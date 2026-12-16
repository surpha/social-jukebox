# Architecture

## Runtime and ownership

```text
Host dashboard ── bearer requests ──┐
Guest browser ── cookie + code ────┴─ FastAPI routers ── SQLAlchemy ── PostgreSQL
                                          │                   ▲
                                   EngineManager              │
                                     SpaceEngine ────────── DbStore
                                          │
                                      LiveSpotify ── async httpx ── Spotify Web API
                                          │
SpaceEngine snapshots ── SSE ── live.js ──┴─ host and guest views
```

[app/main.py](app/main.py) registers routers and static assets. Its lifespan runs [init_db](app/database.py), restarts active engines and stops them and the HTTP client on shutdown. Each process has an independent registry, subscriber set and caches. **Use one worker and one instance.** Multiple processes could compete for playback and miss updates. Horizontal scaling would require shared coordination and event distribution.

## Durable state

See [models.py](app/models.py), [schemas.py](app/schemas.py) and [database.py](app/database.py). Table creation uses SQLAlchemy metadata. Existing databases receive explicit idempotent SQL in `_MIGRATIONS`. Model edits alone cannot upgrade an existing table.

| Entity | Lifetime and meaning |
|---|---|
| User | Owns spaces. Spotify account ID uniquely identifies new logins. Email and legacy identity fields may be null. Encrypted Spotify tokens support playback. |
| Space | Persistent six-character code, owner and active flag. New spaces start inactive. Activation starts the engine. Deactivation stops it and clears local queue items and votes. Deletion also removes the space. |
| QueueItem | Spotify track, display metadata, score and creation time. Current flow moves from pending to queued to removal. |
| Vote | Per queue item and voter UUID. Up contributes +1 and down contributes −1. Switching changes the score by two. |

A space separates requests and votes. Playback belongs to the host’s Spotify account. Two active spaces with one host can affect the same Spotify queue. For independent sessions use different hosts.

## Requests and identity

- [pages.py](app/routers/pages.py) serves `/`, `/dashboard`, `/s/{code}`. GET `/join?code=...` trims and uppercases six ASCII letters/digits, redirects existing codes with 303 and renders errors with 400.
- [auth_routes.py](app/routers/auth_routes.py) handles GET `/api/auth/spotify/login` and `/api/auth/spotify/callback`. Signed state and a short-lived nonce cookie bind the login response. The callback resolves the Spotify profile and upserts by account ID. The dashboard consumes the JWT fragment, clears it from the URL and uses a bearer token for `/api/auth/me` and owner requests.
- [spotify.py](app/routers/spotify.py) handles GET `/api/spotify/link`, `/callback` and `/status` under the Spotify prefix. Linking uses a distinct state purpose and owner ID. POST `/api/spotify/playback/{action}` handles play, pause and skip. [spotify_client.py](app/spotify_client.py) manages HTTP, encrypted tokens, per-owner refresh locks and rate-limit backoff.
- [spaces.py](app/routers/spaces.py) handles authenticated GET/POST `/api/spaces`, PATCH `/{code}/activate` or `/{code}/deactivate`, and DELETE `/{code}`. GET `/{code}/qr` returns a public PNG based on APP_URL.
- [queue.py](app/routers/queue.py) exposes guest routes below `/api/spaces/{code}`. GET search, recommendations, queue, my-votes and events. POST add, vote and downvote. The 30-day voter cookie identifies a browser, not a verified person. Guests can prepare an inactive queue.

## A request becomes a song

1. Search uses host authorization and a five-minute cache per owner and lowercased query. Add validates a 22-character track ID and resolves metadata server-side. The queue caps pending tracks at 50. Adding creates an initial upvote.
2. Vote toggles lock the pending item and update the score with SQL arithmetic. Commit precedes engine notification. The queue loop coalesces bursts over 150 ms and reloads by descending score then ascending creation time.
3. [SpaceEngine.tick](app/engine.py) reads playback and fills an empty on-deck slot when playback has a current item and pending music is available. The choice can lock early in a song. `mark_queued` conditionally claims a pending row before the Spotify call. A failed send attempts to revert it. The database and Spotify cannot commit atomically.
4. When the chosen track starts, the engine removes the item and its votes. A progress reset helps identify same-track repeats. Reconciliation tolerates lag by requiring three misses. An unavailable snapshot does not establish removal. The UI shows only a subset of Spotify’s queue. Startup restores the newest queued item and cleans up extra queued rows.

## Live updates

Active playback normally polls at most five seconds apart outside backoff, with shorter delays near transitions. The Spotify queue refreshes on changes and periodically at 15 seconds. Each subscriber holds only the latest snapshot. Normal elapsed time is interpolated locally. Visible changes or progress drift over 2.5 seconds trigger publication.

GET `events` releases the request DB session and streams JSON over SSE. Clients receive `active`, `space_name`, `now_playing`, `up_next`, `queue`, `spotify_queue` and `recommendations`. Active streams send heartbeat comments after 15 quiet seconds. Inactive streams recheck PostgreSQL every 10 seconds. A deleted space emits a deletion signal. GET `queue` includes private `my_votes` in its snapshot. The shared stream omits them.

[Shared browser code](app/static/live.js) handles EventSource, track rendering, queue updates and progress. [Dashboard](app/templates/dashboard.html) and [guest room](app/templates/space.html) bind their own controls. See [HARNESS.md](HARNESS.md) for end-to-end checks.

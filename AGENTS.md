# Working on Social Jukebox

Read [HANDOFF.md](HANDOFF.md) for current product choices and known gaps. Check `git status -sb`, `git log -5 --oneline` and `git branch -vv` before editing. The release baseline is GitHub `origin/main`. A local worktree or feature branch can be older. Preserve unrelated edits. For new branches use `codex/<topic>` unless directed otherwise.

## Find the change

| Task | Start here | Verify |
|---|---|---|
| Login, account linking | `app/routers/auth_routes.py`, `app/auth.py`, `app/routers/spotify.py`, `app/spotify_client.py` | OAuth guards and email-free login in `tests/test_api_integration.py` |
| Spaces, guest join, QR | `app/routers/pages.py`, `app/routers/spaces.py` | Join, lifecycle and ownership tests |
| Voting, SSE, skips | [Realtime skill](.agents/skills/jukebox-realtime/SKILL.md) | Engine, events and API tests |
| Templates and styles | [UI skill](.agents/skills/jukebox-ui/SKILL.md) | Mobile and desktop plus CSS rebuild when needed |
| Deployment or downtime | [Release skill](.agents/skills/jukebox-release/SKILL.md) | CI, matching Render deployment and both probes |

## Preserve these contracts

- One process owns engine state. New listeners must share it. Keep external I/O asynchronous and release database connections before long-lived streams.
- Keep guest voting anonymous. Resolve track metadata on the server, restrict votes to pending items and keep personal votes out of shared events.
- Keep login and playback linking distinct. Identity comes from Spotify account ID. Email can be absent. Never merge accounts by display name.
- Preserve the minimal UI, original signal mark, six-character join path and existing QR links. Keep the service Spotify-only and free unless scope changes.
- Use a separate development DB. Never commit credentials, export live data into fixtures or paste raw OAuth URLs into reports. Startup can modify schema and resume playback.
- Pushing to `main` can deploy production. Confirm the requested scope covers publishing before doing so. Avoid testing playback or destructive actions against a real space without authorization.

## Finish a change

Use [HARNESS.md](HARNESS.md) for setup and checks. Report what ran, skips and anything requiring a live account. Update the relevant architecture, operations or setup section alongside changed behavior. For meaningful handoffs, update [HANDOFF.md](HANDOFF.md) with decisions, evidence and remaining work. Keep historical milestones in [CHANGELOG.md](CHANGELOG.md). Treat code and fresh observations as authoritative when notes drift.

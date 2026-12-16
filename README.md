# Social Jukebox

[Open the app](https://social-jukebox.onrender.com/) · [Resume development](HANDOFF.md) · [Agent guide](AGENTS.md) · [Architecture](ARCHITECTURE.md) · [Testing](HARNESS.md) · [Operations](OPERATIONS.md) · [Changes](CHANGELOG.md)

A Spotify Premium host plays music on one device. Guests use their own phones to choose what plays next.

1. **Host** — Continue with Spotify, start playback in Spotify, create a space and activate it. Open Manage to control playback.
2. **Guests** — Scan the QR code, follow the link or enter the six-character space code on the homepage. No guest account required.
3. **Queue** — Search for tracks, add them, then vote up or down. The highest score wins the next available slot. Earlier submissions win ties. Once a song is in Up next, voting affects later choices.
4. **End the session** — Deactivating preserves the space and code but clears its local queue and votes. A track already sent to Spotify can remain in Spotify’s queue.

## Start from a fresh checkout

Use Python 3.11, Git and a shell at the repository root. The commands below use a POSIX shell. On Windows activate with `venv\Scripts\Activate.ps1` in PowerShell.

```sh
git clone https://github.com/surpha/social-jukebox.git
cd social-jukebox
python3.11 -m venv venv
source venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q -rs
```

Tests use fake Spotify responses and temporary PostgreSQL. No Spotify app or production credentials are needed. Check the skip summary in [HARNESS.md](HARNESS.md). To preview the homepage without starting the database or engines, run the following and visit [the local site](http://127.0.0.1:8000/).

```sh
python -m uvicorn app.main:app --lifespan off --host 127.0.0.1 --port 8000
```

Use this only for static page work. Database routes can still use configured connections.

## Run the full app locally

Use an **isolated development database**. Startup applies schema changes and restores engines for active spaces. Running a second copy against production could send duplicate playback commands.

1. Create a PostgreSQL database with a role allowed to create and alter its tables. A local example is `createdb social_jukebox_dev` using your local PostgreSQL role.
2. Copy [.env.example](.env.example) to `.env` if you don't already have one. Replace all placeholders. Keep secrets out of Git.
3. Register both exact [redirect URIs](https://developer.spotify.com/documentation/web-api/concepts/redirect_uri) in the [Spotify developer dashboard](https://developer.spotify.com/dashboard). Use the same host when opening the app so the login cookie returns to the right origin.

| Setting | Development value or source |
|---|---|
| `DATABASE_URL` | `postgresql+asyncpg://USER:PASSWORD@127.0.0.1:5432/social_jukebox_dev` with URL-encoded credentials |
| `APP_URL` | `http://127.0.0.1:8000` without a trailing slash |
| `SPOTIFY_LOGIN_REDIRECT_URI` | `http://127.0.0.1:8000/api/auth/spotify/callback` |
| `SPOTIFY_REDIRECT_URI` | `http://127.0.0.1:8000/api/spotify/callback` for reconnecting playback |
| `SPOTIFY_CLIENT_ID`, `SPOTIFY_CLIENT_SECRET` | Your development Spotify app |
| `SECRET_KEY` | Generate once with `openssl rand -hex 32` and keep stable for this database |
| `APP_NAME` | Optional, defaults to Social Jukebox |

```sh
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Visit [the homepage](http://127.0.0.1:8000/) or [interactive API docs](http://127.0.0.1:8000/docs). For a local guest test open a private browser window on the same machine. A QR link to loopback will point a phone at itself.

## Development map

FastAPI serves Jinja templates, vanilla JavaScript and committed CSS. SQLAlchemy uses asyncpg. One in-memory engine per active space shares Spotify playback state with all subscribers over Server-Sent Events (SSE). Run a single application process.

- [Architecture and API](ARCHITECTURE.md) explains persistence, playback and browser state.
- [Test and UI harness](HARNESS.md) includes focused tests, CSS rebuilds and manual checks.
- [Deployment and troubleshooting](OPERATIONS.md) covers Render, Supabase and UptimeRobot.
- [Skills](SKILLS.md) provides task-specific instructions you can open in any editor.

## License

MIT

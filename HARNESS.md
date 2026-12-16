# Development and test harness

Run from the repo root in the [README virtual environment](README.md). CI uses Python 3.11 on Ubuntu. [The workflow](.github/workflows/ci.yml) runs on PRs and pushes to main.

```sh
python -m compileall -q app
python -m pytest -q -rs
git diff --check
```

## Targeted checks

| Change | Command |
|---|---|
| Playback and event lifecycle | `python -m pytest -q tests/test_engine.py tests/test_events.py` |
| Spotify client and retries | `python -m pytest -q tests/test_spotify_client.py` |
| Login, guest codes, voting, database, lifecycle | `python -m pytest -q -rs tests/test_api_integration.py` |
| Imports, routing, liveness and DB failure | `python -m pytest -q tests/test_imports.py tests/test_health.py` |

[conftest.py](tests/conftest.py) overrides DATABASE_URL before app imports. pgserver starts a disposable local PostgreSQL cluster. The integration fixture drops and recreates tables. **Never point it at a shared database.** If startup fails it selects an unusable URL and skips database tests. Check skips even after a green run. Check the dev dependencies, local PostgreSQL binary support and writable temporary/cache directories. The generic skip reason can hide a permission error.

The engine suite uses fake Spotify and store implementations. Drive ticks and clock changes deterministically. The HTTP integration suite uses an ASGI transport, simulated Spotify and real temporary SQL. These tests do not authenticate a real account or prove mobile playback.

## UI workflow

Jinja templates and `app/static/live.js` supply Tailwind classes. Edit [tailwind.input.css](tailwind.input.css) and [tailwind.config.js](tailwind.config.js) for shared styles. The homepage also loads handwritten [home.css](app/static/home.css). Node and npm are only needed to rebuild Tailwind.

```sh
npx tailwindcss@3 -c tailwind.config.js -i tailwind.input.css -o app/static/app.css --minify
node --check app/static/live.js
```

Commit regenerated CSS when it changes. Check stylesheet version query strings across all affected templates if clients retain an older asset. Keep class names discoverable by Tailwind. Preview at narrow phone and desktop widths, including long names and keyboard focus.

## Manual smoke test

Use a disposable development space and an authorized playback account.

1. Open the homepage without login. Submit an incomplete code and a nonexistent six-character code. Verify readable errors. Use an existing lowercase code with outer spaces and verify navigation.
2. Sign in as host, check that the dashboard opens, create a space and start Spotify playback on the intended device. Activate and open Manage.
3. Join in two isolated browser profiles. Verify search, adding, duplicate rejection and both vote directions. Toggle a vote off, then switch directions. Shared counts should converge while each guest keeps their own vote state. Use multiple pending tracks because the first one may lock immediately.
4. Check pause, resume, skip, natural transition, reconnect and an inactive room. Confirm the same on-deck track across clients. Verify that local pending tracks and votes clear on deactivation and the space code survives.
5. Check [both probes](OPERATIONS.md). Document exact outcomes and any missing live coverage.

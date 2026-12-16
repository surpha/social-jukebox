# Resume development

**Last documented baseline — 17 December 2026.** Production app commit `029a3da` passed 53 tests locally and GitHub CI. Both HTTP monitors reported Up at setup. This is a historical checkpoint. Check [current CI](https://github.com/surpha/social-jukebox/actions) and [operations](OPERATIONS.md) before reporting current health.

## Start here on another machine

Clone [main](https://github.com/surpha/social-jukebox/tree/main) and follow [README.md](README.md). In an existing checkout run the following before choosing a base.

```sh
git status -sb
git fetch origin
git log -1 --oneline origin/main
git log --oneline --left-right HEAD...origin/main
```

The realtime work originated on `rebuild/realtime` and shipped to `main`. Historical branches include different queue experiments. A previous checkout had local `main` pinned at `cfdc3e9` in another worktree. Use the fetched release branch for new work. No local paths or prior chat are required.

## Decisions and open edges

- Keep Spotify as the sole provider. Apple Music and YouTube were explored and deferred. Avoid paid infrastructure changes without an explicit request.
- Keep the original Wi-Fi music note, charcoal background, DM Sans, restrained green actions and direct Spotify sign-in. Signed-in visitors can join from home or open the dashboard.
- The current app uses Spotify account IDs. Older email-only owners may have spaces that aren't associated with their new login. There is no automatic backfill. Preserve old rows and require verified ownership before any recovery.
- Render, Supabase and two UptimeRobot checks are configured externally. Git carries configuration examples and instructions only. A new checkout needs separate developer credentials for real playback.
- The last completed task was monitoring. No feature is committed as the next task. For playback reports, capture the symptom, device, time, active space count and whether Spotify already had a queue. Verify real device transitions separately from mocked tests.

## Suggested opening prompt

> Read AGENTS.md and HANDOFF.md, compare this checkout with origin/main, then use the relevant workflow in SKILLS.md for my request. Preserve local work and tell me which checks you performed.

When handing off unfinished work, record the branch, last tested commit, files in progress, next reproducible step and any external dependency. Avoid credentials or personal details.

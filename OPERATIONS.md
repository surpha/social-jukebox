# Deployment and operations

[Production](https://social-jukebox.onrender.com/) · [GitHub Actions](https://github.com/surpha/social-jukebox/actions) · [Render](https://dashboard.render.com/) · [Supabase](https://supabase.com/dashboard) · [UptimeRobot](https://dashboard.uptimerobot.com/monitors)

## Release path

1. Run [the harness](HARNESS.md). Review the full diff from fetched main, including dependencies, generated files and schema changes. Pushing to GitHub main triggers Render and CI independently. CI success alone cannot prove which revision is live.
2. For an authorized release, publish the tested revision through the repository workflow. Check the Render commit and startup logs. [render.yaml](render.yaml) installs requirements.txt, runs Uvicorn with one worker and uses `/health` for liveness. Keep one instance because playback and subscribers are process-local.
3. Verify both probes, then exercise the changed flow. Check the deployed asset or page against the intended change. Record the commit and any untested user interactions.

```sh
curl -fsS --max-time 60 https://social-jukebox.onrender.com/health
curl -fsS --max-time 60 https://social-jukebox.onrender.com/health/db
```

## Configuration and recovery

Render holds the production values for [.env.example](.env.example). APP_URL is the public HTTPS origin. Register both callback paths from [README.md](README.md) on that same origin. Use the Supabase session pooler URL with the asyncpg scheme. Preserve SECRET_KEY across redeployments because it signs sessions and protects stored Spotify credentials. A new environment should use a separate DB and key. Never copy production credentials into documentation.

For a failed rollout, identify the last healthy revision, then compare build and startup logs. Check schema compatibility before an authorized rollback. A Render rollback changes app code only. Startup SQL and Spotify queue side effects can persist. Avoid destructive schema rollback. After recovery verify both probes and the affected workflow.

## Monitoring

Both free HTTP monitors were configured at 10-minute intervals. GET and HEAD work on either path. Their prior history includes old 404s. Check the latest sample time and incident details.

| Monitor | Probe | Interpretation |
|---|---|---|
| [Social Jukebox Keepalive](https://dashboard.uptimerobot.com/monitors/803781217) | `/health` | 200 means the web process responded. Render uses this path. |
| [Social Jukebox Database](https://dashboard.uptimerobot.com/monitors/803781204) | `/health/db` | Executes SELECT 1 in a fresh session with a five-second timeout. Returns 503 on failure. Responses disable caching. |

Neither check confirms Spotify access or track transitions. Monitoring provides no uptime guarantee. [Render free services](https://render.com/docs/free) may sleep or exhaust shared hours. [Supabase free projects](https://supabase.com/docs/guides/platform/free-project-pausing) can pause for low activity.

| Symptom | First checks |
|---|---|
| Both probes fail | Confirm service status, deployed revision, startup migration logs and database availability. The app initializes the DB before accepting requests. |
| Only DB probe fails | Check Supabase status, pooler host, connection capacity and network latency. Avoid printing the connection string. |
| Login loops | Verify exact callback and APP_URL origins, login cookie and provider account ID. Older accounts may lack the new ID. Avoid logging OAuth parameters. |
| Stale playback | Check active device, host subscription, rate limits, room activation, competing spaces and worker count. Compare the room snapshot to the SSE stream. |
| New frontend missing | Compare deployment SHA, generated CSS and stylesheet versions. Verify the intended page in a fresh browser. |

# Project milestones

Selected changes through 17 December 2026. Use Git history for the full record.

| Commit | Behavior |
|---|---|
| `029a3da` | Added separate database readiness, leaving Render liveness independent. Two UptimeRobot monitors were configured outside Git. |
| `d721931` | Added homepage guest join by code and a dashboard option for signed-in hosts. |
| `03597f6` | Simplified UI, adopted DM Sans and made Spotify login a single action. |
| `aba88f3` | Made email optional and switched login to Spotify account ID. No automatic legacy owner migration. |
| `50ecae6` | Introduced Social Jukebox’s signal-note identity. |
| `06e07ed` | Serialized overlapping vote toggles and reconciled Up next during playback. |
| `3786cd1` | Filled the next Spotify slot promptly to handle mid-song skips. |
| `0e98821` | Introduced per-space engines, SSE, asynchronous Spotify requests and regression coverage. |

---
name: jukebox-realtime
description: Diagnose or change Social Jukebox voting, Spotify queue handoff, playback timing and SSE synchronization across listeners.
---

# Trace one track

Read [architecture](../../../ARCHITECTURE.md). Distinguish a pending request, an on-deck claim, the actual Spotify queue and a browser snapshot. Identify the first layer where the observed state diverges.

- For incorrect counts, reproduce with two independent voter cookies and overlapping requests from one cookie. Check the pending-row lock, SQL delta, vote row, commit and queue notification in `app/routers/queue.py`.
- For incorrect skips, use the fake store and Spotify in `tests/test_engine.py`. Drive ticks through claim, enqueue failure, manual removal, track change or replay. Check which claims survive a restart and how many Spotify calls occurred. An unavailable queue response must not count as evidence of removal.
- For stale views, compare `SpaceEngine.payload()`, the subscriber’s latest snapshot, offline rechecks and `app/static/live.js`. Test a slow listener and reconnection. Keep votes private and avoid per-listener Spotify polling.

Add a focused regression reproducing the failure. Run the relevant commands in [HARNESS.md](../../../HARNESS.md) and distinguish fake playback from verified device behavior.

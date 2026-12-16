---
name: jukebox-release
description: Check a Social Jukebox rollout or diagnose Render, Supabase and UptimeRobot incidents. Use for production status, deployment verification or release preparation.
---

# Identify the deployed revision

Use [OPERATIONS.md](../../../OPERATIONS.md) for URLs, probe behavior and recovery. Start with read-only observations. A request for status alone does not authorize a redeploy or changes to monitors.

1. Compare the intended commit with GitHub main, CI and Render’s live revision. Check timestamps so an old incident does not obscure the latest sample.
2. Probe both health paths. If startup never completed, check database initialization first. If only readiness fails, inspect database availability and pooler configuration. If both succeed, reproduce the affected workflow separately.
3. For a requested release, review the main-to-target diff, test results, schema compatibility and single-worker configuration. Publish only within the authorized scope. Monitor the specific revision until success or an actionable failure. Stop repeated deploys on the same unexplained error.
4. Report observed status, revision, user-visible verification and outstanding risks. Redact account details, callback queries and secrets.

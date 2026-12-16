---
name: jukebox-ui
description: Change or verify Social Jukebox homepage, code entry, host dashboard, mobile guest controls, shared rendering or Tailwind assets.
---

# Follow a user action

Trace the page in `app/routers/pages.py`, its Jinja template and shared JavaScript. Check DOM IDs, delegated data attributes and the server payload before changing markup. Preserve escaped track and space names. Use the original signal note, DM Sans, simple neutral surfaces and green actions.

- For entry changes, check anonymous and signed-in states, a valid six-character code, malformed input, unknown spaces and the direct QR route. Keep callback errors visible.
- For queue changes, check host and guest rendering separately. Test an empty list, long titles, live updates while searching and the difference between a local vote and shared totals.
- For asset changes, follow the [CSS rebuild and preview instructions](../../../HARNESS.md). Check the narrowest layout first for clipped labels, wrapping, keyboard focus and touch targets. Commit affected generated CSS.

Report which pages, widths and states you actually saw, distinguishing mock data from live accounts.

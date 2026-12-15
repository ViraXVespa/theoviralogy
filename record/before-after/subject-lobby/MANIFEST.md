# MANIFEST — The Subject record and its lobby (BEFORE)

- **Surface:** The Subject lobby (the home the making loop enters by) and the subject record page — the surface Item 4 re-scopes: the lobby framing (practice banner, nav row, subject card, facet tabs, toggle card) above the record's first step row.
- **Plan item:** Session 6 plan Item 4 — the Subject record and its lobby re-scoped. **Issue:** DD #1826 (cited on the plan: DD #761).
- **Front / route:** SPA, `#/` (lobby) and `#/s/<subject>` (record), as served by the deployed studio.
- **Deployed build stamp:** checkout `1106c05855bfd6a7d25904d54008a5ce57e1165a` — read from the studio's own info surface (`GET /api/studio/info` → `substrate`) at capture time: `checkout_now` identical, `diverged: false`, its words "serving the checkout it started on (1106c05855bf)"; interpreter `C:\Users\Vira\Muse\studio-DepthDriver\.venv\Scripts\python.exe`; game WhatDwellsBelow; `simulated: false`.
- **Captured:** 2026-12-13, 12:59–13:00 CST. Phone form 412×915 @ DSF 2, Chromium (Playwright, DepthDriver repo venv) through the 127.0.0.1 tunnel to the laptop's studio.

## What could not be walked, and why

**The subject record page could not be walked on this build: the store the deployed studio serves holds no subjects.** `GET /api/studio/subjects` at capture time answered `{"subjects": []}`, and the lobby renders its empty state ("Nothing here yet" — the welcome card and the start panel). A direct route to a known subject (`#/s/ikael`) answers "Not found — no subject ikael" (capture 05). So this before set is the lobby as it stands; the record half of Item 4's pair has no before on this build, and the manifest says so rather than dressing the lobby as the record. If the studio is repointed at a populated store before Item 4 lands, this set must be refreshed (the archive's rule) so the record's before exists.

## The walk, in order

| # | File | State |
|---|---|---|
| 1 | `before/01-lobby-top.png` | Lobby top: "Nothing waiting.", the empty state — "Nothing here yet", the welcome card, "Start something new" |
| 2 | `before/02-lobby-scrolled.png` | Scrolled: the start panel — "15 kinds of thing — pick one to begin" |
| 3 | `before/03-start-type-picker.png` | "Start something new" followed: the type picker (`#/start`) |
| 4 | `before/04-start-scrolled.png` | The picker scrolled — the kinds in full |
| 5 | `before/05-subject-route-not-found.png` | The direct subject route's answer on this build: "Not found — no subject ikael" (evidence for the note above, not a walk step) |
| — | `before/walk.webm` | Screen recording of the whole walk |

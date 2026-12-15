# MANIFEST — The header residue (BEFORE)

- **Surface:** The Smoke header as it stands — the status toggle, the aggregate bar and its segments, and the Filters / Settings word-buttons in place.
- **Plan item:** Session 6 plan Item 11 — the header residue (a priced line, in interrogative form: the buttons are put to the Author on the walk; nothing converts in advance of her word). **Issue:** DD #1831 (cited on the plan: DD #1623, DD #1066).
- **Front / route:** SPA, `#/smoke`, as served by the deployed studio.
- **Deployed build stamp:** checkout `1106c05855bfd6a7d25904d54008a5ce57e1165a` — read from the studio's own info surface (`GET /api/studio/info` → `substrate`) at capture time: `checkout_now` identical, `diverged: false`, its words "serving the checkout it started on (1106c05855bf)"; interpreter `C:\Users\Vira\Muse\studio-DepthDriver\.venv\Scripts\python.exe`; game WhatDwellsBelow; `simulated: false`.
- **Captured:** 2026-12-13, 13:00–13:01 CST. Phone form 412×915 @ DSF 2, Chromium (Playwright, DepthDriver repo venv) through the 127.0.0.1 tunnel to the laptop's studio.

## The header as measured (DOM, at capture — `before/header-buttons.json`)

| Control | Width | Notes |
|---|---|---|
| Menu (☰) | 44px | aria-label "Menu" |
| Activity pill ("Idle") | 40px | the watcher/jobs state word; its width follows its word |
| **Status toggle** | **40px** | the #1623 icon button with tone dot; its aria-label speaks the full line: "Not proven yet — 33 of 101 passing · 20 need your eyes · 18 still to run of the 40 owed." |
| Bar segment — passed | 61px | aria "Green is passed · 33" |
| Bar segment — failed | 40px | aria "Red is failed · 22" |
| Bar segment — needs a look | 50px | aria "Solid orange is needs a look · 27" |
| Bar segment — out of date | 33px | aria "Woven orange is out of date · 18" |
| Bar segment — skipped | 2px | aria "Grey is skipped · 1" |
| **Filters** | **59px** | word-button — Item 11's figure, as measured |
| **Settings** | **71px** | word-button — Item 11's figure, as measured |

The plan's "still word-buttons at 59/71px" is confirmed to the pixel on this build.

## The walk, in order

| # | File | State |
|---|---|---|
| 1 | `before/01-header-top.png` | The header at rest: toggle, bar, Filters, Settings |
| 2 | `before/02-filters-open.png` | Filters tapped: the category chips stand under the bar (Passed · 33, Failed · 22, Needs a look · 27, Out of date · 18, Skipped · 1) |
| 3 | `before/03-settings-open.png` | Settings tapped: the settings chips (Review: One at a time / In groups; Pictures: Side by side / Top and bottom; Reference pictures; Shared frame) — opened only, no value changed |
| 4 | `before/04-status-toggle-open.png` | The status toggle tapped: the headline stands in the bar's place — "Not proven yet — 33 of 101 passing · 20 need your eyes · 18 still to run of the 40 owed." (the settings row from step 3 still stands above; the toggle's own state is the headline) |
| 5 | `before/05-header-scrolled.png` | Scrolled 1500px: the sticky header in its scrolled state |
| — | `before/header-buttons.json` | The DOM measurement above, as taken |
| — | `before/walk.webm` | Screen recording of the whole walk |

## Notes

- The pair completes when Item 11 is executed or closed by the Author's word on the walk: if the icons convert, the `after/` set is this same walk against the converted header; if the words stay, this set stands as the residue's portrait and the item closes on it.

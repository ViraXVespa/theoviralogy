# MANIFEST — Verify (BEFORE)

- **Surface:** Verify — the queue of what only a human can confirm: the game's unmarked workflows, step actions, and step kinds, grouped and folded, with the mark sheet as its judgement flow.
- **Plan item:** Session 6 plan Item 3 — Verify re-scoped. **Issue:** DD #1825 (cited on the plan: DD #762, DD #1332).
- **Front / route:** SPA, `#/verify`, as served by the deployed studio. (On this build the server answers every non-API path with the SPA, so the SPA successor is the front as served; no separate legacy page is served by this build.)
- **Deployed build stamp:** checkout `1106c05855bfd6a7d25904d54008a5ce57e1165a` — read from the studio's own info surface (`GET /api/studio/info` → `substrate`) at capture time: `checkout_now` identical, `diverged: false`, its words "serving the checkout it started on (1106c05855bf)"; interpreter `C:\Users\Vira\Muse\studio-DepthDriver\.venv\Scripts\python.exe`; game WhatDwellsBelow; `simulated: false`.
- **Captured:** 2026-12-13, 12:58–12:59 CST. Phone form 412×915 @ DSF 2, Chromium (Playwright, DepthDriver repo venv) through the 127.0.0.1 tunnel to the laptop's studio.
- **State at capture:** **0 of 368 marked, 368 pending** — the plan's 368-row ledger, untouched. The mark sheet was opened and closed without submitting; the queue was re-read after the walk (`GET /api/studio/verify`: checked 0, total 368) — the walk wrote nothing.

## The walk, in order

| # | File | State |
|---|---|---|
| 1 | `before/01-queue-top.png` | Queue top: search ("Find in the list", 368 of 368, Clear), the head card "0 of 368 marked" over its bar, "No new reports →", the honest-limit line, first group open |
| 2 | `before/02-not-proven-open.png` | "What these checks do not prove" fold opened |
| 3 | `before/03-queue-rows.png` | Scrolled: the first group's rows — each with its run link, More fold, "It works" / "It's broken" |
| 4 | `before/04-row-more-open.png` | A row's More fold opened (the full text one tap away) |
| 5 | `before/05-second-group-open.png` | The second group ("Changing pictures") opened |
| 6 | `before/06-mark-sheet-open.png` | The judgement flow's threshold: the mark sheet for "Picture from a description (Qwen Image)" — "Right now: Not marked", the note field, It works / It's broken / Save the note only / Close |
| 7 | `before/07-mark-sheet-closed.png` | The sheet closed via Close — nothing submitted, the queue as it was |
| — | `before/walk.webm` | Screen recording of the whole walk |

## Notes

- "It works" marks immediately on tap, so it was never tapped; the sheet in 06 is as far as the judgement flow can be walked without writing. The pair completes at Item 3's landing with an `after/` set walked in this same order — and the after walk owes the same restraint, or a practice store.

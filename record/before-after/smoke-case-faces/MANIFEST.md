# MANIFEST — Smoke's case faces (BEFORE)

- **Surface:** Smoke's case faces — the review queue's one-at-a-time case face, its folds, the queue browser, and the Every-case list below.
- **Plan item:** Session 6 plan Item 2 — Smoke's case faces re-scoped. **Issue:** DD #1824 (cited on the plan: DD #890, DD #1066).
- **Front / route:** SPA, `#/smoke`, as served by the deployed studio.
- **Deployed build stamp:** checkout `1106c05855bfd6a7d25904d54008a5ce57e1165a` — read from the studio's own info surface (`GET /api/studio/info` → `substrate`) at capture time: `checkout_now` identical, `diverged: false`, its words "serving the checkout it started on (1106c05855bf)"; interpreter `C:\Users\Vira\Muse\studio-DepthDriver\.venv\Scripts\python.exe`; game WhatDwellsBelow; `simulated: false`. The page corroborates on its face: "Counted by the studio's code at checkout 1106c05" (visible in 03).
- **Captured:** 2026-12-13, 12:56–12:58 CST. Phone form 412×915 @ DSF 2, Chromium (Playwright, DepthDriver repo venv) through the 127.0.0.1 tunnel to the laptop's studio.
- **State at capture:** review queue standing at "Reviewing · 20 to go"; the Every-case list reads 101 cases — 33 passed, 22 failed, 27 needs a look, 18 out of date, 1 skipped. Nothing was judged, flagged, or run during the walk.

## The walk, in order

| # | File | State |
|---|---|---|
| 1 | `before/01-landing-case-1-top.png` | Landing: header, status bar, Case 1 of 20's face — "Picture from a description (Flux 3 Klein)", NEEDS A LOOK, "VL review couldn't judge this", the claim line, Flag for a look |
| 2 | `before/02-case-face-made.png` | Scrolled: the Made picture and the face's lower folds |
| 3 | `before/03-full-record-open.png` | "The full record" fold opened: What was asked / VL review / Run details sub-folds; the Every-case header and its counts prose below |
| 4 | `before/04-full-record-judgements.png` | Scrolled through the opened record — the judgement sections |
| 5 | `before/05-full-record-deeper.png` | Further down the record |
| 6 | `before/06-queue-browser.png` | "Queue browser — jump to a case" fold opened (group still folded) |
| 7 | `before/07-queue-browser-expanded.png` | The browser's "Needs a look — 20" group expanded |
| 8 | `before/08-queue-browser-case-list.png` | The browser's case entries in view |
| 9 | `before/09-case-2-face.png` | Jumped: Case 2 of 20 — "Change a picture (Flux 3 Klein)" — its face at top |
| 10 | `before/10-pools-below-review.png` | Below the review node: the pools (Reviewed / Known issues / Dispositioned / Out of date bands) |
| 11 | `before/11-pools-scrolled.png` | The pools scrolled |
| — | `before/walk.webm` | Screen recording: steps 1–6 and 10–11 (the main walk) |
| — | `before/walk-queue-browser.webm` | Screen recording: steps 6–9 (browser open → group → list → the jump to Case 2) |

## Notes

- The face's verdict controls (in its Actions fold) were not touched: the walk stops at the judgement threshold, per the archive's rule.
- The pair completes at Item 2's landing with an `after/` set walked in this same order against the landing build.

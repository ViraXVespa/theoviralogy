# Cold screening — depth 2 (The Web), re-screening of the struck build

**Screener:** fresh isolated reviewer, no history with the work. **Sitting:** 2026-12-14, one full depth-2 tour, start to natural end, no skipping.
**Page:** http://127.0.0.1:8907/graph/ (the struck build served from the clone; final-form candidate after the narration-floor and depth-3 strikes).
**Method:** the DepthDriver venv's Playwright driving headless Chromium at 1600×1000. Depth set to 2 with the page's own depth control (readout confirmed: *"Depth 2 · The Web — positions, relations and threads: the argument's full weave"*); the real Play button clicked; the tour sat through in real time. An in-page recorder sampled the beat readout, the story card's visibility and text, the stop control, and a canvas checksum every 50 ms (motion sub-sampled every 200 ms); screenshots every ~45 s plus two 6-frame bursts at 250 ms spacing. 177 presented beats; the tour ended on its own after **623.6 s** of playing time (636.8 s wall including load and setup).
**Environment, stated once and applied throughout:** this VM is slow (shared CPU, software rendering). Experienced durations run long — the priced tour is 471.3 s, the experienced tour 623.6 s, a tax of ≈1.32×. Slowness stretches time; it cannot shorten a card. Where a reading could be machine tax I say so; where it cannot, I convict.

## Verdict for depth 2: FILM — with one standing defect in the picture track

The edit is real. Selection and compression verify exactly (below), the narration now carries the whole film including its final movement, the floor works, and the opening is alive. One defect stands, and it is in the claim's own terms: **for the long middle of the final movement — about 129 seconds and some 45 beats — the picture does not move at all.** The story card advances over a single frozen frame. The ear gets a film there; the eye gets a still. Everything else in this report is secondary to that sentence and to the floor's verdict, which follows.

## The floor's verdict (the purpose of this sitting)

**The floor holds. The 0.41 s card is gone and nothing like it remains.**

- 177 story cards shown, one per presented beat. Durations: **minimum 2.06 s, 10th percentile 2.22 s, median 3.07 s, maximum 9.61 s.**
- **Six cards measured under the 2.2 s floor**, all of them marginal, all priced at exactly 2.2 s in the record, all in the tour's densest stretches:
  - Beat 100 (s6-b2-027, Session 6 discussion — the Temporalists' positions): **2.12 s**
  - Beat 146 (s7-b2-018, Session 7 crossover — the Relay reviews the council): **2.18 s**
  - Beat 150 (s7-b2-022, the Editors' joint correction): **2.19 s**
  - Beat 152 (s7-b2-024, the glyph bisection filing): **2.19 s**
  - Beat 161 (s7-b2-031, Session 7 discussion — the Relay's positions): **2.15 s**
  - Beat 165 (s7-b2-035, the Editors' discussion concurrence): **2.06 s**
- These are shortfalls of 0.01–0.14 s (at most 6%) against cards *priced* at the floor itself, measured by a 50 ms sampler whose two boundary roundings can shave up to ~0.1 s off a segment when its ticks are starved — and these six sit exactly where the page is busiest and tick starvation is worst. The page's own clock cannot run a 2.2 s dwell short; my ruler can read one short. I report them because they were measured, named to the beat, and I do not average them away — but the honest reading is that the floor is effective in price and in experience to within measurement noise. Against the previous build's witnessed 0.41 s worst card at this depth, the worst card in this sitting is five times longer. A further 64 cards land in the 2.2–2.6 s band — the floor is the tour's normal texture at this depth, not an exception.

## Claim by claim

**Selection, compression, order — VERIFIED exactly.** Every one of the 170 record beats the depth-2 grain admits appeared exactly once, in the record's order, established by sequential alignment of the witnessed captions against the ledger (170 of 170 matched; no beat skipped, duplicated, or reordered). The page interleaves 7 Canon separator beats of its own (the per-session closers and the final "Complete Canon"), making the 177 presented. Nothing invented that I could find; the separators are the page's standing furniture, not new beats.

**Opening — NO DEAD OPENING.** Play press → first beat applied: **1,317 ms**, with the first story card arriving in the same instant (the card and the beat are one event). The claim says "about a second"; on this machine it took 1.3 s, some of which is the click's own mechanics. The previous build's ~11 s of dead air is simply not there.

**Ceiling (7.7 s) — BREACHED three times, twice beyond noise.** Beat tenures: median 3.07 s. The overruns:
- **Beat 59 (s4-b1-001 — "The Author rules the delve state smaller", Session 4's opening beat): 9.61 s against a price of 2.20 s.** A viewer waits nearly ten seconds on a beat priced at two. The mechanism is visible in the build: these are session-opening scope changes, and the player waits for the map to settle inside the beat's tenure; on a slow renderer the settle eats the beat whole. Machine slowness is a contributing cause, not an acquittal — the claim is about what a viewer experiences, and on any machine this slow the ceiling breaks here.
- **Beat 65 (s5-b1-001 — the Author's postscript ruling, Session 5's opening beat): 7.89 s against a price of 4.20 s.** Same shape, smaller overrun.
- Beat 30 (s2-b1-002, the Lesser Canon monument): 7.87 s against a price of 7.64 s — 0.23 s over, within settle noise on this machine; recorded, not convicted.
All three are the first presented beat of a session. No other beat of the 177 exceeds the ceiling.

**Narration — COMPLETE, including the final movement.** The story card was present for **100% of the tour's playing time** — 177 of 177 beats carried a card, zero beats storyless. Session 7's chapter (presented beats 113–176, 191 s) ran at 100% card presence; the whole tail including separators, 194 s at 100%. The previous build's headline defect — the narrator withdrawn for the final chapter's whole length — does not occur in this build. Card text rendered whole in every frame I inspected; no doubling, no mid-word truncation witnessed at this depth.

**Transfers and motion — TRUE for most of the film, FALSE for the final movement's middle.** In the active chapters the picture genuinely travels: burst frames 250 ms apart show continuous canvas change, and full-resolution frame pairs from Sessions 1–2 differ across 13–30% of the graph region. But the canvas checksum stood still for one unbroken **128.8 s** stretch beginning ~456 s into the tour (presented beats ~120–165 — Session 7's §IX readings, summons, interpretations and crossover), and full-resolution frames prove it is not my sampler's blindness: the graph region of the frames at ~459 s, ~507 s and ~555 s is **pixel-identical (0.000% of pixels changed)**, and the region right of the story card is likewise identical; the only pixels that move in that stretch are the story card's own text. The frame the film freezes on is the whole record standing at once, wide — the presented beats' subjects are inside it somewhere, but nothing in the picture marks them: no travel, no arrival, no redraw. When the chapter turns to the Arbitration and the Build (~beat 166), motion resumes. A cold viewer's experience of the film's last movement is: two minutes of narration over a poster, then the film starts moving again for its close.

## Cold-viewer stumbles

- **The depth flyout never closes.** Opened to set the depth, it stayed on screen for the entire ten minutes, parked over the graph's right edge; in the frames it clips at least one node and its label at that edge (visible in `frames/t0507.png`), and it is still open in the resting end frame (`frames/99-end.png`). A visitor who opens it to explore depths watches the rest of the film with a panel standing in it.
- **The frozen frame's density.** The still the final movement sits on is the full record at once; labels collide in its dense quarters and nothing in the picture tells the eye where the current beat lives. The caption and card carry that information alone.
- **The vertical depth slider did not answer my arrow keys** after clicking its thumb; I set the depth through the control's own input value, which the page accepted and displayed correctly. A keyboard-first visitor may find the control stubborn.
- The end is clean: the tour closes on the "Complete Canon" beat, the beat row withdraws, Play returns, no error state.

## Evidence

- `timing_log.json` — the full recorder output (beat/card/stop samples, canvas-motion samples, all 141 distinct story texts), with sitting metadata.
- `frames/` — `00-landing.png`, `01-depth-set.png`, periodic frames `t0046`–`t0634`, motion bursts `burstA-*` (~100 s in) and `burstB-*` (~250 s in), and `99-end.png`. The frozen stretch is frames `t0459.png`, `t0507.png`, `t0555.png`; the resumption is `t0586.png`.

*Verdict restated: depth 2 at this build is a film — edited, ordered, fully narrated, its floor effective — whose final movement's picture freezes for ~129 s while its narration walks on. The floor question this sitting was called to answer: answered, it holds.*

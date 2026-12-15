# COLD SCREENING — Screener C — HEAD 658d241 — Depth 3, "The Record"

## VERDICT — Depth 3: **PROJECTION** — with a film's first two movements, a film's narration, and a film's pricing

The Record's new register is real: the extended edition's beats are held at their extended prices, measurably, in experience — this is not the old tour merely relabelled. But the question this depth has always turned on is the scope question, and on the scope question the final build is, in its final movement, the prior build again: **the last third of the tour — Session 7's whole chapter, 89 steps — plays under one full-record wide frame, 99% of sampled frames wide in a single unbroken run from step 177 to the end**, and across long stretches of that movement the canvas does not move at all while the narration advances beat after beat. An edition that dwells must dwell *on* something; this one dwells on everything at once, which is to say on nothing in particular. The pricing is an edition's. The picture is a projection's.

## Environment and method

Headless Chromium (Playwright, the DepthDriver repo venv), viewport 1280×800, software rendering (SwiftShader), on the shared-CPU VM; the page served locally from HEAD **658d241** at http://127.0.0.1:8911/graph/. Visitor-real throughout: depth set through the page's own depth control (flyout opened, slider driven by keyboard to "Depth 3 · The Record"; the flyout closed cleanly on Release — the old flyout residue did not recur), playback started with the real Play button. No witness API was used to advance anything; page state (beat slider, beat caption, story card) was read only to measure. Polls every ~0.22 s; screenshots every ~2 s (347 frames kept). Characterisation of the machine: requestAnimationFrame ran at **38.4 fps** in a 2 s probe; experienced timings below carry a uniform machine tax of **≈1.10×** against priced values (total experienced 762.2 s vs 690.5 s priced), and convictions are stated on priced terms or on pattern, never on raw seconds alone.

## The sitting

Full sitting, completed: **all 266 steps presented and the tour ended on its own at t = 762.2 s** (no cap stop). Composition of the steps, verified against the ledger (`graph/data/ledger.json`, 259 beats): **259 of 259 ledger beats, in ledger order, none invented, none missing**, interleaved with exactly the 7 reader separators (steps 49, 74, 76, 92, 98, 148, 266). One instrument note: the transition into step 263 (s7-b4-037, "Step 6 lands — the residues…") fell inside one of my own screenshot gaps and was not timestamped by my sampler; its neighbours (steps 262 and 264, s7-b4-036's successor and s7-b4-038) bracket it in sequence, and the count closes only with it present. That is a miss of my instrument, not of the page.

**Opening**: Play pressed; the first beat (s0-b1-001) was applied, with its story card, at **t = 1.13 s**. No dead opening.

## The register, as experienced — the edition does dwell, in price

The ledger prints each beat's dwell per stop (`dwell_s_by_stop`); stop 3 prices the tour at 690.47 s against the reference cut's 631.87 s of dwell (plus 21.0 s of separators in both). Measured step durations track the printed stop-3 prices: **median experienced/priced = 1.02** (p10 0.79, p90 1.40 — the spread is my sampler's granularity plus the page's settle flights, not a pattern). The decisive test is the 45 beats the register actually lifts (stop-3 price > stop-1 price): their experienced durations stand at a median of **1.28× their reference-cut prices** and **1.04× their stop-3 prices** — the quarter-longer hold is in the experienced tour, not only in the artefact. Floor beats (identical at both stops) measure 1.01×. So: the Glance's opposite number is honest — the Record's beats are held longer because the edition prices them longer, and a viewer sits them longer.

No floor or ceiling conviction is available from this instrument: individual short readings cluster within sampler error of the 2.2 s floor, and the longest priced beat (s2-b1-002, 7.7 s) measured 8.6 s experienced — a ratio of 1.12, the machine tax, not a breach. Two measured outliers are named without conviction: the Session 2 separator (step 74) at 8.6 s against 3.0 s priced, and Session 2's opening beats s2-b1-001 (7.6 s vs 2.2 s) and s2-b2-004 (8.1 s vs 2.2 s) — all three sit exactly where the camera flies into the Session 2 delve, and the artefact's own flight note prices settle-gated glides inside the beat; on this slow renderer those glides stretch. Pattern: flight, not dwell inflation.

## The scope question — re-judged fresh, and it is decisive

Method: every kept frame was measured (story card and furniture masked out) by connected-component count and grid occupancy of the canvas structure, calibrated on two frames I viewed directly — the composed delve at step 59 (57 components, occupancy 0.25) and the full-record frame at step 179 (234 components, occupancy 0.66). A frame is counted WIDE when it carries the whole record at once (≥150 components and ≥0.50 occupancy). I visually verified the classification at steps 59, 179, 219 and 249: the wide frames are pixel-for-pixel the same full-record stage — every family, every node, glyphs at fit-all scale — with only the story card and caption changing.

Wide share of sampled frames, by tour third:

| Tour third | Steps | Wide frames |
|---|---|---|
| First | 0–88 | 33% |
| Middle | 89–176 | 66% |
| **Last** | **177–265** | **99%** |

The last third is **one unbroken wide run: every sampled frame from step 177 (s7-b4-017) to step 265 is wide**, ~221 s of experienced tour. The single non-wide frame in the third is the post-tour rest frame after the tour ended. The trend across the tour is the mechanism's confession: early, the camera delves (step 59's Crux C delve is genuinely composed — big glyphs, the beat's own knot, air around it); as the record fills in, the wide stage becomes home (middle third two-thirds wide); by Session 7's chapter the camera no longer leaves it at all. Excursions exist in this build — the first two movements prove the machinery works — but at depth 3 the wide frame is the resting state, and in the final movement it is the only state. That is the composition ground the prior panel convicted on, re-witnessed at this HEAD, undiluted where it matters most: the movement the whole record has been building toward plays as a slideshow's backdrop, not as a film's final act.

## Rest-frame behaviour — frozen film, in named stretches

Canvas motion between consecutive frames (card and furniture masked; near-zero = mean absolute difference < 0.10 on a 320×200 read). A still stage is one beat held in a composed frame; what I measured in the final movement is the other thing — the picture dead while the tour walks on:

- **t 609–655 s (45 s), steps 205→225 — s7-b2-001 → s7-b2-020: twenty beats, no canvas motion.**
- t 552–586 s (34 s), steps 185→198 — s7-b1-021 → s7-b4-026: thirteen beats still.
- t 659–693 s (34 s), steps 227→241 — s7-b2-022 → s7-b2-034: fourteen beats still.
- t 715–730 s (15 s), steps 248→254 — s7-b2-038 → s7-b2-042.
- One earlier span of the same kind: t 49–85 s (36 s), steps 18→31 — s1-b2-011 → s1-b3-002.

Across the whole tour the median inter-frame canvas difference is 0.11 — half the sampled moments are, on the canvas, effectively still. In the composed stretches (the delves of the first two movements) stillness reads as a held stage and is innocent; in the final movement it is a frozen film under live narration.

## Narration — the unqualified pass, again

The story card was **present and non-empty on every one of the 266 steps** — no step without it, none in the final movement (steps 149–266, Session 7's chapter, fully narrated, the closing beats s7-b4-038 and s7-b4-039 and the Complete Canon separator all carrying their stories). 190 distinct story texts across the tour; where a story stands unchanged across consecutive beats it is the held narration the edit prescribes, not an absence. Kickers rotate honestly (THE FILING 88, THE RECORD 132, THE STORY 46). What failed at 94fab6f and was cured at a3503b6 has not recurred at 658d241: the narrator never leaves.

## Depth-1 opening re-check (separate sitting, default depth, "The Families")

Fresh page, Play pressed at the default depth. **Story card visible with its text at 1.03 s**; the first beat applied in the same moment (the old build's ~10–12 s dead transitional state is gone). Beat arrivals thereafter: steps at 1.0, 7.9, 12.2, 15.3, 19.3, 22.9, 30.5, 33.6, 37.8, 42.0, 45.8, 52.3, 56.1, 62.8 s — thirteen beats in the first minute, card present on every one, pacing unhurried and legible. The depth flyout at this sitting was not needed and not touched; the depth-3 sitting's flyout opened, took the keyboard setting, and closed on Release without residue.

## Defects, by identity

1. **Composition / scope (the verdict's ground)** — the final movement entire: steps 177–265 (s7-b4-017 → the Complete Canon separator), 99% wide frames, no re-composition on any beat's subject. Type cases: step 249 (s7-b4-029, "Step 2 lands — the generator…") and step 219 (s7-b2-014, "Crossover — the Editors reviews the council") — frames pixel-identical in layout to step 179's (s7-b1-019's) full-record stage.
2. **Frozen picture under live narration** — s7-b2-001 → s7-b2-020 (45 s, 20 beats), s7-b1-021 → s7-b4-026 (34 s), s7-b2-022 → s7-b2-034 (34 s), s7-b2-038 → s7-b2-042 (15 s); earlier, s1-b2-011 → s1-b3-002 (36 s).
3. Named without conviction (flight/sampler pattern, above): step 74 separator, s2-b1-001, s2-b2-004.

## The verdict, restated

Depth 3 at 658d241: **PROJECTION**. Everything the edit newly claims for this cut is true — the register dwells, the prices hold in experience, the narration is whole, the record is complete and in order. What the cut needed to become a film was a camera that attends to the beat in front of it, and in the final movement that camera has gone home to the wide stage and stayed there, the picture freezing for tens of seconds at a time under a narrator who keeps, faithfully, telling the story the frame no longer shows. The first two movements show the film this could be. The Record, as screened, is a projection of the whole record with an excellent narration — and the claim was a film.

*Evidence beside this report: `depth3_log.jsonl` (the full sitting), `depth1_opening.json` + `frames/d1-opening-65s.png` (the opening re-check), `frame_metrics.json` / `frame_metrics2.json` (frame measures), `canvas_motion.json` (rest-frame spans), `dwell_table.json` (per-step experienced vs priced), 347 frames under `frames/`.*

*— Screener C, cold, on HEAD 658d241*

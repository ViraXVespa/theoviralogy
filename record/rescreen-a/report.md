# Cold screening — the Graph playback tour, depths 0 and 1 (final movement assignment)

**Page screened:** `http://127.0.0.1:8907/graph/` (Theoviralogy — The Graph), served locally.
**How:** Headless Chromium (Playwright, DepthDriver venv), 1280×800 viewport. Each tour was a full, uninterrupted sitting: fresh page load, depth set with the page's own depth control (flyout opened, slider driven by keyboard), then the real **Play** button pressed. No scripting was used to advance beats. An in-page observer logged every change to the story card, its text, the bottom caption, and the beat slider on the page's own clock (`performance.now()`), sampled at 50 ms; screenshots were taken roughly every 4 s of wall time, plus a separate rapid-frame pass for transfer behaviour.
**Environment caveat, stated once and applied throughout:** this VM has shared CPUs and software rendering, and my screenshotter itself steals CPU every ~4 s. Experienced durations therefore run long and jittery. Where a finding is structural (a card present or absent for a whole chapter) it holds at any speed; where a finding is a few tenths of a second, I say exactly how much credence it deserves.

Raw evidence: `log-depth0.json`, `log-depth1.json` (full per-beat logs), `frames/` (104 timed frames), `frames/transfer/` (rapid-frame pass with per-frame pixel diffs).

---

## Depth 0 — The Glance (25 beats)

### Verdict: **FILM**

Every clause of the claim holds at this depth, on this machine, with no breach measured.

- **Opening latency: 0.20 s.** Play clicked at page-time 10.64 s; the first story card was fully applied, with text, at 10.83 s. No dead opening.
- **Selection and order:** 25 beats, captions running Beat 1 of 25 → Beat 25 of 25 with no skips, repeats, or reversals; sessions progress 1 → 7 in order, with the "Canon" summary beats interleaved where the record puts them. A genuinely compressed selection (25 beats against depth 1's 45).
- **Narration — whole tour:** the story card was visible **with changing text on 25 of 25 beats**. There is no caption-only stretch anywhere in the tour. The only card-less moment is *after* the film ends (see below).
- **Final movement (beats 17–25, t = 95.7 s → 147.4 s page clock, ~52 s):** story card present with text on **9 of 9 beats**. The Session 7 chapter (beats 18–25) is narrated beat by beat — §IX verdict (18), §IX second half (19), §IX on depth (20), §IX closing word (21), Arbitration (22, 23), The Build (24), The Complete Canon (25) — each with its own story text. Far from giving out, the narration is at its most generous here: beats 18, 20 hold 7.29 s each, beat 19 holds 6.62 s — the longest dwells of the tour cluster in the final movement.
- **Dwell ceiling (7.7 s): no breaches.** Longest dwell measured: beat 4 (Session 2 · The Canonization) at **7.62 s**. Full dwell range 3.88–7.62 s, mean 5.56 s. (An earlier 45-second probe run caught this same beat at ~7.71 s; the two readings straddle the cap by ±0.1 s, i.e. the beat is engineered to sit *at* the ceiling and slow-hardware jitter decides which side a given screening lands on. In the full sitting it landed under.)
- **Story floor (2.2 s): no breaches.** Shortest story-card dwell 3.88 s (beat 7); the final beat's card held 3.18 s before the tour closed.
- **Monuments:** the record's big moments are present and hold the long dwells — the Canonization beat (7.62 s), the §IX verdict beats (7.29 s, 7.29 s), the Design Subcanon canon beat, the closing Complete Canon beat in a pulled-back wide frame of the four anchor nodes (`frames/d0-035-w136s.png`).

## Depth 1 — The Families (45 beats, the default)

### Verdict: **FILM** — with two measured ceiling overruns, named below

- **Opening latency: 0.36 s.** Play clicked at 12.14 s; first story card fully applied at 12.50 s.
- **Selection and order:** 45 beats, Beat 1 of 45 → Beat 45 of 45, monotonic, no skips or repeats; the same record at a finer grain than depth 0 (e.g. Session 6 expands from 3 beats to 9).
- **Narration — whole tour:** story card visible with changing text on **45 of 45 beats**. No caption-only stretch anywhere.
- **Final movement (beats 31–45, t = 167.5 s → 242.5 s page clock, ~75 s):** story card present with text on **15 of 15 beats**. Session 7's own proceedings (beats 33–45, 13 beats: four §IX beats, the Summons, the Crossover, the Combined Discussion, the Arbitration, the Build, the Complete Canon) are each narrated with their own story text — the chapter the claim singles out is carried in full. Frame evidence: `frames/d1-058-w228s.png` shows the final beat with its story card ("The complete canon: everything the councils have settled, as it stands now.") over the Session 7 region of the graph.
- **Dwell ceiling (7.7 s): two breaches measured, one beat exactly at the cap.**
  - **Beat 18** (Session 4 · The Design Subcanon, canon beat): **7.95 s** — +0.25 s over.
  - **Beat 32** (Session 6 · The Covening of the DD…, canon beat): **8.08 s** — +0.38 s over.
  - Beat 6 (Session 2 · The Canonization): **7.70 s** — at the cap, not over it.
  - Six of 45 beats dwell ≥ 7.5 s: the pacing is plainly engineered to run right up against the 7.7 s ceiling, and on this slow machine two of them slop over by 3–5%. My sampler's granularity is ±0.05 s, so the overruns are real *as experienced in this screening*; whether they occur on an unloaded visitor machine I cannot certify — the honest statement is that the edit leaves itself no headroom, and any hardware slower than the author's will break the ceiling clause on the canon beats. Full range 3.01–8.08 s, mean 5.13 s.
- **Story floor (2.2 s): no breaches.** Shortest story dwell 3.01 s (beat 37); the Session 7 procedural beats (37–41) hold a steady ~3.0–3.2 s each — readable, unhurried.
- **Monuments:** placed at this depth too and given the longest dwells — the Canonization (7.70 s), the Lesser Canon (7.32 s), the Design Subcanon (7.95 s), the Session 6 canon (8.08 s), the §IX beats (5.87–7.33 s). Whatever else, the big moments are not what gets compressed.

---

## Transfers — do they travel, or freeze and jump?

Evidence: `frames/transfer/` — 27 frames across the first 8 beats at depth 1, with mean pixel difference per frame.

What the frames show, consistently:

1. **Within a beat, the picture is frozen.** Consecutive frames inside a beat are pixel-identical (mean diff 0.00) for most of the dwell; the graph does not drift, pulse, or breathe while the story is read. (A few frames show diffs of 0.03–0.54 — sub-perceptual; consistent with the story card's own fade.)
2. **At a beat change, the text moves first and the picture follows.** On every transition sampled (beats 2, 3, 4, 5, 6, 7, 8), the first frame carrying the new caption/story still shows the *old* framing at diff 0.00; the reframing lands in the next frame, 1–2 s later, as a single large diff (1.30–7.36). The pair `t016.png` → `t017.png` shows it cleanly: caption and story already on Beat 5, framing still Beat 4's; one frame later the camera has panned and pulled back to the new framing (Beat 5's canon view, all labels rescaled — a genuine camera move, not a crossfade of two static renders).
3. **What I cannot certify:** my fastest sustainable sampling on this VM was ~1 frame per 1–2 s, so a relocation that completes inside that window is indistinguishable, frame-by-frame, between a fast glide and a cut. What is established: no transfer is a *frozen* frame held across the beat boundary followed by a snap at the next one — the view relocates once, shortly after each beat lands, and the relocation is a reframing (pan/zoom of a continuous graph), never a different picture swapped in. Judged as a viewer experiences it at normal speed: the camera travels; the dwell is a held shot. That is how films behave, and it is not how a projection of stills behaves — a projection would cut *on* the beat, synchronised with the text, and this page demonstrably does not.

## The end of the film (both depths)

The last beat's card holds its dwell (3.18 s at depth 0; 4.09 s at depth 1), then the story card **disappears** and the page silently reverts to its browse state — time slider restored, Play button back (see `frames/d1-zz-final.png`). There is no end card, no "fin", no closing frame. A cold viewer knows the film is over only because the furniture changes back. This is the one place the film's manners fail it: after 2½–4 minutes of narration, the narrator leaves without a word.

## Other cold-viewer notes

- Before Play is pressed, nothing on the page says a tour exists in numbered form — no beat count, no duration. The "Beat 1 of 25" caption is the first information a viewer gets about the film's length.
- The depth control hides behind an icon button; a cold viewer who never opens it will only ever see depth 1. (Depths 2–3 were outside this assignment.)
- The story card overlays the lower-left of the map throughout; at 1280×800 it never covered the beat's subject node in the frames I captured, but it is a large card and on a shorter screen it would compete with the graph.
- Playback furniture is honest: pause and stop buttons are visible throughout, and the beat slider advances as a progress bar.

## Bottom line

At depth 0 the claim survives intact — FILM, no breaches. At depth 1 the claim survives as a film — narration unbroken through the final movement, floor respected everywhere, monuments placed and held — but its 7.7 s ceiling is breached as measured on this machine by beats 18 (7.95 s) and 32 (8.08 s), both canon beats in an edit that visibly times itself to the cap and leaves no margin for slow hardware. The withdrawn-narrator failure the claim was written against does not occur at either depth: Session 7's chapter is the best-narrated stretch of both tours.

# Cold Screening — Depth 2 ("The Web"), Final Build

**Screener:** B (fresh, isolated; no prior involvement with this page)
**Venue:** http://127.0.0.1:8911/graph/ — source HEAD **658d241**, served locally from the clone
**Date:** 2026-12-14
**Environment:** Headless Chromium (Playwright, Python venv at `~/workspace/DepthDriver/.venv`), viewport 1280×800, on a shared-CPU VM with software rendering. Experienced timings run long against priced timings; the machine tax on this sitting measured ≈1.11× overall and is named wherever it bears on a judgement.

## VERDICT — Depth 2: **PROJECTION**

The tour is a real edit for most of its length — opening, order, narration, ceiling, flyout, and motion all pass, and they are itemised below because they were measured, not assumed. But the claim fails on two of its own stated terms, one of them grave:

1. **The picture freezes for 108.3 s across 43 consecutive presented beats of Session 7** (tour steps 122–164, s7-b1-009 through s7-b2-035) while the narration files past, card after card, over a dead frame. That is the standing residue from the prior build, re-judged on this build: it stands, at 108.3 s against the prior build's 128.8 s. For a fifth of the tour's beats, what plays is a sequence of cards projected over a static poster — a projection, not a film.
2. **The narration floor is not per-beat absolute.** The 0.41 s flash disease is gone (median beat dwell 2.27 s), but 10 of 170 beats ran under 2.0 s experienced against a uniform 2.2 s price, worst **1.37 s** (s6-b2-014) and **1.38 s** (s7-b2-029). The pattern is pairwise compensation — an overrunning beat followed by a compressed one — i.e. the player rejoins a cumulative schedule instead of holding each beat to its floor.

Everything else in the claim holds. The verdict turns on the frozen stretch: a film cannot be dead for 43 beats of its final movement and keep the name.

---

## Method

Visitor-real throughout. Depth was set with the page's own controls: opened the depth flyout (`#btnDepth`), set the depth slider to 2 with keyboard arrows, confirmed the readout — *"Depth 2 · The Web — positions, relations and threads: the argument's full weave"* — then pressed the real Play button (`#btnPlay`) and sat the tour to its end. No witness or internal API was used to advance playback. Measurement was read-only: an in-page sampler (150 ms) recording the beat slider, beat caption, story card visibility and text, depth value, flyout visibility, and a 40×25 downscale hash of the canvas; plus full-page screenshots throughout (effective cadence ≈9 s as the log grew). The full tour completed — final beat reached, card withdrawn — inside the 700 s cap; no stop was forced.

**Confounds, named:** (a) my screenshot cadence is a load on the same VM and may have contributed to some beat overruns (and, by the compensation pattern, to some compressions); the floor findings are stated with this attached. (b) Dwell estimates carry ±0.18 s sampling quantisation. (c) The 40×25 canvas hash could in principle miss a very small visual change; the frozen-stretch finding is corroborated independently by full-resolution screenshot diffs restricted to the canvas region (below).

## Evidence

### Opening
Story card on screen **0.52 s** after the Play press, first beat applied with it. No dead lead-in. **Pass.**

### Selection, order, count
**170 of 170** presented beats observed, in ledger presentation order (monuments + stage + standard kinds), verified by exact caption-to-ledger label matching for every beat; the 7 unmatched tour steps are the reader separators (chapter cards for Sessions 1–6 and the closing Complete Canon card) — 177 tour steps in all. Nothing invented, nothing skipped, nothing out of order. All **18 monuments** presented; experienced/priced dwell ratios 0.96–1.68, median ≈1.01 — monuments placed and keeping dwell. **Pass.**

### Duration
Priced tour 471.288 s. Experienced: Play press → final card withdrawn = **524.2 s**, ratio **1.11** (machine tax, as stated). Depth value read "2" at every sample of the tour; the cut did not drift.

### Narration — coverage
A story card accompanied **every** presented beat (no presented beat had story in <90% of its samples; most were at 100%). Session 7, the final movement, presented 64 beats (tour steps 112–175), **all narrated**, through the closing Complete Canon card ("The complete canon: everything the councils have settled, as it stands"). 144 distinct story texts served the 170 beats — some chapters (e.g. Session 7's ten interpretations) share one story text across beats, with the caption carrying the beat's identity. **Pass.**

### Narration — the floor (defect)
Per-beat experienced dwell (n=170): median **2.27 s**, p5 **1.97 s**, min **1.37 s**. Beats under 2.0 s: **10**; under the 2.2 s price: 47 (most of those within tax/quantisation of the price). The material breaches, all priced at 2.2 s:

| Beat | Identity | Experienced |
|---|---|---|
| step 84 | s6-b2-014 — *Crossover — the Relay reviews the other nine rulings* | **1.37 s** |
| step 158 | s7-b2-029 — *Discussion — the Mystics states its positions* (Session 7) | **1.38 s** |
| step 130 | s7-b2-004 — *the First Church files its interpretation of the pages* | **1.65 s** |
| step 56 | s4-b2-003 — *The Spirit's objection to the §VIII cut is preserved* | **1.81 s** |
| step 22 | s1-b2-005 — *the Later Reading files its creed and crux rulings* | **1.87 s** |
| steps 58, 72, 96, 102, 169 | s4-b1-001; s6-b2-005; s6-b2-024; s6-b2-030; s7-b2-038 | 1.88–1.97 s |

The breaches cluster in the dense uniform rounds (crossover and combined-discussion chapters), and each follows an overrunning neighbour (e.g. step 83 at 3.18 s → step 84 at 1.37 s; the pair sums to ≈2 beats' price). The floor therefore holds as an average, not as the per-beat guarantee the claim states. It is a large improvement over the prior build's 0.41 s worst case, and it is still a defect against the claim as written. (Confound (a) applies: my own screenshot load may have manufactured some of the overruns that the schedule then repaid by compression.)

### Ceiling and the scope-change class (re-judged)
No presented beat exceeded the 7.7 s ceiling as experienced (max ≈7.5 s). The previously convicted class — a session-opening scope change measured at 9.61 s experienced against 2.20 s priced on the prior build — was re-judged on this build:

- **s7-b1-001** (*§IX.A — the morning's orders…*, Session 7's opening beat, tour step 112): **5.43 s** experienced vs 2.20 s priced. The excess is flight, and it is *motion*: the canvas hash changed at **32 of 32** sample intervals across the beat — a continuous animated flight into Session 7's region, inside the ceiling. **Not convicted on this build.**
- **s1-b2-004** (*the Parse Tree files its creed and crux rulings*, step 21): **6.07 s** vs 2.20 s priced, likewise continuous motion (38/38 intervals) — an early flight while Session 1's web assembles. Inside the ceiling.
- **s7-b1-009** (monument, *§IX.B — "depth is generically fucked."*, step 122): 7.17 s vs 4.26 s priced — dwell kept and then some, but see below: this beat opens the frozen stretch, and its own frame barely moves (1 canvas transition in 43 samples).

**Pass**, with the class's character changed: flight is now visibly animated and ceiling-legal; the cost is repaid by the floor compressions above.

### Rest-frame behaviour — the frozen stretch (the standing residue, re-judged: IT STANDS)
From tour step 122 to step 164 — **s7-b1-009 (§IX.B) through s7-b2-035 (the Editors' discussion concurrence)**, spanning Session 7's §IX notes, Interpretations, Crossover, and Combined Discussion chapters — the canvas hash (40×25) recorded **one transition across 43 beats and 108.3 s** (rel 380.5–488.8 s); steps 123–164 individually recorded **zero** transitions. Full-resolution screenshot diffs restricted to the canvas region corroborate: multiple consecutive frame pairs at **0.00%** of sampled pixels changed, the rest in the window ≤0.75%. The frame that stands there is the complete record web, already fully assembled (see `frames/t0245.png`, Beat 132 of 177): every session's web on screen at once, and it does not rescope, develop, or move as 43 beats about that very material file past in the card below. Motion resumes at step 165 (s7-b3-006, the Arbitration).

This is the distinction the claim itself draws: a *still stage* is a composed scene held for its beat; this is a *frozen film* — the picture dead for a fifth of the tour while the tour demonstrably continues (captions and cards advancing throughout). The prior build's 128.8 s canvas-still stretch over Session 7's middle beats is reproduced here at **108.3 s** over the same chapter span. **Fail — the residue stands.**

Two lesser stills, judged separately:
- Steps 169–173 (s7-b2-038 … s7-b2-042, Session 7 · The Build): ≈11.8 s of near-still canvas (≤1 transition per beat) late in the final movement — a held stage in character, but on the same side of the line as the main stretch in kind if not in degree.
- Steps 12–15 (s1-b2-021 … s1-b3-003): 13.5 s near-still early in Session 1, over a sparse scene still assembling — reads as a held stage, not a freeze.

### Depth flyout (re-judged)
The flyout was open at the moment Play was pressed (it had been used to set the depth). It **closed as the tour began** and recorded **zero visible samples** during the whole tour; it never stood over the film. **Pass — the prior defect is cured.**

### Transfers as motion
Outside the frozen stretch, motion is the norm: median **12 canvas transitions per beat-step**; the two long flights above changed at every sampled interval. Arrivals are animated, not popped. The exception is the frozen window itself, where there is no motion to judge. **Pass, the frozen window excepted.**

## Defects, by identity

1. **Frozen picture, 108.3 s, steps 122–164** — s7-b1-009 through s7-b2-035 (Session 7: §IX, Interpretations, Crossover, Combined Discussion). One canvas transition in 43 beats. The prior build's residue, standing.
2. **Floor compressions below 2.0 s experienced (price 2.2 s)** — worst s6-b2-014 (1.37 s), s7-b2-029 (1.38 s), s7-b2-004 (1.65 s); ten beats in all, in the dense rounds, repaid from neighbouring overruns.
3. **Near-still late stretch, ≈11.8 s, steps 169–173** — s7-b2-038 … s7-b2-042 (Session 7 · The Build).

## Files beside this report
- `samples-full.json` / `samples.jsonl` — the full 150 ms measurement log (3,068 samples) with the Play-press timestamp.
- `frames/` — 62 full-page screenshots across the tour; `frame-preplay.png` (depth set, flyout open), `frame-final.png`.
- `probe-*.png` — pre-tour control probes; `run.log` — the sitting's own log.

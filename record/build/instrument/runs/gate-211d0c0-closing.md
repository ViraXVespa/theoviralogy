# Gate closing verification — HEAD 211d0c0 (the re-priced build)

The closing verification bound to the re-priced HEAD (branch
session7-step2-generator, 211d0c0 over a9260e1: the §6 settlement —
a register per cut, Glance 0.75 / Families 1.0 / Web 1.0 / Record
1.25 on (base + curve), floor/ceiling/flight cut-invariant; the
Glance's telling cut to the story's headline). Scope, as
commissioned: (a) the dedicated openings at all four grains under
quiet conditions, limit 1,000 ms unmoved; (b) the re-pricing tracked
from the artefact's printed dwells; (c) the Glance's headline
telling read as a narration face; plus the tour1 pacing re-read the
builder's scratch run made necessary. The rest of the a9260e1
protocol stands as passed and was not re-run. Evidence in
`runs/211d0c0/`. The clone was verified clean at 211d0c0 before and
after; nothing in it was edited. The one correction in this report
is to the gate's own instrument (outside the clone), §2.

## 1. The openings under quiet — N-1 struck at grains 0, 1, 3; standing at grain 2 on the dedicated denomination

The set waited for a durable quiet (three consecutive readings with
the 1-minute load under 3.0 and the 5-minute under 4.5; the server
came up at load 0.85), and each grain's drives were additionally
gated on a 1-minute load under 3.0, the gated reading recorded per
grain in the evidence. Two instruments, as in every whole run: the
tour phases' own `measure_opening` drive (one per grain) and the
supplementary probe (five drives per grain, 20 ms poll, same
denomination).

| Grain | Gate load (dedicated) | **Dedicated** | Gate load (probe) | **Probe median (range, n=5)** | Verdict |
|---|---|---|---|---|---|
| 0 — Glance | 0.78 | **513 ms** | 2.27 | **524 ms (412–1,386)** | PASS |
| 1 — Families | 0.99 | **706 ms** | 1.65 | **503 ms (495–907)** | PASS |
| 2 — Web | 0.92 | **1,189 ms — over** | 0.97 | **995 ms (783–1,206)** | dedicated over; median under |
| 3 — Record | 2.94 | **992 ms** | 2.35 | **918 ms (615–1,686)** | PASS |

- **Grains 0, 1, 3 read under the limit on both instruments.** The
  Record — the deep grain the strike chiefly addressed, 1,840 ms
  dedicated on 0c0c52e and 2,129 ms on a9260e1 — reads 992 ms
  dedicated and 918 ms median on clean evidence. The Glance reads
  513 / 524 (one probe drive, the set's first, at 1,386 ms is
  printed in the range; the median carries the grain).
- **Grain 1 carries one dissenting reading, printed:** the tour1
  phase's own opening drive (§3) read 1,087 ms on a tour started at
  load 1.09. Against it stand this set's dedicated drive (706 ms)
  and all five probe drives (495–907 ms). The grain's verdict rests
  on the openings set, the commissioned instrument for the question;
  the phase's drive is reported in §3 where it belongs.
- **Grain 2 straddles its limit.** The dedicated drive — the
  denomination check 3(b) itself carries — reads **1,189 ms at a
  gate load of 0.92**, over the limit on demonstrably quiet
  evidence. The probe's median reads 995 ms, under by 5 ms, with
  two of five drives over (1,107 / 1,206 ms) and a range of
  783–1,206 ms. The Web's opening sits at its boundary: **N-1
  therefore stands NOT STRUCK at grain 2 alone** — narrowed from
  grains 2–3 on a9260e1 to the Web's grain, on the dedicated
  denomination, with the straddling distribution printed whole
  beside it for the Office's weighing.
- **No element is late, again:** in all twenty probe drives the
  complete beat's four elements land in the same 20 ms poll step
  (spread 0 ms). The long-task trains persist as the opening's
  texture (counts 2–13 per drive; sums tracking the slower drives —
  grain 3: 517 ms of train in its fastest 615 ms drive, 1,682 ms in
  its slowest 1,686 ms drive) — under quiet they no longer carry
  three of the four grains over the limit. The builder's stated
  caveat (one ~200 ms full-grade task per arrival, by design)
  remains denominated as before: tasks of its size occur inside the
  trains; the observer cannot name them; the verdicts above rest on
  the limit, not on the caveat.

## 2. The re-pricing, tracked — and the instrument's join, corrected

Factors read from the artefact itself: `registers: [0.75, 1.0, 1.0,
1.25]` in graph/data/curve-params.json, with the law on its face
(register → floor → flight → ceiling; the narration floor 2.2 s,
the ceiling 7.7 s, and the flight cap 3.5 s cut-invariant), and the
ledger's register_note to the same effect. Printed durations:
**Glance 97.378 s · Families 180.402 s · Web 471.288 s · Record
690.470 s** (presented 18 / 38 / 170 / 259) — the Office's stated
figures, read off durations_per_depth. Exactly one beat sits at
the ceiling at stop 3 (s2-b1-002, 7.7 s), verified in the artefact.

The model's predicted totals (predicted_tour_ms, the whole runs'
MODEL denomination) against those printed durations:

| Stop | Predicted BEFORE | Δ before | Predicted AFTER | Δ after |
|---|---|---|---|---|
| 0 — Glance | 117,651.64 | **+20,273.64 ms** | 97,377.64 | −0.36 ms |
| 1 — Families | 180,401.73 | −0.27 ms | 180,401.73 | −0.27 ms |
| 2 — Web | 471,288.13 | +0.13 ms | 471,288.13 | +0.13 ms |
| 3 — Record | 652,868.00 | **−37,602.00 ms** | 690,470.00 | 0.00 ms |

The before-divergences reproduce the builder's stated figures
(+20,274 / −37,602 ms) to rounding. **The correction is the
instrument's, as the builder named it:** the printed-dwell join read
only dwell_s — the reference cut's figure — at every stop.
`load_model` now also joins `dwell_s_by_stop` per beat identity
under the same ambiguity discipline as the other joins;
`Model.printed_dwell_ms(beat, grain)` reads the caller's stop from
that join; `dwell_ms` and the three tenure functions that carry a
grain (`predicted_beat_ms`, `predicted_beat_range_ms`,
`hidden_between`) pass theirs through. A grain-less read falls back
to dwell_s — exact at stop 1, and the only figure a reader without
a stop can honestly carry. After the correction the model tracks
the artefact at **every depth and register within rounding
(≤ 0.36 ms — the reference cut's long-standing band)**, and the
predicted totals at stops 1 and 2 are identical before and after:
the Families and the Web stand unchanged to the millisecond, as
§6 prices them.

## 3. The tour1 re-read — the flagged departure does not reproduce

The builder's scratch run flagged one tour1 check-3 low-side
departure, A/B-controlled as their loaded VM's first-tenure
measurement. This verification re-read tour1's pacing on a quiet
start (gate load 1.09; the load rose during the seven-minute tour
to 10.25, printed here as the run's weather). Findings
(`runs/211d0c0/tour1.json`):

- **Check 3 departures: none.** The departures list is empty over
  the ten sampled beats. With stop-1 prices provably unchanged
  (§2: the tracking Δ at stop 1 is −0.27 ms, and the predicted
  total is identical before and after the join correction), the
  flagged departure denominates as **measurement weather**, as the
  Office directed it be read if it did not reproduce.
- The phase's check 3 nonetheless FAILs — on its own opening drive
  (1,087 ms), the dissenting reading printed in §1. No per-beat
  departure and no flight defect accompanies it.
- Check 1 PASS; check 4 PASS (no empty narration, no duplications —
  the Families' telling intact); check 5 PASS.
- **Check 2 FAIL — denominated the instrument's.** The failing
  subject is presentedPos 0's v6: identified from the ledger
  artefact, its settled snap None — no reading captured — and the
  verdict expression counts an identified subject with no settled
  reading as failing. A supplementary probe
  (`runs/211d0c0/comp-probe-211d0c0.json`) drove the same tour and
  polled the instrument's own COMP_JS for v6 thirty times through
  the first two tenures: **zero null returns** — v6 reads ca
  0.952→1 (painted), inViewport true, assigned true, of family
  A-GC, receded false, at every poll. The subject stands in the
  settled frame; the phase's None is a reading the run failed to
  capture, counted as a failure by the expression — the F-D species
  (absence of a reading recorded as a failure), entered for the
  instrument's owners. At a9260e1 the same phase carried no reading
  for pos 0 at all (its readings began at pos 1) and passed: the
  absence was silent there and is counted here; neither run
  measured a composition defect at this beat.
- **Check 6 FAIL — the standing N-3 denomination.** The tour-window
  expression reads pos 1's late intervals at ≈0.03 and pos 7's
  burst early (5.9 / 2.8) with late ≈0.1 — the Session 1 monument
  shape the a9260e1 adjudication denominated as the instrument's
  finding (the late-burst window opening after these transfers
  complete). Not re-litigated; the targeted transfers phase was
  not in this set's scope.

## 4. The Glance's headline telling — PASS, 25 of 25

Read as a narration face at stop 0: the tour started with the real
Play button and stepped through all 25 presented beats with the
page's own playTo, each reading taken on the beat's own ledger
position with the story text stable across two reads
(`runs/211d0c0/narration-glance-211d0c0.json`). Every presented beat
at the Glance carries a story, and **every card reads exactly the
renderer's own firstSentence of that beat's story text** — the
headline telling, present, in presented order, with no empty
narration and no beat unread. Captions were recorded per beat;
their invariance across the cuts stands on applyBeat's code, which
builds the caption from the beat's index, ctxLabel, label, and kind
only — the story text is the telling's only depth-dependent term.

The face's first drive is preserved beside it
(`narration-glance-211d0c0-v1-wronglist.json`) as the gate's own
defect, denominated plainly: it stepped playTo on a resting page,
which steps the session view's canon progression rather than the
tour's beats, and read 25 wrong cards. It measured the drive, not
the page; the v2 drive above supersedes it entire.

## 5. Dispositions

- **N-1 on 211d0c0:** struck at grains 0, 1, and 3 on clean,
  quiet evidence; **standing at grain 2** on the dedicated
  denomination (1,189 ms at gate load 0.92), the probe median
  (995 ms) and the straddling distribution printed beside it.
  One grain, at its boundary, is what remains of the defect that
  read over at all four grains on the contended a9260e1 run.
- **The re-pricing tracks:** model and artefact agree at every
  depth/register within rounding after the instrument's join
  correction (before/after printed in §2); the correction is the
  gate's own tool's and is reported as such.
- **The tour1 flagged departure:** measurement weather; does not
  reproduce. Tour1's check-2 and check-6 FAILs denominate as the
  instrument's (an absent reading counted as failure; the standing
  N-3 window), each with its evidence.
- **The Glance's headline telling:** stands as §6 prices and tells
  it — 25 of 25.
- Carried, as before and outside this set's scope: the Session 4
  progression axis (not entered), F-A (not re-run). The publish's
  safety judgement rests on the drain, per G-9 as corrected; this
  report is its evidence for the build.

# Gate report — the screening instrument, whole re-run against HEAD a3503b6

**Instrument:** `~/workspace/theoviralogy/build/instrument/` — `model.py`
(the separate path) and `instrument.py` (the Playwright harness, eleven
phases including the targeted `transfers` phase and check 2's mechanical
half). Specification: `editors-session7-instrument-spec.md` + addendum,
as amended — the three settlements, the curve law with the narration
floor, the unattested-flight correction, and check 2's split (mechanical
half to the instrument, compositional half to the closing witness set's
eyes).

**Specimen:** the seven published files of the theoviralogy pages at
HEAD `a3503b684e8536ee5f17c79ad5411eec68c56595` of
`~/workspace/theoviralogy-pub` (branch `session7-step2-generator`, tree
clean before and after; no published file was edited), served locally
from the clone root and driven through the pages' own controls in
Chromium via Playwright (`~/workspace/DepthDriver/.venv/bin/python`).
HEAD a3503b6 stands five commits over the published 94fab6f: the
screening strikes (4d93ffe), the telling completed (91f61d1), the
narration floor (32c4047), the depth-3 strikes (d579216), and the
spelling rider (a3503b6).

**Protocol:** the full protocol — all eleven phases (`counts stations
delve absent prose phone tour0 tour1 tour2 tour3 transfers`), desktop
1280×800 and phone 390×844. Evidence for every reading below is in
`runs/<phase>.json`, bundled for this HEAD in `runs/a3503b6/`; tour
screenshots in `runs/a3503b6/shots-tour*/`. One supplementary probe
(delve states entered from rest vs in the phase's sequence) is recorded
in §1-delve with its script at `~/tmp-gate/probe_delve.py`. Every
reading names its denomination. This report states mechanism, never
conformance.

---

## Verdict table

| Check | Face | Verdict |
|---|---|---|
| Counts (addendum A) | MODEL vs DOM | **PASS** |
| 7 station-keeping / 1 scope at rest | desktop, 8 stations × 3 configs | **PASS** |
| 1 scope | delve states (station 2, stop 3) | **FAIL** — two states, on transitions (new, §1-delve) |
| 1 scope within the tour | grains 0–3 | **PASS** at all four grains |
| 2 composition (mechanical half) | grains 0–3 | **PASS** at all four grains (UNMEASURED beats named) |
| 2 composition (compositional half) | — | assigned to the witness set's eyes, per the amended spec — not an instrument reading |
| 3 pacing | grains 0–3 | **FAIL** at all four grains — the opening only (new, §3) |
| 4 narration integrity + duplication | grains 0–3 | **PASS** |
| 4 standing-prose inventory (addendum C) | DOM | **PASS** (inventory emitted) |
| 5 absent-state | at rest / during play / narrow width | **PASS** in all three faces |
| 6 transfers as motion | targeted `transfers` phase | **PASS** (grains 1–3 witnessed; grain 0 UNEXERCISED by law) |
| 6 transfers as motion | tour windows | grains 0, 2, 3 **UNEXERCISED**, recorded FAIL by the verdict expression (carried item i); grain 1 **FAIL** — exercised, no late motion read in its window (new, §6) |

---

## Counts (addendum A) — PASS

MODEL and DOM agree exactly: presented counts {0: 25, 1: 45, 2: 177,
3: 266} by the model's grain rule and by the page's `playState().beats`
per depth stop; stamp disagreements model-vs-page data: none. The
page's ledger carries 266 entries — the derivation's 259 beats plus the
seven reader separators, presented at every depth. Grain split of the
266: {0: 25, 1: 20, 2: 132, 3: 89}.

## Check 7 / check 1 at rest (stations) — PASS

Frame set vs model state set at all eight canon stations in three rest
configurations (depth unconfigured; stop 1; stop 3): every station
exact, `extra` and `missing` empty throughout (sizes 1, 4, 5, 5, 5, 5,
5, 5 unconfigured; 7, 25, 34, 35, 35, 35, 38, 38 at stop 1; 15, 52, 72,
73, 73, 73, 76, 76 at stop 3).

## Check 1 in delve states — FAIL, a new face: omissions on anchor-to-anchor transitions

Seven delve states at station 2, stop 3 (expand each anchor in sorted
order, no collapse between expansions; focus c1 after a collapse).
`extrasAfterStation` is empty in **every** state — settlement (iii)'s
face holds: no delve counts its own subject an extra, A-CONV included.
Five states are clean. Two fail on **omissions**:

- **expand A-CONV** (entered directly from expand A-CH): frame size
  **1**, `missingFromFamily: [A-CONV, A-CRUX, A-GC, A-LC, A-OFF]` — the
  subject and its whole family absent.
- **expand A-OFF** (entered directly from expand A-LC): frame size
  **0**, `missingFromFamily: [A-OFF, office]` — the subject and its
  child absent; an empty frame.

The phase reads settled frames (`wait_frame_stable`: unchanged across
3 reads 300 ms apart, up to 9 s), so these are standing states, not
transients. A supplementary probe separates the transition from the
state: entered **from rest**, expand A-CONV settles at frame size **6**
({A-CH, A-CONV, A-CRUX, A-GC, A-LC, A-OFF} — its expected set, A-CH
standing beside) and expand A-OFF settles at **2** ({A-OFF, office} —
exactly its expected set); entered **in the phase's order** (expand
A-CH, then expand A-CONV with no collapse between), the frame reads
**{A-CH}**, size 1, reproducing the phase's reading. The delve states
are correct from rest and wrong on the direct anchor-to-anchor
transition: the second expansion does not rescope while a first
expansion stands. This defect is **new on this HEAD** — the same phase,
same sequence, passed at 8c22733 with A-CONV's frame at 6. Of the five
commits over 94fab6f, d579216's own description ("adoption is per
resting episode") names the seam the transition face points at; that is
a lead for the builder from the commit record, not a finding of this
run. The run's finding is the transition behaviour itself, denominated
FRAME, with the two transitions and both frame sizes named.

## Check 1 within the tour — PASS at all four grains

Per-beat scope at every sampled beat, every grain: `extrasFuture: []`,
`admittedAboveConfiguredDepth: []`, `ownIntroMissingSettled: []`
throughout.

- **The grain-3 omission (v4) stands struck.** Tour3's beat at
  presentedPos 3 (ledgerPos 3; s0-b1-004, "The Author speaks —
  scripture, text 4 of the canon") reads frame size 5 against a state
  size of 4 — v4 standing in its own beat's settled frame, its own
  introductions complete.
- **Settlement (i) operates in its own field.** Tour0 records
  `ownCastAboveDepth: ['v6']` at beat 0 and `['L0']` at beat 3 — the
  beats' own introduced nodes, carried in the settlement's named
  exception field; the verdict field `admittedAboveConfiguredDepth` is
  empty at every sampled beat at every grain.
- **Arrivals stand struck, on the page clock.** The arrival judgement
  reads the page's own advance log (the denomination the 8c22733
  strikes established): grain 1's Summons cruxes c1/c2/c3/cg advance at
  Δ16 ms against their priced moments, `arrivedInSpan: True`; grain 2's
  relations r1–r4 at Δ37 ms, in-span. The frame corroboration
  (`nodesFirstSeenMs: None`, `seenOnlyAtNextBeat: True`) carries its
  stated limit — the control channel starves during an advance cluster
  — and is not the verdict's basis. At grain 0, every hidden
  introduction in the sampled spans is ceiling-excluded and denominated
  `hiddenUnjudged` with the exclusion named — the depth-admission
  condition is absorbed in the judgement, as settled.

## Check 2 (composition, mechanical half) — PASS at all four grains; the 1eb3969 gap is closed

The instrument now emits the mechanical reading the amended
specification assigns it: at each sampled presented beat, the subject
(the beat's single introduced node, else the anchor of its ctxLabel)
is read at its tenure's settled sample — painted (ca > .05), centre
inside the viewport, in the state the depth law assigns. Identified
subjects failing a half: **none at any grain**. Beats no subject
resolves for are reported **UNMEASURED for composition, by name**,
never silently passed: grain 0 — 2 (the Session 1 arbitration
monument; the Session 1 separator); grain 1 — 7 (the arbitration
monument; "The First Convening closes"; "The First Convening is
summoned"; the Session 1 separator; "The debate settles in layers";
"Session 2 closes — #1623 on file"; the Session 2 separator); grain 2
— 2 (the two CRUX 1 rebuttals); grain 3 — 0. The compositional half —
whether the subject stands AS the frame's subject — is the closing
witness set's, on captures, per the amended spec's stated assignment;
this instrument reads neither for nor against it, and the gate's
silence on that half is the assignment, not a gap.

## Check 3 (pacing) — FAIL at all four grains, on the opening only

Everything in the check except sub-check (b) passes, with numbers:

- **Per-beat departures: none at any grain.** Flight defects: none in
  either denomination (the artefact carries no per-beat flight terms;
  every sampled flight unattested and carried as the range
  [0, 3,500] ms, never as zero).
- **MODEL predicted totals against the ARTEFACT's printed durations:**
  grain 0 — 117,651.64 ms predicted vs 117,652 printed (Δ −0.36 ms);
  grain 1 — 180,401.73 vs 180,402 (Δ −0.27 ms); grain 2 — 471,288.13
  vs 471,288 (Δ +0.13 ms); grain 3 — 652,868.00 vs 652,868 (Δ 0.0 ms).
  The printed totals at depths 2–3 stand far above the 1eb3969 run's
  (298,910 / 350,932 ms): the narration floor (32c4047) re-priced the
  tour, the artefact prints the new figures, and the model — reading
  its parameters from the artefact at run time — reproduces them to
  rounding at every depth.
- **(b) The opening — FAIL, and new on this HEAD.** Dedicated
  measurements (Play → first complete beat, the focus walk kept out of
  the clock): **1,169 ms** at grain 0, **1,196 ms** at grain 1,
  **1,373 ms** at grain 2 — each beyond the 1,000 ms limit. At grain 3
  the dedicated measurement returned **no reading** (None); the tour
  run's internal opening reading stands at **1,952 ms**, also beyond
  the limit, and is the only TIMED evidence at that grain (see the
  instrument gap below). The prior whole runs read 74 / 106 / 225 /
  239 ms (1eb3969) and 67 / 114 / 275 / 196 ms (8c22733) on the same
  dedicated drives. The mute-opening class therefore reproduces on
  this HEAD in a marginal degree — 169–373 ms over the limit on the
  dedicated drives — at every grain, where the struck build read an
  order of magnitude under it. The overrun is the run's second new
  defect, denominated TIMED; its seam among the five commits is the
  builder's to find.

Protocol limit, printed as the instrument prints it: sampling is
budget-capped (4 / 10 / 4 / 4 presented beats at grains 0–3), so no
full TIMED tour exists; the totals above are MODEL readings against
the artefact's printed figures, and per-beat TIMED readings cover the
sampled windows only.

**Instrument gap, named for its owners (not a page defect):** grain
3's dedicated opening measurement produced no value on this run. The
grain-3 opening verdict rests on the tour-internal reading alone; a
gate that cannot produce its dedicated reading at one grain says so,
as here.

## Check 4 (narration integrity + duplication) — PASS

At every grain: presented beats with empty story text — none;
duplication findings — none. The standing-prose inventory (addendum C)
is emitted verbatim with rendered heights, at rest and with the depth
flyout open (prose phase, DOM): wordmark Θ / "THEOVIRALOGY" / "— THE
GRAPH", the time-end labels ("The Greater Canon", "The Complete
Canon"), the canon statement line ("The Complete Canon — the current
complete canon, with Session 6 complete and its plan filed"), and the
flyout's depth readout with its tooltip text — the list the residues
class closes against stands in `runs/a3503b6/prose.json`.

## Check 5 (absent-state) — PASS in all three faces

- **At rest (stop button), DOM:** the three denominations agree —
  `hidden` true, display none, 0×0. The keyboard route never reaches
  it in a 45-press Tab walk; a DOM `focus()` call leaves the active
  element elsewhere.
- **During play (time row), DOM/TIMED:** no third-state sample at any
  grain (`timeRowThirdState` null in all four tours). The grain-1
  focus attempt during play never reaches the time slider; the walk
  cycles the play-state controls only.
- **At narrow width (390 px), DOM/FRAME:** the sigil and the wordmark
  name both read display none, 0×0 — the sigil joins the wordmark's
  hiding; the navigation button stands at x=12, w=36, with no glyph
  beside it.

## Check 6 (transfers as motion) — PASS by targeted selection; the tour-window face separated

**Targeted `transfers` phase — PASS.** At each grain the phase selects
presented beats that actually launch flows and witnesses the transfer
as motion by late-burst frame differencing, counting a beat only when
the page itself reports flows rendered for it:

- Grain 1 — 7 flow-bearing presented beats; witnessed: the Session 5
  arbitration monument (late-burst mean 2.05, motion) and the Session
  7 arbitration monument (1.32, motion); the Session 1 arbitration
  monument read late mean 0.18, no motion, and does not carry the
  grain's verdict alone.
- Grain 2 — 63 flow-bearing; witnessed motion at late means 0.45 /
  1.90 / 2.87.
- Grain 3 — 72 flow-bearing; witnessed motion at late means 1.62 /
  1.78; the Session 1 arbitration monument read 0.22, no motion.
- Grain 0 — **UNEXERCISED (by law)**: the page renders no transfer at
  stop 0 (a transfer renders when the stop admits both endpoints, and
  stop 0 admits none); no selection can witness one there. That is the
  ceiling's own statement, not a sampling gap.

**Tour windows — denominated separately, per carried item (i).**
Grains 0, 2, 3: no flow-bearing beat fell inside the sampled windows —
UNEXERCISED, recorded FAIL by the tour phases' verdict expression,
which records the absence of a passing reading, not a measured absence
of motion. **Grain 1: exercised, and FAIL on measured readings** — the
window's two flow-bearing beats (presentedPos 1 and 7, 10 flows each)
read no late-burst motion: pos 1's late intervals (4–9) sit at the
still-frame floor (0.1 / 0.0 / 0.0 / 0.0 / 0.0 / 0.0); pos 7's burst
lands early (5.6 / 2.2 at intervals 1–2, inside the camera settle) with
late intervals at 0.2 / 0.2 / 0.1 / 0.1 / 0.1 / 0.1 (late mean ≈ 0.13
against the 0.4 threshold). At 1eb3969 the same two positions read
late motion (0.4 / 0.3 / 0.2… and 2.5 / 2.3 / 2.4 / 2.1 / 2.0 / 1.2).
The targeted phase witnesses motion at this grain on other beats
(above). The two faces stand as read: in the tour's own windows the
transfers complete inside the settle window or at the floor; under
targeted selection the motion is witnessed. This run does not merge
the faces; the difference is the run's third new item, denominated
FRAME, for the Office and the builder to weigh.

---

## Dispositions of the previously named defects

1. **v4's omission at grain 3 (page)** — stands **struck** (§1-tour).
2. **Hidden introductions applied at span ends, grains 0–1 (page)** —
   stands **struck**, judged on the page's own clock (Δ16 / Δ37 ms,
   in-span; §1-tour).
3. **The delve verdict counting the subject as an extra (settlement
   iii unabsorbed)** — stands **struck** as an extras defect: extras
   are empty in all seven delve states. The delve check nevertheless
   FAILs on this HEAD on a new omissions face (§1-delve).
4. **The own-cast exception counted as failure (settlement i
   unabsorbed)** — stands **struck**: v6 and L0 are carried in
   `ownCastAboveDepth`; the verdict field is empty everywhere.
5. **The arrivals test's missing depth-admission condition** —
   **absorbed**: ceiling-excluded introductions are denominated
   `hiddenUnjudged`, not late.
6. **Check 2 emitting no reading (instrument gap)** — **closed**: the
   mechanical half is emitted and passes at all four grains, with
   UNMEASURED beats named (§2). The compositional half stands assigned
   to the witness set's eyes by the amended spec.
7. **Check 6 unexercised at grains 0/2/3 (instrument gap)** — the
   targeted phase now exercises grains 1–3 (PASS) and denominates
   grain 0 unexercised by law. The tour-window expression still
   records an unexercised window as FAIL (carried item i), and grain
   1's window adds a measured face (§6).

## New defects on this HEAD

- **N-1 (check 3b, TIMED):** the opening exceeds its 1,000 ms limit at
  every grain — 1,169 / 1,196 / 1,373 ms on the dedicated drives at
  grains 0–2; 1,952 ms tour-internal at grain 3. Prior whole runs read
  67–275 ms. (§3)
- **N-2 (check 1, delve, FRAME):** direct anchor-to-anchor expansion
  does not rescope — A-CH→A-CONV reads frame {A-CH} (the subject's
  whole family missing), A-LC→A-OFF reads an empty frame; both states
  are exact from rest. (§1-delve)
- **N-3 (check 6, tour window grain 1, FRAME):** the window's two
  flow-bearing beats read no late-burst motion (late mean ≈ 0.13 and
  floor-level), where the targeted phase witnesses motion at the same
  grain on other beats. (§6)

## The carried items — dispositions on this run's records

**(i) Check 6's tour-phase verdict expression (F-D at 8c22733).**
Stands as the gate left it: an unexercised tour window is recorded
FAIL by the expression and denominated on its evidence face as the
absence of a passing reading; the targeted phase is the exercise.
This report's table follows that convention and names it wherever it
applies.

**(ii) The calibration's printed limit — the Office blink and Session
4's progression axis.** **Not reached by this run.** No phase drives
the progression axis: the tours sample the first 4–10 presented beats
at each grain (Sessions 0–2; the deepest position reached is
ledgerPos 72, at grain 1); the transfers phase selects flow-bearing
beats from Sessions 1, 5, 6, and 7 — no Session 4 beat was witnessed
by any phase; the stations phase drives the canon-time axis at rest,
and the delve phase works at station 2. The limit therefore carries
to the witness set, stated as it stood: this run neither reproduces
the blink nor reads it as absent; the habitat was not entered.

**(iii) The cast scan's eleven beats (F-A at 8c22733).** The cast scan
is not a phase of this protocol and was not re-run. This run's sampled
tour windows (≤10 beats per grain) contain no multi-crux filing beat
and read `ownIntroMissingSettled: []` at every sampled beat — the
windows neither strike F-A nor confirm it. Its disposition awaits a
cast-scan re-run against this HEAD or the witness set's walk, and is
carried as open, not as passed.

## Limits of this run, on its face

Sampling is budget-capped in every tour (see check 3); grain 3's
dedicated opening measurement returned no reading (see check 3);
check 2's compositional half is the witness set's by assignment, not
read here; the progression axis is unvisited (carried item ii); the
cast scan was not re-run (carried item iii). The verdicts above bind
to HEAD `a3503b6` and to no other build.

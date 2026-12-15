# Gate report — the screening instrument, whole re-run against HEAD 0c0c52e

**Instrument:** `~/workspace/theoviralogy/build/instrument/` — `model.py`
(the separate path) and `instrument.py` (the Playwright harness, eleven
phases including the targeted `transfers` phase and check 2's mechanical
half). Specification: `editors-session7-instrument-spec.md` + addendum,
as amended — the three settlements, the curve law with the narration
floor, the unattested-flight correction, and check 2's split (mechanical
half to the instrument, compositional half to the closing witness set's
eyes).

**Specimen:** the seven published files of the theoviralogy pages at
HEAD `0c0c52e4c49b530679c9271efafc9231a7a79696` of
`~/workspace/theoviralogy-pub` (branch `session7-step2-generator`, tree
clean before and after; no published file was edited), served locally
from the clone root and driven through the pages' own controls in
Chromium via Playwright (`~/workspace/DepthDriver/.venv/bin/python`).
HEAD 0c0c52e stands one commit over a3503b6 — the gate strikes (N-2,
the N-1/beat-59 family, the flyout): the page's stillness re-denominated
from draw frames into time.

**Protocol:** the full protocol — all eleven phases (`counts stations
delve absent prose phone tour0 tour1 tour2 tour3 transfers`), desktop
1280×800 and phone 390×844. Evidence for every reading below is in
`runs/<phase>.json`, bundled for this HEAD in `runs/0c0c52e/`; tour
screenshots in `runs/0c0c52e/shots-tour*/`. Three supplementary probes
are recorded where they are used, with their scripts: the delve probe
(`~/tmp-gate/probe_delve.py`, carried from the a3503b6 run), the grain-3
opening probe (`~/tmp-gate/probe_opening3.py`, output
`runs/0c0c52e/opening3-0c0c52e.json`), and the separator full-tour probe
(`~/tmp-gate/probe_separators.py`, output
`runs/0c0c52e/separators-0c0c52e.json`). Every reading names its
denomination. This report states mechanism, never conformance.

**This run's named work** (the Office's, on the builder's account of
the strikes): the delve frames (N-2); check 3's dedicated openings at
grains 0–2 in this environment and grain 3's dedicated opening (N-1 and
the a3503b6 run's named instrument gap); the separator-settle residue;
and N-3, returned by the builder as instrument, judged with both of the
gate's transfer instruments in hand.

---

## Verdict table

| Check | Face | Verdict |
|---|---|---|
| Counts (addendum A) | MODEL vs DOM | **PASS** |
| 7 station-keeping / 1 scope at rest | desktop, 8 stations × 3 configs | **PASS** |
| 1 scope | delve states (station 2, stop 3) | **PASS** — N-2 struck (§1-delve) |
| 1 scope within the tour | grains 0–3 | **PASS** at all four grains |
| 2 composition (mechanical half) | grains 0–3 | **PASS** at all four grains (UNMEASURED beats named) |
| 2 composition (compositional half) | — | assigned to the witness set's eyes, per the amended spec — not an instrument reading |
| 3 pacing | grains 0–1 | **PASS** — the opening restored under its limit (§3) |
| 3 pacing | grains 2–3 | **FAIL** — the opening only; N-1 reproducing at these grains (§3) |
| 4 narration integrity + duplication | grains 0–3 | **PASS** |
| 4 standing-prose inventory (addendum C) | DOM | **PASS** (inventory emitted) |
| 5 absent-state | at rest / during play / narrow width | **PASS** in all three faces |
| 6 transfers as motion | targeted `transfers` phase | **PASS** (grains 1–3 witnessed; grain 0 UNEXERCISED by law) |
| 6 transfers as motion | tour windows | grains 0, 2, 3 **UNEXERCISED**, recorded FAIL by the verdict expression (carried item i); grain 1 **FAIL** by the expression — denominated **instrument**, not page (§6, N-3) |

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
73, 73, 73, 76, 76 at stop 3) — the same sizes as the a3503b6 run.

## Check 1 in delve states — PASS; N-2 stands struck

Seven delve states at station 2, stop 3, expansions driven in the
phase's own order (each anchor in sorted order, no collapse between
expansions; focus c1 after a collapse). Every state is clean:
`extrasAfterStation` and `missingFromFamily` empty in all seven —
expand A-CH frame 11, **expand A-CONV frame 6** (a3503b6: frame 1, the
subject and its whole family missing), expand A-CRUX frame 24, expand
A-GC frame 7, expand A-LC frame 20, **expand A-OFF frame 2** (a3503b6:
frame 0, an empty frame), focus c1 frame 10. Settlement (iii)'s face
holds with the rest: no delve counts its own subject an extra.

The supplementary probe separates the transition from the state, as it
did when the defect stood: A-CONV expanded alone settles at frame size
**6** ({A-CH, A-CONV, A-CRUX, A-GC, A-LC, A-OFF}) from t+1.4 s on (its
t+0.7 s reading of 72 is the ambient frame before the entering hold —
the strike's 400 ms budget denominated in the same dt that times the
flights — has spent itself); A-OFF alone settles at **2** ({A-OFF,
office}) at every sample; and the phase-order sequence (expand A-CH,
then expand A-CONV with no collapse between) settles at **6** — the
direct anchor-to-anchor transition rescopes. The builder's driven
after-reading (A-CONV 6, A-OFF 2, no missing, no extras) is confirmed
in this environment on both the phase's settled frames and the probe's
timed samples. **N-2 is struck, in the FRAME denomination, on settled
frames.**

## Check 1 within the tour — PASS at all four grains

Per-beat scope at every sampled beat, every grain: `extrasFuture: []`,
`admittedAboveConfiguredDepth: []`, `ownIntroMissingSettled: []`
throughout — the grain-3 omission (v4) and settlements (i) and (iii)
stand as struck at the last gate, unmoved: tour0 again records
`ownCastAboveDepth: ['v6']` at beat 0 and `['L0']` at beat 3, the
verdict field empty everywhere; tour3's beat at presentedPos 3
(ledgerPos 3; s0-b1-004) reads its own introductions complete.

**Arrivals stand struck, on the page clock.** Grain 1's Summons cruxes
advance at Δ4 ms against their priced moments (a3503b6: Δ16 ms),
`arrivedInSpan: True`; grain 2's relations r1/r2 at Δ82 ms, in-span.
The frame corroboration carries its stated limit (control-channel
starvation during an advance cluster) and is not the verdict's basis.
At grain 0, every hidden introduction in the sampled spans is
ceiling-excluded and denominated `hiddenUnjudged` with the exclusion
named — the depth-admission condition remains absorbed in the
judgement, as settled.

## Check 2 (composition, mechanical half) — PASS at all four grains

At each sampled presented beat, the subject (the beat's single
introduced node, else the anchor of its ctxLabel) is read at its
tenure's settled sample — painted (ca > .05), centre inside the
viewport, in the state the depth law assigns. Identified subjects
failing a half: **none at any grain**. Beats no subject resolves for
are reported **UNMEASURED for composition, by name**, never silently
passed: grain 0 — 2 (the Session 1 arbitration monument; "Session 1 ·
The First Covening"); grain 1 — 9 (the arbitration monument; "The
First Convening closes"; "The First Convening is summoned"; "Session
1 · The First Covening"; "The debate settles in layers"; the Session 2
arbitration monument; "The Editors' Lock Test is adopted"; "Session 2
closes — #1623 on file"; "Session 2 · The Lesser Canon"); grain 2 — 3
(the chart-footer ruling; the two CRUX 1 rebuttals); grain 3 — 0. (The
counts differ from the a3503b6 run's 2/7/2/0 because the sampled
windows' composition snaps resolve slightly differently run to run;
an UNMEASURED beat is a named non-reading, not a failure, and the
difference is recorded here rather than smoothed.) The compositional
half — whether the subject stands AS the frame's subject — is the
closing witness set's, on captures, per the amended spec's stated
assignment; this instrument reads neither for nor against it.

## Check 3 (pacing) — PASS at grains 0–1; FAIL at grains 2–3, on the opening only (N-1, partially struck)

Everything in the check except sub-check (b) passes, with numbers:

- **Per-beat departures: none at any grain.** Flight defects: none in
  either denomination (the artefact carries no per-beat flight terms;
  every sampled flight unattested and carried as the range
  [0, 3,500] ms, never as zero).
- **MODEL predicted totals against the ARTEFACT's printed durations:**
  grain 0 — 117,651.64 ms predicted vs 117,652 printed (Δ −0.36 ms);
  grain 1 — 180,401.73 vs 180,402 (Δ −0.27 ms); grain 2 — 471,288.13
  vs 471,288 (Δ +0.13 ms); grain 3 — 652,868.00 vs 652,868 (Δ 0.0 ms)
  — identical to the a3503b6 run's readings; the strikes did not move
  the printed prices, and the model reproduces them to rounding at
  every depth.
- **(b) The opening — the settle cure lands at grains 0–1 and does
  not reach grains 2–3.** Dedicated measurements (Play → first
  complete beat, the focus walk kept out of the clock), in this
  environment, against the 1,000 ms limit and the runs' history:

  | Grain | defe24f-era bands (8c22733 / 1eb3969) | a3503b6 | **0c0c52e** |
  |---|---|---|---|
  | 0 | 67 / 74 ms | 1,169 ms | **608 ms — PASS** |
  | 1 | 114 / 106 ms | 1,196 ms | **928 ms — PASS** |
  | 2 | 275 / 225 ms | 1,373 ms | **1,494 ms — FAIL** |
  | 3 | 196 / 239 ms | no reading (internal 1,952) | **1,840 ms — FAIL** |

  The tour runs' internal readings corroborate the dedicated drives'
  order: 494 / (7,616 — the focus walk, superseded by the dedicated
  drive, as the instrument's own text provides) / 1,122 / 1,816 ms.
  The four dedicated readings rise monotonically with the grain —
  608 / 928 / 1,494 / 1,840 ms against presented sets of 25 / 45 /
  177 / 266 beats: in this environment the first complete beat's cost
  grows with the depth the stop admits. At grains 0–1 the strike's
  cure (stillness denominated in time) restores the opening under its
  limit, halving the a3503b6 readings; at grains 2–3 the opening
  remains beyond the limit, at magnitudes continuous with a3503b6's.
  **N-1 therefore stands struck at grains 0–1 and reproducing at
  grains 2–3, denominated TIMED; its remaining seam is the builder's
  to find.** Grain 1's 928 ms passes with 72 ms of headroom — the
  margin is printed, not padded.

- **Grain 3's dedicated opening — the a3503b6 instrument gap is
  closed.** The instrument's dedicated drive returned a reading at
  grain 3 on this run: **1,840 ms**. The supplementary probe (three
  dedicated drives, milestones recorded separately) reads the
  complete beat at **1,814 / 1,097 / 2,181 ms** — in each drive all
  four elements (story shown, story text, caption, stop) land in the
  same poll step, so no single element is late; the spread is the
  drive's own variance on this machine, and the instrument's 1,840 ms
  sits inside it. Every grain-3 drive in this environment, by either
  instrument, exceeds the 1,000 ms limit; the verdict at grain 3
  rests on dedicated readings, not on the tour-internal measure
  alone. The gap the last report named for the instrument's owners
  does not reproduce.

Protocol limit, printed as the instrument prints it: sampling is
budget-capped (4 / 10 / 4 / 4 presented beats at grains 0–3), so no
full TIMED tour exists in the protocol phases; the totals above are
MODEL readings against the artefact's printed figures, and per-beat
TIMED readings cover the sampled windows only. (The separator probe
below drove two full tours outside the protocol phases; its tenures
are TIMED readings on the same drives.)

### The separator-settle residue — re-read in full tours at grains 0–1

The builder's slow environment left some separator settles at the 6 s
cap (5 of 34, improved from 7 of 33). The supplementary probe drove
the **full** tours at grains 0 and 1 (25 and 45 presented beats, real
Play, no budget truncation) and recorded every presented beat's
tenure. The seven reader separators (sess 0, ctx "The Canon", the
chapter entries `buildLedger` interleaves) read, tenure against model
dwell (the settle component is tenure − model, poll-sampled at
200 ms, TIMED):

**Grain 0** — tenures 3,022 / 3,693 / 4,309 / 4,624 / 3,783 / 7,172 /
5,397 ms (presentedPos 24 / 2 / 6 / 10 / 13 / 16 / 7); settle
components +22 / +693 / +1,309 / +1,624 / +783 / +828 / +1,397 ms.
Median tenure 4,309 ms.

**Grain 1** — tenures 3,508 / 6,370 / 6,718 / 4,264 / 3,589 / 8,191 /
4,592 ms (presentedPos 4 / 10 / 12 / 17 / 21 / 31 / 44); settle
components +508 / +3,370 / +2,718 / +1,264 / +589 / +1,847 / +1,592
ms. Median tenure 4,592 ms.

Across the 14 tenures: settle components run **+22 to +3,370 ms,
median +1,287 ms**; four tenures exceed 6 s in total, each carrying a
priced dwell of 4,000–6,344 ms of it. **No separator's settle
component reaches the 6 s cap in this environment** — the cap-form of
the residue does not survive at this environment's frame rates. A
reduced form remains and is printed at its size: two grain-1
separators (Session 2 · The Lesser Canon, +3,370 ms; Session 3 · The
Implementation Council, +2,718 ms) carry settle components beyond the
2,500 ms settle allowance — inside the unattested-flight range
[lo, lo + cap] + allowance that the pacing law judges a tenure by,
and check 3 records no departure for any separator, in the protocol's
windows or the probe's full tours. The residue is therefore read as:
struck in its cap form; a settle tail of up to ~3.4 s on the deepest
separators at grain 1 stands on the record, within the law's priced
range, for the Office and the builder to weigh.

## Check 4 (narration integrity + duplication) — PASS

At every grain: presented beats with empty story text — none;
duplication findings — none. The standing-prose inventory (addendum C)
is emitted verbatim with rendered heights, at rest and with the depth
flyout open (prose phase, DOM): wordmark Θ / "THEOVIRALOGY" / "— THE
GRAPH", the time-end labels ("The Greater Canon", "The Complete
Canon"), the canon statement line ("The Complete Canon — the current
complete canon, with Session 6 complete and its plan filed"), and the
flyout's depth readout with its tooltip text — the list the residues
class closes against stands in `runs/0c0c52e/prose.json`.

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

## Check 6 (transfers as motion) — PASS by targeted selection; N-3 denominated instrument

**Targeted `transfers` phase — PASS.** At each grain the phase selects
presented beats that actually launch flows and witnesses the transfer
as motion by late-burst frame differencing, counting a beat only when
the page itself reports flows rendered for it:

- Grain 1 — 7 flow-bearing presented beats; witnessed: the Session 5
  arbitration monument (late-burst mean 2.05, motion) and the Session
  7 arbitration monument (1.30, motion). The Session 1 arbitration
  monument (presentedPos 1, 10 flows carried, 10 rendered, witness
  true) reads late mean **0.20, no motion** — its signature stands at
  [0, 14.3, 4.1, 3.2, 0.5, 0.2, 0.2, 0.1, 0.1, 0.1]: the frame change
  is heavy in intervals 1–3 and at the floor from interval 4.
- Grain 2 — 63 flow-bearing; witnessed motion at late means 2.28 /
  2.10. The Session 1 monument (presentedPos 14) reads late mean
  **0.33, no motion**, early intervals 21.5 / 10.9.
- Grain 3 — 72 flow-bearing; witnessed motion at late means 1.23 /
  1.90. The Session 1 monument (presentedPos 30) reads late mean
  **0.22, no motion**, early intervals 12.2 / 6.1.
- Grain 0 — **UNEXERCISED (by law)**: the page renders no transfer at
  stop 0 (a transfer renders when the stop admits both endpoints, and
  stop 0 admits none); no selection can witness one there. That is the
  ceiling's own statement, not a sampling gap.

**Tour windows — denominated separately, per carried item (i).**
Grains 0, 2, 3: no flow-bearing beat fell inside the sampled windows —
UNEXERCISED, recorded FAIL by the tour phases' verdict expression,
which records the absence of a passing reading, not a measured absence
of motion. **Grain 1: exercised** — the window's two flow-bearing beats
are the Session 1 arbitration monument (presentedPos 1) and the
Session 2 arbitration monument (presentedPos 7), 10 flows each. Pos 1
reads [0, 0.2, 0.1, 0.1, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0] (late mean
≈ 0.03); pos 7 reads [0, 6.3, 2.9, 1.8, 0.2, 0.2, 0.1, 0.1, 0.1, 0.1]
(late mean ≈ 0.13) — the expression records FAIL, as it did at
a3503b6, on substantially the same numbers.

**N-3 — the builder's return is upheld: the defect denominates as
the instrument's, not the page's.** Three readings, one beat class:

1. *The tour window* (above): the two arbitration monuments' bursts
   land in intervals 1–3 and read at the floor late.
2. *The gate's own targeted phase* — the instrument the last gate
   trusted for this check — reads the **same** Session 1 monument
   below the motion threshold at **every** grain (late means 0.20 /
   0.33 / 0.22, motion false at grains 1, 2, 3), on signatures whose
   early intervals are the heaviest in their rows (14.3 / 21.5 /
   12.2). At a3503b6 the targeted phase read the same beat at 0.18 —
   the blindness the builder cited is reproduced by the gate's own
   second instrument, on the struck HEAD, at all three grains where
   the beat renders flows. The targeted phase witnesses motion at the
   same grains on other beats (1.23–2.28), so the blindness is not
   the phase's general failure: it is specific to transfers whose
   travel completes inside the burst's early intervals.
3. *The builder's in-page sampling* (their reading, from the Office's
   account): the transfers launch at applyBeat and travel inside
   their tenures, up to 9 of 10 pulses verifiably mid-flight.

The three readings agree on the mechanism and differ only in what
their denominations can see: the motion exists, early in the tenure;
the late-burst denomination — intervals 4–9 of a 10-sample burst that
itself starts on the tour's 200 ms poll, thresholded at a 0.4 late
mean — opens its window after these transfers have completed, and so
reads a travelling transfer as stillness. A denomination that cannot
see the class it judges manufactures the defect it reports (the
specification's own barred species, named there for the unattested
flight). **No page defect stands on N-3.** What stands is an
instrument finding, entered here for its owners: the late-burst
verdict expression, in both the tour phases and the targeted phase,
is blind to transfers that complete within roughly the first three
burst intervals (~330 ms from burst start); the Session 1 arbitration
monument is its standing exhibit at every grain. Until the expression
gains an early-window denomination, tour-window FAILs of this shape
record the instrument's limit, and the targeted phase's PASS — which
requires only one witnessed beat per grain — should be read with the
same limit printed beside it, as this report prints it.

---

## Dispositions of the a3503b6 defects

1. **N-1 (check 3b, TIMED — the opening over its limit at every
   grain)** — **struck at grains 0–1** (608 / 928 ms, under the
   1,000 ms limit, against a3503b6's 1,169 / 1,196 ms); **reproducing
   at grains 2–3** (1,494 / 1,840 ms on the dedicated drives;
   corroborated tour-internal at 1,122 / 1,816 ms and, at grain 3, by
   the supplementary probe's three drives at 1,097–2,181 ms). The
   a3503b6 run's companion instrument gap (grain 3's dedicated
   reading returning no value) is **closed**: the dedicated drive
   returned 1,840 ms.
2. **N-2 (check 1, delve transitions, FRAME)** — **stands struck**:
   the phase passes in its own order (A-CONV frame 6, A-OFF frame 2,
   no missing, no extras), and the probe confirms the transition
   itself, not only the states (§1-delve).
3. **N-3 (check 6, tour window grain 1, FRAME)** — **returned to the
   instrument** (§6): both of the gate's transfer instruments
   reproduce the blindness on the same beat at every grain; the
   builder's in-page sampling and both instruments' early intervals
   agree the transfers travel. No page defect stands.

**The separator-settle residue** (the builder's honest denomination
from their slow environment): the cap form does not survive in this
environment — no separator settle component reaches 6 s across 14
full-tour tenures; a reduced tail (to +3,370 ms at grain 1, inside
the pacing law's priced range, no departure recorded) stands on the
record (§3).

## The carried items — dispositions on this run's records

**(i) Check 6's tour-phase verdict expression (F-D at 8c22733).**
Stands as the gate left it, and this run adds the measurement of §6:
an unexercised tour window is recorded FAIL by the expression and
denominated on its evidence face as the absence of a passing reading;
the targeted phase is the exercise. N-3's disposition shows the same
expression's second face — exercised and failed in a denomination
blind to the class — now measured on both instruments, and entered
above as an instrument finding for its owners.

**(ii) The calibration's printed limit — the Office blink and Session
4's progression axis.** **Not reached by this run.** No phase drives
the progression axis: the tours sample the first 4–10 presented beats
at each grain (Sessions 0–2); the transfers phase witnesses beats
from Sessions 1, 5, 6, and 7 — no Session 4 beat was witnessed by any
phase; the stations phase drives the canon-time axis at rest, and the
delve phase works at station 2. The limit therefore carries to the
witness set, stated as it stood: this run neither reproduces the
blink nor reads it as absent; the habitat was not entered.

**(iii) The cast scan's eleven beats (F-A at 8c22733).** The cast scan
is not a phase of this protocol and was not re-run. This run's
sampled tour windows contain no multi-crux filing beat and read
`ownIntroMissingSettled: []` at every sampled beat — the windows
neither strike F-A nor confirm it. Its disposition awaits a cast-scan
re-run against this HEAD or the witness set's walk, and is carried
as open, not as passed.

## Limits of this run, on its face

Sampling is budget-capped in every protocol tour (see check 3); the
separator distribution rests on two full tours at grains 0–1 only —
grains 2–3 separators were read only where the protocol's windows
reached them (none did), so the distribution's grains are 0–1 and it
says so. The flyout strike's behaviour (Play closes the depth flyout)
is exercised by no phase of this protocol — the prose phase reads the
flyout open at rest and no phase drives Play against it — so this run
reads it neither way. Check 2's compositional half is the witness
set's by assignment, not read here; the progression axis is unvisited
(carried item ii); the cast scan was not re-run (carried item iii).
The verdicts above bind to HEAD `0c0c52e` and to no other build.

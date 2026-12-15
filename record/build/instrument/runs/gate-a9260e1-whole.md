# Gate report — the screening instrument, whole re-run against HEAD a9260e1

**Instrument:** `~/workspace/theoviralogy/build/instrument/` — `model.py`
(the separate path) and `instrument.py` (the Playwright harness, eleven
phases including the targeted `transfers` phase and check 2's mechanical
half). Specification: `editors-session7-instrument-spec.md` + addendum,
as amended — the three settlements, the curve law with the narration
floor, the unattested-flight correction, and check 2's split (mechanical
half to the instrument, compositional half to the closing witness set's
eyes).

**Specimen:** the seven published files of the theoviralogy pages at
HEAD `a9260e1b4dba730d2f86e667cde4e760e110096b` of
`~/workspace/theoviralogy-pub` (branch `session7-step2-generator`, tree
clean before and after; no published file was edited), served locally
from the clone root and driven through the pages' own controls in
Chromium via Playwright (`~/workspace/DepthDriver/.venv/bin/python`).
HEAD a9260e1 stands one commit over 0c0c52e — the N-1 strike at the
deep grains: transit frames carry a 6-iteration relaxation budget; the
arrival pass keeps the full 40-iteration grade.

**Protocol:** the full protocol — all eleven phases (`counts stations
delve absent prose phone tour0 tour1 tour2 tour3 transfers`), desktop
1280×800 and phone 390×844. Evidence for every reading below is in
`runs/<phase>.json`, bundled for this HEAD in `runs/a9260e1/`; tour
screenshots in `runs/a9260e1/shots-tour*/`. Two supplementary probes
are recorded where they are used, with their scripts: the all-grains
opening probe (`~/tmp-gate/probe_openings_all.py`, five dedicated
drives per grain with milestones and a long-task observer; output
`runs/a9260e1/openings-a9260e1.json`) and the flyout probe
(`~/tmp-gate/probe_flyout.py` + a confirmatory drive
`~/tmp-gate/probe_flyout2.py`; output `runs/a9260e1/flyout-a9260e1.json`).
Every reading names its denomination. This report states mechanism,
never conformance.

**This run's named work** (the Holy Office's, on the strike's landing):
the dedicated openings re-read at all four grains in this environment,
with the builder's caveat (a single ~200 ms full-grade task once per
state arrival, the adoption pass, by design, not struck) read
explicitly; and a supplementary probe for the flyout strike — open
the flyout, press Play, read the flyout closed and the depth engaged —
so that strike stands on a second pair of eyes. The rest of the
protocol stands as before: the delve judged (N-2's strike should
hold), and check 6's targeted phase read only to confirm it still
witnesses motion at grains 1–3 (N-3 stands denominated as the
instrument's finding and is not re-litigated here).

**This run's weather, printed on its face:** the machine was heavily
contended throughout — the opening probe recorded load averages
(1-minute) of 20.0 / 19.0 / 14.4 / 13.9 ahead of its four grain sets,
on a 1.5-CPU VM. Every TIMED reading below carries that contention;
the report prints it beside the numbers it qualifies rather than
letting a later reader mistake the weather for the build — and judges
the limit as the gate judges it, on the readings taken.

---

## Verdict table

| Check | Face | Verdict |
|---|---|---|
| Counts (addendum A) | MODEL vs DOM | **PASS** |
| 7 station-keeping / 1 scope at rest | desktop, 8 stations × 3 configs | **PASS** |
| 1 scope | delve states (station 2, stop 3) | **PASS** — N-2's strike holds (§1-delve) |
| 1 scope within the tour | grains 0–3 | **PASS** at all four grains |
| 2 composition (mechanical half) | grains 0–3 | **PASS** at all four grains (UNMEASURED beats named) |
| 2 composition (compositional half) | — | assigned to the witness set's eyes, per the amended spec — not an instrument reading |
| 3 pacing | grains 0–3 | **FAIL** at all four grains — the opening only (§3); N-1 not struck in this environment |
| 4 narration integrity + duplication | grains 0–3 | **PASS** |
| 4 standing-prose inventory (addendum C) | DOM | **PASS** (inventory emitted) |
| 5 absent-state | at rest / during play / narrow width | **PASS** in all three faces |
| 6 transfers as motion | targeted `transfers` phase | **PASS** (grains 1–3 witnessed; grain 0 UNEXERCISED by law) |
| 6 transfers as motion | tour windows | grains 0, 2, 3 **UNEXERCISED**, recorded FAIL by the verdict expression (carried item i); grain 1 **FAIL** by the expression — denominated **instrument**, not page (§6, N-3 standing) |
| Flyout strike (supplementary probe) | DOM, page state | **STANDS** — both readings, both drives (§5-flyout) |

---

## Counts (addendum A) — PASS

MODEL and DOM agree exactly: presented counts {0: 25, 1: 45, 2: 177,
3: 266} by the model's grain rule and by the page's `playState().beats`
per depth stop; stamp disagreements model-vs-page data: none. The
page's ledger carries 266 entries — the derivation's 259 beats plus
the seven reader separators, presented at every depth. Grain split of
the 266: {0: 25, 1: 20, 2: 132, 3: 89}. Identical to both prior runs.

## Check 7 / check 1 at rest (stations) — PASS

Frame set vs model state set at all eight canon stations in three rest
configurations (depth unconfigured; stop 1; stop 3): every station
exact, `extra` and `missing` empty throughout (sizes 1, 4, 5, 5, 5, 5,
5, 5 unconfigured; 7, 25, 34, 35, 35, 35, 38, 38 at stop 1; 15, 52, 72,
73, 73, 73, 76, 76 at stop 3) — the same sizes as the 0c0c52e run.

## Check 1 in delve states — PASS; N-2's strike holds

Seven delve states at station 2, stop 3, expansions driven in the
phase's own order (each anchor in sorted order, no collapse between
expansions; focus c1 after a collapse). Every state is clean:
`extrasAfterStation` and `missingFromFamily` empty in all seven —
expand A-CH frame 11, expand A-CONV frame 6, expand A-CRUX frame 24,
expand A-GC frame 7, expand A-LC frame 20, expand A-OFF frame 2,
focus c1 frame 10 — the 0c0c52e run's figures exactly, read on the
struck HEAD's successor. Settlement (iii)'s face holds with the rest:
no delve counts its own subject an extra. **N-2 stands struck, in the
FRAME denomination, on settled frames.**

## Check 1 within the tour — PASS at all four grains

Per-beat scope at every sampled beat, every grain: `extrasFuture: []`,
`admittedAboveConfiguredDepth: []`, `ownIntroMissingSettled: []`
throughout. Tour0 again records `ownCastAboveDepth: ['v6']` at beat 0
and `['L0']` at beat 3 — settlement (i)'s one named exception, carried
in the field named for it, the verdict field empty everywhere.
Tour3's beat at presentedPos 3 (ledgerPos 3; s0-b1-004) reads its own
introductions complete — the grain-3 omission (v4) stands struck.

**Arrivals stand struck, on the page clock.** Grain 1's Summons
cruxes c1/c2/c3 advance at Δ24 ms against their priced moments,
`arrivedInSpan: True`; grain 2's relations r1/r2 at Δ46 ms, in-span.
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
First Convening is summoned"; "Session 1 · The First Covening"; "The
debate settles in layers"; the Session 2 arbitration monument; "The
Editors' Lock Test is adopted as the settlement's final clause";
"Session 2 closes — #1623 on file"; "Session 2 · The Lesser Canon";
"Session 3's check on the live build"); grain 2 — 3 (the chart-footer
ruling; the two CRUX 1 rebuttals); grain 3 — 0. The counts are the
0c0c52e run's (2/9/3/0); two of grain 1's names differ with the sampled
windows, as they did between earlier runs — an UNMEASURED beat is a
named non-reading, not a failure, and the difference is recorded here
rather than smoothed. The compositional half — whether the subject
stands AS the frame's subject — is the closing witness set's, on
captures, per the amended spec's stated assignment; this instrument
reads neither for nor against it.

## Check 3 (pacing) — FAIL at all four grains, on the opening only (N-1, not struck in this environment)

Everything in the check except sub-check (b) passes, with numbers:

- **Per-beat departures: none at any grain.** Flight defects: none in
  either denomination (the artefact carries no per-beat flight terms;
  every sampled flight unattested and carried as the range
  [0, 3,500] ms, never as zero).
- **MODEL predicted totals against the ARTEFACT's printed durations:**
  grain 0 — 117,651.64 ms predicted vs 117,652 printed (Δ −0.36 ms);
  grain 1 — 180,401.73 vs 180,402 (Δ −0.27 ms); grain 2 — 471,288.13
  vs 471,288 (Δ +0.13 ms); grain 3 — 652,868.00 vs 652,868 (Δ 0.0 ms)
  — identical to both prior runs' readings; the strike did not move
  the printed prices, and the model reproduces them to rounding at
  every depth.
- **(b) The opening — the strike does not reproduce its improvement
  in this environment, and the shallow grains read over the limit
  again.** Dedicated measurements (Play → first complete beat, the
  focus walk kept out of the clock), against the 1,000 ms limit and
  the runs' history. This run carries two dedicated instruments: the
  tour phases' own `measure_opening` drive (one per grain) and the
  supplementary probe (five drives per grain, same denomination —
  depth configured as the tour configures it, the real Play button,
  milestones polled at 20 ms):

  | Grain | defe24f-era bands (8c22733 / 1eb3969) | a3503b6 | 0c0c52e | **a9260e1 dedicated** | **a9260e1 probe, median (range, n=5)** | tour-internal |
  |---|---|---|---|---|---|---|
  | 0 | 67 / 74 ms | 1,169 ms | 608 ms | **1,315 ms — FAIL** | **1,294 ms (989–1,414) — FAIL** | 689 ms |
  | 1 | 114 / 106 ms | 1,196 ms | 928 ms | **1,475 ms — FAIL** | **1,396 ms (1,103–1,730) — FAIL** | 11,971 ms (the focus walk; superseded, as the instrument's own text provides) |
  | 2 | 275 / 225 ms | 1,373 ms | 1,494 ms | **2,472 ms — FAIL** | **1,300 ms (1,205–2,368) — FAIL** | 1,998 ms |
  | 3 | 196 / 239 ms | no reading (internal 1,952) | 1,840 ms | **2,129 ms — FAIL** | **2,895 ms (867–5,462) — FAIL** | 1,710 ms |

  Every dedicated reading and every probe median exceeds the limit,
  at the deep grains the strike addressed and at the shallow grains
  it had already cured on the previous HEAD. The distribution is
  printed whole because it is not tight: grain 3's five drives span
  867–5,462 ms, and single drives under the limit exist at grains 0
  (989 ms) and 3 (867 ms) — the opening *can* complete under its
  limit on this machine; on this HEAD, in this environment, it does
  not hold it at any grain. The builder's interleaved A/B (grain 3,
  3,587 → 1,322 ms median in their environment) does not reproduce
  here: this environment's grain-3 median is 2,895 ms. The gate
  cannot separate the strike's effect from this run's measured
  contention (load average 13.9–20.0 against 1.5 CPUs, printed
  above); what it says on its own denomination is that the readings
  were taken on the named HEAD in the gate's environment, and there
  the limit is not met. **N-1 therefore stands NOT STRUCK on
  a9260e1: reproducing at grains 2–3, and its shallow-grain face —
  struck at 0c0c52e (608 / 928 ms) — reads over the limit again this
  run.** Whether the next step is a further strike or a re-read on an
  uncontended machine is the Office's and the builder's to weigh;
  the numbers and the weather are both on this face for that weighing.

- **No element is late.** In all twenty probe drives, the four
  elements of the complete beat (story shown, story text, caption,
  stop) land in the *same* 20 ms poll step — spread 0 ms in every
  drive, at every grain. The opening's cost is main-thread work
  ahead of the completing frame, never a staggered arrival of the
  beat's parts.
- **The builder's caveat, read explicitly — the window does not show
  a lone designed task.** A long-task observer (installed immediately
  before each click, after depth configuration; read 600 ms past
  the complete beat) records, in every drive, a *train* of long
  tasks, not a single ~200 ms one: counts 3–5 at grain 0, 5–7 at
  grain 1, 6–10 at grain 2, 5–18 at grain 3; their durations sum to
  343–736 / 642–1,099 / 941–2,327 / 754–4,455 ms respectively, and
  the sum tracks the drive's opening (grain 3's slowest drive: 18
  tasks summing 4,455 ms of a 5,462 ms opening; its fastest: 5 tasks,
  754 ms of 867 ms). Individual tasks of the caveat's size occur —
  per-drive maxima run 192–564 ms — so a full-grade arrival task of
  ~200 ms may be *among* the train; the observer cannot name tasks,
  and this report does not pretend it can. What the reading
  denominates, TIMED, is narrower and sufficient: in this
  environment the opening's cost is sustained main-thread work
  across the whole window, of which any single designed arrival task
  is at most a small part. The caveat is therefore not the opening's
  explanation here, and is not charged against the strike — the
  strike is judged on the limit, above.

Protocol limit, printed as the instrument prints it: sampling is
budget-capped (4 / 10 / 4 / 4 presented beats at grains 0–3), so no
full TIMED tour exists in the protocol phases; the totals above are
MODEL readings against the artefact's printed figures, and per-beat
TIMED readings cover the sampled windows only. The separator-settle
distribution was not part of this run's named work and was not
re-read; the 0c0c52e run's distribution (14 full-tour tenures at
grains 0–1, no settle component reaching the 6 s cap) stands as its
last reading, neither extended nor contradicted here.

## Check 4 (narration integrity + duplication) — PASS

At every grain: presented beats with empty story text — none;
duplication findings — none. The standing-prose inventory (addendum C)
is emitted verbatim with rendered heights, at rest and with the depth
flyout open (prose phase, DOM): wordmark Θ / "THEOVIRALOGY" / "— THE
GRAPH", the time-end labels ("The Greater Canon", "The Complete
Canon"), the canon statement line ("The Complete Canon — the current
complete canon, with Session 6 complete and its plan filed"), and the
flyout's depth readout with its tooltip text — the list the residues
class closes against stands in `runs/a9260e1/prose.json`.

## Check 5 (absent-state) — PASS in all three faces

- **At rest (stop button), DOM:** the three denominations agree —
  `hidden` true, display none, 0×0. The keyboard route never reaches
  it in a 45-press Tab walk; a DOM `focus()` call leaves the active
  element elsewhere.
- **During play (time row), DOM/TIMED:** no third-state sample at any
  grain (`timeRowThirdState` null in all four tours). The grain-1
  focus attempt during play never reaches the time slider; the walk
  cycles the play-state controls only, and the DOM route's focus call
  lands on btnReset, not the slider.
- **At narrow width (390 px), DOM/FRAME:** the sigil and the wordmark
  name both read display none, 0×0 — the sigil joins the wordmark's
  hiding; the navigation button stands at x=12, w=36, with no glyph
  beside it.

## §5-flyout — the flyout strike, on the supplementary probe: STANDS

The strike's claim (0c0c52e): Play closes the depth flyout, and the
depth selected in the flyout is the depth the tour engages. No phase
of the protocol exercises it; this probe does, in the delve probe's
manner — from rest, through the page's own controls. Two full drives,
plus a confirmatory drive read in the page's own state variables:

- **Before Play (both drives):** the flyout open through the Depth
  button — `#depthFly` rendered (display flex, 320×228), stop 2
  selected through the flyout's own slider (depthIdx 2, presented
  set 177 beats), tour not playing, stop hidden.
- **(a) The flyout closed after Play — READ CLOSED, both drives.**
  `#depthFly` reads display none, 0×0 at the settled sample in both
  drives (first observed closed at poll times 1,033 / 2,507 ms — the
  poll's own cadence on a loaded machine bounds those figures, and
  they are printed as poll readings, not as the close's instant).
  The confirmatory drive reads the close in the page's own
  denominations: `depthFly.hidden` false → **true** and the Depth
  button's `aria-expanded` 'true' → **'false'** within 0.9 s of
  Play, still closed at +3.4 s. The button's `aria-pressed` remains
  'true' throughout — by the page's own wiring that attribute carries
  *depthEngaged*, a different state from the flyout's openness (which
  `hidden` + `aria-expanded` carry); the two do not disagree, and the
  distinction is printed here so no later reader mistakes it.
- **(b) The depth engaged — READ ENGAGED, both drives.** depthIdx 2
  holds from selection through the tour; `playState` reads playing
  and live, on the grain-2 presented set (177 beats); the tour
  advances past its first beat (settled reading: the designation
  monument, "The Author designates the canon"); the stop stands
  present (not hidden) from the play.

**The flyout strike stands, on this probe's readings, in the DOM
denomination and in the page's own state variables — not on the
builder's account alone.**

## Check 6 (transfers as motion) — PASS by targeted selection; N-3's denomination stands

**Targeted `transfers` phase — PASS, and the confirmation this run
was charged with is made: the phase still witnesses motion at grains
1–3.** At each grain the phase selects presented beats that actually
launch flows and witnesses the transfer as motion by late-burst frame
differencing, counting a beat only when the page itself reports flows
rendered for it:

- Grain 1 — 7 flow-bearing presented beats; witnessed: the Session 5
  arbitration monument (late-burst mean 0.8, motion) and the Session
  7 arbitration monument (1.08, motion). The Session 1 arbitration
  monument (presentedPos 1, 10 flows carried, 10 rendered, witness
  true) reads late mean **0.20, no motion** — its signature stands at
  [0, 13.5, 4.8, 1.7, 0.5, 0.2, 0.2, 0.1, 0.1, 0.1]: the frame change
  is heavy in intervals 1–3 and at the floor from interval 4.
- Grain 2 — 63 flow-bearing; witnessed motion at late means 2.38 /
  1.78. The Session 1 monument (presentedPos 14) reads late mean
  **0.20, no motion**, early intervals 16.9 / 3.7.
- Grain 3 — 72 flow-bearing; witnessed motion at late means 2.37 /
  1.82. The Session 1 monument (presentedPos 30) reads late mean
  **0.28, no motion**, early intervals heavy.
- Grain 0 — **UNEXERCISED (by law)**: the page renders no transfer at
  stop 0 (a transfer renders when the stop admits both endpoints, and
  stop 0 admits none); no selection can witness one there. That is
  the ceiling's own statement, not a sampling gap.

The Session 1 monument's readings are printed because they are the
standing exhibit of the instrument finding entered at the last gate
(N-3): the late-burst denomination opens its window after these
transfers complete. This run does not re-litigate that disposition;
it records that the exhibit behaves on this HEAD exactly as the
finding describes, and that the phase's PASS — which requires only
one witnessed beat per grain — is read with the same limit printed
beside it, as the last report printed it.

**Tour windows — denominated separately, per carried item (i).**
Grains 0, 2, 3: no flow-bearing beat fell inside the sampled windows
— UNEXERCISED, recorded FAIL by the tour phases' verdict expression,
which records the absence of a passing reading, not a measured
absence of motion. **Grain 1: exercised** — the window's two
flow-bearing beats are the Session 1 arbitration monument
(presentedPos 1) and the Session 2 arbitration monument (presentedPos
7), 10 flows each. Pos 1 reads [0, 0.2, 0.1, 0.1, 0.1, 0.0, 0.0, 0.0,
0.0, 0.0] (late mean ≈ 0.03); pos 7 reads [0, 1.4, 0.2, 0.2, 0.1,
0.1, 0.1, 0.1, 0.1, 0.1] (late mean ≈ 0.12) — the expression records
FAIL, on substantially the same numbers as both prior runs; per the
standing disposition the failure denominates as the instrument's
(N-3), not the page's.

---

## Dispositions of the standing defects on this HEAD

1. **N-1 (check 3b, TIMED — the opening over its limit)** —
   **NOT STRUCK on a9260e1, in this environment.** The deep-grain
   strike (transit frames at a 6-iteration relaxation budget, the
   arrival pass at full grade) does not reproduce its builder-side
   improvement here: dedicated readings 2,472 / 2,129 ms at grains
   2–3 against 0c0c52e's 1,494 / 1,840 ms, probe medians 1,300 /
   2,895 ms; and the shallow grains, struck at 0c0c52e, read over
   the limit again (dedicated 1,315 / 1,475 ms; medians 1,294 /
   1,396 ms). Every dedicated reading and every median exceeds the
   1,000 ms limit; single sub-limit drives exist (989 ms at grain 0,
   867 ms at grain 3) and are printed in the distribution, not
   smoothed away. The run's contention (load average 13.9–20.0 on
   1.5 CPUs) is printed on the report's face as the readings'
   weather; the verdict binds to this HEAD in this environment, as
   every gate verdict does. The builder's caveat (one ~200 ms
   full-grade arrival task per state arrival, by design) was read
   explicitly and is not the opening's explanation in this
   environment: the window shows a train of long tasks whose sum
   tracks each opening, with no element of the beat arriving late
   (§3).
2. **N-2 (check 1, delve transitions, FRAME)** — **stands struck**:
   the phase passes in its own order on this HEAD (A-CONV frame 6,
   A-OFF frame 2, no missing, no extras), the 0c0c52e figures read
   again exactly (§1-delve).
3. **N-3 (check 6, tour window grain 1, FRAME)** — stands
   denominated as the **instrument's**, per the last gate's
   disposition, not re-litigated: the targeted phase still witnesses
   motion at grains 1–3 on this HEAD, and its standing exhibit (the
   Session 1 arbitration monument) reads motion-false at every grain
   on early-heavy signatures, exactly as the finding describes (§6).
4. **The flyout strike (0c0c52e)** — **stands**, on this run's
   supplementary probe: the flyout closed after Play and the depth
   engaged, both readings in both drives, the close confirmed in the
   page's own state variables (§5-flyout). It no longer stands on
   the builder's account alone.

**No new defect is entered by this run.** The one movement against
the previous HEAD is N-1's shallow-grain face reading over its limit
again — a change in a standing defect's readings under measured
contention, recorded in its disposition above, not a new class.

## The carried items — dispositions on this run's records

**(i) Check 6's tour-phase verdict expression (F-D at 8c22733).**
Stands as the gate left it: an unexercised tour window is recorded
FAIL by the expression and denominated on its evidence face as the
absence of a passing reading; the targeted phase is the exercise.
Its second face — exercised and failed in a denomination blind to
the class — stands measured and entered as an instrument finding
for its owners at the last gate (N-3); this run confirms the
exhibit's behaviour on the new HEAD and adds nothing to the finding.

**(ii) The calibration's printed limit — the Office blink and Session
4's progression axis.** **Not reached by this run.** No phase drives
the progression axis: the tours sample the first 4–10 presented beats
at each grain (Sessions 0–2); the transfers phase witnesses beats
from Sessions 1, 5, 6, and 7 — no Session 4 beat was witnessed by any
phase; the stations phase drives the canon-time axis at rest, and
the delve phase works at station 2. The limit therefore carries to
the witness set, stated as it stood: this run neither reproduces the
blink nor reads it as absent; the habitat was not entered.

**(iii) The cast scan's eleven beats (F-A at 8c22733).** The cast
scan is not a phase of this protocol and was not re-run. This run's
sampled tour windows contain no multi-crux filing beat and read
`ownIntroMissingSettled: []` at every sampled beat — the windows
neither strike F-A nor confirm it. Its disposition awaits a cast-scan
re-run against this HEAD or the witness set's walk, and is carried
as open, not as passed.

## Limits of this run, on its face

Sampling is budget-capped in every protocol tour (see check 3); the
separator distribution was not re-read (its last reading stands at
0c0c52e). The run's TIMED readings were taken under heavy machine
contention (load average 13.9–20.0 on a 1.5-CPU VM, recorded by the
opening probe ahead of each grain set); that weather qualifies every
duration in this report and is printed wherever the durations are.
The flyout probe's close-times are poll readings at 50 ms cadence on
that loaded machine and bound, rather than pinpoint, the close; the
confirmatory drive's state-variable reading is the denomination the
strike stands on. Check 2's compositional half is the witness set's
by assignment, not read here; the progression axis is unvisited
(carried item ii); the cast scan was not re-run (carried item iii).
The verdicts above bind to HEAD `a9260e1` and to no other build.

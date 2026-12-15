# Gate report — the screening instrument, whole re-run against HEAD 1eb3969

**Instrument:** `~/workspace/theoviralogy/build/instrument/` — `model.py` (the
separate path; check 3 on the corrected model: curve law, flight as third
term, an unattested flight carried as unknown-within-cap) and
`instrument.py` (the Playwright harness). Specification:
`editors-session7-instrument-spec.md` + addendum, including the three
settlements entered at the gate on step 4's HEAD.

**Specimen:** the seven published files of the theoviralogy pages at HEAD
`1eb39698621264cd59d9e8f32e94e70e645213c4` of `~/workspace/theoviralogy-pub`
(branch `session7-step2-generator`, tree clean before and after; no
published file was edited), served locally from the clone root and driven
through the pages' own controls in Chromium via Playwright
(`~/workspace/DepthDriver/.venv/bin/python`).

**Protocol:** the full protocol — all ten phases (`counts stations delve
absent prose phone tour0 tour1 tour2 tour3`), desktop 1280×800 and phone
390×844. Evidence for every reading below is in `runs/<phase>.json`,
bundled for this HEAD in `runs/1eb3969/`; tour screenshots in
`runs/shots-tour*/`. Every reading names its denomination. This report
states mechanism, never conformance.

---

## Verdict table

| Check | Face | Verdict |
|---|---|---|
| Counts (addendum A) | MODEL vs DOM | **PASS** |
| 7 station-keeping / 1 scope at rest | desktop, 8 stations × 3 configs | **PASS** |
| 1 scope | delve states (station 2, stop 3) | **FAIL** — one state, its subject |
| 1 scope within the tour | grain 0 | **FAIL** — own-cast exception ×2; arrivals |
| 1 scope within the tour | grain 1 | **FAIL** — arrivals |
| 1 scope within the tour | grain 2 | **PASS** |
| 1 scope within the tour | grain 3 | **FAIL** — one omission (v4) |
| 2 composition | — | **NO READING** (no phase emits it) |
| 3 pacing | grains 0–3 | **PASS** at all four grains |
| 4 narration integrity + duplication | grains 0–3 | **PASS** |
| 4 standing-prose inventory (addendum C) | DOM | **PASS** (inventory emitted) |
| 5 absent-state | at rest / during play / narrow width | **PASS** in all three faces |
| 6 transfers as motion | grain 1 | **PASS** (exercised) |
| 6 transfers as motion | grains 0, 2, 3 | **FAIL — unexercised** (see §6) |

---

## Counts (addendum A) — PASS

MODEL and DOM agree exactly: presented counts {0: 25, 1: 45, 2: 177,
3: 266} by the model's grain rule and by the page's `playState().beats`
per depth stop; stamp disagreements model-vs-page data: none. The page's
ledger carries 266 entries — the derivation's 259 beats plus the seven
reader separators, presented at every depth (25 = 18 + 7, and so on down
the stops, against the artefact's printed 18 / 38 / 170 / 259). Grain
split of the 266: {0: 25, 1: 20, 2: 132, 3: 89}.

## Check 7 / check 1 at rest (stations) — PASS

Frame set vs model state set at all eight canon stations in three rest
configurations (depth unconfigured; stop 1; stop 3): every station exact,
`extra` and `missing` empty throughout (sizes 1, 4, 5, 5, 5, 5, 5, 5
unconfigured; 7, 25, 34, 35, 35, 35, 38, 38 at stop 1; 15, 52, 72, 73, …
at stop 3). The calibration's one named difference does not reproduce:
A-CONV stands at stations 4–7 in all three configurations (station 4
unconfigured now reads frame 5 = model 5, against calibration's 4 vs 5).

## Check 1 in delve states — FAIL, on the delve's own subject

Seven delve states at station 2, stop 3 (expand each anchor; focus c1).
Six are clean. One flags: **expand A-CONV — `extrasAfterStation:
["A-CONV"]`**, frame size 6, `missingFromFamily: []`. `missingFromFamily`
is empty in **every** state — no delve omits any member of its family,
including A-CONV's own (the calibration-era defect, A-CONV absent from
its own delve, stands inverted: the subject is present, its family
complete).

Mechanism, from the phase's own code: the delve phase computes extras as
any frame node whose stamp `tIntro` exceeds the station (here 2), with no
exception for the delve's subject. A-CONV's introduction stands after
station 2, so expanding A-CONV at station 2 flags A-CONV itself. The
specification's settlement (iii) — entered at the gate on step 4's HEAD —
names this exact case: a delve's expected set includes the delve's own
subject; A-CONV's presence in its own delve is the plan's named case, not
an extra. The phase's verdict expression has not absorbed settlement
(iii); the FAIL records the subject's presence under a station test, and
the differing set is the subject alone.

## Check 1 within the tour — FAIL at grains 0, 1, 3; PASS at grain 2

Three distinct mechanisms stand under this one check's verdict lines.
They are separated here because they do not share a cause.

**(a) Grain 0, FRAME — the beat's own cast, failed by the verdict
expression.** Per-beat scope at grain 0 shows `extrasFuture: []` and
`ownIntroMissingSettled: []` at every sampled beat. The verdict's FRAME
trigger is `admittedAboveConfiguredDepth`: beat at ledgerPos 5 admits
`v6`; beat at ledgerPos 50 admits `L0`. Both are the beats' **own**
introduced nodes, on the artefact's record: s0-b1-006 ("The Author
designates the canon") introduces `node:v6`; s2-b1-002 ("The Author
canonizes the Lesser Canon of the Banner") introduces `node:L0`.
Settlement (i) carries exactly this as its one named exception — the
presented beat's cast stands at its own beat; the ceiling filters the
rest. The instrument records the admission in the field named for the
exception and its verdict expression counts the field's non-emptiness as
failure. The exception operating is the whole of this FAIL face.

**(b) Grains 0 and 1, TIMED — within-beat arrivals.** Every sampled
window containing hidden beats with introductions was all-late: grain 0,
2 of 2 windows; grain 1, 3 of 3. `nodesFirstSeenMs` is **None for every
hidden beat in those windows** — the introductions were never co-present
in any poll sample of the presented beat's tenure; they stand in the
frame when the next presented beat applies. Two sub-mechanisms are
separable on the evidence:

- *Above the ceiling.* At grain 0, every failing introduction sits at a
  depth class above the grain's ceiling (relations r1–r8 and sect/office
  positions, class 2; cruxes, class 1). At grain 1, the window after
  presentedPos 0 is the same eight relations (class 2 > 1). The
  arrivals test as coded applies no depth-admission condition to a
  hidden beat's introductions: a node the ceiling itself excludes from
  the frame is recorded as arriving only at the next beat.
- *Ceiling-admitted, applied at the next beat.* The grain-1 windows
  after presentedPos 3 (the Summons beat, tenure 4,631 ms) and after
  presentedPos 5 (the Lesser Canon canonization, tenure 9,705 ms) also
  contain class-1 introductions the grain-1 ceiling admits — cruxes
  c1–c3 and cg; lesser-canon LA, LB, LC, Llaw, L1623, Lgnostic, Lunm —
  and none appeared in any sample of those spans either. On this face
  the page applies a hidden beat's introduction when the next presented
  beat applies, not at the hidden beat's boundary inside the span.

Contrast at grain 2, where check 1 **PASSes**: the single sampled window
with introductions (after presentedPos 0) is not all-late — the same
eight relations, class 2 and admitted at grain 2, were first seen
together 254 ms into the span. At grain 3 the sampled beats contain no
windows with hidden introductions.

**(c) Grain 3, FRAME — one omission, the mirror of (a).** PresentedPos 3
(ledgerPos 3; s0-b1-004, "The Author speaks — scripture, text 4 of the
canon") carries `ownIntroMissingSettled: ["v4"]`: the beat's own
introduced node (artefact: s0-b1-004 introduces `node:v4`) is absent
from both its start frame and its settled frame, which read
{A-GC, v1, v2, v3} — frame size 4 against a state size of 4, with v4 the
differing node and `extrasFuture` empty. Grain 3 admits every depth
class, so no ceiling reading covers the absence. This is settlement
(i)'s positive face — a beat whose own introductions are missing at its
own presentation fails as an omission — and it is the run's one
unqualified scope defect against the page.

## Check 2 (composition) — NO READING

No phase emits a composition verdict or composition evidence in this
run; the check is named only in `run_tour`'s docstring. The run
certifies nothing about composition in either direction, and this
report enters no verdict for it.

## Check 3 (pacing) — PASS at all four grains

TIMED openings (Play → first complete beat, focus walk kept out of the
clock): **74 / 106 / 225 / 239 ms** at grains 0–3 against a limit of
1,000 ms and a model expectation of 0 (span-before-first cut entire).
The mute opening does not reproduce at any grain.

Per-beat departures beyond the stated tolerance: **none at any grain**
(the budget-truncated last beat excluded by the protocol, never
verdicted). Flight defects: **none** in either denomination — no
artefact flight exceeds the cap (MODEL; the artefact carries no
per-beat flight terms, stated on its face), and no measured tenure's
implied flight clears cap + settle allowance (TIMED). Every sampled
beat's flight is unattested and was carried as the range [0, 3,500] ms,
never as zero.

MODEL predicted totals against the ARTEFACT's printed durations
(printed figures price the tour as screened, separators counted in):
grain 0 — 117,652.26 ms predicted vs 117,652 ms printed (Δ 0.26 ms);
grain 1 — 180,402.35 vs 180,402 (Δ 0.35 ms); grain 2 — 298,909.70 vs
298,910 (Δ −0.30 ms); grain 3 — 350,932.47 vs 350,932 (Δ 0.47 ms). The
model reproduces the printed durations to rounding at every depth; its
sums run over the page's presented sequence (25 / 45 / 177 / 266,
separators included as the stage beats they are) against the artefact's
printed counts (18 / 38 / 170 / 259).

The depth-0 arbitration monument of the earlier runs reads 7,170 ms
measured against its expectation range [5,959, 9,459] ms — inside, no
departure: the former depth-0 pacing failure does not reproduce on the
corrected model.

Protocol limit, printed as the instrument prints it: sampling is
budget-capped (4 / 10 / 4 / 4 presented beats at grains 0–3), so no full
TIMED tour exists; the totals above are MODEL readings against the
artefact's printed figures, and per-beat TIMED readings cover the
sampled windows only.

## Check 4 (narration integrity + duplication) — PASS

At every grain: presented beats with empty story text — none;
duplication findings — none. The calibration's doubled beat-readout line
does not reproduce in any sampled frame. The standing-prose inventory
(addendum C) is emitted verbatim with rendered heights, at rest and
with the depth flyout open (prose phase, DOM): wordmark Θ /
"THEOVIRALOGY" / "— THE GRAPH", the time-end labels ("The Greater
Canon", "The Complete Canon"), the canon statement line, and the
flyout's depth readout with its tooltip text — the list the residues
class closes against stands in `runs/1eb3969/prose.json`.

## Check 5 (absent-state) — PASS in all three faces

- **At rest (stop button), DOM:** the three denominations agree —
  `hidden` true, display none, 0×0. The keyboard route never reaches it
  in a 45-press Tab walk; a DOM `focus()` call leaves the active element
  elsewhere. The time row at rest is present and consistent (hidden
  false, display flex, 1252×38).
- **During play (time row), DOM/TIMED:** no third-state sample at any
  grain (`timeRowThirdState` null in all four tours — no sample where
  the row is unhidden yet 0-wide or display-none). The grain-1 focus
  attempt during play never reaches the time slider; the walk cycles
  the play-state controls only.
- **At narrow width (390 px), DOM/FRAME:** the sigil and the wordmark
  name both read display none, 0×0 — the sigil joins the wordmark's
  hiding; the navigation button stands at x=12, w=36, with no glyph
  beside it.

## Check 6 (transfers as motion) — PASS where exercised; FAIL as unexercised at grains 0, 2, 3

**Grain 1 — PASS, exercised.** Two flow-bearing beats fell inside the
sampled window: presentedPos 1 and presentedPos 7, 10 flows each.
Late-burst signature diffs (intervals 4–9, after the camera settle;
still-frame floor ~0.1) read 0.4 / 0.3 / 0.2 / 0.2 / 0.2 / 0.1 at pos 1
and 2.5 / 2.3 / 2.4 / 2.1 / 2.0 / 1.2 at pos 7 — intermediate states
across the flows' intervals, above the floor: motion, read in the FRAME
denomination, with the denomination's stated limit (the signature
cannot separate a travelling pulse from camera travel).

**Grains 0, 2, 3 — FAIL, in the instrument's own words on its
evidence:** no flow-bearing beat fell inside those runs' sampled
windows (4 presented beats each), the check is UNEXERCISED in those
runs, and the FAIL records the absence of a passing reading, not a
measured absence of motion. No flow burst was measured at those grains
in either direction.

---

## The two carried items — dispositions on this run's records

**(i) The earlier partial run's check 1 / check 6 summary FAIL lines.**
Check 6's depth-0 line settles as §6 records: at depth 0 the check is
unexercised in the full protocol as in the partial run — its FAIL is
the absence of a passing reading over a 4-beat window with no
flow-bearing beat in it; where the full protocol exercises the check
(grain 1, two flow-bearing beats), it passes on measured late-burst
diffs. Check 1's depth 0–1 lines settle into §1-tour's three separated
mechanisms: the own-cast exception counted as failure by the verdict
expression (grain 0, FRAME), the arrivals face in its two
sub-mechanisms (grains 0–1, TIMED), and — new on this HEAD's evidence —
the grain-3 omission of v4 at its own beat. Nothing in the earlier
summary lines survives as an unexplained residue; each is accounted
for by a named mechanism above.

**(ii) The calibration's printed limit — the Office blink and Session
4's progression axis.** **Not reached by this run.** No phase drives
the progression axis: the tours sample the first 4–10 presented beats
at each grain (Sessions 0–2; the deepest position reached is ledgerPos
72, at grain 1), the stations phase drives the canon-time axis at rest,
and the delve phase works at station 2. Session 4's beats — the blink's
known habitat, the tour state at Session 4 beats — are unvisited by
every phase of this protocol. The limit therefore carries to the
witness set, stated as it stood: this run neither reproduces the blink
nor reads it as absent; the habitat was not entered.

## Limits of this run, on its face

Sampling is budget-capped in every tour (see check 3); check 2 emits
no reading; check 6 is unexercised at three of four grains; the
progression axis is unvisited (carried item ii). The verdicts above
bind to HEAD `1eb3969` and to no other build.

# Session 7 — the gate's strikes, and the whole protocol re-run against the struck build

**Build:** branch `session7-step2-generator`, final HEAD **8c22733** (tree byte-identical to
93fd916 — see the fan entry under Findings; `git diff 93fd916 8c22733` is empty). All verdicts
below bind to that tree. Generator drift check passes on all seven published files. Not pushed.
**Protocol:** counts · stations · delve · absent · prose · phone · tour0 · tour1 · tour2 ·
tour3 · transfers, run whole against the struck build; per-phase evidence in `runs/<phase>.json`
beside this report; the cast scan's evidence in `runs/cast-scan.json`.
**Denominations** are the gate's own: FRAME (the painted set, ca > .05), TIMED (a clock —
the tour's, or the page's own), DOM (the document as rendered), MODEL (the model's reading
of the record), ARTEFACT (the emitted ledger's printed figures).

---

## The strikes, defect by defect

### 1 — The grain-3 omission (v4). STRUCK. (FRAME)

**Mechanism, in two layers.** (a) The beat's own verse stood inside the 24-frame entering
hold when the gate read it: `solve()` sets `_hold = 24` for any entering node (ca < .02)
while a scope is expanded or focused, and `draw()` skips a held node entirely — the hold
exists so persisting nodes can fly through the space an entering node will occupy. The
presented beat's own cast has no flight to wait for; held, it is invisible for the first
~400 ms of its own beat. (b) On the instrument's side, the same reading was guaranteed by
the tour budget: the gate's run sampled four beats and clicked Stop in the same poll cycle
that detected the fourth, so that beat's "settled frame" was its detection sample — taken
inside the hold.

**Strike (page, 93fd916).** `castHold()`: while the tour is live, a node the presented beat
itself introduces is exempt from the entering hold, at both `_hold` sites. A beat opens
with its cast standing in the frame; the hold still spaces scope changes for every other
entering node. **Strike (instrument).** A budget-truncated beat now pauses the tour where
it stands, lets the frame settle, and takes its tenure's final sample from the settled
state before stopping — a settled frame is read off a settled state, never off a beat's
first instant.

**Verification.** Tour3, beat s0-b1-004: settled frame {A-GC, v1, v2, v3, v4}, v4 at ca = 1,
subject reading centred (640, 526), in viewport, assigned. The full cast scan (every
presented beat at every grain driven through the page's own `playTo`, settled frame against
the whole introduced set): grains 0–1 clean on all 25/45 beats; no future extras at any
grain (513 presentations). Grains 2–3 return eleven beats whose cast is partly absent —
a different mechanism, denominated under Findings, not this defect.

### 2 — Arrivals at grains 0–1. STRUCK. (TIMED, page clock; FRAME corroboration)

**Mechanism, in two layers.** (a) *Page:* `playLoop` awaited `waitSettle` before starting
`waitSpan`, and `waitSpan` stamped its own clock when entered — so every hidden beat's
moment (dwell + its share of the span, priced from the presented beat's application) was
deferred by the whole settle wait. Where the span's attested gap prices small, all advances
burst at the tenure's final instant and their blooms completed inside the next beat: the
state teleported instead of growing across the span. Grain 2's passing window had real
attested gaps, which left room after the burst — the difference was never a grain law.
(b) *Instrument:* once the page is repaired, frame sampling through the control channel
still cannot see inside an advance cluster — each arrival calls `solve()`, and a cluster
saturates the main thread for its whole length on this machine (measured evaluate latencies
of ~1–4 s bracketing a cluster, against 3–140 ms outside one), so samples bracket the very
arrivals they would judge and a frame-only reading denominates the channel's starvation as
the page's lateness.

**Strike (page, 93fd916).** The span's schedule starts on the beat's own clock:
`playLoop` calls `waitSpan(run, performance.now())` immediately after `applyBeat`, and the
settle runs concurrently — the settle is the transition's overhead, not a prelude.
**Strike (instrument).** The arrival judgement now reads the page's own advance log:
the instrument wraps `setTourState`/`applyBeat` for the tour's duration, and each hidden
beat's arrival is judged on the page's clock — logged during its presented beat, before
the next beat's application, against its priced moment. The frame reading is printed per
beat as corroboration, with the starvation limit stated on check 1's evidence face. The
depth-admission condition (defect 5) is applied in the same judgement.

**Verification.** The gate's two named spans, grain 1, page clock: the Summons' cruxes
c1/c2/c3/cg advance at +67/+132/+196/+263 ms against their priced moments, in-span; the
Lesser Canon set (LA/LB/LC/Llaw/L1623/Lgnostic/Lunm) at +164…+1,317 ms, in-span (the drift
is the cluster's own solve cost accumulating in the schedule — the arrivals land in ledger
order, inside the tenure, before the next application). A frozen mid-tenure state
(tourPos 33, statePos 37, tour paused by an in-page hook at the fourth advance) shows
c1/c2/c3/cg standing at ca = 1 inside the Summons' span. Tour2's relation span: arrivals
first seen by frame 229 ms into the span. Settled frames are judged at the position the
tenure REACHED (settlement (ii), absorbed into the scope analysis): tour0 beat 0 reached
7 of ledger 5; tour1 beat 0 reached 7 of 5.

### 3 — The delve verdict counts the delve's own subject. STRUCK. (FRAME)

Settlement (iii) absorbed in the instrument's code, not just its text: `phase_delve`'s
assessor now takes the delve's subject and excludes it from the extras. This run's delve
evidence prints the subject on every row — expand A-CONV: subject A-CONV, extras [],
missing [], frame 6. **Check 1 in delve states: PASS.**

### 4 — The grain-0 verdict counts v6 and L0. STRUCK. (FRAME)

Settlement (i) absorbed in the verdict expression: the scope analysis now partitions
above-ceiling admissions into `admittedAboveConfiguredDepth` (the field the verdict reads)
and `ownCastAboveDepth` (the settlement's named exception, recorded in its own field).
This run, tour0: beat 0 ownCastAboveDepth ['v6'], beat 3 ['L0'] — admittedAbove [] on
every sampled beat at every grain. **Check 1 in tour: PASS at grains 0–3.**

### 5 — The arrivals test's missing depth-admission condition. STRUCK. (TIMED)

A hidden introduction the ceiling excludes at the grain is no longer judged for arrival:
the within-beat analysis partitions each hidden beat's introductions into the depth-admitted
subset (judged, on the page-clock log) and the excluded subset (recorded in
`hiddenUnjudged` with the exclusion named). At grain 0, all 21 hidden introductions in the
sampled spans are ceiling-excluded (relations and positions — the stop-0 ceiling admits
neither class) and are denominated unjudged, not late; at grain 1 the position papers of
the creed and lesser-canon beats are likewise excluded and denominated.

### 6 — Check 6 unexercised at grains 0/2/3. STRUCK, as a sampling gap. (FRAME)

New phase `transfers`: at each grain it selects presented beats that actually launch flows
— the page's whole launch rule (the beat carries a position of its own, and the stop admits
both endpoints) — drives each through `playTo` inside a Play-started session, and witnesses
the transfer as motion by late-burst frame differencing, counting a beat only when the page
itself reports flows rendered for it. Readings (rendered flows / late-burst mean):
grain 1 — 2 launchable beats, witnessed 10 flows / 2.68 and 2 / 2.93, PASS;
grain 2 — 38 launchable, witnessed 4 / 2.87, 1 / 12.3, 2 / 2.02, PASS;
grain 3 — 46 launchable, witnessed 10 / 1.62, 1 / 10.48, 2 / 2.63, PASS;
grain 0 — 0 launchable, **UNEXERCISED (by law)**: the page renders no transfer at stop 0,
so no selection can witness one there; that is the ceiling's own statement, not a gap.
The tour phases' own check-6 entries stand as the gate left them: tour1 PASS (a flow-bearing
beat fell in its window), tours 0/2/3 UNEXERCISED in their windows, recorded FAIL by the
verdict expression and denominated on the evidence face as the absence of a reading. The
check as a whole is exercised by the transfers phase.

### Check 2 — the mechanical half, built per the amended specification. (FRAME)

At each presented beat, the subject — identified from the ledger artefact: the node the beat
introduces where it introduces exactly one, otherwise the anchor of its ctxLabel — is read
at the tenure's settled sample: painted (ca > .05), its centre inside the viewport, and in
the state the depth law assigns (the scope's expanded anchor, its focus, its deep node, a
member of the expanded family, or standing on the wide map). **PASS at all four grains.**
Beats no subject resolves for are reported UNMEASURED for composition **by name**, never
silently passed:

- tour0 (2): "The Holy Office arbitrates the First Convening — closing notes and per-sect
  verdicts" (monument, Session 1 · The Arbitration); "Session 1 · The First Covening" (the
  reader separator).
- tour1 (8): the same arbitration monument; "The First Convening closes — positions stand;
  the glosses schism left open"; "The First Convening is summoned — ten sects sit on the
  Scripture" (introduces eleven nodes — no single subject, and its ctxLabel names no anchor);
  the Session 1 separator; "The debate settles in layers — state the node, channel its
  rendering, time its trace, attention its effect"; "The Holy Office arbitrates Session 2 —
  "Attention expires; orders fulfil; canon doesn't.""; "The Editors' Lock Test is adopted
  as the settlement's final clause"; "Session 2 closes — #1623 on file; the UNMEASURED
  label stands until the witnessing".
- tour2 (3): "The Author rules the chart's footer — one big slider through time, snapping
  to each major change"; "Rebuttal — CRUX 1, the brace war: Letter vs Mystics"; "Rebuttal —
  CRUX 1, the brace war: Parse Tree vs Mystics".
- tour3: none — every sampled beat's subject resolves.

The compositional half — whether the subject stands AS the frame's subject — is the closing
witness set's, on captures; this instrument reads neither for nor against it.

---

## The whole protocol, check by check (against 8c22733)

| Check | Reading | Verdict |
|---|---|---|
| Counts (addendum A) | presented 25/45/177/266 at grains 0–3, by both paths | PASS |
| 7 station-keeping / 1 scope at rest | exact at all 8 stations × 3 configurations | PASS |
| 1 scope in delve states | subject excluded per settlement (iii); no extras, no missing | PASS |
| 1 scope within the tour | grains 0–3: no future extras, no own-cast missing at settle, no above-ceiling admissions outside the own-cast field; arrivals in-span on the page clock | PASS ×4 |
| 2 composition (mechanical half) | PASS ×4, UNMEASURED beats named above | PASS |
| 3 pacing | openings 67/114/275/196 ms (grains 0–3; grain 1's is the dedicated measurement, superseding its in-tour 3,156 ms, which prices the instrument's focus walk); no departures, no flight defects; printed durations agree with the model to 0.35 ms at grain 1 (180,402 ms) | PASS ×4 |
| 4 narration + standing prose | no empty narration, no duplication; prose inventory emitted | PASS |
| 5 absent-state | at rest, during play (no third-state sample), and at 390 px (the sigil joins the wordmark's hiding) | PASS |
| 6 transfers as motion | exercised by targeted selection: PASS at grains 1–3; grain 0 unexercised by law; tour windows: tour1 PASS, tours 0/2/3 unexercised | PASS (transfers phase) |

---

## Findings — what did not close at this desk

**F-A. The cast scan's eleven beats: a collision of two standing laws, reported, not settled.**
At grains 2–3, eleven beats (the creed, position-paper, and lesser-canon ruling beats of
Sessions 1–2) present with part of their introduced set absent: each misses exactly the
positions it introduces on cruxes other than the one its application focuses (the Letter's
beat: p1-desc stands; p2-corrupt, p3-flat, pg-commentary do not). Mechanism: `playScope`'s
law frames a one-family position filing on its FIRST position's crux — its own comment:
"a position's filing focuses its crux, so the ring visibly gathers the position" — and in
solve's focus shape the sibling cruxes are not placed at all, under the rescope (the
Author's correction, printed in solve itself: "the selection's siblings fall away with the
rest of the previous area"). The absent papers are not lost: verified standing in their own
cruxes' delves (p2-corrupt in c2's delve, station 2, stop 3) and in the ambient scope at
stop ≥ 2. The collision: settlement (i)'s own-cast clause, read at full strength, wants the
whole introduced set in the beat's frame; the director's focus law and the rescope frame
part of it away, by design, in the same presentation. Which law governs a multi-crux filing
is a ruling for the Office — a candidate third schism beside §6.1/§6.2 — not a strike a
builder makes unilaterally. A fan-placement change attempted on the placement reading of
the mechanism (3c21dea) was reverted (8c22733) when the mechanism proved to be the rescope:
its premise was falsified, and the build stands byte-identical to the measured tree.

**F-B. `playTo`'s session start does not rebuild the play list.** Every reader entry (Play,
the depth control) refreshes the play list for the configured stop; the test surface's
`playTo`, starting a session inline, does not — driven cold it plays the full-ledger list
under a configured stop and every index names the wrong beat. The instrument now starts its
sessions through the Play button. Page-side, this is an API-surface inconsistency on a test
hook, not a reader defect; recorded for the Office to weigh.

**F-C. Carried from the gate, untouched by these strikes:** the calibration's printed limit —
the Office blink's habitat (Session 4's progression axis) was not entered by any phase of
this run either. It belongs to the witness set's Session-4 run, as the gate left it.

**F-D. Check 6's tour-phase verdict expression** still records an unexercised window as
FAIL, denominated on its evidence face. The expression is the gate's own convention; the
targeted phase is the exercise. Left as it stands, deliberately.

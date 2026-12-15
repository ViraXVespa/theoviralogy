# Gate re-run — check 3 (pacing) at depths 0–1, flight-term model, against HEAD 2008a17

**HEAD under run:** `2008a17` (branch `session7-step2-generator`, clone
`~/workspace/theoviralogy-pub`, working tree clean before and after;
nothing edited). Served from the clone root on port 8937; the instrument
(`~/workspace/theoviralogy/build/instrument/instrument.py`, DD venv
python) drove the real Play button at desktop width. Phases run:
`tour0 tour1`. Evidence JSON: `runs/tour0.json`, `runs/tour1.json`
(this run's, by the instrument's convention), bundled at
`runs/2008a17/tour{0,1}.json`. The prior amended run's evidence was
preserved before this run overwrote the convention paths:
`runs/315ed06/amended-tour{0,1}.json`.

**Why this run exists.** The amended-model run against 315ed06
(`amended-315ed06-check3.md`) passed depths 2–3 whole and held depths
0–1 open on three scope-change beats whose measured tenures overran the
curve law's expectations beyond the 2500 ms settle allowance. The
settlement (edit §3, the gate's judgement concurring) priced the flight
into the beat — price = base(kind) + curve(gap) + min(flight, cap),
cap 3.5 s — and both halves have since landed: the model prices flight
as the expectation's third term, and the artefact at this HEAD prints
the cap (`flight_cap_s: 3.5` in `graph/data/curve-params.json`, read by
the model at run time — this run's evidence names the cap's source as
"printed in curve-params.json as flight_cap_s"). Per-beat `flight_s`
is null throughout, by the derivation's stated determination that
flight is not computable from ledger data; the model's operative path
is therefore the TIMED implied-flight rule: implied flight = measured
tenure − (expectation without its flight term), a flight defect when
the implied figure clears cap + the full settle allowance (6000 ms),
and an artefact flight beyond the cap a defect on the MODEL
denomination. This run resolves the held-open entry on that law.

---

## 1. Verdicts

| Depth | Check 3 verdict | Opening (TIMED, own drive) | Sampled beats |
|---|---|---|---|
| 0 | **FAIL** | 56 ms | 4 |
| 1 | **PASS** | 137 ms | 10 |

**The opening (sub-check b): PASS at both depths** — 56 / 137 ms
against the 1000 ms limit, measured on the walk-free drive (the
grain-1 tour run's internal reading, 3084 ms, is the instrument's own
focus walk and is superseded in the evidence, as before). The mute
opening does not reproduce at this HEAD.

**No flight defects on either denomination, at either depth.** The
artefact carries no per-beat flights (MODEL list empty by
construction), and no sampled tenure's implied flight clears
6000 ms (TIMED list empty).

## 2. The three held-open beats, on this run's numbers

Implied flight = measured − expected (the flight term is 0 for every
beat, the artefact carrying none). Cap: 3500 ms.

| Beat | Depth / pos | Measured | Expected | Implied flight | Disposition |
|---|---|---|---|---|---|
| Session 1, stage 3 — "The Holy Office arbitrates the First Convening" (monument) | 0 / pos 1 | 7232 | 4200 | **3032 ms** | Under the cap; not a flight defect. **Entered as a tolerance departure** (see §3) |
| The same arbitration monument | 1 / pos 1 | 5095 | 4200 | 895 ms | Inside tolerance; no entry |
| Session 1, stage 0 — "The First Convening is summoned" (the Summons, stage) | 1 / pos 3 | 4523 | 3000 | **1523 ms** | Under the cap; inside tolerance; no entry |
| Session 2, stage 0 — "The Author canonizes the Lesser Canon of the Banner" (monument) | 1 / pos 5 | 9761 | 7638 | **2123 ms** | Under the cap; inside tolerance; no entry |

All three named beats' implied flights sit under the 3.5 s cap on
this run — as they did on the 315ed06 run (3334 / 2606 / 2781 ms).
None is a flight defect, and none was copied into the artefact. At
depth 1 every sampled beat, the three included, sits inside the
stated tolerance: **the depth-1 hold is discharged — PASS.**

## 3. The depth-0 FAIL — one departure, mechanism stated

Depth 0 fails on a single departure, the arbitration monument at
pos 1: measured 7232 ms against an expectation of 4200 ms — over the
expected + 2500 ms settle allowance (6700 ms) by 532 ms. Its implied
flight is 3032 ms: under the cap, so the flight law acquits it, but
the expectation it is priced against carries **no flight term** —
the artefact carries no flight for the beat (the derivation's
determination), so the tenure's flight component lands entirely on
the settle allowance, and 3032 ms of flight overflows a 2500 ms
allowance by the 532 ms the departure records. The same beat
measured 7534 ms (implied 3334 ms) at 315ed06 and overran there too;
at depth 1 it has now measured inside tolerance on both runs
(5129 / 5095 ms). No other sampled beat at either depth departs;
grain 0's remaining tenures: (0) 7209 vs 5959, (2) 3795 vs 3000,
(3) truncated, not a dwell.

So the held-open question resolves in two parts at this HEAD: the
flight settlement holds — no flight is a defect, the cap is printed
and read, depth 1 passes whole — and depth 0 carries one named
tolerance departure whose mechanism is the seam between the two
settled laws: a beat whose flight is real, under the cap, and
unpriceable from the ledger is charged to the settle allowance
alone, and at grain 0 this beat's flight exceeds it. Whether that
charge is the page's, the allowance's, or the derivation's to
answer is the gate's judgement to make on these numbers; the
instrument prints them and fails the depth under its stated rule
rather than absorbing them.

## 4. Predicted totals vs the artefact's printed durations

| Depth | Model predicted | Artefact printed | Difference |
|---|---|---|---|
| 0 | 112,191.07 ms | 112,191 ms | 0.07 ms |
| 1 | 174,941.16 ms | 174,941 ms | 0.16 ms |

The model's predicted totals reproduce the artefact's printed
durations (112.191 / 174.941 s) to within the printed figures'
rounding — exact in substance, as at 315ed06. The model's sum runs
over the page's presented sequence (24 / 44 presented, separators
included as the stage beats they are); the printed figure prices the
tour as screened over its 17 / 37 ledger-presented beats with the
seven reader separators counted in. No full TIMED tour exists —
the protocol budget-caps its sampling (4 / 10 beats) — so the totals
stand as MODEL readings against the ARTEFACT's claim, as before.

## 5. Gate statement

Check 3 at HEAD 2008a17, on the flight-term law: **depth 1 PASS**
(the held-open depth discharges — its three scope-change beats all
sit inside tolerance with implied flights under the cap), **depth 0
FAIL on one named departure** — the Session 1 arbitration monument,
measured 7232 ms against 4200 ms expected, implied flight 3032 ms,
under the flight cap and not a flight defect on either
denomination, entered as a departure because the flight the
settlement prices has no term in this beat's expectation. The
model's debt stays discharged; the openings pass at both depths;
the predicted totals reproduce the printed claim. The depth-0
departure is the record the gate resolves on: one beat, both
numbers, and the mechanism that joins them, printed above.

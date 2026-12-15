# Corrected-model re-run — check 3 (pacing) at depths 0–1, the range law, against HEAD 2008a17

**HEAD under run:** `2008a17` (branch `session7-step2-generator`, clone
`~/workspace/theoviralogy-pub`, working tree clean before and after;
nothing in the clone was edited). Served from the clone root on port
8937; the instrument (`~/workspace/theoviralogy/build/instrument/`,
DD venv python) drove the real Play button at desktop width. Phases
run: `tour0 tour1`. Evidence JSON: `runs/tour0.json`, `runs/tour1.json`
(this run's, by the instrument's convention), bundled at
`runs/2008a17/range-tour{0,1}.json`. The gate run's evidence remains
preserved at `runs/2008a17/tour{0,1}.json`.

**Why this run exists.** The gate's re-run against this HEAD
(`gate-2008a17-check3.md`) discharged depth 1 and entered depth 0's
FAIL as manufactured in the model's expectation path: the artefact
carries `flight_s` null on every beat (the derivation's determination —
flight is a runtime-geometry property, not computable from ledger
data), and the model priced a null flight as **zero**, charging a
lawful, capped flight (the arbitration monument's implied 3032 ms,
under the 3.5 s cap) against the 2500 ms settle allowance until it
overflowed by 532 ms. The gate's ruling: a default silently standing
in for an unknown is a model defect, of the same species as a
self-resolving verification. This run is the correction's validation.

---

## 1. The correction, as implemented

Confined to the instrument (`model.py`, `instrument.py`); nothing else
in the model or the checks changed, and the separate-path discipline
stands (flights and gaps are still read as data values only).

- **The range.** `Model.predicted_beat_range_ms(grain, pos)` returns
  the tenure expectation as `(lo, hi, flight)`. When a beat's flight
  is attested (page path or artefact path), the range is the point
  expectation itself — lo == hi == `predicted_beat_ms` — and the
  attested law prices the tenure exactly as before. When the flight
  is unattested (null or absent on both paths), the flight is carried
  as unknown-within-cap: lo prices it at 0, hi at the cap.
- **The verdict.** In `phase_tour`'s departure rule: an attested beat
  departs as before (measured > expected + 2500 ms settle allowance,
  or measured < half the expectation). An unattested beat departs on
  the high side only beyond **hi + allowance** — base + curve + span
  + cap + allowance — and on the low side only below half of lo, the
  minimum expectation (base + curve + span, flight 0). Each departure
  entry prints its range, the flight's attestation, and where the
  measurement fell relative to the range; the run's per-beat evidence
  prints (presentedPos, measured, point expectation, range lo, range
  hi) for every sampled beat.
- **What did not move.** The point expectation and the tour totals
  summed from it still price an unattested flight at 0 — the
  artefact's printed durations, the totals' comparison term, price no
  flights, and the model's totals must keep reproducing them (they
  do: §4). The cap's source rule is unchanged (the artefact's printed
  `flight_cap_s` governs — this run's evidence names it: "printed in
  curve-params.json as flight_cap_s", 3500 ms). The flight-defect
  rules are unchanged in both denominations: an attested flight
  beyond the cap is a MODEL defect naming its beat; a measured tenure
  whose implied flight clears cap + allowance entire is a TIMED
  defect. The settle allowance is not widened anywhere.
- **Unit validation before the run.** The range method was exercised
  synthetically on all four paths: attested via the page record
  (flight 3032 ms → range the point, 7232 ms); unattested (range
  [4200, 7700] for a gap-0 monument); attested via the artefact join
  by beat identity (2123 ms → point); attested beyond the cap
  (4100 ms → term priced at the 3500 ms cap, over-cap defect flagged).

## 2. Verdicts

| Depth | Check 3 verdict | Opening (TIMED, own drive) | Sampled beats |
|---|---|---|---|
| 0 | **PASS** | 71 ms | 4 (3 verdicted, last truncated) |
| 1 | **PASS** | 108 ms | 10 (9 verdicted, last truncated) |

**The opening (sub-check b): PASS at both depths** — 71 / 108 ms
against the 1000 ms limit, measured on the walk-free drive (the
grain-1 tour run's internal reading, 3084 ms, is the instrument's own
focus walk and is superseded in the evidence, as before). The mute
opening does not reproduce at this HEAD.

**No departures at either depth. No flight defects on either
denomination, at either depth** — the artefact carries no per-beat
flights (the MODEL list is empty by construction), and no sampled
tenure's implied flight clears cap + allowance (6000 ms).

## 3. The arbitration monument, on this run's numbers

Session 1, stage 3 — "The Holy Office arbitrates the First
Convening" (monument), the beat the depth-0 FAIL hung on:

| Depth / pos | Measured | Point expectation (flight 0) | Range [lo, hi] | Implied flight | Position |
|---|---|---|---|---|---|
| 0 / pos 1 | 7012 ms | 4200 ms | [4200, 7700] | 2812 ms | **Inside the range itself** — within base + curve + span + cap, before any allowance |
| 1 / pos 1 | 5085 ms | 4200 ms | [4200, 7700] | 885 ms | Inside the range |

On the gate's run the same beat measured 7232 ms at depth 0 (implied
flight 3032 ms) — that figure too falls inside [4200, 7700], and
inside the high-side bound of 10,200 ms with 2968 ms to spare. The
depth-0 departure the gate entered does not reproduce under the range
law on either run's numbers: the tenure was always lawful; only its
expectation was mispriced.

The other two scope-change beats named in the settlement, at depth 1:
the Summons (pos 3) measured 4657 ms against range [3000, 6500]
(implied flight 1657 ms, inside the range), and the Lesser Canon
canonization (pos 5) measured 9597 ms against [7638, 11138] (implied
1959 ms, inside the range). At depth 0 the canonization fell as the
sample's truncated last beat and is not verdicted, as before.

Every verdicted sampled beat at both depths, with both numbers:

**Depth 0** — (pos, measured, range): (0, 7260, [5959, 9459]),
(1, 7012, [4200, 7700]), (2, 3847, [3000, 6500]); pos 3 truncated,
not a dwell.

**Depth 1** — (0, 4248, [5959, 9459]), (1, 5085, [4200, 7700]),
(2, 3818, [3000, 6500]), (3, 4657, [3000, 6500]), (4, 3752,
[3000, 6500]), (5, 9597, [7638, 11138]), (6, 3823, [3000, 6500]),
(7, 4848, [4200, 7700]), (8, 4652, [4200, 7700]); pos 9 truncated,
not a dwell. Every measurement falls inside its range — none needed
the settle allowance at all.

## 4. Predicted totals vs the artefact's printed durations

| Depth | Model predicted | Artefact printed | Difference |
|---|---|---|---|
| 0 | 112,191.07 ms | 112,191 ms | 0.07 ms |
| 1 | 174,941.16 ms | 174,941 ms | 0.16 ms |

Unchanged from the gate's run — the correction touched only the
tenure verdict's expectation, not the point expectations the totals
sum. No full TIMED tour exists (the protocol budget-caps sampling
at 4 / 10 beats), so the totals stand as MODEL readings against the
ARTEFACT's claim, as before.

## 5. What the range rule cannot decide

Printed on this run's face, as the model's limits:

1. **The attested branch was not exercised against the live
   artefact.** The artefact at this HEAD carries no per-beat flight
   on any beat, so every sampled beat took the unattested branch.
   The attested law (point expectation; an over-cap artefact flight
   as a MODEL defect) stands as implemented and was exercised only
   in the synthetic unit validation, not against the pages. A future
   artefact that attests flights will exercise it for the first time.
2. **Inside the range, composition is undecidable.** A tenure inside
   [lo, hi] is consistent with any split of its excess between
   camera flight and settle — the two remain inseparable in the
   TIMED denomination. The rule decides a tenure's lawfulness, not
   its composition: a beat with a true flight of 0 and an unusually
   long settle passes indistinguishably from one carrying a capped
   flight, provided the sum stays within cap + allowance of the
   minimum expectation.
3. **The low side gains nothing from the range.** Flight only adds
   time, so the low bound stays at half the minimum expectation
   (flight 0); a tenure cannot be acquitted or convicted on the low
   side by any flight consideration.
4. **Sampling.** The verdicts rest on the protocol's budget-capped
   samples (4 / 10 presented beats); unsampled beats carry the
   model's range arithmetic but no TIMED reading.

## 6. Gate-facing statement

Check 3 at HEAD 2008a17, on the corrected model: **PASS at depth 0
and PASS at depth 1.** The seam the gate named is closed in the
model's expectation path — an unattested flight is carried as
unknown-within-cap, never priced as zero — and the depth-0 departure
entered against this HEAD does not reproduce under the corrected
law, on this run's numbers or on the gate run's own (7232 ms sits
inside [4200, 7700]). The flight settlement's other half stands as
the gate found it: the cap is printed in the artefact and read at
run time, no flight on either denomination is a defect, the settle
allowance is unwidened, and the predicted totals reproduce the
printed durations to rounding.

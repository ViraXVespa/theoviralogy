# Run — check 3 (pacing) on the AMENDED model, against HEAD 315ed06

**HEAD under run:** `315ed06` ("Session 7 step 5, accounting correction"),
branch `session7-step2-generator`, clone `~/workspace/theoviralogy-pub`,
served from the clone root on port 8937; the instrument
(`~/workspace/theoviralogy/build/instrument/instrument.py`, DD venv python)
drove the real Play button at desktop width. Phases run: `tour0 tour1
tour2 tour3`, plus `counts` as a smoke pass over the amended code.
Evidence JSON: `runs/tour{0,1,2,3}.json` (this run's, by the instrument's
own convention; the gate run's copies are preserved under `runs/315ed06/`).
One report per HEAD per model: this file is the check-3 report for
315ed06 under the amended model; it supersedes the pacing verdicts of
`gate-315ed06-check3.md`, whose finding — the specification was amended,
the code was not — is the debt this run discharges.

**Concurrency note, printed not buried:** during this run the clone's
working tree carried a concurrent step's uncommitted edits, confined to
`graph/shell.html` and the seven rendered pages (furniture class).
`graph/data/` — the ledger, the gaps, `curve-params.json` — is untouched,
and the model's predicted totals reproduced the artefact's printed
durations exactly at all four depths both in a standalone validation
before the tours and inside each tour phase's own evidence. The pacing
substrate this report prices is HEAD 315ed06's; the openings measured are
the served page's.

---

## 1. What the amendment changed (the model's owners' debt, discharged in code)

`model.py`:

- The hard-coded defe24f pricing table (`BASE_DWELL`, stage base 1500,
  under its "pricing table at defe24f" comment) is **deleted**, and with
  it `dwell_for`'s reading-time term (`450 + w * 205`, capped 6200) —
  struck entire. There is no reading-time term anywhere in the model:
  narration's pace is priced in the bases, in the edit, not modelled here.
- Expected dwell of a beat = **base(kind) + curve(its own gap)**;
  `curve(gap) = max_gap · gap / (gap + k)`, saturating-rational; an
  unattested gap (0) prices as no time.
- `span_after` = **the curve over the span's aggregated attested gap,
  curved once** — the summed base-dwell span is struck.
- `span_before_first` = **0** at every grain — the pre-first flush the
  edit cut is no longer priced.
- `hidden_between` boundary offsets follow the span's share law (a hidden
  beat's moment = the presented beat's dwell + the span's price × the
  attested gap accumulated before it over the span's whole gap; an
  all-unattested span's beats land together at the dwell's end).
- **Every parameter is read at run time from the artefact that prints
  them**: `instrument.load_model` fetches `data/curve-params.json` from
  the page's own origin and hands it to the Model (bases micro 0.48 /
  standard 0.85 / stage 3.0 / monument 4.2 s; max_gap 3.5 s; k 1800 s).
  Nothing prices from a table of the model's own: if the artefact cannot
  be read, the pricing methods raise rather than substitute. One named
  exception: a 900 ms fallback for a beat kind absent from the artefact's
  bases table (the page's own `baseDwell` falls back the same way); every
  kind in this ledger is in the table, so it is never exercised here.

`instrument.py`:

- `DATA_JS` now carries each ledger beat's `gap` (seconds, the
  derivation's attested interval before the beat) as data. The model's
  separate path is unchanged in kind: gaps are read as data values; no
  page visibility or dwell function is called or consulted.
- The **opening is measured on its own drive** (`measure_opening`): depth
  configured exactly as the tour configures it, the real Play button,
  tight polling to the first complete beat, then Stop and a reload so
  the tour starts from rest. The grain-1 focus walk (check 5's carrier)
  stays inside the tour run, where it belongs, and **out of the opening
  clock** — the tour run's internal opening reading is printed in the
  evidence as superseded, never verdicted.
- Check 3's verdict now carries the amended spec's tolerance rule: a
  measured dwell departing from the model's expectation **beyond the
  run's stated tolerance FAILs with both numbers printed**. The stated
  tolerance: measured tenures include the page's settle/transition time,
  which the model excludes by definition, so the high side departs only
  beyond **expected + 2500 ms**; the low side departs below **half the
  expectation** (settle only adds time; a beat ending inside half its
  priced tenure did not dwell). The budget-truncated last beat is not a
  dwell and is never verdicted.

## 2. The model against the artefact (MODEL vs the printed claim)

Before any tour ran, the amended model — parameters fetched from the
served artefact, presented sets from the page's ledger data — predicted
the full-tour totals. Against the artefact's printed durations (which
price the tour as screened, separators included, pre-first silence
excluded):

| Depth | Model predicted | Artefact printed | Difference |
|---|---|---|---|
| 0 | 112,191 ms | 112,191 ms | 0 |
| 1 | 174,941 ms | 174,941 ms | 0 |
| 2 | 286,649 ms | 286,649 ms | 0 |
| 3 | 332,737 ms | 332,737 ms | 0 |

Exact at all four depths. The model now prices the same law the artefact
prints — the gate run's 1.65–2.56× overshoot was the old regime's
arithmetic and does not survive the amendment.

## 3. Check 3 verdicts on the amended law

| Depth | Verdict | Opening (TIMED, own drive) | Expected | Sampled beats |
|---|---|---|---|---|
| 0 | **FAIL** | 85 ms | 0 ms | 4 |
| 1 | **FAIL** | 88 ms | 0 ms | 10 |
| 2 | **PASS** | 388 ms | 0 ms | 4 |
| 3 | **PASS** | 414 ms | 0 ms | 4 |

**The opening (sub-check b): PASS at every depth.** Measured on the
walk-free drive: 85 / 88 / 388 / 414 ms, against the 1000 ms limit. The
grain-1 tour run's internal reading was 3170 ms — the instrument's own
focus walk, superseded in the evidence by the dedicated measurement
(88 ms), exactly as the gate's report denominated it. The mute opening
does not reproduce at this HEAD, now measured by an instrument whose
clock the walk cannot enter.

**Per-beat tenures (TIMED measured vs MODEL expected, ms):**

- Grain 0: (0) 7552 vs 5959 · (1) 7534 vs 4200 · (2) 4168 vs 3000 ·
  (3) 1094 vs 7638 — truncated, not a dwell
- Grain 1: (0) 4262 vs 5959 · (1) 5129 vs 4200 · (2) 3869 vs 3000 ·
  (3) 5606 vs 3000 · (4) 3989 vs 3000 · (5) 10419 vs 7638 ·
  (6) 3880 vs 3000 · (7) 5001 vs 4200 · (8) 4803 vs 4200 ·
  (9) 1106 vs 3000 — truncated, not a dwell
- Grain 2: (0) 7199 vs 5959 · (1) 1969 vs 850 · (2) 1396 vs 850 ·
  (3) 818 vs 850 — truncated, not a dwell
- Grain 3: (0) 1336 vs 480 · (1) 2792 vs 980 · (2) 2685 vs 1217 ·
  (3) 735 vs 798 — truncated, not a dwell

**The departures — three, each named, both numbers printed:**

| Depth | Beat | Measured | Expected | Over by |
|---|---|---|---|---|
| 0 | pos 1 — Session 1, stage 3, "The Holy Office arbitrates the First Convening" (monument) | 7534 | 4200 | +3334 |
| 1 | pos 3 — Session 1, stage 0, "The First Convening is summoned — ten sects sit on the Scripture" (stage) | 5606 | 3000 | +2606 |
| 1 | pos 5 — Session 2, stage 0, "The Author canonizes the Lesser Canon of the Banner" (monument) | 10419 | 7638 | +2781 |

Each exceeds its expectation by more than the stated 2500 ms settle
allowance — by 834, 106, and 281 ms respectively — so grains 0 and 1
FAIL on the tolerance rule as stated. The mechanism the numbers are
consistent with, denominated as reading, not verdict: all three are
scope-change beats (an arbitration closing a convening, a summons
seating ten sects, a canonization) — the beats where the camera travels
furthest and the most records fly — and a measured tenure carries the
page's settle (its `waitSettle` runs until the map and camera rest,
capped at 6 s) inside it, where the model's expectation carries none.
Whether the allowance or the page owns these three overruns is the
gate's judgement to make on these numbers; the instrument as amended
prints them and fails them under its stated tolerance rather than
absorbing them silently. Every other sampled beat at every depth —
including grain 2's standard beats at 1969/1396 ms against 850 ms
expectations, and grain 3's micros — sits inside the tolerance.

**Totals:** no full TIMED tour exists — the protocol budget-caps its
sampling (4/10/4/4 beats of 24/44/168/245 presented). The full-tour
figures are MODEL readings (§2), exact against the artefact's printed
claim; a full-tour timed reading remains outside what this instrument
produces.

## 4. What the amended spec's text the code still cannot express

- **Sub-check (c), dead air:** still text only. The instrument takes no
  state-change-interval reading from which an idle interval could be
  flagged with its duration and beat; nothing in this amendment built
  one. The longest tenure sampled was grain 1 pos 5 at 10,419 ms — a
  priced monument tenure with a departure recorded in §3, not a
  dead-air reading.
- **Sub-check (d), arrivals:** the evidence exists, filed under check 1
  (within-beat sampling against the model's boundary offsets — which
  this amendment re-priced to the share law), not under check 3. The
  pacing face of arrivals is measured there or nowhere.
- **The settle inside every TIMED tenure is inseparable from dwell** in
  that denomination: the model prices dwell + span only, the clock
  prices settle + dwell + span. The stated tolerance is the run's way
  of carrying the difference; §3's three departures are exactly where
  that carrying shows its edge.
- **Sub-check (a)'s "monuments keeping their dwell"** is priced in the
  expectation (a monument's base + curve is in every expected figure)
  but not separately verdicted: a monument whose tenure was consumed by
  settle rather than dwell would pass the tolerance rule indistinguish-
  ably. The denomination cannot separate the two; the report does not
  pretend it can.

## 5. Gate statement

Check 3 at HEAD 315ed06, on the amended law, by an instrument whose code
now implements it: **the model's debt is discharged** — parameters from
the artefact, spans curved once, no reading-time term, no pre-first
flush, and the model's totals exact against the printed claim. The
opening passes at every depth with the walk out of its clock. Grains 2
and 3 pass whole. **Grains 0 and 1 FAIL on three named beats** whose
measured tenures overrun the curve law's expectations beyond the run's
stated settle allowance — the first pacing failures at this HEAD that
are the page's to answer or the tolerance's to be re-stated against,
with both numbers on the record either way.

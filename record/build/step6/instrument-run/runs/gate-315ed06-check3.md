# Gate run — check 3 (pacing) against HEAD 315ed06

**HEAD under gate:** `315ed0656d59802782f36f51a70a322a8ea226e0` ("Session 7 step 5,
accounting correction: the printed durations price the tour as screened"),
branch `session7-step2-generator`, clone `~/workspace/theoviralogy-pub`,
working tree clean. Served from the clone root on port 8937; the instrument
(`~/workspace/theoviralogy/build/instrument/instrument.py`, DD venv python)
drove the real Play button at desktop width. Phases run: `tour0 tour1 tour2
tour3`. Evidence JSON: `runs/315ed06/tour{0,1,2,3}.json` (also left in
`runs/tour{0,1,2,3}.json` by the instrument's own convention; the defe24f
calibration JSONs are preserved under `runs/defe24f/`). One report per HEAD:
this file is the check-3 gate report for 315ed06. Nothing in the instrument,
the pages, or the artefact was edited — evidence only.

---

## 1. The model's regime — FINDING: the defe24f regime, unamended in code

The amended check-3 text stands in the specification
(`editors-session7-instrument-spec.md` §3: expected dwell = base(kind) +
curve(its own gap); spans curved once over their aggregated attested gap; no
reading-time term; parameters read at run time from
`graph/data/curve-params.json`). **The code does not implement it.**
`model.py` still prices pacing exactly as it did against defe24f:

- Hard-coded defe24f bases, stage base 1500 (amended law: stage 3.0 s, read
  from the artefact):
  > `BASE_DWELL = {"micro": 480, "standard": 850, "stage": 1500, "monument": 4200}`
  > — under the comment "Base dwell per kind (ms): the record's pricing table
  > at defe24f."
- The reading-time term, which the amendment struck, is present and active:
  > `read = 450 + w * 205`
  > `return max(base, min(read, 6200))`
  Its 6200 ms cap surfaces verbatim in this run's predictions (below).
- Spans are summed base dwells, not a span curved once over its gap:
  > `span_after`: "summed base dwells of the full-ledger beats strictly
  > between it and the next presented beat" —
  > `return sum(base_dwell(x) for x in self.ledger[a + 1:b])`
- The pre-first flush the edit cut from the screen is still priced:
  `span_before_first()` sums base dwells before the first presented beat, and
  the model predicts a 2400 ms lead-in at grains 0–2 that the page no longer
  performs (measured openings: 68 / 250 / 684 ms at the uncontaminated
  grains).
- Neither `model.py` nor `instrument.py` contains any occurrence of
  "curve", "gap", or "curve-params" (grep-verified). The parameters in
  `graph/data/curve-params.json` (bases 0.48 / 0.85 / 3.0 / 4.2 s; max_gap
  3.5 s; k 1800 s) are never read.

So the run below is the old instrument measuring the new page: its failure
modes are the model's, and they are reported as such.

## 2. Check 3 verdicts, as the instrument computes them

The implemented verdict rule is opening-only: FAIL iff the measured opening
(Play → first complete beat) exceeds 1000 ms. Per-beat measured-vs-model
figures are printed as evidence and never verdicted; there is no tolerance
comparison anywhere in `phase_tour`.

| Depth (grain) | Verdict | Opening measured | Model span-before-first |
|---|---|---|---|
| 0 | **PASS** | 68 ms | 2400 ms |
| 1 | **FAIL** | 3162 ms | 2400 ms |
| 2 | **PASS** | 250 ms | 2400 ms |
| 3 | **PASS** | 684 ms | 0 ms |

**The grain-1 FAIL is the instrument measuring itself.** The grain-1 run
performs the keyboard focus attempt (up to 45 Tab presses, ~60 ms apart plus
a DOM read each — "the walk takes ~4s of wall time", per the code's own
comment) after clicking Play and *before its first poll sample*; the clock
starts before the click. At defe24f an 11.9 s lead-in absorbed the walk. At
this HEAD the edit cut the lead-in, so nothing absorbs it: the first sample
lands at 3162 ms with the first beat already complete, and the "opening"
on record is the walk's duration. The three grains that run no walk measured
the page's true opening: 68 / 250 / 684 ms. The page opens inside one frame
interval class at every depth the instrument measured cleanly.

## 3. Durations — measured vs the artefact's printed figures

The protocol budget-caps its sampling (tour0/2/3: first 4 presented beats;
tour1: first 10), so **no full measured tour exists** — a full-tour TIMED
reading is outside what this instrument produces. What stands:

| Grain | Presented (page LEDGER) | Sampled dwell sum (TIMED) | Model predicted tour (MODEL) | Artefact printed (curve law) | Model ÷ printed |
|---|---|---|---|---|---|
| 0 | 24 | 19,146 ms / 4 beats | 287,290 ms | 112,191 ms | ×2.56 |
| 1 | 44 | 45,453 ms / 10 beats | 325,675 ms | 174,941 ms | ×1.86 |
| 2 | 168 | 11,858 ms / 4 beats | 472,565 ms | 286,649 ms | ×1.65 |
| 3 | 245 | 8,905 ms / 4 beats | 590,630 ms | 332,737 ms | ×1.78 |

The model's predicted totals are the old regime's arithmetic — summed base
dwells plus the reading-time term over the whole ledger — not a measurement
of the page and not the curve law. They overshoot the artefact's printed
durations (which price the tour as screened, separators included, pre-first
silence excluded) by 1.65–2.56× at every depth.

Per-beat (TIMED measured tenure vs MODEL dwell+span; measured tenures
include the page's transitions/settle, which the model excludes by its own
docstring; the last sampled beat at each grain is budget-truncated and is
not a dwell):

- Grain 0: 7236 vs 22520 · 7247 vs 18470 · 3852 vs 6680 · 811* vs 19785
- Grain 1: 4222 vs 22520 · 5171 vs 4200 · 3708 vs 6015 · 4590 vs 16620 ·
  3780 vs 6680 · 9754 vs 18285 · 3772 vs 1500 · 4916 vs 4200 · 4631 vs
  4200 · 909* vs 6200
- Grain 2: 7152 vs 10990 · 1841 vs 850 · 1570 vs 850 · 1295* vs 850
- Grain 3: 1391 vs 5165 · 2910 vs 3320 · 3427 vs 6200 · 1177* vs 3730

(* = budget-truncated.) Measured tenures sit far under the model's
predictions wherever a span or the reading term dominates the prediction —
the 6200 ms figures are the struck reading-time cap appearing in the
evidence — and modestly above bare-base predictions (1500 / 850 / 4200)
where the curve-priced span the model cannot see does the work. No amended
expectation (base + curve(gap)) can be produced from this instrument at
all: it never reads a gap.

## 4. Dead air and arrivals

- **Dead air:** the implemented check 3 emits no dead-air flag or verdict —
  spec sub-check (c) exists in the amended text only. The longest true
  tenure sampled was grain 1, presented pos 5 (a monument beat): 9754 ms.
  Under the curve law a monument's priced ceiling is base 4.2 s + max curve
  3.5 s = 7.7 s plus settle; the instrument as built cannot make that
  comparison, and this report does not make it for it — the number stands
  as a TIMED reading for the model's owners.
- **Arrivals** (spec check-3 sub-check (d); the instrument files this
  evidence under check 1): at grains 0 and 1, every sampled hidden beat's
  introduced nodes appeared only at the next presented beat (21/21 at
  grain 0; 33/33 at grain 1) — within-span arrivals are not distributed
  across the span's dwell in the sampled windows. At grain 2, 0 of 8 were
  late; at grain 3 no hidden beats fell in the window.

## 5. Gate statement

Check 3 at HEAD 315ed06, on the amended law: **not decidable by this
instrument.** Its code prices the defe24f regime the amendment retired, so
its per-beat and total predictions are the model's debt made visible, and
its one FAIL (grain 1) records its own focus walk, not the page. What the
run does establish, in TIMED readings the model cannot contaminate: the
page's opening is 68–684 ms at the three cleanly measured depths (the
mute-opening defect does not reproduce), and measured beat tenures run far
below the old model's pricing. The model's debt — amend `model.py` to the
curve law, parameters from the artefact — stands open, and check 3 should
be re-run on the amended model before any pacing verdict is entered for
this HEAD.

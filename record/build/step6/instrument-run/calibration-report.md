# Calibration report — the screening instrument against specimen defe24f

**Instrument:** `~/workspace/theoviralogy/build/instrument/` — `model.py` (the
separate path) and `instrument.py` (the Playwright harness). Evidence for every
reading below is in `runs/<phase>.json`; tour screenshots in `runs/shots-*/`.

**Specimen:** the seven published files of the theoviralogy pages at HEAD
`defe24f`, served locally from the clone `~/workspace/theoviralogy-pub`
(branch `session7-step2-generator`; the files are byte-identical to defe24f).
No published file was edited. The page was driven through its own controls
(Play, Stop, depth arrows, time slider) in Chromium via Playwright
(`~/workspace/DepthDriver/.venv/bin/python`).

**How to run:** start a server from the clone root
(`python3 -m http.server 8937`), then from the instrument directory:
`~/workspace/DepthDriver/.venv/bin/python instrument.py <phase...>` with
phases `counts stations delve absent prose phone tour0 tour1 tour2 tour3`.
Each phase writes `runs/<phase>.json` and prints PASS/FAIL per check.

**The separate path.** `model.py` recomputes every state set from the page's
data files (ledger, nodes, edges, anchor introductions) using the stamp,
grain, depth-class, dwell, and introduction rules re-derived from the source —
it never calls the page's own visibility or playback functions to decide what
should be visible. The frame it is checked against is what the page actually
paints: the set of nodes the draw loop renders (drawn alpha above the page's
own 0.05 draw threshold), read from the canvas state each poll. DOM readings
are computed style, bounding boxes, the `hidden` property, and the live focus
target. Timed readings are wall-clock measurements around the real Play
button. A reading below always names its denomination.

---

## The calibration targets — the session's witnessed findings, with numbers

| Witnessed finding | Instrument reading |
|---|---|
| Presented counts 16 / 26 / 99 / 377 | **Reproduced exactly, by both paths.** Model: {0: 16, 1: 26, 2: 99, 3: 377}; page `playState().beats` per depth stop: {0: 16, 1: 26, 2: 99, 3: 377}. Grain split of the 377: 16 / 10 / 73 / 278. Independent stamp computation vs the page's stamp data: **0 disagreements over 377 records** (MODEL vs DOM). |
| The mute opening's duration | **Reproduced.** Grain 1: Play pressed → first complete beat (story, caption, and stop all present) at **13,260 ms** measured (12,536 ms in the earlier run; run-to-run variance ~0.7 s). The model's span-before-first-presented-beat is **11,900 ms**; the remainder is the first beat's own settle. Grain 0: 12,312 ms measured, same 11,900 ms span. Grains 2/3: 602 ms / 1,092 ms measured against a model span of 0 — the mute opening is a grain-0/1 phenomenon, and the instrument shows why: at those grains the first presented beat is not the ledger's first beat, and the span in front of it must elapse first. |
| The stop's late arrival | **Reproduced.** The stop control is `hidden` in every poll sample before the first beat applies and appears only with it — arrival **13,260 ms** after Play at grain 1. Before that moment there is no stop to press: at rest the control reads hidden=true, display none, 0×0 (DOM), a 45-press Tab walk never reaches it, and a DOM `focus()` call is refused (DOM). Its absence is total in all three denominations, at rest and throughout the lead-in. |
| The time row's third state (collapsed) | **Reproduced, all three denominations disagreeing with each other.** Sampled during play (t=3,918 ms, grain-1 lead-in): `hidden` property **false**, bounding box **0×0**, `#timebar` computed display **none**, slider disabled, row carries the locked class (DOM). The property says present, the box says nothing is there, the stylesheet says the bar is gone. During play the keyboard walk cycles the other controls and never reaches the time slider; a DOM `focus()` call on it leaves the active element on the Play button (TIMED/DOM). |
| The doubled beat-readout line | **Reproduced with the strings.** **16 duplication findings** across the 10 sampled grain-1 beats. Mechanism, from the harvested texts: for stage beats the caption head is built as `Beat N of 26 — <ctxLabel>` and the caption line is the beat's label, and the ctxLabel contains the label — e.g. head "Beat 2 of 26 — Session 1 · The Summons — the scripture designated; the council called", line "The Summons — the scripture designated; the council called". The line is restated inside the head on every stage beat sampled (DOM). |
| The council's Office blink (Session 4 axis) | **Not reproduced — and the instrument says why on its face.** The rest-state station protocol (below) found no Office anomaly at any of the eight stations in any configuration. The blink's known habitat is Session 4's *progression* axis — the tour state at Session 4 beats — which the calibration's sampled grain-1 window (Sessions 0–2) did not reach. This is a limit of this run, recorded under Limits; it is not a reading that the blink does not exist. |

---

## Check by check

### Check 7 (counts, addendum A) — PASS
As the table: 16/26/99/377 by both paths, grain split 16/10/73/278, zero
stamp disagreements. The separate path and the page agree on what the ledger
contains; everything below is about what the page *does* with it.

### Check 1/7 at rest — station-keeping — FAIL on one named difference
Frame set vs model state set at all eight time stations, in three rest
configurations (depth unconfigured; depth stop 1; depth stop 3). Every
station matched exactly **except one record**: **A-CONV is missing from the
frame at stations 4–7 in all three configurations** (frame 4 vs model 5
nodes unconfigured at station 4; 34 vs 35 at stop 1; 72 vs 73 at stop 3).
All other stations matched to the node (sizes 1, 4, 5, 5 / 7, 25, 34, 35 /
15, 52, 72, 73 …). A-OFF behaves per the introduction law at all eight
stations — present only from its introduction onward, in every
configuration. Mechanism of the one difference: the page's anchor working
set (`ANCHOR_SET="four"`) does not contain A-CONV — A-CONV is not in the
anchor family set, and roots only under the "one" anchor configuration. The
model admits it from its recorded introduction (canon time 4); the page
never draws it at rest. The difference is denominated FRAME vs MODEL and is
left standing as a difference: which of the two readings the law intends is
settled by the plan's later steps, not by this instrument.

### Check 1 in delve states — FAIL on the same record
At station 2, depth stop 3: expanding A-CH (frame 11), A-CRUX (24), A-GC
(7), A-LC (20), A-OFF (2), and focusing the crux c1 (10) are all clean — no
record present that the station's state set does not contain, no family
member missing. **Expanding A-CONV itself: frame 5 nodes, and A-CONV is
missing from its own expansion** — the same working-set mechanism.

### Check 5 at rest — absent-state — PASS
The stop control at rest: hidden=true, display none, 0×0 (DOM); unreachable
by a 45-press keyboard walk (TIMED); DOM `focus()` refused (DOM). The time
row at rest is genuinely present: display flex, 1252×38 (DOM).

### Check 3 — pacing, the timed play-through protocol — FAIL
Full-tour durations, model (dwell + span arithmetic over the presented
list): grain 0 **302,445 ms (5:02)**, grain 1 **347,580 ms (5:48)**, grain 2
**661,265 ms (11:01)**, grain 3 **1,798,585 ms (29:59)**. Measured per-beat
durations at grain 1 run consistently *over* the model — the model counts
dwell and span only; the page additionally spends camera-settle and
animation time on every beat (TIMED vs MODEL):

| beat (grain 1) | measured | model dwell+span |
|---|---|---|
| 0 · the designation (monument) | 7,000 ms | 6,190 ms |
| 1 · The Summons (stage) | **42,922 ms** | 41,760 ms |
| 2 · Session 1 arbitration | 7,704 ms | 6,200 ms |
| 3 · The Output | 6,214 ms | 5,165 ms |
| 4 · Session 1 stage | 7,098 ms | 6,200 ms |
| 5 · the Lesser Canon canonization | **37,769 ms** | 35,190 ms |
| 6 · Session 2 arbitration | 8,746 ms | 6,200 ms |
| 7 · The Output (DD #1623) | 8,358 ms | 6,200 ms |
| 8 · Session 2 stage | 7,895 ms | 6,200 ms |
| 9 · The Specimen | 1,505 ms | 5,370 ms — *truncated by the instrument's own stop; not a page duration* |

One stage beat (The Summons) holds the visitor for ~43 s; the canonization
beat for ~38 s. The spans are the mechanism: a presented beat does not end
until every hidden beat inside its span has also elapsed, at hidden-beat
dwells the visitor never sees counted.

### Check 1 within the tour — scope and the introduction law — FAIL
Three distinct readings, each denominated:

- **Nothing arrives early.** After the anchor correction (anchors are
  governed by canon time, not by beat introduction — see Instrument defects),
  zero records appeared in any settled frame before their introduction, at
  any grain sampled (FRAME vs MODEL).
- **The depth floor admits above the configured depth.** At grain 1, the
  Session 1 arbitration beat's settled frame contains **27 records of depth
  class 2** (the session's positions and relations) and the Session 2
  arbitration beat's contains **38** — at a configured depth of 1. At grain
  0, the corresponding beat admits **48** records above configured depth 0.
  Mechanism: the playback scope raises its own depth cap for beats whose
  subject is a crux (the floor), regardless of the visitor's depth setting
  (FRAME vs MODEL).
- **A beat's own cast can be absent for the beat's whole tenure.** The
  Summons beat (grain 1) introduces eleven records — the office and the ten
  sects. Its settled frame, at the end of its 42.9 s tenure, holds ten
  nodes: the four anchors and the six verses. **None of the eleven records
  the beat introduces is drawn at any point in the beat** (FRAME, sampled
  every 200 ms). They first appear in the next beat's frame. At grains 2
  and 3 the same shape repeats at the opening: the first four presented
  beats are the verse beats, and each one's settled frame is **[A-GC]
  alone** — the verse the beat presents is never drawn during its beat, at
  either grain (FRAME).

### Check 1, the addendum's within-beat sampling — FAIL
Inside a presented beat's span, the state does not move. After grain-1
beat 1, **23 of 23** hidden beats' introduced records arrive only at the
next presented beat, **0** inside the span; after beat 5, **18 of 18**;
after grain-0 beat 0, **24 of 24** (FRAME, sampled at hidden-beat
boundaries). The span elapses as time, not as progression: the frame at
the span's end is the frame the next beat opens with.

### Check 4 — narration integrity and duplication — FAIL (duplication); narration complete
No presented beat sampled at any grain had empty story text (DOM). The
duplication reading is the table's: 16 findings in 10 beats, all the same
mechanism (the caption line contained in, or restated by, the caption head
on stage beats). The standing-prose inventory (addendum C) is emitted in
full in `runs/prose.json`: **15 standing items at rest, 21 with the depth
flyout open**, verbatim with rendered heights — among them the legend's
eight items, the hint line, and the flyout's own two prose blocks
(depthTipText at 71 px rendered height, depthTipBeats at 66 px), which
restate the timing model in prose next to the control that sets it.

### Check 5 during play — the time row's third state — FAIL
As the table: during play the row's `hidden` property is false while its
box is 0×0 and its bar's display is none; the slider is disabled and
unreachable by keyboard and by DOM focus call. The row is neither present
nor absent; it is in the third state the session witnessed, now with the
numbers on it (DOM + TIMED).

### Check 6 — transfers as motion — PASS at grains 0/1; UNEXERCISED at grains 2/3
Frame-differencing bursts (48×30 downscale, mean per-cell luminance change
per 110 ms; still-frame floor ≈0.1 measured on settled intervals) on six
flow-bearing grain-1 beats: late-burst intervals (4–9, after the camera
settle) stay above the floor on five of the six (e.g. beat 2, 14 flows:
0.9, 0.7, 0.9, 0.2, 0.2, 0.2; beat 5, 10 flows: diffs of 0.9–1.9 sustained
across the whole burst) — intermediate states exist; the transfers travel
rather than cutting (FRAME). Beat 1's burst decays to the floor by
interval 5: its flows' visible travel is brief inside the burst window.
Limit of the denomination, printed here as on the evidence: the signature
cannot separate a travelling pulse from camera travel; the reading rests
on the late intervals, after the settle. At grains 2 and 3 no flow-bearing
beat fell inside the sampled 4-beat window (the prelude verse beats carry
no flows), so the check is **unexercised** in those runs — the harness
records FAIL there for the absence of a passing reading, which this report
denominates as unexercised, not as a measured absence of motion.

### The arrival check / phone width (390 px) — FAIL, reproducing the witnessed sigil finding
At 390 px the wordmark's name is display none, 0×0 — but the Θ sigil
beside it renders at **11×13 px at x=58**, inline-block, next to the nav
button (x=12, width 36) (DOM/FRAME). The sigil does not join the
wordmark's hiding: at phone width the lockup's name vanishes and the
sigil stands alone where the title was.

---

## Instrument defects found by calibration — fixed in the instrument, not in the expectations

Calibration caught four defects in the instrument itself; each was fixed
and the affected runs re-taken:

1. **Beat-start detection.** The play index already reads 0 during the
   lead-in, before any beat is applied; keying beat starts to index
   changes misdated the first beat and harvested its narration before it
   existed. Beats are now keyed by identity (session, stage, label) and a
   beat counts as applied when the tour's ledger position reaches it.
2. **The anchor law.** The first scope pass judged anchors by beat
   introduction and reported them as arriving from the future. Anchors
   are the map's furniture, governed by canon time; the check now judges
   each record by its own class's law. (The A-CONV and floor findings
   above survived this correction; the phantom anchor findings did not.)
3. **Settled frames.** A beat's first poll sample is mid-animation —
   nodes are still fading in. Scope and own-introduction readings now use
   the beat's last poll sample before the next beat (its settled frame);
   the first sample is kept separately as the arrival reading.
4. **Focus-walk contamination.** The keyboard-focus attempt takes ~4 s of
   wall time; at grains 2/3, whose first beat applies immediately, it
   inflated the opening measurement (4,873 ms / 5,081 ms against a model
   span of 0). The attempt is now made only in the grain-1 run, whose
   11.9 s lead-in absorbs it; the other runs carry the note on their
   evidence. Re-taken openings: 602 ms (grain 2), 1,092 ms (grain 3).

## Limits of this report — printed on its face

- **Tours are sampled, not complete.** The grain-1 run sampled the first
  10 of 26 presented beats; grains 0/2/3 sampled 4 each. Full-tour
  durations at grains 0–2 are model projections over measured per-beat
  behaviour (the model's dwell+span arithmetic agreed with measurement to
  within the per-beat settle overhead on every fully-measured beat); the
  grain-3 full tour — 1,798,585 ms, ~30 minutes of wall time — was not run
  end-to-end in this calibration. Its projection is labelled a projection
  wherever it appears.
- **The Office blink was not reproduced** because its habitat (Session
  4's progression axis) lies beyond the sampled window; see the target
  table. The rest-state protocol that did run found the stations exact
  except for A-CONV.
- **The last beat of every sampled tour is truncated** by the
  instrument's own stop; its measured duration and settled frame are not
  page readings (grain-1 beat 9 and grain-0 beat 3 carry this; grain-0
  beat 3's "L0 missing" reading is an artifact of the truncation and is
  not reported as a finding).
- **Frame readings are the drawn frame** — nodes the page paints above
  its own 0.05 alpha threshold. A node the page holds below that
  threshold is, in this denomination, not in the frame, whether or not
  the page's state sets contain it.
- `prefers-reduced-motion` is false in this Chromium; no reading here
  speaks for the reduced-motion configuration.

## Spec requirements that proved unimplementable as written

None outright. Two qualifications, both recorded above rather than
silently worked around: (1) the timed protocol's full depth-3 tour is
~30 minutes by the specimen's own pacing; the calibration ran it as a
sampled partial with the full duration carried as a denominated model
projection, as the tasking allowed. (2) The calibration target list
includes the council's Office blink, whose habitat the spec's
station protocol does not drive; the instrument reports it as not
reproduced with the reason on its face, rather than extending the
protocol beyond the spec on its own authority.

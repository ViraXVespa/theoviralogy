# Gate final re-read — HEAD b282b19 (the frame-tax strike)

The closing verification's last work, bound to the struck HEAD
b282b19 (branch session7-step2-generator, over 211d0c0: rest frames
skip the canvas paint when the picture cannot have changed — all
bookkeeping running exactly as before, the gate conservative, a 2 s
backstop repainting in full — and Play first snaps to a still
stage). Scope, as commissioned: the dedicated openings at all four
grains under quiet conditions (limit 1,000 ms, unmoved), the
supplementary probe beside them, 211d0c0's quiet readings carried
for comparison, and a spot-confirm of the strike's conservatism
from the rendered state. Evidence in `runs/b282b19/`. The clone was
verified clean at b282b19 before and after; nothing in it was
edited; the server was verified serving the clone's own bytes
(index.html and ledger.json byte-identical to disk).

## The load record

The watcher polled /proc/loadavg from 13:35:06Z and took the set on
a durable quiet: three consecutive readings 30 s apart with the
1-minute load under 3.0 and the 5-minute under 4.5, reached at
13:45:08Z (final reading 0.94 / 3.60 / 4.99). The set ran
13:45–13:55Z; each grain's drives were additionally gated on a
1-minute load under 3.0, the gated reading recorded per grain in
the evidence (all gate waits 0 except the probe's grain 0, 330 s).
The weather after the set is printed where it belongs: the 1-minute
average rose sharply by the end of grain 3's dedicated drive (gate
1.05 ahead of it, 5.53 after it — the rise's onset inside the
drive's own ~1 s window is not resolvable from a 1-minute average)
and through the spot drive (1-minute 3.05 at its start, 6.46 at its
end). The openings set itself was read inside the quiet.

## 1. The openings — N-1 struck at grains 0, 1, 2; standing at grain 3 on the dedicated denomination

Two instruments, as in every run of this closing: the tour phases'
own `measure_opening` drive (one per grain) and the supplementary
probe (five drives per grain, 20 ms poll, same denomination).

| Grain | Gate load (dedicated) | **Dedicated** | 211d0c0 dedicated | Gate load (probe) | **Probe median (range, n=5)** | 211d0c0 probe median | Verdict |
|---|---|---|---|---|---|---|---|
| 0 — Glance | 0.95 | **364 ms** | 513 | 1.97 | **383 ms (280–588)** | 524 | PASS |
| 1 — Families | 0.96 | **675 ms** | 706 | 1.17 | **424 ms (399–572)** | 503 | PASS |
| 2 — Web | 0.96 | **833 ms** | 1,189 | 0.65 | **607 ms (486–794)** | 995 | PASS |
| 3 — Record | 1.05 | **1,041 ms — over** | 992 | 0.79 | **905 ms (523–1,016)** | 918 | dedicated over; median under |

- **The strike's target grain is cured.** Grain 2 — the Web, the
  grain whose 1,189 ms dedicated reading on 211d0c0 returned N-1 to
  the builder — reads **833 ms dedicated and 607 ms median** on
  clean quiet evidence, all five probe drives under the limit
  (486–794). Grains 0 and 1 read under on both instruments, faster
  than their 211d0c0 readings.
- **Grain 3 straddles its limit from the other side.** The
  dedicated drive reads **1,041 ms at a gate load of 1.05** — over
  the limit by 41 ms. The probe's median reads 905 ms, under, with
  a range of 523–1,016 ms and one of five drives over (1,016). On
  211d0c0 the positions were exactly exchanged: the Web's dedicated
  over (1,189) with its median under (995), the Record's dedicated
  under (992). Here the Web is cured and the Record straddles.
  **N-1 therefore stands NOT STRUCK at grain 3 alone** — narrowed
  across the closing from all four grains on the contended a9260e1
  run, to grain 2 on 211d0c0, to a 41 ms dedicated overage at
  grain 3 here, with the straddling distribution printed whole
  beside it for the Office's weighing, as grain 2's was.
- **No element is late, again:** in all twenty probe drives the
  complete beat's four elements land in the same 20 ms poll step
  (spread 0 ms), and in the spot-confirm's own Play drive (§2).
  The opening's cost remains uniform, never compositional.
- **The long-task trains persist as texture** (count, summed ms
  per probe drive): grain 0 — (4, 308) (4, 295) (4, 359) (1, 72)
  (1, 93); grain 1 — (5, 444) (4, 433) (4, 418) (5, 431) (7, 553);
  grain 2 — (6, 712) (6, 836) (8, 672) (5, 413) (4, 670); grain 3 —
  (8, 636) (9, 890) (11, 851) (11, 1,109) (7, 783). At grain 2 the
  trains no longer carry the opening over the limit on any drive;
  at grain 3 the heaviest train (1,109 ms summed) rides the one
  over-limit probe drive. The builder's A/B claim for the strike
  was about rest frames, and §2 confirms it there; the opening's
  own trains are the tour's arrival machinery, denominated as
  before, and they are what grain 3's distribution is made of.

## 2. The spot-confirm — the skip is paint-only, and the backstop fires

One drive, three readings, from the rendered state
(`spot-b282b19.json`, `spot-b282b19-flyout-repoll.json`,
`spot-flyout-before.png`, `spot-flyout-after.png`):

- **At rest, frames run and paints do not.** After a 4.5 s settle,
  over a 5.1 s analysis window the page's own paint record
  (`lastPaintT`, read as data) shows exactly **4 paints, at page
  times 4,984.5 / 7,001.3 / 9,001.5 / 11,064.6 ms — spacings of
  2,017 / 2,000 / 2,063 ms, the 2 s backstop cadence** — while an
  rAF counter advanced **194 frames** in the same window. The loop
  runs at full rate; the canvas is repainted only on the backstop.
  The skip is real, and it is bounded exactly as built.
- **A furniture change repaints in full, promptly.** Opening the
  depth flyout at rest (#btnDepth): the flag string changed (the
  depth-engaged mark set), the flyout opened (hidden true→false),
  and the screenshot pair shows the canvas repainted in full — the
  before frame is the five-anchor rest picture; the after frame is
  the complete depth-1 Families picture (every family open, labels
  throughout) with the flyout standing over it. The post-interaction
  picture was painted, never stranded on the stale rest canvas.
  The latency's denomination is stated plainly: the first drive's
  1.5 s observation window was consumed by the click dispatch
  itself (measured at 1,647 ms wall on the re-poll) and recorded
  no timestamp — a defect of that drive's window, preserved in its
  evidence. The re-poll, polling the paint record with its clock,
  observed a paint carrying the post-click flag state **128 ms
  after the click call returned**, the loop running throughout
  (16 rAF frames across the dispatch); the 2 s backstop was
  independently due ~99 ms before that same paint, so the two
  triggers coincide on this drive and are not separated — what is
  established is the outcome both were built to guarantee: the new
  picture on the canvas, promptly and in full.
- **Play still lands the complete beat in one poll step.** The
  spot drive's own grain-2 Play: story shown, story text, caption,
  and stop all first present at **633 ms, spread 0 ms** — the
  snap-to-still and the paint gate between them cost the first
  beat nothing compositional; it arrives whole, as in every prior
  run.

## 3. Dispositions

- **N-1 on b282b19:** struck at grains 0, 1, and 2 on clean quiet
  evidence — grain 2, the defect's last face, cured on both
  instruments with all five probe drives under. **Standing at
  grain 3 alone**, on the dedicated denomination (1,041 ms at gate
  load 1.05), the probe median (905 ms) and the straddling
  distribution (523–1,016, one of five over) printed beside it.
  The closing's remaining question is one grain at its boundary,
  exchanged for the one the strike was aimed at.
- **The strike's mechanism, verified independently of the
  builder's A/B:** at rest the page paints on the 2 s backstop
  cadence only (4 paints against 194 frames); a furniture change
  repaints the full new picture promptly; Play's first beat lands
  complete in one poll step. The skip is paint-only, as built.
- Carried, as before and outside this set's scope: the Session 4
  progression axis (not entered), F-A (not re-run). This report is
  the gate's final re-read; the closing's completion and the
  publish rest on the Office's weighing of grain 3.

# Gate quiet re-read — HEAD a9260e1, the openings only: CARRIED READINGS

Filed under the Holy Office's call (the a9260e1 whole run's openings
verdict was confounded by load averages of 13.9–20.0 on a 1.5-CPU
machine; N-1 was to be judged on a re-read under quiet conditions —
dedicated openings only, all four grains, limit 1,000 ms unmoved).
This file is a9260e1's record from that re-read. The closing
verification itself was re-bound by the Office to the re-priced HEAD
211d0c0 before a full quiet set could be completed against a9260e1;
what was read under quiet against a9260e1 stands here as that HEAD's
carried readings, with its weather printed. Evidence:
`runs/a9260e1/openings-quiet-attempt1-dedicated.json` and
`runs/a9260e1/openings-quiet-attempt1-probe.json` (this gate's scratch
copies, filed beside the whole run's evidence).

## The attempt and its weather

The watcher polled from 11:34 UTC under load 14–20. A shallow lull
triggered the set at 11:55 UTC (three consecutive 1-minute readings
under 3.0: 2.28 / 1.20 / 2.22 — with the 5-minute averages still
8.03 / 6.67 / 5.91, a dip, not a durable quiet). The set started
quiet (server up at load 2.13; grain 0's dedicated drive at 1-minute
load 1.80) and contention returned during it: the dedicated drives
at grains 1–3 ran at 1-minute loads 6.73 / 8.80 / 10.48, and the
supplementary probe ran at 12.7–17.4. A second, stricter watcher
(durable-quiet trigger, per-grain gates) was armed and never
triggered before the binding change superseded the HEAD; it took
no readings.

## Carried readings for a9260e1

Dedicated (the tour phases' own `measure_opening` drive):

| Grain | Reading | 1-min load ahead of the drive | Denomination |
|---|---|---|---|
| 0 | **697 ms — under the limit** | 1.80 | QUIET — a clean reading |
| 1 | 1,805 ms | 6.73 | read under renewed contention |
| 2 | 1,203 ms | 8.80 | read under renewed contention |
| 3 | 3,015 ms | 10.48 | read under renewed contention |

Supplementary probe (five drives per grain, 20 ms poll), run after
the dedicated set at the loads printed in its evidence: medians
826 (603–1,196) / 982 (807–2,469) / 1,104 (690–1,605) / 2,208
(1,399–3,312) ms at grains 0–3. In all twenty drives the complete
beat's four elements landed in the same poll step (spread 0 ms) —
no element late, as in every prior run. These medians are carried
as readings under contention (12.7–17.4), not as quiet evidence.

## What stands for a9260e1

- Grain 0's opening stands read under demonstrably quiet conditions:
  **697 ms, under the limit** — the strike's shallow-grain cure holds
  on this HEAD on clean evidence.
- Grains 1–3 of a9260e1 were never read under full quiet: the
  re-read was overtaken by the re-priced HEAD (211d0c0), to which
  the Office bound the closing verification. N-1's disposition is
  therefore stated on 211d0c0 (gate-211d0c0-closing.md); for
  a9260e1 the whole run's verdict (NOT STRUCK, load 13.9–20.0
  printed on its face) stands unamended, qualified by the one clean
  reading above.
- The clone was verified clean at a9260e1 before and after the set;
  nothing was edited.

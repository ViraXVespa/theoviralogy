# Gate openings re-read — HEAD 658d241 (the grain-3 limit-cycle strike)

The closing's last gate act, bound to the struck HEAD 658d241
(branch session7-step2-generator, over b282b19: the transit
relaxation pass stands down when no lit node is traveling, the lerp
finishes the last fraction of a pixel alone, the arrival pass's full
grade untouched). Scope, as commissioned: the dedicated openings at
all four grains under the quiet protocol (limit 1,000 ms, unmoved),
the supplementary probe beside them, both carried HEADs' readings
for comparison, and a spot-confirm of the strike's mechanism from
the rendered state at grain 3 rest. Evidence in `runs/658d241/`.
The clone was verified clean at 658d241 before and after; nothing
in it was edited; the server was verified serving the clone's own
bytes (index.html byte-identical to disk at each set's start).

## The load record — two sets, the first denominated weather

The re-read took two sets, and the report carries both.

**Set 1 (weather).** The first launch (14:39:39Z) was killed ~14:44Z
by an environment event that wiped /tmp and the serving process;
ten quiet readings survive in its evidence, the server was
restarted from the workspace, and the runner was moved into the
workspace and made resumable (the interruption is recorded in the
evidence, not smoothed over). The resumed watch reached the ruled
durable quiet at 14:54:40Z (1.46/4.40, 1.07/4.02, 0.90/3.70), and
the set ran 14:55–15:10Z with each grain gated on the 1-minute load
alone, as commissioned. But an onset was already arriving as the
quiet broke: grain 0's gate waited 320 s against repeated l1
spikes, and the 5-minute load stood at **5.66 / 5.38 / 5.22 / 5.00
across the four dedicated gates**, decaying only slowly; the probe's
grain 3 gate waited 300 s at l5 6.45. No prior closing set ran a
dedicated drive above l5 3.97. The readings show the burst, not the
page: dedicated **499 / 1,074 / 2,720 / 2,232**, probe medians
514 / 880 / 997 / 1,426 — grain 2's dedicated reading two and a
half times its own probe median taken minutes later at l5 3.65.
**Set 1 is denominated a weather set: printed whole in its
evidence files (`*-set1-weather.json`), never a verdict** — the
same treatment this closing gave the contended a9260e1 run. Its
spot-confirm (§2) is of a different kind and stands as taken.

**Set 2 (the verdict set).** The re-take held every grain's gate to
the durable-quiet pair itself (l1 < 3.0 **and** l5 < 4.5) — the
amendment is recorded in the runner — and watched from 15:11:49Z
through a long busy afternoon (l1 peaks of 15.28) until durable
quiet returned at 15:44:20Z (2.67/4.40, 2.01/4.07, 2.75/4.08). The
set ran 15:44–15:48Z; every gate in it satisfies the pair:
dedicated gates (2.99, 3.99), (2.99, 3.97), (2.83, 3.92),
(2.55, 3.83); probe gates l5 3.68–3.86; the spot's gate (2.95,
3.62). One reading is printed for completeness: grain 3's
load-after is l1 3.06, a hair over the line *after* a drive that
read 222 ms at a gate of 2.55 — no weighing turns on it.

## 1. The openings — N-1 STRUCK at all four grains

Two instruments, as in every run of this closing: the tour phases'
own `measure_opening` drive (one per grain) and the supplementary
probe (five drives per grain, 20 ms poll, same denomination).
Set 2's readings, beside both carried HEADs:

| Grain | Gate load (dedicated) | **Dedicated** | Probe median (range, n=5) | b282b19 dedicated / probe | 211d0c0 dedicated / probe | Verdict |
|---|---|---|---|---|---|---|
| 0 — Glance | 2.99 / 3.99 | **115 ms** | **61 ms (59–84)** | 364 / 383 | 513 / 524 | PASS |
| 1 — Families | 2.99 / 3.97 | **96 ms** | **101 ms (89–123)** | 675 / 424 | 706 / 503 | PASS |
| 2 — Web | 2.83 / 3.92 | **202 ms** | **175 ms (112–230)** | 833 / 607 | 1,189 / 995 | PASS |
| 3 — Record | 2.55 / 3.83 | **222 ms** | **201 ms (98–276)** | 1,041 / 905 | 992 / 918 | PASS |

- **Every grain reads under on both instruments, with room.**
  The worst reading in the set is grain 3's dedicated 222 ms —
  22% of the limit. All twenty probe drives are under the limit;
  the widest probe range (grain 3, 98–276) never approaches it.
  Against b282b19, the strike's target grain improves 1,041 → 222
  dedicated and 905 → 201 median; grains 0–2, already struck
  there, read faster still (the frame tax's removal and the
  stand-down together leave the opening as the handler's own
  ~100–200 ms, the size the builder's decomposition measured).
- **No element is late, again:** in all twenty probe drives the
  complete beat's four elements land in the same 20 ms poll step
  (spread 0 ms). The opening's cost remains uniform, never
  compositional.
- **The long-task trains are gone at the shallow grains and
  vestigial at the deep ones** (count, summed ms per probe drive):
  grain 0 — none in any drive; grain 1 — none in any drive;
  grain 2 — one drive with (1, 74), the rest none; grain 3 —
  (2, 127) (2, 143) none (1, 59) none. Against set 1's weather
  trains (up to 6 tasks summing 1,344 ms at grain 3) and every
  prior HEAD's, the opening's texture on this HEAD under quiet is
  a short handler and silence.
- The builder's driven evidence is confirmed, not inherited:
  their rig's dedicated-style medians (~706 ms at grain 3, tour3's
  dedicated 297 ms, both under their loaded conditions) sit above
  this set's quiet readings in the direction load explains, and
  the mechanism they named is the one §2 watches die.

## 2. The spot-confirm — the limit cycle is dead in the gate's own observation

At grain 3 rest, after the frame settled and a 4.5 s allowance,
a ~5 s window sampled every 250 ms read the page's own state:
the per-node stillness counters (`_stillMs`, the accumulation the
cycle pinned at zero), the maximum displacement of any lit node
from its target, the paint record (`lastPaintT`), and an rAF
counter. Taken twice — in set 1 under the burst and in set 2 under
quiet — with the same result both times (set 2's figures here;
set 1's in `spot-658d241-set1.json`):

- **Stillness accumulates.** The least-still lit node's counter
  grows monotonically at every one of the 21 samples, 5,793 →
  10,877 ms — ≈1 ms of stillness per 1 ms of wall time across the
  whole window (Δ5,083 ms over 5,085 ms of page time). Under the
  cycle this counter could not rise: the tremble reset it every
  frame, which was the defect's signature. It rises here even in
  set 1's burst (5,627 → 10,133), where CPU weather could slow
  the accumulation but could not manufacture it.
- **Nothing trembles.** The maximum displacement of any of the
  76 lit nodes from its target reads **0.00 px at all 21
  samples** — every node sits exactly on its solved position for
  five seconds. The grazing node that fed the cycle is at rest.
- **Paints keep only the backstop cadence.** `lastPaintT` changes
  three times in the window — 8,468 → 10,485 → 12,502 → 14,518,
  spacings of 2,017 / 2,017 / 2,016 ms, the 2 s backstop — while
  the rAF counter advances 305 frames. Zero relax-driven paints
  between backstops: the frame train that every real drive's
  click once queued behind does not run.

The strike's mechanism is verified from the rendered state, in
the gate's own observation, independent of the builder's A/B:
the transit pass stands down at rest, the lerp's last fraction
settles, stillness accumulates as it does at every shallower stop.

## 3. Dispositions

- **N-1 on 658d241: STRUCK at all four grains** on clean quiet
  evidence — dedicated 115 / 96 / 202 / 222 ms against the
  1,000 ms limit, probe medians 61 / 101 / 175 / 201 with every
  probe drive under, spread 0 throughout. The defect's arc
  across the closing closes: all four grains on the contended
  a9260e1 run → grain 2 on 211d0c0 → grain 3 on b282b19 → no
  grain on 658d241, each narrowing bought by a named mechanism
  (the transit budget, the frame tax, the limit cycle) and the
  last verified at rest as well as at the click.
- **Set 1 stands in evidence as a weather set** (`*-set1-weather`
  files), its readings printed and denominated, its spot-confirm
  standing as taken. Nothing in it is buried and nothing in it
  verdicts.
- Carried, as before and outside this set's scope: the Session 4
  progression axis (not entered), F-A (not re-run). **This report
  is the gate's last act of the closing.** On this pass the
  witness redo (walk, screening, cold read) commissions on this
  HEAD and the publish follows the redo — both on the Office's
  hand, as the gate's sequence ends here.

# Cold Screening — Depth 3 (The Record), HEAD a3503b6

**Screener:** cold, isolated; no history with the work, no stake in it.
**Page screened:** `http://127.0.0.1:8907/graph/` served from the clone at a3503b6 (the struck build; republication held under gate G-9).
**Sitting:** complete. Depth set to 3 with the page's own depth control (readout confirmed: "Depth 3 · The Record"), the real Play button pressed, and the tour sat through from beat 0 to beat 265 — all 266 beats, no scripting shortcut used to advance anything. Playback ran 841 s (14.0 min) against a 20-minute cap; the tour finished on its own and handed the map back.
**Machine caveat, stated once and applied throughout:** headless Chromium on a shared-CPU VM with software rendering. Everything on this box runs slow — the page took ~4 s to load and the tour as a whole ran ≈1.33× its priced dwell (~632 s of priced dwell vs 841 s experienced). Where a finding depends on absolute seconds I give both the experienced number and the number with that uniform tax divided out. The tax did **not** grow with density: mean dwell was 3.08 s over beats 0–39 and 2.57 s over the last 40 beats.

## Verdict for depth 3: **PROJECTION** — with a film's first movement

The first ~55% of this tour is a real playback: scoped, composed, narrated. The final movement is not. From beat ~145 to beat 265 the frame never once leaves the full-record wide shot while 120 beats tick past underneath it. The claim under screening says the frame "does not simply stand wide showing the whole record at once while the beats tick past." For the last 45% of the tour, that is exactly, continuously, what it does. A claim made about the whole tour fails on the whole tour's last movement.

## The scope question, answered directly

**Does the frame still vary by beat at this depth, or does it lock wide?** It locks wide — later than the previous build's reported onset (~beat 83), and by a softer path, but it locks, and once locked it never releases.

**Mechanism or composition?** Composition. The mechanism is alive: it can and does re-scope when a beat calls for it (beat 65 is a tight delve into the Canon Law cluster, one cluster filling the frame; beat 66 is a zoomed pan at well above fit-all scale). Nothing seizes. What happens instead is that the wide shot is this depth's resting state, delves are excursions from it, and the excursions thin out and then stop. The beats themselves, past the halfway mark, stop asking the camera to move — every one of them is played against the whole map.

The numbers (162 frames sampled every ~5 s; "wide" = ink coverage ≥ 0.095, against the pre-play fit-all frame's 0.1089):

| Stretch | Sampled frames | Wide frames | Near-static consecutive pairs |
|---|---|---|---|
| Beats 0–64 | 41 | 3 (7%) | 3 |
| Beats 65–132 | 48 | 35 (73%) | 12 |
| Beats 133–199 | 37 | 32 (86%) | 25 |
| Beats 200–265 | 36 | **36 (100%)** | 25 |

- **Beats 0–~64: genuinely composed.** Beat 6's frame holds only the Greater Canon ring in a field of empty space; coverage averages 0.049, less than half the wide value. The camera is on the moment.
- **Beats 65–144: excursions from a wide home.** The delve at beat 65 and the zoom at beat 66 prove the view still travels; sub-wide samples recur at beats 66–144. But the home position is already the full record, and the tour keeps returning to it.
- **Beat 145 onward: the lock.** 66 consecutive sampled frames — every frame from beat 145 to the end — are the full-record composition, the longest unbroken wide run of the sitting, and it runs to the credits. Mean coverage over beats 200–265 is 0.107, statistically the pre-play fit-all frame (0.1089). In the last two stretches most consecutive samples are near-identical (frame difference < 1.5 on a 0–255 scale): beats advance, the story card changes, the map does not.
- **The end state is the tell.** The final frames are pixel-identical to each other (difference 0.0) and match the pre-play frame's coverage to four decimal places (0.1089). The tour ends on exactly the static map it started from. Beat 221's frame and beat 81's frame are the same picture as beat 151's and beat 265's: everything, everywhere, at fit-all scale, with no visible emphasis singling out the beat's subject. In beat 221's frame nothing in the picture tells a visitor the beat concerns "the Mystics reviews the council"; only the caption does. That is a projected record with narration, not a composed frame.

Comparison with the previous build, as instructed: the disease is **not cured; it is postponed and diluted**. The old build reportedly stood wide from ~beat 83 (a third in). This build composes honestly for the first quarter, fights a rearguard action of delves and zooms until ~beat 144, and then surrenders the final 45% entirely. If depth 3's definition — "everything, at full record" — makes the wide frame inevitable once the record is complete, then the honest conclusion is the second horn of the question put to me: this **is** what the Record is, and the playback claim should not be made for it in the form screened. The frame cannot be "composed on each beat's subject" at a depth whose subject, for 120 consecutive beats, is everything.

## The other claims

- **Selection, order, nothing invented:** every beat index 0–265 was observed in sequence; none skipped, none out of order. As far as a viewer can judge, the edit's selection and ordering claims hold.
- **Opening latency:** Play pressed at t=17.5 s of the session; first beat applied (story card up, first text on screen) at **1.78 s** after the click. The claim is "within about a second." As measured, **not met** — though there is no dead opening either: no multi-second blank, no frozen first frame; the film is visibly alive inside two seconds on a machine that needed ~4 s merely to load the page. A miss, honestly recorded, of the smallest size that still counts as a miss.
- **Dwell ceiling, 7.7 s:** six beats were *experienced* over the ceiling — beats 5 (8.9 s), 50 (7.8), 68 (7.8), 76 (8.2), 92 (9.1), 147 (10.0). Divided by the tour's uniform machine tax (×1.33), the worst of them prices to ≈7.5 s: the overages track the slowdown that inflated every beat on this box rather than any editorial overrun. In the page's own terms the ceiling holds; on this machine a visitor nonetheless sits through six beats longer than the ceiling promises.
- **Dwell floor, 2.2 s for story beats:** not decidable at my instrument's resolution, and I decline to fake a verdict. My poll cadence (~1.6–2.4 s per cycle) cannot resolve individual dwells near 2.2 s; the 72 sub-2.2 s observed intervals are consistent with sampling phase. One bound does hold: all 266 beats were individually observed — none flashed past between polls — so no story beat dwelled at a fraction-of-a-second rate. No gross violation witnessed; the floor is neither confirmed nor convicted.
- **Narration:** the one unqualified pass. The story card was visible and non-empty in every polled state of the sitting; 191 distinct story texts carried the tour; where a text spans several beats (e.g. beats 236–240) it is a held narration, not a stalled one. The final movement is fully narrated to the last beat — "The complete canon: everything the councils have settled, as it stands now." — and only then does the card withdraw and hand the map back, which is what a finished film should do. The telling never fails this tour. The picture does.

## Evidence

- `log.json` — every beat/story state change with timestamps (266 changes), the depth-set confirmation, the 1.78 s opening latency, the tour-finished state.
- `frame_stats.json` — per-frame ink coverage and frame-to-frame difference for 162 sampled frames plus the pre-play baseline.
- `frames/` — the screenshots themselves, named by elapsed time and beat (`f000_preplay_depth3.png` is the fit-all baseline; `f041`/`f042` are the beat-65 delve and beat-66 zoom; `f159`/`f999_final.png` are the end state).
- `sitting.py`, `dwell.py`, `analyze.py` — the instruments, for whoever wants to re-run them.

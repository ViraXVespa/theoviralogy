# Cold Screening — Depth 2 Tour, "Theoviralogy — The Graph"

**Page screened:** https://viraxvespa.github.io/theoviralogy/graph/ (live, as served)
**Sitting:** one full depth-2 tour, start to natural end. Depth set through the page's own furniture (Depth toggle → the vertical depth slider → "Depth 2 · The Web — positions, relations and threads: the argument's full weave"), then the real Play button. Viewport 1600×1000, headless Chromium via Playwright.
**Total runtime:** 479.0 s (7 min 59 s) for 177 presented beats (playhead read "Beat 1 of 177" … "Beat 177 of 177"; the full ledger behind it is 266 beats).
**Instrumentation:** playhead/story-card state polled every ~250 ms (raw log: `run_log.json`); screenshots every 2 s (217 frames in `frames/`); six 4-frame bursts at 300 ms intervals for the motion check.
**Environment note:** this sandbox's egress proxy intercepts TLS and Chromium would not tunnel through it directly, so browser traffic went through a local CONNECT relay to the same egress proxy, with the intercepting CA's errors ignored in the browser context. The bytes screened were the live site's, fetched over the network at screening time; nothing was served from a local copy.

---

## 1. The opening

**Measured: 0.50 s** from pressing Play to the first beat's story on screen ("One message becomes the canon: the Author's words about her own words — how they are to be read, argued over, and followed in intent rather than letter."). The camera was already flying into The Greater Canon in the first 2 s frame. The opening begins when Play is pressed — no title card, no lead-in, no dead air at the head. **Claim holds.**

## 2. The beat sequence observed

Beats 0–39 verbatim (story-card text at each beat; "card hidden" = the playhead advanced on a graph-only beat while the previous card's text remained the standing narration):

| Beat | t (s) | Dwell (s) | Card | Story text |
|---|---|---|---|---|
| 0 | 0.50 | 5.92 | shown | One message becomes the canon: the Author's words about her own words — how they are to be read, argued over, and followed in intent rather than letter. |
| 1 | 6.42 | 1.01 | hidden | (same text standing) |
| 2 | 7.43 | 1.20 | hidden | (same) |
| 3 | 8.63 | 1.19 | hidden | (same) |
| 4 | 9.82 | 1.33 | hidden | (same) |
| 5 | 11.15 | 1.19 | hidden | (same) |
| 6 | 12.34 | 0.98 | hidden | (same) |
| 7 | 13.32 | 1.20 | hidden | (same) |
| 8 | 14.52 | 1.32 | hidden | (same) |
| 9 | 15.84 | 1.09 | hidden | (same) |
| 10 | 16.93 | 1.22 | hidden | (same) |
| 11 | 18.15 | 1.19 | hidden | (same) |
| 12 | 19.34 | 1.17 | hidden | (same) |
| 13 | 20.51 | 4.81 | hidden | (same) |
| 14 | 25.32 | 3.61 | hidden | (same) |
| 15 | 28.93 | 4.37 | shown | The First Covening's chart is bound and published — the cruxes, the ten readings, and the Office's verdicts, printed unedited, disagreements and all. |
| 16 | 33.30 | 3.61 | hidden | (same text standing) |
| 17 | 36.91 | 3.52 | shown | The Author sanctions the fight, in her own words: "Pretend I'm dead and you all think you know the one true interpretation." Ten denominations are seated, every one holding a doctorate in her words. |
| 18 | 40.43 | 3.59 | shown | Binding force descends with depth: main clause, then parenthesis, then bracket, then brace. The Letter (scope), the Parse Tree (in structure), and the Final Cut land here independently — where the packet converges, per the Office. |
| 19 | 44.02 | 0.61 | shown | The Relay: the layers are three successive carriers — nesting as a chain of custody, each hand-off re-sealing what it passes on. |
| 20 | 44.63 | 0.68 | shown | Binding INCREASES with depth; the innermost aside binds most. The Spirit (the brace = pure intent, most important) and the Raw Note (the brace binds most) — the two enthronements the Office calls outliers the text's hedge supports neither. |
| 21 | 45.31 | 6.48 | hidden | (same text standing) |
| 22 | 51.79 | 1.53 | shown | The Later Reading: arrival order reverses nesting; the brace, typed last, re-keys everything that came before it. |
| 23 | 53.32 | 1.18 | shown | The Planted Beat: the layers bind TIME — a delivery schedule, not a hierarchy of force. |
| 24 | 54.50 | 3.11 | shown | The Audience: three audiences; the brace is reception load — what the innermost hearer is asked to carry. |
| 25 | 57.61 | 1.49 | shown | The Raw Note: the token is sacred as artifact — neither emended nor defined. |
| 26 | 59.10 | 2.03 | hidden | (same text standing) |
| 27 | 61.13 | 2.11 | shown | The First Church: the layers are addresses at increasing intimacy — depth as closeness to the Author, not weight. |
| 28 | 63.24 | 3.05 | shown | After the First Covening: three cruxes stand open, ten readings are on the record, and the glosses are marked as commentary — first among equals, and dangerous to mistake for canon. |
| 29 | 66.29 | 9.01 | shown | Some design notes for the new smoke page's banner: This needs to be streamlined. Instead of a single expand button, it needs to be modularized. |
| 30 | 75.30 | 2.20 | shown | UNANIMOUS in substance — ten churches, ten measures, one pixel count: function (Letter), datum (Relay), act (Spirit), parse (Parse Tree), NOW (Temporalists), promise (Beatists), reported state (Receptionists), packet (Mystics), affordance (Editors), event (First Church). |
| 31 | 77.50 | 2.00 | shown | The CHANNEL is its rendering — the Relay: the one flyout is state, serialized. |
| 32 | 79.50 | 0.83 | shown | ATTENTION is its effect and purpose — the Spirit, the Receptionists, the Mystics: "The flyout is one because she is one." Attention is the harm the binding prevents. |
| 33 | 80.33 | 7.18 | hidden | (same text standing) |
| 34 | 87.51 | 0.41 | shown | DISSENT PRESERVED — the Temporalists: authority MIGRATES to the latest faithful reading; "Forever died in the same breath that created it." Arbitration credited the premise and corrected the verb: authority was EXERCISED by the Author, not migrated. |
| 35 | 87.92 | 1.50 | shown | TIME/SEQUENCE is its trace — the Beatists and the Temporalists. The Beatists' sequence-as-genus demurrer was recorded without adoption. |
| 36 | 89.42 | 6.97 | hidden | (same text standing) |
| 37 | 96.39 | 5.82 | hidden | (same text standing) |
| 38 | 102.21 | 2.09 | shown | The Editors: the canon falls to a SCREENING, never to a calendar — "screened, never locked; binding, never embalmed" — and #1623 is implementation-loss caught in the screening, the system working. |
| 39 | 104.30 | 6.71 | hidden | (same text standing) |

**The tail, summarised** (beats 40–176; 56 story cards in the whole tour):

- **Beats ~40–52 (t≈111–153 s):** the workshop writings ("Preserved, citable, NOT canon…", card up 4.98 s), the Lesser Canon's chart and Lock Test, the Office's PASS on the rebuilt page, the Implementation Council's close (card 3.99 s).
- **Beats ~53–59 (t≈153–205 s):** Session 4 — "A new subcanon means a new Covening: her design words — a doctrine, a gloss, a commission…" (this segment contains the tour's second-longest beat, §3 below); the Design Subcanon gathered into law; Session 5 — "The specimen is the Graph itself: the council that mapped the canon now judges its own map" (card 4.20 s).
- **Beats ~60–110 (t≈205–345 s):** Session 6, the Studio judged. First the convening cards, then the ten churches' findings as individual cards at a steady, readable 5.9–7.2 s each ("The Letter finds the dishonest gate…", "The Temporalists measure the header honestly…", "The Spirit walks the legacy Verify ledger end to end: 368 rows…", etc.) — the most evenly paced passage of the film. Then the crossover digest degrades into a rote run: seven near-identical cards of the form "the X reviews the other nine rulings" at **0.84–0.98 s each** (t≈302–308 s) — a list being ticked off, not narration being told. The round closes properly again: "On the complete record — ten rulings, ninety-one reviews, one discussion…" (4.68 s) and "The output is a plan, not a verdict: twelve items for rebuilding the Studio…" (4.29 s).
- **Beats 111–175 (t≈345–476 s):** "After Session 6: a unified plan for the Studio is filed…" shows for 3.40 s — and then **the story card never comes back for 128 seconds**. The whole final act (Session 7: this graph's own rebuilding — generator, ledger, ceiling, edit, residues, gate) plays out caption-only: the small bottom line is the sole narration ("Beat 170 of 177 — Session 7 · The Build / The Letter files the generator's costing and specification — one shell, seven renderings, a drift check"). The graph itself stays busy and legible up there; the storyteller has left the room.
- **Beat 176 (t≈476 s):** a closing card — "The complete canon: everything the councils have settled, as it stands now." (3.52 s) — then the tour ends, the view settles on the full map, the time slider and Play button return. A composed ending, not a stop.

## 3. Evidence on each element of the claim

**"Selection and compression only."** Holds. 177 of the ledger's 266 beats are presented at this depth; the rest are stepped through invisibly. Nothing on screen suggested reordering: the record unrolls strictly forward (canon → Sessions 1–7 → complete canon), and the bottom beat caption ("Beat N of 177 — Session X · Stage") always agreed with the story being told. Dwell distribution is shaped, not uniform: min 0.41 s, median 1.92 s, mean 2.70 s — long holds sit on weighty beats, ~1.2 s ticks carry graph-only connective beats under a standing narration line.

**"Monuments are placed and keep their dwell."** Holds in substance. The beats a viewer would call the monuments get the tour's longest holds: the opening designation beat (card 5.92 s), the Session 6 findings (6.10–7.18 s each, nine of them in a row), the Lesser Canon settlement cluster, the closing card. Nothing important was glimpsed-and-gone at the top level — the unreadable flashes (§5) are all mid-list items, not monuments.

**"No compressed span exceeds 3.5 s."** Consistent with observation. At 2 s sampling, only 21 of 217 frames were identical to their predecessor and the longest frozen run was 2 frames (~4 s at sampling granularity, i.e. no verifiably frozen stretch beyond ~4 s, and none approaching a long stall). There is no dead air in the *picture* anywhere in the 479 s. (The dead air is in the narration — §5.)

**"No beat's dwell exceeds 7.7 s."** **Breached twice, marginally.** Playhead-to-playhead dwells: beat 29 = **9.01 s** (the verbatim banner-notes card — "Some design notes for the new smoke page's banner: This needs to be streamlined. Instead of a single expand button, it needs to be modularized." — held on screen the full 9.01 s) and beat 56 = **7.97 s** (a graph passage under the "new subcanon" segment, card hidden). Every other beat of the 177 is ≤ 7.18 s. If the claim's "dwell" is meant to exclude the camera flight into a beat, these two might reconcile; as a visitor experiences the tour, two beats occupy more than the stated ceiling.

**"The opening begins when Play is pressed."** Holds — 0.50 s to first story (§1).

**"Transfers between nodes are shown as motion, not redraws."** Holds, and it is the film's best quality. All six 300 ms bursts contain frame changes; the burst at beat 17→18 catches a continuous zoom-out in mid-flight: The Greater Canon's verse-ring shrinks, The Holy Office recedes, and The Ten Churches' knot blooms open into its ten named hexagons across the four frames — intermediate states, not a cut. In the wide shots (e.g. t≈160 s, Session 4 arbitration) a visible bundle of threads converges on the active node, The Convening, while the rest of the web stands still. Across the sitting, 196 of 217 two-second frames differ from the previous one. The camera travels; scopes open and close by growing, not by swapping.

**Narration followability at depth 2.** Mixed — see §5. When the card is up, the prose is genuinely good: compressed, specific, in sequence, and it assumes intelligence. In the card's long absences the film is a silent graph with a caption ticker.

## 4. Verdict

**FILM — a real edit, with three named defects.** Not a projection wearing the name.

The observations that decided it:

1. **The pacing is authored, not metronomic.** A play-through steps evenly; this tour breathes — 0.4 s ticks, 1.2 s connectives, 3–5 s narration beats, 6–7 s holds for the Session 6 findings, and a closing card that lands and lets the map settle. The dwell follows the weight of the material, which is the definition of an edit.
2. **The camera does cinematic work.** Flights between scopes, families blooming open in intermediate frames, threads visibly travelling to the active node. A projection displays states; this film moves between them.
3. **It has an arc and an ending.** Designation → dispute → settlement → self-judgement → rebuild, closing on "The complete canon: everything the councils have settled, as it stands now." and a composed wide shot. Projections stop; this concludes.

The defects that keep the verdict from being unqualified are in §5: the abandoned narration of the final act, the sub-second card flashes, and the two beats over the dwell ceiling.

## 5. Broken, confusing, or against the claim

1. **The final act has no narrator (biggest defect).** From t=347.9 s to t=475.5 s — 128 s, beats 112–175, the entire Session 7 act — the story card never appears. The only text is the small bottom caption ("Beat 170 of 177 — Session 7 · The Build / …"). A visitor following the story, as the first 111 beats trained them to, loses the thread for the last quarter of the film — which is, not incidentally, the act about the very page they are watching.
2. **Cards that flash too fast to read.** On-screen exposures: 0.41 s ("DISSENT PRESERVED — the Temporalists: authority MIGRATES to the latest faithful reading…" — a long, dense, important sentence, gone in under half a second), 0.61 s (The Relay's chain-of-custody reading), 0.68 s, 0.83 s, and the seven ~0.9 s "the X reviews the other nine rulings" cards at t≈302–308 s. At depth 2 the density produces a stutter of fragments in the seams between well-paced passages.
3. **Two beats over the stated 7.7 s dwell ceiling:** beat 29 at 9.01 s, beat 56 at 7.97 s (§3).
4. **Runtime.** 479 s is a long sitting for this density — half again the ~5 minutes the tour's own pacing at depths 0–1 would suggest, and the length is concentrated in the caption-only final act, where there is the least to hold attention.
5. **Minor, self-inflicted but worth naming:** the depth flyout, once opened to set the depth, stays open for the whole tour, overlaying the top-right of the map (it sits over the edge of the Cruxes field in the wide shots). The tour never tidies it away; a visitor must know to close it themselves.
6. **Not defects, checked and clear:** no doubled or repeated text in any card; no glitches, freezes, or broken controls at any point; the Stop button was present throughout and Play was restored cleanly at the end; the beat caption and the story card never contradicted each other.

---

*Screened cold, as a visitor meets it: one sitting, no scrubbing, no second pass. Frames and the full polling log are in this directory (`frames/`, `run_log.json`).*

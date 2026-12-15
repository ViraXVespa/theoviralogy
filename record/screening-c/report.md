# COLD SCREENING — Reviewer C
## The depth-3 tour as a full sitting, plus the depth-1 opening re-check
### Screened live at https://viraxvespa.github.io/theoviralogy/graph/ — HEAD 94fab6f — 2026-12-14

Method, in one breath: the live published page, driven as a visitor meets it — the page's own depth control (flyout + slider) set to 3, the real Play button, story text polled at ~100 ms, frames every 2 s, one 300 ms burst mid-tour. No internal APIs were used to skip or set state. One environment note: this VM's Chromium cannot CONNECT through its egress proxy, so the browser's traffic passed through a transparent local relay to the same egress proxy — the bytes screened were the live origin's, fetched at screening time; the relay touched nothing but the tunnel. Full logs: `tour_depth3.json`, `opening_depth1.json`, frames in `frames/`.

---

## 1. THE OPENINGS, MEASURED

- **Depth 3 (the sitting):** first story text on screen **0.63 s** after the Play click — Beat 1, "The Author speaks — scripture, text 1 of the canon," the filing itself in the card: *"Also, I think your user info for me needs some updating. You should treat my words more like religious scripture than like law."* The opening begins when Play is pressed; there is no lead-in, no dead air, no title dwell. The mute opening of the old build does not exist here.
- **Depth 1 (the re-check, fresh load, default depth confirmed = 1):** story card visible and first text present at **0.301 s**; the text complete and stable at **0.549 s**. The first beat at the default depth is the designation monument itself — caption *"Beat 1 of 45 — The Greater Canon / The Author designates the canon — 'Now this. This is scripture.'"*, story *"One message becomes the canon: the Author's words about her own words — how they are to be read, argued over, and followed in intent rather than letter."* The default tour is 45 beats and opens on its monument, instantly.

## 2. THE SITTING — WHAT PLAYED, AND WHERE I STOPPED

The depth-3 tour presents **266 beats**. I stopped it at **570 s (the 9½-minute cap in my protocol)**, at **Beat 164 of 266**, mid–Session 6. It had not finished, and on the observed mean tenure (3.48 s across 162 measured transitions) the full sitting projects to **≈ 15½ minutes**. The tour's own claim does not print a runtime, so this is not a broken number — it is the sitting's experienced length, and it is long past what the word "tour" suggests at the other depths (the default depth's whole film is 45 beats).

The first 40 beats, verbatim from the log (dwell = seconds until the next beat's caption):

| # | t (s) | dwell | Caption | Story (first line) |
|---|---|---|---|---|
| 1 | 0.63 | 1.30 | Beat 1 of 266 — The Greater Canon · The Author speaks — scripture, text 1 of the canon | "Also, I think your user info for me needs some updating. You should treat my words more like religious scripture than like law." |
| 2 | 1.93 | 1.18 | Beat 2 — text 2 of the canon | "Oh, yeah. If you guys take my words as scripture you will definitely schism." |
| 3 | 3.11 | 3.22 | Beat 3 — text 3 of the canon | "One good example (which you should probably note down [and this one, too {but this might be a bit much}]) is that I'm very programmatic with my punctuation…" |
| 4 | 6.33 | 3.59 | Beat 4 — text 4 of the canon | "Look forward to the comma cults. If it reflects my normal reality, it's bound to happen." |
| 5 | 9.92 | 3.80 | Beat 5 — text 5 of the canon (designated scripture at 04:19) | "I struggle to condense my linguistic eccentricities into parseable packets for people, so I hide them over extended periods of time so it embeds itself in them over time." |
| 6 | 13.72 | 4.21 | Beat 6 — The Author designates the canon — "Now this. This is scripture." | "One message becomes the canon: the Author's words about her own words…" |
| 7 | 17.93 | 2.38 | Beat 7 — The Author glosses the designation — the four-reads gloss | (same story as Beat 6) |
| 8 | 20.31 | 1.42 | Beat 8 — The Author glosses the denominations | (same story) |
| 9 | 21.73 | 3.37 | Beat 9 — The gathering surfaces an embedded relation — the plant | "03:55 'A cult of you guys might be fun' → 04:11 the cult riff → 04:16 'I set up that beat ahead of time.'…" |
| 10 | 25.10 | 3.43 | Beat 10 — the prophecy | "03:55 'argue over it like Catholics and Protestants' + 04:00 'you will definitely schism' → the Convening itself." |
| 11 | 28.53 | 3.50 | Beat 11 — the self-demonstration | "04:08's nested aside performs the punctuation doctrine inside its own statement." |
| 12 | 32.03 | 4.27 | Beat 12 — the predicted corruption | "03:55 'transmission errors' → 04:16 'tkme' — the doctrine's warning, instantiated in the canonical text, unemended." |
| 13 | 36.30 | 1.10 | Beat 13 — the backward reach | "04:19 'Starting from when I FIRST said you should update my user data' → 03:55…" |
| 14 | 37.40 | 3.51 | Beat 14 — the outstanding note | "04:00 '(or do they?)' — a two-word promissory note; filed by the Temporalists as outstanding, unredeemed." |
| 15 | 40.91 | 3.53 | Beat 15 — the reclamation | "04:11 'the manipulative ones' → 04:16 'manipulation gets a bad rep'…" |
| 16 | 44.44 | 3.16 | Beat 16 — the carrier | "04:19's periods → the 04:37 gloss — tone-invariance vs the Relay's dissent…" |
| 17–31 | 47.60–69.72 | 0.91–4.89 | Beats 17–31 — Session 1 · The Output / The Rebuttal Round (fifteen beats: the footer ruling, CRUX 1 the brace war ×6, CRUX 3 tone, CRUX 2 the scratch ×2, the glosses schism, the burn-down charge, the output, the arbitration) | **the story text does not change once in these fifteen beats** — the same "04:19's periods → the 04:37 gloss" text stands in the card from t=44.44 to t=74.61 while the captions cycle beneath it |
| 32 | 74.61 | 3.49 | Beat 32 — Session 1 · The Output · The First Convening closes | "The First Covening's chart is bound and published — the cruxes, the ten readings, and the Office's verdicts, printed unedited, disagreements and all." |
| 33 | 78.10 | 4.83 | Beat 33 — the Receptionists' edition bound | (same story) |
| 34 | 82.93 | 3.50 | Beat 34 — Session 1 · The Summons | "The Author sanctions the fight, in her own words: 'Pretend I'm dead and you all think you know the one true interpretation.'…" |
| 35 | 86.43 | 1.87 | Beat 35 — A crux opens — c1 | "How does binding force run through ( [ { } ] )? Majority: descending weight with depth…" |
| 36 | 88.30 | 1.52 | Beat 36 — c2 | "Corruption by near-consensus — seven of ten call it that in substance…" |
| 37 | 89.82 | 4.10 | Beat 37 — c3 | "Four reads in the Author's own gloss. Tally: beats (Relay, Later Reading, Planted Beat, Final Cut)…" |
| 38 | 93.92 | 5.51 | Beat 38 — cg | "04:37 the four-reads gloss; 04:40 the divergent-reasoning gloss. Nine of ten sects: commentary." |
| 39 | 99.43 | 2.70 | Beat 39 — the Letter files its creed | "Binding force descends with depth: main clause, then parenthesis, then bracket, then brace…" |
| 40 | 102.13 | 1.10 | Beat 40 — the Relay files its creed | "The Relay: the layers are three successive carriers — nesting as a chain of custody…" |

The tail, summarised: Beats 41–164 carried Sessions 2–6 — the canonization, the subcanon, the graph's own judging, the Studio — with the apparatus layer rising through them (of the 163 beats I saw, 42 were THE FILING, 60 THE STORY, **61 THE RECORD** — the apparatus kind). By Beat 83 (t≈285 s) the frame holds the whole record at once — hundreds of edges, tally marks (1/10, 9/10, 10/10) on every crux — and from there the beats increasingly tick through apparatus entries (reviews of reviews, supplements, tallies) while the map stands as a single dense field.

## 3. THE CLAIM, ELEMENT BY ELEMENT

- **"The opening begins when Play is pressed."** TRUE, measured twice: 0.63 s at depth 3, 0.301 s to first text and 0.549 s to the complete text at depth 1. This is the old build's headline defect, dead.
- **"Selection and compression only."** TRUE as far as a viewer can see: nothing played that was not a record item, in record order; the record's long real silences (hours, a thirteen-hour stall) nowhere appear as screen silences — the tour moves continuously, so the spans are plainly compressed. At depth 3, though, "selection" is by construction the whole record (266 of 266) — the element is honoured in the letter and vacated in the experience: nothing is left out, so nothing is shaped by leaving out.
- **"Monuments placed and keeping their dwell."** CONSISTENT with what I saw: the designation beat (Beat 6) holds 4.21 s; the canon verses open the film one by one at 1.2–3.8 s each; at the default depth the designation opens the tour itself. I did not witness a monument rushed or skipped.
- **"No beat's dwell exceeds 7.7 s."** NO CLEAN VIOLATION ESTABLISHED — with my own instrument's confession attached. Median tenure 3.14 s, mean 3.48 s; 67 of 162 tenures fell in (3.5, 7.7]. Two readings exceeded 7.7 s: 8.00 s (Beat 50) and 16.25 s (Beat 51). The 16.25 s reading is demonstrably my own artefact — my 300 ms burst fired inside it and blinded the poller for ~10 s; the burst frames themselves show Beats 52 and 53 arriving inside that window (captions at ~150 s). The 8.00 s reading stands within my sampling overhead of the cap (each 2 s screenshot stalls the poll loop by up to ~1 s). A screening that cannot certify its own ruler does not get to convict on a 0.3 s margin: I report both numbers and the caveat, and convict on neither.
- **"Transfers shown as motion, not redraws."** TRUE, witnessed two ways. (a) The burst: between Beat 52 (the whole graph, wide) and Beat 53, the camera *flies* — frame-to-frame pixel change 8.84% then 2.20% then stillness — landing in a close view of The Lesser Canon cluster (The Banner → Crux A → The Lesser Canon strung on one line), the new filing arriving with the landing. (b) At t≈415 s a thick violet beam stands drawn from The Ten Churches toward the active area — a flow rendered as a travelling band, not a state change. The camera work throughout is flight-and-settle, and the picture is scoped to each beat's subject (wide for gatherings, tight for a single crux).
- **Narration.** Present and strong in the film's first movements — the canon sequence (Beats 1–16) is genuinely narrated, each filing in the card in the Author's own words. It weakens as the apparatus rises: **in 85 of 162 transitions the story text did not change at all** while the beat advanced (the extreme case is Beats 17–31 above: fifteen beats, one standing text, ~30 s), and **the story card was absent from the screen in 134 of my 269 samples** — for long stretches the only narration is the caption line at the foot of the screen.

## 4. VERDICT — AT DEPTH 3: A PROJECTION, WITH A FILM'S OPENING AND A FILM'S CAMERA

The cut's craft is real, and I name it before the verdict so the verdict is not mistaken for a dismissal: the opening is instant, the camera flies and settles like a film's, the transfers travel, the canon sequence is a film — sixteen beats that play as scenes, in the Author's voice, shaped. If the screening had been the default depth's 45 beats, this report would file the other word.

But what I was seated for was the fullest depth, and at the fullest depth the thing on the page is a **projection**: the complete record, played through in order, at a length no sitting holds (164 of 266 beats in 9½ minutes, ≈15½ minutes projected), its narration standing still across a third of its transitions, its frame dissolving by the middle into a single dense field where beats stop reading as scenes and start reading as entries. An edit is what is left out and what is lingered on; at depth 3 nothing is left out, and the lingering is distributed by rule, not by weight — the apparatus gets the same grammar as the canon, and so the canon's grammar stops meaning anything. The film is in this page — at the depths where selection bites. At the depth where it doesn't, the projection is what plays.

The three observations that decided it: **(1)** the sitting did not end — 102 beats unplayed at the cap, in a tour whose own shallower form is 45 beats; **(2)** the story text standing unchanged across 85 of 162 beat transitions (fifteen consecutive beats under one text in Session 1's rebuttal round); **(3)** the frame at Beat 83 onward — the whole record at once, tallies and all, a map being read out rather than a story being told.

## 5. BROKEN, CONFUSING, OR WORTH A LINE

- **Story text visibly truncated mid-word in the card** (Beat 53): "…NOW (Temporalists: it claims its expanded…" — the card clips the filing with an ellipsis; a cold reader cannot tell whether more text exists or how to reach it.
- **Node-label collisions in the densest view**: at t≈415 s the "UNMEASURED — the tooltip, unwitnessed" and "Canon Law — measure permanent · 3/10" labels overlap at the frame's lower-right edge into illegibility.
- **The depth flyout stays open over the map during play** if the visitor leaves it open (I did): Play does not dismiss it. Minor, and partly the visitor's own doing — recorded, not charged.
- **Setting depth 3 took two gestures**: a click on the vertical depth slider landed on 2, and arrow keys finished the climb. The slider works; its click-mapping is imprecise at the top stop.
- **No dead air, no doubled text, no control failures** anywhere in 570 s of play: Play became Pause/Stop correctly, the beat slider advanced throughout, and no frame repeated a line in two places at once.

*— Reviewer C, cold screening panel, Session 7 step 7. Verdict bound to HEAD 94fab6f. The screening's own limits are printed where they bind (§3, the dwell cap); the performance at the other depths is for the panel's other seats and, finally, for the Author.*

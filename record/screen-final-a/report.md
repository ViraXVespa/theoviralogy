# Cold Screening — Final Build (HEAD 658d241) — Screener A

**Depths screened:** Depth 0 · The Glance, and Depth 1 · The Families.
**Venue:** http://127.0.0.1:8911/graph/ served from the clone at HEAD 658d241.
**Environment:** headless Chromium (Playwright, Python venv at `~/workspace/DepthDriver/.venv`), viewport 1280×800, on a shared-CPU VM with software rendering. Experienced timings therefore run long against the artefact's prices; the tax is measured per tour below (1.18× at Depth 0, 1.11× at Depth 1) and convictions are made on priced values and ratios, not raw seconds.
**Method:** visitor-real. Depth was set through the page's own depth control (toolbar button → flyout → slider by keyboard; the readout confirmed the stop's name before Play). Play was pressed with the real Play button; the flyout was deliberately left open at that moment (see Residue 2). A read-only in-page sampler recorded DOM state every 100 ms and a downscaled canvas pixel hash every 200 ms. No page API was used to advance playback; state was only read. Each tour was sat in full, Play to natural end (neither sitting hit the 400 s cap).
**Pricing model (from the ledger artefact):** a presented beat's expected tenure = its printed `dwell_s_by_stop` + the curved span of the hidden beats that follow it (curve max 3.5 s, k = 1800). The seven reader separators are priced at a flat 3.0 s each (21.0 s of each printed tour total). Printed totals: Depth 0 = 97.378 s (18 presented beats), Depth 1 = 180.402 s (38 presented beats).

---

## Depth 0 · The Glance — **VERDICT: FILM**

**Opening.** The click on Play produced the stop control, the "Beat 1 of 25" caption, and the first story card all within the first sampler tick after the click (≤ 0.21 s, the sampler's resolution). No dead lead-in, no empty stage.

**Selection and order.** 25 steps played: the 18 monuments, in exact ledger order — Session 0 · s0-b1-006 ("The Author designates the canon"), Session 1 · s1-b3-002, Session 2 · s2-b1-002, s2-b3-002, s2-b4-007, Session 4 · s4-b1-005, s4-b3-003, Session 5 · s5-b3-002, s5-b1-001, Session 6 · s6-b3-008, s6-b4-003, and Session 7 · s7-b1-011, s7-b1-013, s7-b1-009, s7-b1-026, s7-b3-006, s7-b4-027, s7-b3-007 — interleaved with the 7 reader separators at the chapter boundaries (steps 3, 7, 8, 11, 14, 17, 25). Nothing invented, nothing dropped, nothing reordered. Every monument is placed, and the monuments keep the longest tenures of the cut.

**Narration.** The story card was present with text for 100% of the sampled life of every one of the 18 monuments (coverage 1.00 each). The final movement — Session 7's seven monuments, steps 18–24 — is narrated at the same coverage as the rest of the tour, including s7-b3-007 ("The Holy Office arbitrates the discrepancy — the strikes are vacated"), the tour's last beat. (The closing separator, step 25, shows its card for the first ~⅔ of its tenure — coverage 0.68 — after which the card withdraws as the session ends; see Observations.)

**The register, as experienced (0.75).** The Glance does play tight, and measurably so. The 18 monuments' aggregate experienced tenure is 80.9 s here against 98.2 s for the same 18 beats at Depth 1 (ratio 0.82, spans and settle overhead included). On the ten monuments whose price is pure dwell at both depths (no span), the experienced Depth 0 / Depth 1 tenure ratios are 0.74–0.76 in six cases — s2-b1-002 (Session 2 · "The Author canonizes the Lesser Canon of the Banner") 5.80 s vs 7.78 s, s2-b3-002 3.21 vs 4.33, s4-b1-005 3.74 vs 5.03, s5-b3-002 3.26 vs 4.35, s6-b3-008 3.30 vs 4.32, s7-b3-006 (Session 7 · The Arbitration) 3.21 vs 4.28, s7-b4-027 3.20 vs 4.21 — i.e. the 0.75 register is felt in the room, not merely printed in the artefact; settle-heavy beats dilute toward 0.84–0.90. Tour total: 115.3 s experienced against 97.378 s priced (tax 1.18×). No priced dwell at this depth exceeds 5.728 s (the 7.7 s ceiling is not approached), and no story beat's experienced tenure fell anywhere near the 2.2 s floor (shortest monument tenure 3.20 s).

**The headline telling.** Witnessed, exact, on all 18 beats — see the cross-depth table below. Where the full story is a single sentence, the two cuts' cards are identical, as they must be; where it is multi-sentence (10 of 18), the Glance's card is its first sentence and nothing more.

**Rest frame.** The picture changed at essentially every 200 ms hash sample of the tour. Exactly one static run of ≥ 2 s occurred in 115 s: 2.4 s at t ≈ 110 s, inside the final monument (Session 7 · s7-b3-007), a held still stage at the tour's end — the scene composed and resting while the last beat's dwell completes — after which the session closed. That is a film resting, not a film frozen: no stretch exists at this depth where the tour notionally continues over a dead picture while only text changes.

**Transfers.** Every step showed 12–32 distinct canvas hashes and 8–10 hash transitions within its first 2 s: arrivals, flights and flows travel. Of the flow-carrying monuments (s1-b3-002, s2-b3-002, s4-b3-003, s5-b3-002, s6-b3-008, s6-b4-003, s7-b3-006), none popped at any sampled instant.

**Residues at this depth.** The flyout residue is cured (see Residue 2, both depths).

---

## Depth 1 · The Families — **VERDICT: FILM**

**Opening.** Stop control, "Beat 1 of 45" caption and first story card all present within the first sampler ticks after the click (≤ 0.49 s at sampler resolution). No dead lead-in.

**Selection and order.** 45 steps played: the 38 presented beats — the 18 monuments plus the 20 stage beats — in exact ledger order, interleaved with the 7 reader separators (steps 5, 11, 13, 18, 22, 32, 45). Nothing invented, dropped, or reordered.

**Narration.** Coverage 1.00 on every one of the 38 beats. The final movement — Session 7's twelve presented beats, steps 33–44 (the four §IX monuments s7-b1-011, s7-b1-013, s7-b1-009, s7-b1-026; the five stage beats s7-b3-001…s7-b3-005; the monuments s7-b3-006, s7-b4-027, s7-b3-007) — is narrated at full coverage, identically to the rest of the tour. The last of them, s7-b3-007, carries the tour's longest card (262 chars) at coverage 1.00.

**Pacing (register 1.0, the reference cut).** Experienced tenures track the artefact's prices closely: of the 38 beats, the large majority land within ±0.35 s of their expected tenure (dwell + span), e.g. s1-b3-002 at 4.21 vs 4.20 expected; s7-b1-009 (Session 7 · §IX) at 7.11 vs 7.10; s7-b1-013 at 6.53 vs 6.56. Tour total: 200.9 s experienced against 180.402 s priced (tax 1.11×).

**Residue 1 — the at-ceiling beats — RE-JUDGED: substantially cured.** At the prior HEAD two beats priced at the 7.7 s ceiling slopped ~3–5% over as experienced. At this build only one beat on the whole page is priced anywhere near the ceiling: Session 2 · s2-b1-002 ("The Author canonizes the Lesser Canon of the Banner"), priced dwell 7.638 s — under the 7.7 s ceiling as priced. Its experienced tenure was 7.78 s against an expected tenure of 7.64 s: +1.8%, inside the settle-and-sampler noise that moves every other beat by ±0.3 s, and roughly half the prior build's slop. No other presented beat's priced dwell exceeds 5.05 s; no beat's experienced tenure breached any bound. The floor holds as experienced too: the shortest story-beat tenure was 2.73 s (Session 6 · s6-b3-005, priced 3.0 s) — above the 2.2 s narration floor.

**Rest frame.** No static run of ≥ 2 s occurred anywhere in the 201 s tour — at 200 ms hash resolution the picture changed at virtually every sample of every beat, rests included. There is no frozen-film stretch at this depth to report; where the stage rests, it rests briefly inside beats whose flights have landed, and the span that follows is already moving the state.

**Transfers.** Every step showed 11–38 distinct canvas hashes with 5–10 transitions in its first 2 s. Change travels; nothing popped at any sampled instant, flow-carrying beats (listed under Depth 0) included.

**Residues at this depth.** The flyout residue is cured (Residue 2).

---

## Residue 2 — the depth flyout — RE-JUDGED at both depths: CURED

At the prior HEAD the depth control's flyout never closed and stood over the film for the whole tour. In both of this screening's sittings the flyout was opened to set the depth and **deliberately left open** when Play was pressed. In both, the flyout was closed from the first sampler tick after the click onward, and the sampler recorded **zero** samples with the flyout open at any point during either tour (Depth 0: 1,025 samples; Depth 1: 1,863 samples). The control's open state no longer stands over the film.

## The headline telling — cross-depth witness (all 18 monuments)

For every monument, the Depth 0 card text was compared with the same beat's Depth 1 card text (the whole card). In all 18 cases the Glance's text is **exactly the first sentence** of the Families' text:

| Beat | Depth 0 card | Depth 1 card | Multi-sentence at Depth 1 |
|---|---|---|---|
| Session 0 · s0-b1-006 | 152 chars | 152 chars | no — identical, as required |
| Session 1 · s1-b3-002 | 118 | 250 | yes — headline only |
| Session 2 · s2-b1-002 | 80 | 143 | yes — headline only |
| Session 2 · s2-b3-002 | 86 | 180 | yes — headline only |
| Session 2 · s2-b4-007 | 210 | 210 | no — identical |
| Session 4 · s4-b1-005 | 207 | 207 | no — identical |
| Session 4 · s4-b3-003 | 181 | 181 | no — identical |
| Session 5 · s5-b3-002 | 106 | 169 | yes — headline only |
| Session 5 · s5-b1-001 | 118 | 240 | yes — headline only |
| Session 6 · s6-b3-008 | 164 | 164 | no — identical |
| Session 6 · s6-b4-003 | 170 | 170 | no — identical |
| Session 7 · s7-b1-011 | 135 | 201 | yes — headline only |
| Session 7 · s7-b1-013 | 81 | 159 | yes — headline only |
| Session 7 · s7-b1-009 | 90 | 179 | yes — headline only |
| Session 7 · s7-b1-026 | 102 | 158 | yes — headline only |
| Session 7 · s7-b3-006 | 206 | 206 | no — identical |
| Session 7 · s7-b4-027 | 158 | 158 | no — identical |
| Session 7 · s7-b3-007 | 172 | 262 | yes — headline only |

Verbatim, Session 7 · s7-b3-007 — Glance: *"In the build, verification caught its own error: two entries the read-back struck stood correct in the artefact, and the mechanical pass was found resolving its own lookup."* — Families: the same sentence, then *"The Office arbitrates — the strikes vacated, verification rebuilt to resolve by path."* The distinction the edit claims is on the screen, working, at every beat where it has something to distinguish.

## Observations (named, neither averaged away nor inflated)

1. **Separator tenures absorb the incoming chapter's settle.** The separators are priced flat at 3.0 s, but their experienced tenures ran 3.19–9.38 s at Depth 0 and 2.82–7.39 s at Depth 1. The long ones coincide with heavy chapter transitions — the pre-Session-7 separator was the longest at both depths (9.38 s / 7.39 s) — and throughout them the picture is in motion (29–32 distinct hashes): the loop awaits the new chapter's settle alongside the separator's clock, so the flight's cost lands on the separator's tenure. A visitor experiences a longer, moving chapter pause than the artefact prices. It is not a freeze and it does not stall the tour, but the flat 3.0 s price is not what is experienced at chapter boundaries.
2. **One span under-elapses at both depths.** Session 6 · s6-b4-003 ("The unified plan is filed — twelve items") carries an expected tenure of 6.49 s (Depth 0) / 7.54 s (Depth 1), dwell 3.15/4.2 s plus a 3.34 s span; it experienced 4.13 s / 5.05 s. The span after this beat elapses ~2.4 s shorter than the artefact's arithmetic at both depths. The direction is compression — the tour hurries there, it does not stall — but the experienced pacing departs from the printed price at this one joint, identically in both cuts.
3. **The closing separator's card withdraws early.** The final separator (step 25 / step 45) shows its story card for only 0.68 / 0.55 of its tenure; the card is withdrawn as the session ends, so the tour's last seconds play without narration furniture. It is the session closing, not a beat losing its story — every ledger beat at both depths held its card for its whole tenure — but it is the one moment in either tour where the card leaves before the step does.
4. **Occasional settle-extended monuments.** A few monuments ran ~1.5–1.7 s over their expected tenure with the picture in continuous flight throughout (Depth 0: Session 0 · s0-b1-006, 6.60 vs 4.83; Session 5 · s5-b1-001, 5.24 vs 3.15. Depth 1: Session 5 · s5-b1-001, 5.91 vs 4.20). These are the scope-change beats whose flights are heaviest; the overage is motion, priced by nobody — the artefact carries no flight value for any beat (flight is, by the artefact's own note, measured at screening). Named here as that measurement: worst case ≈ +1.8 s over expected tenure, in flight the whole time.

## Artefacts

- `d0/samples.json`, `d1/samples.json` — full sampler logs (DOM state at 100 ms, canvas hash at 200 ms) for both sittings.
- `d0/flyout-open.png`, `d1/flyout-open.png` — the depth flyout open at the chosen stop, immediately before Play (the residue test's setup).
- `d0/shot-early.png` (Beat 2 of 25), `d0/shot-mid2.png` (Session 7 · Beat 18 of 25), `d1/shot-mid3.png` (the pre-Session-7 separator, Beat 32 of 45, Families map open), `d0/shot-after-end.png`, `d1/shot-after-end.png`, and further timed frames in each folder.

*Screener A — cold, isolated, no prior involvement with this page. Verdicts bind to HEAD 658d241 only: Depth 0 — FILM. Depth 1 — FILM.*

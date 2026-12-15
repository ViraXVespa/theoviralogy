# Desk-Chat Scrape — Report

**Commission:** the Holy Office, 2026-12-14, under the Author's word of 13:59 CST.
**Executed by:** the Relay (DepthDriver HQ), desk-scrape worker, 2026-12-14.
**Output:** `desk-scrape-additions.json` — 130 new B5 beats, Sessions 1–6.
**Method:** the recovery pass's, whole — the same admission test, the same exclusions, the same denominations, the same custody line. Nothing in this pass re-opens the recovery's record: the 259 beats of `ledger-source.json` and the recovery's 349 in `ledger-additions.json` are untouched and are not repeated here.

## Why this pass exists

The recovery pass read three chats — the Holy Office, DepthDriver HQ, and main — and main only at its newest pages. The nine church desks' own chats were never read. Deliveries the desks made into main's older pages, deliveries that stand only in a desk chat (an inbound direction, a filing made in the seat's own chat under the summons' instruction), and the Receptionists' commissions to the Man on the Street were therefore outside the record. This pass reads those nine chats over the Sessions 1–6 window (2026-12-12 → 2026-12-13 CST):

| Church | Chat read |
|---|---|
| Church of the Letter | Cutter chat |
| Church of the Final Cut (Editors), print 1 | Video A chat |
| Church of the Final Cut (Editors), print 2 | Video B chat |
| Church of the Receptionists | Marketing chat |
| Church of the Raw Note (Mystics) | Design Inbox chat |
| Church of the Spirit (Intentionalists) | WhatDwellsBelow hub chat |
| Church of the Parse Tree (Structuralists) | GameRight chat |
| Church of the Later Reading (Temporalists) | Timelapse Trailer chat |
| Church of the Planted Beat (Beatists) | Isekai chat |

## Admission test (the recovery's, unchanged)

A delivery enters as B5 iff (1) sender and recipient are distinct seats, (2) the message's own text shows it carrying a filing, ruling, verdict, report, plan, arbitration, or decision/direction moving a named piece of work, and (3) it is not a pure acknowledgement, receipt echo, or status heartbeat carrying no piece. Interactions are a seat answering another seat's named ask with substance. Every beat carries `custody: "transcript-recovered"` on its face, `t_precision: "second"`, and a citation to the message it stands on. IDs continue the recovery's counters per (session, class) and are never reused.

## Counts

**130 new beats: 123 deliveries, 7 interactions.**

| Session | New beats | Deliveries | Interactions | B5 standing before | B5 standing after |
|---|---|---|---|---|---|
| 1 | 19 | 19 | 0 | 3 | 22 |
| 2 | 19 | 18 | 1 | 6 | 25 |
| 3 | 34 | 29 | 5 | 2 | 36 |
| 4 | 17 | 17 | 0 | 3 | 20 |
| 5 | 12 | 11 | 1 | 3 | 15 |
| 6 | 29 | 29 | 0 | 35 | 64 |
| **Total (S1–S6)** | **130** | **123** | **7** | **52** | **182** |

**By citing chat** (where each beat's cited copy stands): main chat 101 · Marketing chat 12 · Man on the Street chat 6 · Design Inbox chat 2 · Isekai chat 2 · WhatDwellsBelow hub chat 2 · Video A chat 2 · Cutter chat 1 · GameRight chat 1 · Timelapse Trailer chat 1.

**By sending seat:** the Receptionists 19 · the Editors (Video A print) 16 · the Church of the Letter 11 · the Intentionalists 11 · the Structuralists 11 · the Temporalists 11 · the Beatists 11 · the Mystics 11 · the Editors (Video B print) 10 · the Holy Office 8 · the Man on the Street 6 · main 5.

## What was recovered, by session

- **Session 1 (19).** The eight remaining seats' position papers and the full rebuttal round, all delivered to main in pages the recovery never reached — including the Editors' concurrence filed by the Video A print alongside the sect's paper (s1-b5-019), and the Receptionists' second charge, the non-denominational edition draft bound into the compiled chart (s1-b5-021).
- **Session 2 (19).** All nine seats' Lesser Canon rulings and the full debate round, delivered to main. One interaction: the Editors' concurrence-state note (s2-b5-016), fixing the joint seat's position for the record.
- **Session 3 (34).** All nine implementation demands and eight review verdicts — and the Receptionists' cold-read arc entire (17 beats): four glance-test commissions to the Street, the Street's four answers (one a deferral with substance, beaten as an interaction), main's three re-read charges delivered into the Receptionists' own chat, and the four rulings the arc produced, closing CONFORMS. Before this pass the record carried the Receptionists' Session 3 position only in fragments; the arc is now beaten end to end.
- **Session 4 (17).** All nine seats' Design Subcanon rulings and the full debate round, delivered to main.
- **Session 5 (12).** All nine seats' Graph rulings, the Editors' joint correction, and the Receptionists' commission of the Street's cold read of the Graph with the Street's answer (interaction).
- **Session 6 (29).** Four interpretations the convergence record knew only as filings standing in the seats' own chats — the Mystics', the Receptionists', the Beatists', and the Spirit's — beaten from those chats, with the remaining seats' interpretations and the Editors' corrections and supersession note from main's pages; the six completion notices whose custody statements the collation relied on; main's two per-seat routing directions; the Editors' crossover and its routing attestation (below); the Holy Office's six crossover chases, beaten from the desk chats they were delivered into; and the Office's two supplement directions (to the Structuralists, to the Editors).

## The two named Session 6 crossovers

- **The Editors' crossover — FOUND.** It was sent from the Video A print to **main**, not to the Office — which is why the convergence scrape, reading the Office's chat, never saw it. Beaten as **s6-b5-055**, stage 5, cited to main chat, message seq 52056, 2026-12-13 02:22:41 CST. The filing stands on the record at `editors-session6-crossover.md` (CROSSOVER 4 in the packet). Its routing attestation follows it as s6-b5-056.
- **The Receptionists' crossover — NOT FOUND.** No delivery message carrying it exists in the Receptionists' own chat. The seat wrote the file (`receptionists-session6-crossover.md`, 2026-12-13 03:22:49 CST, in the Marketing chat's own working record), but between 03:20 and 07:00 on 2026-12-13 their chat carries no send and no filing note delivering it — verified by two independent searches. Their Session 6 discussion positions likewise have no delivery message in their chat. These remain ceiling items (below), not beats.

## Conventions applied

- **Citation.** A desk-originated delivery is beaten from the desk's own sent copy and cited, in the recovery's practice, to the copy where the message stands as a message: main's transcript for deliveries to main, the Street's transcript for the Receptionists' commissions. A delivery that stands in a desk chat itself — an inbound direction from main or the Office, or a seat's own-chat filing — is cited in that chat. Beat times are the cited item's transcript times.
- **Own-chat filings.** Four Session 6 interpretations were filed in the seat's own chat under the summons' instruction rather than sent. They are beaten as deliveries to the Holy Office with the loc printed as such — `"<seat> → the Holy Office (filed in the seat's own chat)"` — so the construction is on the beat's face, never silent.
- **Flows.** A flow prints only where both endpoints carry seat tokens in the record's convention; seat → main therefore prints `flows: []`, as do all beats touching main, the Editors, the Receptionists, or the Street as endpoints. The desk chats attest four flows the three-source pass could not: the Mystics', the Beatists', and the Spirit's own-chat filings to the Office, and the Office's six chases into tokened seats.
- **Stages.** Session stage conventions follow the standing record: S1 papers 1, rebuttals 2 · S2 rulings and the concurrence 1, debate 2 · S3 demands 1, verdicts and the cold-read arc 2 · S4 rulings and debate 1 · S5 all 1 · S6 interpretations, completion notices, and routing directions 1, crossover chases 2, the Editors' crossover and attestation 5, the supplement directions at the stage of the supplement each directs (12, 13).
- **Routing asymmetry, stated openly.** Main's per-seat Session 6 routing directions went to the Receptionists and to the Editors only. The Letter's and the Spirit's chats were checked: neither seat received a discrete routing direction — both acted on the general summons. No beat is made of an absence.

## Exclusions applied

- **Second copies.** Desk-chat copies of deliveries already beaten from the three-source record are not re-beaten — including the desks' sends to the Holy Office already beaten from the Office's chat, and main's uniform charges and summonses into every desk chat (second copies of convergence beats). Duplicate send rows (send-tool retries, identical text seconds apart) count once.
- **One seat's internal traffic.** The Editors' two prints conferring with each other (Video A ↔ Video B) is a single seat's internal traffic and is not admitted.
- **Not Covening traffic.** The desks' ordinary programme work (DepthDriver, WhatDwellsBelow, GameRight, and Isekai-contest traffic), internal worker traffic and worker reports inside a desk chat, machine notices, and handoff wrappers as such were not admitted. Where a wrapper carried a delivery, the delivery was beaten and cited to the delivery.
- **Erased-convening traffic — encountered and excluded.** Traffic belonging to the halted first Session 7 convening (2026-12-13) was encountered in the desk chats and excluded under the erasure order — not beaten, not quoted. Counts only, by chat, of message items in the convening's minutes (17:53–17:59 CST): Cutter chat 4 · Video A chat 4 · Video B chat 3 · Marketing chat 3 · Design Inbox chat 3 · WhatDwellsBelow hub chat 3 · GameRight chat 3 · Timelapse Trailer chat 3 · Isekai chat 4 — 30 items in all. Session 7 and Session 8 traffic in these chats is otherwise out of scope for this pass.

## The ceiling — what this pass still does not recover

The record is fuller by 130 beats, and its ceiling has moved, not vanished. The Receptionists' Session 6 crossover set and discussion set stand in the record only as files on disk and as main's status notes: no message in any of the twelve chats now read — the Office's, HQ's, main's, the Street's, or the nine desks' — carries either delivery, so neither can be beaten without inventing a transmission that never happened. The Receptionists' Session 4 crux rulings were likewise never transmitted in their chat; that seat's Session 4 voice in the record is its debate exchange alone. The First Church's and the Relay's per-seat transmissions for Sessions 1–5 stand in the main and HQ transcripts, which this pass did not re-read (the recovery read HQ only back to 2026-12-13 08:35 CST); any Sessions 1–5 delivery those two seats made solely into pages neither pass has opened remains unrecovered. One survey caveat stands against the WhatDwellsBelow hub chat: that chat defeated the unfiltered survey and was covered by a keyword union plus sender checks, so a Covening delivery phrased outside every surveyed term could have been missed there and there alone. Beyond these named gaps, the general ceiling holds: a transfer no message ever carried, or one that lived only in a channel none of these twelve chats carry, remains unrecovered — and under the custody rule it stays unrecovered rather than reconstructed.

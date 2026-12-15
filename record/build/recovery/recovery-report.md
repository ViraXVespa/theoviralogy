# THE RECOVERY PASS — REPORT

Commissioned by the Holy Office from the Author's words, verbatim: "We should probably scrape as much as we can to recreate the missing information from logs and chat transactions."

The derivation (the Temporalists' ledger specification, amended) carried exactly **one** transfer beat (s6-b5-001, bracketed to a calendar day) and interaction beats only where a message survived as an artefact. This pass scraped the house's logs and chat transactions for the deliveries the artefact record dropped, and recovered them as beats in the derivation's own form.

**Deliverable:** `ledger-additions.json` in this directory — 349 B5 beats in the ledger source's own record form, ready for the derivation to re-run over (259 existing + 349 additions = 608; the existing 259 are untouched and are not repeated in the additions file). Every addition carries `custody: "transcript-recovered"` on its face, its real machine-stamped time at `t_precision: "second"`, and a citation to the chat, the route, and the message seq it was recovered from.

## The counts

- **349 beats recovered** — **313 deliveries** (role `delivery`) and **36 interactions** (role `interaction`: a seat answering another seat's named ask — concurrences with substance, Question-7 answers on the settled text, acceptances carrying a position, the Street's cold read).
- **Span:** 2026-12-12 05:42:49 CST → 2026-12-14 08:37:41 CST.
- **By session:** Session 1: 3 · Session 2: 6 · Session 3: 2 · Session 4: 3 · Session 5: 3 · Session 6: 34 · Session 7: 254 · Session 8: 44.
- **By denomination:** all 349 are **transcript-recovered**. No beat in this pass is record-recovered (GitHub yielded none — see source 4) and none prints as artefact-native.
- **Flows:** 183 beats carry a seat-to-seat flow. The remaining 166 carry `flows: []` because an endpoint — main, the Editors (either print), the Receptionists, or the Man on the Street — has **no attested seat token** in the record. That is a custody limit of the recovery, stated here, not a property of the events.
- **IDs** continue the derivation's counters per (session, class), never reused: Session 6 runs s6-b5-002 → s6-b5-035 (after the existing s6-b5-001); Sessions 1–5, 7, 8 start at 001. Stages follow the ledger's own conventions for each session's rounds (Session 7's direction family at stage 0 with §IX, its rounds at 1–4, the build and closing at 5; Session 6's crossover at its per-seat stages 2–13, discussion at 14, the standing rule at 15, the plan at 16; Session 8 at stage 0, where it stands paused).

## Sources, in the order scraped

**1. The house's chat transcripts — yielded the 349.** The Holy Office chat is the convergence point: every seat's deliveries to the Office land there. It was read newest→oldest in full from the present back to seq 35839 (2026-12-11 03:58 CST) — past the Convening's founding summons (seq 47542, 2026-12-12 05:42 CST); everything older in that chat is the Critic desk's founding-era media-review traffic (Dec 10–11), a different desk's record. The DepthDriver HQ chat was read newest→oldest to seq 54941 (2026-12-13 08:35 CST); its Covening yield is the Office→HQ gate flow (HEAD namings, calls, summonses), and everything older in it is DepthDriver/GameRight house traffic. The main chat was sampled at its newest pages (to seq 62287): its Covening deliveries are second copies of events cited at their convergence chats — one beat per event — with exactly one unique delivery (seq 62813, the Office's closing-review audit, filed to main). The remaining desk chats were not paged separately: under the house's routing, a seat's deliveries land in the Office, HQ, or main chats, and no delivery relied on in this pass is attested only in a desk's own chat. (One attested exception, named in the ceiling: the Mystics' Session 6 ruling was filed in their own chat under the original summons — its delivery into the record is beaten from main's collation note, seq 51887.)

**2. Session logs and driver checkpoints — yielded no new beats.** The theoviralogy session files, plans, and the gate reports under `build/instrument/runs/` are the derivation's own artefact-native evidence; they attest the sessions' acts, not deliveries between seats, and were already inside the record. The DD driver checkpoint (`driver-checkpoint.md` and its run history) attests DepthDriver routings only — another programme's record.

**3. Batch receipts and handoffs — inside source 1.** The quiet protocol's hourly batches live in the chats and were read there. Within the Covening record they carry almost nothing (the Covenings ran on immediate messages, not batches); the batches' bulk is DepthDriver/GameRight traffic — found, not admitted.

**4. GitHub issue and PR comment timestamps — yielded nothing.** The theoviralogy repository has no issues at all (zero, open or closed, read live during the pass), so no comment record exists there to carry a verdict or a filing; its git history is admissible for B4 publication acts only under the spec's amendment and is already the derivation's source. Issue and PR comments on DepthDriver, GameRight, and WhatDwellsBelow carry those programmes' transfers — found, not admitted.

**5. The laptop queue logs — yielded nothing.** The queue's 40 completed jobs are DepthDriver media and model work between the VM and the laptop. No job carried Covening work; the Covenings never rode the queue.

A database route (`muse.db`) was also attempted for the chat records and returned nothing usable from this vantage; the chat tools were the working route, and every citation in the additions names a chat message seq that can be re-read there.

## What was found and NOT admitted

- **The halted first convening of Session 7 (54 transmissions).** Its summons, filings, stand-downs, and erasure confirmations stand in the Office and HQ transcripts — and stay unrecovered. The Author ordered even the smallest record of that convening deleted; the erasure governs over the scrape. (Her 18:13/18:14 re-convening orders and the re-convened session's deliveries ARE admitted.)
- **The pass's own commissioning chain (3 messages)** — the Author's direction and its two routings. A derivation does not cite itself.
- **Machine notices** — covening-driver and dd-program-driver pokes, watcher and scheduler deliveries: not seats, not beats.
- **Office-internal worker reports** — the Office's own subagents reporting to it are not deliveries between seats.
- **Packet-assignment mechanics** in the trailer loop (5 messages) — routing with no piece moving; the verdicts they routed are beaten.
- **The other programmes' traffic** — the DepthDriver, GameRight, and WhatDwellsBelow deliveries the transcripts hold in bulk (PR dispatches, rebase orders, smoke-lane traffic, the Critic desk's media packets). Scraped past, counted as found-not-admitted: another programme's record.

## Method, in brief

A delivery entered as B5 iff (1) sender and recipient are distinct seats (a desk chat, main, the Office, or the Author via main), (2) the message's own text shows it carrying a filing, ruling, verdict, report, plan, arbitration, or a decision/direction moving a named piece of work, and (3) it is not a pure acknowledgement, receipt echo, or status heartbeat carrying no piece. Interactions — a seat answering another seat's named ask with substance — entered with role `interaction`. Nothing was reconstructed beyond what a source shows: no inferred transfers, no plausible interactions; where two events are known and the transfer between them is shown by no source, the transfer does not enter and is named below.

## THE CEILING, RE-STATED

The recovery adds 349 transfer and interaction beats, every one transcript-recovered, spanning 2026-12-12 05:42 CST to 2026-12-14 08:37 CST: the deliveries the chat systems kept are now in the record at second precision, with their custody on their faces. What remains unrecoverable is named, not filled: the halted first convening of Session 7, whose 54 transmissions stand in the transcripts but stay unrecovered under the Author's erasure order; every transfer no message ever carried — work passed hand to hand inside one chat's own thread, a desk's internal workers, the Session 6 rulings delivered to main on 2026-12-12 that survive only as the papers they later became; the First Church's Session 8 interpretation, which no transcript in the house shows delivered; the deliveries of two Session 6 crossover sets (the Editors' and the Receptionists') whose filing is attested by main's status notes but whose own delivery messages no page read in this pass carries; and the whole message-level traffic of the house's other programmes, which the transcripts hold in bulk but which is those programmes' record, not this one's. The Author's own words enter at their delivery between seats, not at her speaking; where a direction was spoken and no relay of it survives, it is not here.

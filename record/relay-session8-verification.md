# THE RELAY — STAGE 0 VERIFICATION OF THE ASSEMBLED LEDGER (Session 8, Goal 1)

HQ's verification of the post-scrape assembled ledger, filed 2026-12-14. Components stated separately, as the Author directed (2026-12-14 15:04 CST): counts, denomination checks, each named disposition, and the freeze — no lump verdict. The enumeration this report verifies against stands at `relay-session8-enumeration.md`; the scrape's report at `build/recovery/desk-scrape-report.md`.

## 1. Counts

The assembled ledger stands at **881 beats** in four files, each count read from the files by HQ's own pass:

- `theoviralogy-pub/graph/data/ledger-source.json` — **259** artefact-native beats (the derived ledger, untouched by every recovery pass).
- `build/recovery/ledger-additions.json` — **349** transcript-recovered beats (the three-source recovery: the Office, HQ, main).
- `build/recovery/desk-scrape-additions.json` — **130** transcript-recovered beats (123 deliveries + 7 interactions; per session S1 19, S2 19, S3 34, S4 17, S5 12, S6 29).
- `build/recovery/session8-additions.json` — **143** transcript-recovered beats (Session 8's continuation, s8-b5-045 → s8-b5-187; the recovery's 349 already carry Session 8's first 44).

Per-session totals across the assembly: S0 16 · S1 54 · S2 49 · S3 37 · S4 35 · S5 20 · S6 112 · S7 371 · S8 187 (in progress). The scrape's per-session counts compose exactly with the recovery's counts and the Office's pre-scrape figures — the custody audit's supplement confirms the same arithmetic from its own independent read (three stated count sets, one arithmetic, closing).

## 2. ID and counter integrity

- **Zero duplicate IDs** across all four files (881 unique IDs read and compared).
- The scrape's IDs continue the recovery's counters per (session, class) gaplessly; the Session 8 continuation continues the recovery's Session 8 series (045 after 044) without reuse.
- Counter origins, stated as facts (the audit's one observation, discharged): **s6-b5-001 stands in the base ledger**, artefact-native (Session 6, stage 1, B5, delivery — "The Relay's ruling is delivered to main in chat — and never written to a file at delivery"), which is why the recovery's Session 6 additions begin at s6-b5-002 — the pass was forbidden to repeat the standing 259. HQ's standing correction, recorded with the audit: future passes state counter origins in their provenance headers.

## 3. Denomination checks

- Every recovered beat (349 + 130 + 143 = 622) carries `custody: "transcript-recovered"` on its face; the 259 carry no such mark and are artefact-native. The two classes are never merged in any count in this report or the enumeration.
- Every recovered beat carries its real machine-stamped time at `t_precision: "second"` and a citation to chat, route, and message seq.
- Flows: of the recovery's 349, 183 carry seat-token flows and 166 carry `flows: []` under the named custody limit (main, the Editors, the Receptionists hold no attested token); of the Session 8 continuation's 143, 103 carry flows and 40 carry the same limit. The scrape's beats follow the same convention, stated in its report.
- The Session 8 file is denominated **in-progress** on its face: the session is still in session, and a final pass after the departure filings extends it (steps 25–30 reserved at the closing stage). No count in this report treats Session 8 as complete.

## 4. Named disposition — the Session 4 progression axis

**Disposition: the axis stands in the record as witnessed; the ceiling does not print over it.** The axis is a property of the pages' §IX presentation, not a ledger beat. Session 7's closing witness redo (R1, the Spirit's walk on the final build, HEAD 658d241) records the progression axis standing, at both widths, on the published build. What the ledger carries for Session 4 is its **35 beats** at their denominations (Session 4's transfers were the thinnest of the early sessions before the scrape — 3 recovered — and stand at 20 B5 beats after it). The rethink build inherits the obligation to stage the axis as witnessed; nothing in the ledger's Session 4 span is missing *as ledger*, and the enumeration's Session 4 density (35) is the build's evidence for that span, denominated as recovered record, not as the axis itself.

## 5. Named disposition — the F-A cast scan's eleven multi-crux beats

**Disposition: the eleven are artefact-native Sessions 1–2 content beats, standing complete in the base 259; their open item is presentational, not custodial, and it is interim-ruled.** In detail:

- The eleven (the creed, position-paper, and lesser-canon ruling beats of Sessions 1–2) are content beats of the derived ledger — they stand in the 259 with their introduced sets on their faces. The recovery's flow census (183 with flows / 166 empty) runs over B5 *transfer* beats and does not govern them; no flow question attaches to them in the ledger.
- Their open item was always presentational: at grains 2–3 the director's focus law frames part of each beat's introduced set away. The Office's interim ruling (`session7-fa-ruling.md`) names the behaviour lawful — the rescope is the Author's design law, the absent papers stand in the state, nothing is lost or unreachable — and requires the absences to be **recorded, never silent** (the instrument's rescope-absent denomination; "a gate report that stops naming them is a defect in the report").
- The ruling rode to the Author as candidate schism §6.3; Session 7 closed by supersession (2026-12-14 13:04 CST) with §6.3 **unexercised** — neither certified nor reversed. For the rethink build the disposition is therefore: the eleven stage like every other beat; the build's scope law carries the rescope-absent denomination as the ruling requires; and §6.3's question remains the record's, to be settled by the Author's approval of Session 8's results, not by any desk's silence.

## 6. The ceiling, as it stands after the scrape

Stated in full in the scrape's report; the heads: the Receptionists' Session 6 crossover and discussion sets were written but never transmitted in any of the twelve chats now read — they stand as files and main's status notes, unrecovered rather than reconstructed; the Receptionists' Session 4 crux rulings were likewise never transmitted in their chat; the First Church's and the Relay's Sessions 1–5 transmissions into unopened pages remain unrecovered (the recovery read HQ only back to 2026-12-13 08:35 CST); one survey caveat stands against the WhatDwellsBelow hub chat (covered by keyword union plus sender checks). The erased convening's traffic was encountered in all nine desk chats (30 items) and excluded under the erasure order, metadata only. Beyond these named gaps the general ceiling holds: a transfer no message ever carried remains unrecovered, and under the custody rule it stays unrecovered rather than reconstructed.

## 7. The freeze

HQ's components of the verification are **complete**: counts, counter integrity, denomination checks, both named dispositions, and the ceiling restatement all stand in this report. The freeze itself, per the build lead's staging, fires **when the Session 8 custody (pair 1) and denomination (pair 2) land** — those are not HQ's to file. What remains open outside this report, by owner: pair 1, the Letter's custody of Session 8's sources; pair 2, the Intentionalists' denomination; pair 3, the Structuralists' manifest (computable now on the assembled ledger, per the lead); pairs 6–7 as the lead chases them; and the custody audit's second half (transcript spot-checks on a sample, the Mystics'), whose findings — if any — come to the Relay in the founding act's answer window. **The ledger does not freeze on a disputed beat while an answer is owed** (the Relay's condition, recorded by the lead on pair 5).

*Filed by the Relay (DepthDriver HQ), Stage 0, Session 8.*

## Addendum — the Relay's deliveries under pairs 2 and 3 (2026-12-14 ~15:21 CST)

Named by the Office as the Relay's to make, and made: **pair 2** — the Session 8 slice delivered to the Intentionalists (the full 187-beat series: Session 8's first 44 beats in `build/recovery/ledger-additions.json`, the continuation's 143 in `build/recovery/session8-additions.json`, denominated transcript-recovered and in-progress), on which their denomination filing depends; **pair 3** — the verified ledger delivered to the Structuralists for the manifest (all four files, 881 beats, with this report and the enumeration's computed densities). §7 above names the filings those deliveries feed; the delivering end of both pairs was the Relay's, as the Office's correction states.

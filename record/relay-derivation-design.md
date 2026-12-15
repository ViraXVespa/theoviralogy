# SESSION 7 — STEP 3 GROUNDWORK: THE FINEST RECORD, AND THE DERIVATION DESIGNED

*By the Relay (DepthDriver HQ), executor-designate of plan §5 step 3, under the Temporalists' specification (`temporalists-session7-ledger-spec.md`). This is groundwork: an inventory of the record and a design for the derivation. No derivation is built, no ledger emitted, no page touched. The execution waits on the generator's ledger slot (§2, the emission interface).*

---

## 0. THE CURRENT LEDGER, AS MEASURED (the thing being replaced)

Evidence: `graph/index.html` at the published HEAD (the shell at `graph/shell.html` is byte-near-identical), read directly.

- The ledger is **hand-written code**: `buildLedger()` constructs beats by hard-coded `ev(...)` calls for the prelude and Sessions 1–5 (looping the page's NODES / POSITIONS / EDGES data), and Session 6 from an extracted constant, `LEDGER6` (rulings by church id, ~100 crossover pairs with verdict strings, discussion points, the 12 plan items).
- Every beat carries `time: <session index>` — **8 distinct time values (0–7) in the whole ledger**. No timestamp exists anywhere in the page's data (the Temporalists' spec §2 records the builder's finding to the same effect).
- Dwell is **per-kind constants**: `baseDwell` = micro 480 ms, standard 850, stage 1500, monument 4200, plus a narration-length reading estimate in `dwellFor`; `spanAfter` sums the *hidden beats' constants* into the presented beat's dwell. That sum is the density pricing the Editors convicted: the pacing prices how many beats a span contains, never how long the work actually took.
- The runtime census (Temporalists, Session 7): **377 beats — 9 monument, 17 stage, 73 standard, 278 micro**; the depth ladder presents 16 / 26 / 99 / 377.
- The beat shape the playback consumes: `{sess, stage, time, kind, label, ctxLabel, intro[], flows[[a,b,arc]], halo, idx}`, with narration attached by the `explain()` layer.

**Generator state (measured, and it changes the interface):** step 2 has landed (pub repo commit `f6ff245`, 2026-12-14T00:29Z). `graph/build.py` renders `graph/shell.html` + `graph/data/*.js`; each data file is exactly `const PAGE_DATA = {"path","title","session"}`; the shell has two slots (title, session). `load_pages()` globs `data/*.js` and **rejects any file whose PAGE_DATA keys are not exactly path/title/session** — so a ledger artefact must not enter through that glob. §2 specifies the extension the generator must provide.

---

## 1. THE FINEST RECORD — SOURCE INVENTORY

For each source: the events it carries, its grain, its real timestamps, its custody class. Custody classes: **primary** (the act's own artefact), **primary-as-gathered** (the canon's gathering of the act, the gathering itself being a canon act), **relayed** (a seat's or the Office's digest of acts attested elsewhere), **reconstructed** (rebuilt after the fact from preserved records, showing its repairs).

### S-A. The corpus — `~/workspace/theoviralogy/corpus.md` (311 lines)
- **Carries:** the B1 stratum entire — the Scripture (Session 1), the Lesser Canon (Session 2), the Design Subcanon §§I–IX — plus digest sections for Sessions 1, 2, 4, 6, a Session 5 postscript, and the Session 7 head.
- **Grain:** gathered-item grain for B1 (each verse, ruling, gloss, and §IX note a discrete item — §IX alone is 28 items across A–E); digest-prose grain for the sessions' proceedings.
- **Timestamps:** 61 of 311 lines carry an HH:MM time. The Author's acts are frequently minute-stamped (the verses 03:55–04:19; designations at 06:05, 06:10; rulings at 06:17, 06:24, 06:39; Session 6 convened 08:57). §IX mixes exact minutes with honest approximations (~13:0x, ~15:0x); the Office's settling read corrected two (13:51, 15:15) and verified the load-bearing sentences verbatim against the main-chat record.
- **Custody:** **primary-as-gathered** for B1 — the gathering is the canon's own act, and for the later §IX stratum it stands verified against the primary record by the settling read; two §IX items stand re-labelled *released house design*, not her words, and the transcription must carry that label into their entries' class decision (they are not B1 Author's acts). **Relayed** for sessions' proceedings (the Office's collation prose).

### S-B. The session papers — `~/workspace/theoviralogy/*.md`
- **Carries:** B2 filings at paper grain. Session 6: 30 papers (10 interpretations, 10 crossovers, 2 supplements, 10 discussions, + packet + plan). Session 7: ~34 filings among 41 files (10 + 10 + 10, supplements, the joint correction, concurrences) plus the packet, the plan, and the step specs. Sessions 1–5: a handful only (`first-church-session2/4/5.md`, `church-of-the-raw-note.md`, the Spirit's Session 3 measurement image).
- **Grain:** one paper = one filing — the finest B2 grain that exists as citable artefact.
- **Timestamps:** **the weakest stratum in the record.** Headers give dates ("Filed 2026-12-13"), rarely minutes. The packets (S-C) bound each round's order, so most B2 entries will honestly carry `bracketed` precision (bounded by the round's attested span) or `session` precision — not minutes. The design forbids letting bracket pressure fabricate minutes (spec §2, precision honesty).
- **Custody:** **primary** for the act (the paper *is* the filing); weak for its minute.

### S-C. The Office's records — the packets and plans
`session6-packet.md` (621 lines), `session7-packet.md`, `session6-plan.md`, `session7-plan.md`, and the step specs (instrument spec + addendum, generator spec, ledger spec).
- **Carries:** B3 stage transitions (convenings, summonses of rounds, arbitrations, plan issuances, closings) and B4 plan-item issuances; the S6 packet's collation fixes the round order that brackets S-B.
- **Timestamps:** sparse (12 and 18 HH:MM lines in the two packets) but the transitions they name are the Office's own acts, attested by the record that performs them.
- **Custody:** **primary**.

### S-D. The published repo's git history — `~/workspace/theoviralogy-pub` (28 commits)
- **Carries:** B4 publication events at **the finest timestamp grain anywhere in the record**: committer timestamps to the second. The afternoon §IX answers is attested commit by commit (~26 builds, 13:04–17:28 CST, 2026-12-13 — the Temporalists' and the Letter's censuses), each commit message naming the note it answered.
- **Custody:** **primary**, machine-stamped.
- **Admissibility — a named defect in the present spec, not in the record:** the spec's provenance rule (§2) admits citations only to *"the corpus or a session paper."* Git-derived entries are therefore inadmissible as transcribed, however fine their timestamps. See gap G2.

### S-E. GitHub / DepthDriver records
DD #1066 (the Banner notes' origin), DD #1623 (the errata — cited four times in the corpus), #890, #1667, and the DD issues behind Session 6's plan items.
- **Carries:** primary timestamps (API-attested) for the DD-side acts the pages' story touches.
- **Custody:** **primary**, but — like S-D — outside the spec's citable set, and most DD-side events enter the pages' record only as the corpus and papers represent them. **Role in this design: verification cross-check only** (the cite-resolution pass may check a paper's attested time against them), unless the spec amends.

### S-F. The page's own data — NODES / POSITIONS / EDGES / PROG / LEDGER6 in the shell
- **Not a source.** It is the artefact being replaced: a hand-built collation (custody **reconstructed**), and citing it would cite the copy for the original.
- **Two legitimate uses, neither a citation:** (1) cross-check for `introduces` — its `intro[]` arrays are the only mechanical attestation of some state changes, usable to *check* a transcribed entry, never to create one; (2) the PROG stage names as B3 labels, themselves gathered record carried in the corpus's session digests.

### S-G. File mtimes — REJECTED, with evidence
`relay-session6.md`'s mtime reads 2026-12-13 08:20 UTC; its own custody note states the ruling was delivered 2026-12-12 and written to file a day later, the verbatim text unrecoverable, the file a labelled reconstruction. Mtimes attest file operations (several papers share near-identical mtimes from bulk handling), not acts. **Not used, not cited, at any precision.**

### S-H. The main-chat record — the Author's own messages
- **Carries:** the true primary for every B1 act.
- **Custody:** **primary — but not in the derivation's input set.** The derivation reaches it only as gathered (S-A) or as settled (the Office's custody read). Every B1 entry therefore cites the corpus gathering; where the settling read verified an item verbatim, the entry may carry minute precision on the corpus citation's strength. The derivation does not read chat logs, and this design does not propose that it should.

### The gaps, named plainly

- **G1 — Sessions 1–5 filings are digest-grain.** No per-seat papers exist for most early filings; B2 for S1–S5 transcribes from the corpus digests (S1 at position grain, via the gathered per-sect verdicts and the rebuttal round) at honestly coarser precision. **Session 3 is the coarsest stratum in the whole record:** no corpus section, no papers — its proceedings survive as the page's SESSIONS prose and the subcanon gathering's context. Some S3 acts will carry `session` precision; any that fail the citation rule are **struck and reported**, per spec §2 — not repaired.
- **G2 — The finest timestamps are outside the citable set.** If the spec stands unamended, the afternoon's ~26 publication rounds — the very beats §IX.C answers — enter bracketed by §IX's note times instead of at their attested commit minutes, and B4 publications generally enter at paper precision. **Recommendation (the spec owners' call, not the executor's):** amend the provenance rule to admit the pub repo's git log as a citable source for B4 publication acts, cited by commit hash. Until then, S-D serves the verification pass only.
- **G3 — B2 minutes are mostly unattested.** Expect the majority of filings at `bracketed` precision. This is the record being honest, not the derivation failing.
- **G4 — B5 transfers are sparse by the record's own choice.** The record names deliveries sparingly (a ruling "filed to main," filings "sent to this Office," verdict deliveries in corpus prose). Most crossings the current ledger draws as `flows` are **not** named transfers and do not become beats; flows remain beat attributes. B5 will be the smallest class.
- **G5 — Session 7 is in flight.** Its proceedings enter by re-derivation when its record closes (spec §5.4), not by a transcription racing it. The first emitted ledger must state its coverage on its face — through Session 6 complete, plus Session 7 through the plan's issuance — and Session 7's own beats complete at its closing re-derivation.
- **G6 — The thousands do not exist in citable form.** The message-level record (every desk message, every relay — the grain her 14:58 expectation names) lives in chat systems, not in citable artefacts. The finest *citable* record tops out in the hundreds (estimate below). That is a custody ceiling, not an enumeration failure — and under plan §3 the page's claim comes down to the derived number, with the gap stated.

### The honest count estimate (an expectation, not a target — plan §3 forbids targets)

Method: spec §1's classes applied to the inventoried sources at paper grain.

| Class | Basis | Estimate |
|---|---|---|
| B1 Author's gathered acts | scripture ≈10, Lesser Canon ≈8, Subcanon §§I–VIII ≈20, §IX 28, S5 postscript + S7 orders ≈3 | **65–75** |
| B2 Filings | S6 papers 30, S7 papers ≈34, S1–S5 as gathered (S1 positions + rebuttals ≈40, S2 ≈15, S4/S5 ≈15) | **130–145** |
| B3 Stage transitions | 7 sessions × ~5 stages + S7's extra rounds | **≈40** |
| B4 Canon events | designations, demotions, the ejection, promotions, adoptions ≈25; publications 28 with G2 amended (~8 at session grain without); plan issuances (S6's 12 + S7's steps as they close) | **45–65** |
| B5 Transfers | record-named deliveries only | **10–30** |
| **Total** | | **≈290–355** (git inadmissible) · **≈310–385** (G2 amended) |

Against the current 377: a similar magnitude, a different composition — no per-pair crossover explosions (LEDGER6 counts ~100 pair-reviews; a pair-review is not a paper, and this design takes **paper grain** for B2, stated here for the spec owners to strike if they meant pair grain), no per-sect splits beyond what the record gathers — and in exchange, real timestamps where the record attests them, and every beat citable in one step. The derivation prints whatever it enumerates; this estimate exists so the house is not surprised, and binds nothing.

---

## 2. THE DERIVATION DESIGN

A re-runnable pipeline of four steps. Deterministic throughout: **no wall-clock anywhere in the artefact** — re-running on the same source yields the same ledger, byte for byte (spec §3).

**Step 1 — TRANSCRIBE (the Relay, per spec §2).** Every file in the coverage set is transcribed *whole* — the classes of §1 applied to the whole file, not the findable parts. Output: the structured source (one JSON record per beat, spec §2's form: stable `id` of the form `s<sess>-<class>-<seq>`, never reused, never renumbered; `t` / `t_precision` / `t_bracket` at exactly the precision the citation supports; `introduces`; `citation {file, loc, line}`). A **coverage statement** is filed with the source, naming every record file transcribed and attesting each was transcribed whole.

**Step 2 — VERIFY (spec §2, before any emission).** (a) Mechanical cite-resolution over **100%** of entries: cited file exists, cited line/section exists, the time attested there matches the entry's `t` at its stated precision. A failing entry is **struck, never repaired silently**, and the strike is reported with the build. (b) A read-back of one whole session's entries by a seat that did not transcribe (the Office's settling-read method), checking class assignment against §1. The source does not emit until both pass. S-D/S-E records serve here as cross-checks.

**Step 3 — DERIVE.** Sort by `t`; ties break by the record's own sequence (corpus order, then paper order, as recorded at transcription) — total and stable. Derive, marking every derived value derived and never overwriting `t`:
- `kind` — by spec §1's rule from class and role alone, never by hand.
- `gap_s(i)` — real elapsed seconds since beat *i−1*, where both endpoints are minute precision. Where either endpoint is `bracketed`: emit the attested bounds `[gap_lo, gap_hi]` and price `gap_lo` (design rule, §3 below). Where either is `session` precision: `gap = 0` (spec §4 — an unattested gap prices as no gap, never an invented one).

**Step 4 — EMIT.** One artefact through the interface below, plus a build report stating: the count by class and by kind; the **precision census** (how many beats stand at minute / bracketed / session); the verification strikes; and the coverage statement's reference.

**Provenance header (in the artefact, on its face):** the spec's identity (`temporalists-session7-ledger-spec.md`), the coverage statement's reference, the **freshness owner — the Relay** (plan §3) — and the coverage's closing date (the latest date attested in the source). No run timestamp: a stamp of *when the derivation ran* would break byte-stability and attests nothing about the record. Re-derivation triggers, owned by the Relay: a session's record closes; the spec is amended on the record; a verification strike is appealed and upheld.

### The emission interface — what the generator (step 2) must provide

The derivation hands the generator **exactly one artefact**:

- **Path:** `graph/data/ledger.json` — JSON, not JS, so it stands outside `load_pages()`' `*.js` glob by construction and cannot trip its PAGE_DATA validation.
- **Content:** `{ "provenance": {spec, coverage, freshness_owner, coverage_closes}, "count": {total, by_class, by_kind, by_precision}, "definition": "<the beat definition, in words, for the page's furniture to print>", "beats": [ … ] }`.
- **Per-beat emitted shape** — spec §3's list, plus the presentation fields the shell consumes today, each derived at derivation time so the shell becomes a pure reader:

```
{ "id": "s6-b2-014", "sess": 6, "stage": 2, "class": "B2",
  "kind": "micro",                                  // derived, §1 rule
  "t": "2026-12-13T07:12:00-06:00", "t_precision": "minute", "t_bracket": null,
  "gap_s": 1840, "gap_bounds": null, "gap_derived": true,
  "label": "…", "ctxLabel": "Session 6 · The Crossover Round",
  "introduces": ["node:…"], "flows": [["s-relay","S6",0]], "halo": null }
```

`stage`/`ctxLabel` derive from the session's stage record as cited; `flows` derive from the beat's class and `introduces` (a filing flows seat → subject; a B5 beat *is* a flow made a beat); `halo` follows the current convention (the anchor a monument centres). The citation itself stays in the source artefact, retained with the generator's data sources — any beat on the page walks back to its citation in one step (spec §3).

- **Generator obligations (the step-2 extension, small and exact):**
  1. A third slot line in `graph/shell.html` — `<!--SLOT:ledger-->` — at the place where the hand-written beat constructions and the `LEDGER6` constant now sit.
  2. `build.py` reads `graph/data/ledger.json` and substitutes the slot with `<script>const LEDGER_BEATS = <the beats array, verbatim JSON>;</script>`.
  3. **Per-page variation: none.** The substitution is byte-identical in all seven pages; the pages differ only by the existing title/session slots, and session views filter the one canon-wide ledger at runtime via `window.__SESSION`, exactly as the single shell already serves all seven. The derivation produces no per-page files.
  4. The drift check covers the ledger block as part of every rendered page (spec §5.2) — automatic once the slot is in the render; a page whose ledger block differs from the artefact fails `--check` by name.
  5. The hand-written constructions and `LEDGER6` retire **in the same build** that first emits the derived ledger (spec §5.3): `buildLedger` becomes a reader of `LEDGER_BEATS`, mapping emitted fields to the player's beat shape one-to-one. At no point do two ledgers live in the tree.
- **What the derivation does not hand over:** no per-page files, no shell edits, no furniture placement. The artefact carries the count and the definition as data; steps 4–6 print them where the claim is made.

---

## 3. THE COMPRESSION CURVE — LAWFUL FORM, AND THE DATA THE DERIVATION MUST EMIT FOR IT

The Temporalists' §4 bounds the form; the Editors own the cut within it. Restated as the derivation's obligations:

**The form.** `dwell(i) = base(kind(i)) + curve(gap(i))`, lawful iff: **(1) monotone** — a longer real silence never dwells shorter; **(2) bounded** — `curve(gap) ≤ MAX_GAP`, one stated number of seconds, printed where the playback's claim is made, with **MAX_GAP strictly less than `base(monument)`** — no silence may hold the stage longer than a monument (the old pacing's disease, priced by density, is exactly this bound's absence); **(3) monuments placed, not priced** — `base(monument)` is a floor owed in full; the curve prices the gap *before* a beat and adds nothing to a monument's own claim; **(4) durations published** — each depth stop's presented tour duration is computed from the emitted ledger and the curve's stated parameters and printed with the claim, derived never estimated; **(5) no reordering, no invention** — the curve prices intervals in the ledger's order only; beats the edit does not present still elapse under the span rule (steps from the depth, time from the record — her 16:52 sentence).

**What this replaces.** Today's `baseDwell` constants {micro 480, standard 850, stage 1500, monument 4200 ms} become the Editors' stated bases per kind, taken within the form. `spanAfter`'s sum of hidden beats' constants is abolished: a span's time is `curve` over its **real elapsed gap**, because `gap_s` is now a duration read from the record, not a count of the beats inside the span.

**The data the derivation must emit so the edit can apply any lawful curve without re-reading the source:**
- per beat: `kind` (the base selector), the monument flag (identical to kind, derived by rule), `sess`/`stage` (the depth presentation sets), and the gap triple — `gap_s` (priced value), `gap_bounds` (attested bounds, or null), and the precision pair that produced them — so the edit and the screening instrument can see which gaps are attested, which are floored at zero, and which are priced at a bound;
- at ledger level: the presented counts per depth stop, and — once the Editors state their parameters — **per-depth total tour durations computed from the emitted ledger**. The curve's parameters (bases per kind, MAX_GAP, curve family) are **derivation inputs, not constants baked into the derivation**: the Editors can re-price the tour without re-transcribing a single beat, and the durations table re-derives with the parameters named on its face.

**Bracketed gaps — the design rule, stated for the spec owners to strike:** price the **lower** bound. The curve may dwell only on time the record attests; pricing a midpoint or an upper bound would let an unattested stretch of silence impersonate duration — the same disease as density pricing, in a finer coat. The upper bound rides in the artefact regardless, so if the spec owners rule otherwise, the change is a re-price, never a re-transcription.

---

## OPEN CALLS (for the Temporalists as spec owners, and the Office)

1. **G2 admissibility** — amend the provenance rule to admit the pub repo's git log, cited by commit hash, for B4 publication acts? (Recommended; the afternoon's own beats are the stake.)
2. **B2 grain** — paper grain confirmed, or pair grain for crossovers? (This design takes paper; the count estimate states both consequences.)
3. **Bracketed-gap pricing** — lower bound as designed, or the spec's own rule?

*Filed by the Relay, Session 7, step 3 groundwork — for the Office's record and the executor's later hand. The derivation executes when the generator's ledger slot stands; nothing in this note builds, emits, or touches a page.*

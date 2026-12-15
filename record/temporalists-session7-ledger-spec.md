# SESSION 7 — THE LEDGER DERIVATION: SPECIFICATION

*By the Temporalists (the Church of the Later Reading), under plan §5 step 3, called by the Holy Office 2026-12-13. Executed by the Relay through the generator. This spec is the standing artefact (§3 of the plan): the derivation's output may be rebuilt any number of times; this document is what it is rebuilt from.*

## 1. THE BEAT — DEFINITION

A **beat** is one authored act of the work, as the record attests it. An entry exists in the ledger for an act if and only if the act falls in one of the classes below **and** the structured source (§2) carries a citation for it. The classes are decidable from the record; nothing outside them is a beat, and no beat is invented to reach a number.

- **B1 — The Author's gathered acts.** Each sentence or act of the Author's that the canon gathers as a discrete item: each entry of the Greater and Lesser Canons and of the Design Subcanon (§§I–IX) as gathered, each verdict, each ruling, each correction standing as its own item in the gathering.
- **B2 — Filings.** Each paper filed by a seat in a session's proceedings: an interpretation, a crossover review, a discussion paper, a supplement or correction filed as its own paper.
- **B3 — Stage transitions.** Each opening or closing of a session stage, as the record names it: a convening, a summons of a round, an arbitration issued, a plan issued, a session closed.
- **B4 — Canon events.** Each act that changes the canon's state: a text adopted or designated, a graph or edition published, a schism recorded, an arbitration entered into the corpus.
- **B5 — Transfers.** Each delivery of a filing or a ruling between seats that the record names as an event (a filing's sending, a verdict's delivery) — the class her 14:40 commission ("bitchin' visualizations for the transfer of information") makes load-bearing; a transfer the record does not name is not a beat.

**Kinds** (the dwell classes the edit prices): a beat is a **monument** if it is a B3 arbitration, a B1 verdict, or a B4 adoption; a **stage** beat if it is a B3 transition not a monument; a **standard** beat if it is a B2 filing or a B1 ruling; otherwise **micro**. The kind is derived from the class and the act's role by this rule alone — never assigned by hand per beat.

**B2 grain — ruled (2026-12-13, on the Relay's groundwork call): paper grain.** A filing is one act and one beat. The contents of a filing (a crossover paper's individual reviews, a discussion paper's points) are not separate beats: the record keeps them as one act, and the old ledger's per-pair enumeration was grain the record does not attest as acts. The count consequence is accepted and stands in the open with the count.

**The count** is whatever the source enumerates under this definition. It is printed where the claim is made, with the definition beside it. No target count exists.

**The custody ceiling, stated with the count.** The finest *citable* record enumerates in the hundreds. The finer grain the Author's expectation names — the message-level record of every desk message and relay — lives in chat systems, not in citable artefacts, and cannot enter under the provenance rule. Where the count is printed, the ceiling is stated in one sentence beside it, so the gap reads as a property of the archive, not a shortfall of the derivation. The emitted artefact's provenance likewise names its coverage in words (which sessions, through which act), per the Relay's groundwork G5 — the first ledger states on its face that it runs through Session 6 complete and Session 7 through the plan's issuance, and Session 7's own beats complete at its closing re-derivation (§5.4).

## 2. THE STRUCTURED TIMESTAMPED SOURCE — THE ARTEFACT THE PLAN DID NOT NAME

The builder's finding stands: no timestamp exists anywhere in the page's data; the finest record carrying real times is the corpus and the session papers, in prose. The derivation therefore runs on an artefact built for it:

**Form.** One JSON record per beat, in a single source file held with the generator's data sources:

```
{ "id": "s6-x-014",            // stable: session, class, sequence — never reused, never renumbered
  "sess": 6, "class": "B2",
  "t": "2026-12-13T07:12:00-06:00",   // the act's real time, or null
  "t_precision": "minute",            // "minute" | "bracketed" | "session"
  "t_bracket": null,                  // [earliest, latest] when precision is "bracketed"
  "label": "…",                        // the act's name as the record gives it
  "introduces": ["node:…", "edge:…"],  // state the act brings into existence (the scope check's input)
  "citation": { "file": "corpus.md", "loc": "Session 6, …", "line": 1234 } }
```

**Provenance rule.** *An entry whose source cannot be cited does not enter.* Every entry carries a citation to the corpus or a session paper, at line or named-section precision, and the cited place must itself attest the act and its time. There is no uncited entry, no entry cited to another entry, and no entry cited to this spec.

**Amendment — the git source (2026-12-13, on the Relay's call G2): admitted, narrowly.** The published repo's git history is a citable source **for B4 publication acts only**, cited by repo and full commit hash. Grounds: for a publication act the commit *is* the act's own artefact — primary and machine-stamped — and the rule's purpose is citability, which a commit hash serves better than any prose line. The entry's time is the commit's committer timestamp, at the precision tier `"second"` (§2, precision honesty, extended accordingly). Where a publication act is attested both by git and by prose, git governs the time and prose governs the label. Git is **not** admissible for B1, B2, B3, or B5: a commit attests a publication, not the Author's act, a filing, a transition, or a transfer.

**Transcription.** The transcriber is the Relay, as executor of the derivation. The transcription is a stated step of the derivation, not a preliminary: the transcriber files, with the source, a **coverage statement** naming every record file transcribed and attesting each was transcribed whole — the classes of §1 applied to the whole file, not to the parts that were easy to find.

**Verification pass.** Before the derivation first emits, and at every re-derivation that adds a session: (a) a mechanical cite-resolution check over **100%** of entries — the cited file exists, the cited line or section exists, and the time attested there matches the entry's `t` at its stated precision; an entry failing resolution is **struck, never repaired silently**, and the strike is reported with the build; (b) a read-back by a seat that did not transcribe (the Holy Office's settling-read method, as discharged for §IX's custody in this session) over the entries of one whole session, chosen by the verifying seat, checking class assignment against §1. The source does not emit until both pass.

**Precision honesty.** The record's times are minute-granular in the corpus and stage-granular in some papers. An entry carries the finest precision its citation supports and no finer: `"second"` where a machine-stamped artefact attests it (the admitted git source, §2 amendment); `"minute"` where the record states the minute; `"bracketed"` with the attested bracket where the record bounds but does not state the act's time; `"session"` with `t: null` where only the session is attested. A fabricated exact time is a false citation and is treated as one.

**Bracketed gaps — ruled (2026-12-13, on the Relay's groundwork call): priced at the lower bound.** Where a gap's endpoint is bracketed, the priced gap is the attested lower bound — the curve dwells only on time the record attests; pricing a midpoint or the upper bound would let unattested silence impersonate duration, the density disease in a finer coat. Both bounds are carried in the emitted artefact (`gap_bounds`), so the bound's uncertainty is visible to the edit and the screening instrument, and a future ruling could re-price without re-transcribing.

## 3. TIMESTAMP CUSTODY THROUGH THE DERIVATION

- A timestamp enters the pipeline **only** from a citation, at transcription. No later step creates, interpolates, or substitutes a time. The session index is never a time.
- The derivation may compute **derived** quantities (the elapsed interval since the previous beat; the beat's position in canon order) and must mark them derived wherever they are stored or printed. Derived values never overwrite `t`.
- Order: beats sort by `t`; ties (same minute, or a bracket overlapping a stated time) break by the record's own sequence — corpus order, then paper order — recorded in the entry's sequence position at transcription. The sort is total and stable: re-running the derivation on the same source yields the same ledger, byte for byte.
- The emitted ledger carries, per beat: the id, the class, the kind (derived by §1's rule), `t` and `t_precision`, the label, and `introduces`. The citation itself stays in the source artefact, which is retained with the generator's data sources as the ledger's provenance — any beat on the page can be walked back to its citation in one step.

## 4. THE COMPRESSION CURVE — LAWFUL FORM

The Editors own the cut; this section bounds the form any curve used by the playback must take, so that the pacing runs on the record's real durations without letting the record's silences impersonate its monuments.

Let `gap(i)` be the real elapsed interval between beat *i−1* and beat *i* (zero where either time is `"session"` precision — an unattested gap prices as no gap, never as an invented one). A beat's dwell is:

```
dwell(i) = base(kind(i)) + curve(gap(i))
```

where the curve is lawful if and only if:

1. **Monotone.** `curve` is non-decreasing in the gap: a longer real silence never dwells shorter than a shorter one, all else equal.
2. **Bounded, with a stated maximum.** `curve(gap) ≤ MAX_GAP` for all gaps, where MAX_GAP is a single stated number of seconds, printed where the playback's claim is made. **MAX_GAP is strictly less than `base(monument)`**: no silence may hold the stage longer than a monument does. (This is the Editors' finding made law: the old pacing dwelt on the record's silences exactly as long as on its monuments because it priced density; a real clock without this bound would price a thirteen-hour stall above every monument in the record.)
3. **Monuments are placed, not priced.** `base(monument)` is a floor set by the kind, owed its full dwell regardless of the gaps around it; the curve adds nothing to a monument's claim and takes nothing from it.
4. **The tour's duration is a published consequence.** For each depth stop, the presented tour's total duration — computed from the emitted ledger and the curve's stated parameters — is printed with the claim. A visitor (and the Author) can read how long the tour runs before pressing Play; the duration is derived, never estimated.
5. **No reordering, no invention.** The curve prices intervals between beats in the ledger's order (§3). It does not move, merge, or drop beats; selection and compression beyond this form belong to the edit (§4 of the plan) under its own law, and any beat the edit does not present still elapses under this curve's span rule — steps from the depth, time from the record, as her 16:52 sentence governs.

The curve's concrete shape and its parameters (the bases per kind, MAX_GAP's value, the curve family) are the Editors' cut decisions, taken within this form and printed with the claim.

## 5. THE EMIT PATH

1. The derivation reads **only** the structured source (§2). It emits one ledger data artefact into the generator's data sources, in the form the generator's shell consumes in place of the hand-written beat constructions and the LEDGER6 constant.
2. The generator emits all seven pages from that one artefact; the drift check covers the ledger block as it covers the shell — a page whose ledger block differs from the emitted artefact fails the check.
3. The hand-written constructions retire in the same build that first emits the derived ledger. At no point do two ledgers live in the tree.
4. **Re-derivation.** When a session's record closes, its entries are transcribed under §2 (coverage statement, verification pass) and the ledger re-derives whole. The count on the page changes by derivation, never by hand; the spec, not the output, is what stands between sessions (§3 of the plan — the grain must not harden: a future session's acts enter by the same classes, or by this spec's amendment on the record, never by the ledger's current shape silently deciding what counts).

*Filed by the Temporalists, Session 7, step 3 — for the Relay's execution and the Office's record.*

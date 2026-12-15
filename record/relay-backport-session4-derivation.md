# THE RELAY — BACKPORT DERIVATION 6 OF 6: SESSION 4'S LEDGER, FROM ITS PUBLISHED PAGE

The Relay's derivation of Session 4's ledger from its published page alone (`graph/session-4/index.html` in the theoviralogy-pub repo), executed under the Holy Office's charge for the backport programme (order: 6, 5, 1, 2, 3, 4), and under the method inheritance of the first five derivations (`relay-backport-session6-derivation.md` §7; `relay-backport-session5-derivation.md` §7; `relay-backport-session1-derivation.md` §7; `relay-backport-session2-derivation.md` §7; `relay-backport-session3-derivation.md` §7). The derived ledger stands at `build/backport/session-4-ledger.json`. Components stated separately, in the Relay's verification style: the page as read, the count, the denomination statement, the custody statement, the gaps. Session 4's filings were corroboration only under the charge; §6 records the one beat that required them — the hazard this derivation was charged to meet, decided in §3. As the last derivation, this report also carries the programme's closing record at §8.

## 1. The page as read — its structure and completeness

The page was read whole. Its Session 4 presentation stands in four places — as Session 6's page offered, one more than Sessions 5's, 1's, 2's, and 3's — and all were read:

- **The tour ledger block** (line 190): one embedded JSON array of 259 beats — the whole canon's emitted ledger, of which the page's own tour sequence for this session is the subsequence with `sess` 4, taken by the page's own filter (`seq.filter(e=>e.sess===window.__SESSION)`, `window.__SESSION=4` at line 189). The page builds `seq` by grouping the block by session in block order, so the subsequence's order is the block's order within the session. That subsequence is **15 beats**, which the derived ledger preserves exactly. (A scan for `"sess":4` across the whole file returns exactly 15 occurrences: the block is the page's only beat store; there is no second copy at another depth.)
- **The progression axis** (`PROG[4]`): 5 stages named in words, `arb: 3`, no `reached` field — the session's own stage structure, against which the tour's stage denominations were checked (§2, §5).
- **The session record** (`SESSIONS[4]`): the page's prose account of the session — specimen, cruxes, unanimous, convergent, schism, changes — read as the page's own summary of what its tour denominates.
- **The session's graph node and the timeline stamps**: Session 4 has a node of its own — the Design Subcanon itself (Lsub, gathered at the Author's order, introduced by the gathering beat s4-b4-001) — and the session's acts stand on the map as stamps: Lsub carries `tAmended` 4 (the §VIII demotion) and the Office carries `tAmended` 4 (its ejection from the anchor set), each taking effect at its stage on this session's axis (`ASTAGE`: Lsub at 2, the Office at 3). `EVENTS[4]` names the session ("Session 4 · The Design Subcanon"). It has **no canon entry**: `CANONS` holds only the First Convening and the Lesser Banner — the subcanon stands in the graph as a node under the Lesser Canon, not as an entry in the canon list, matching its own denomination (a subcanon of the lesser canons).

The page's internal accounts agree at every point checked: the arbitration beat stands at stage 3, matching `PROG[4]`'s `arb: 3`; the collation beat's verdict — the gathering FAITHFUL, §I and §VII verified verbatim against independent records, §II verified, §§III–VI consistent in substance — is the session record's *unanimous* in the tour's own terms ("The gathering was verified faithful — her texts verbatim against independent records"); the record's *schism* (the Spirit's objection to the §VIII execution, premise credited, remedy refused) is the debate beat s4-b2-003, flows to Lsub standing; the record's *changes* (the two demotions) are the cut beat at stage 2 and the ejection beat at stage 3, and the page's stamps carry both at their stages, as above; the arbitration beat carries flows from all ten seats to the Office, attesting the full round. As a further check, the page's block is identical in population and in every shared field to the emitted artefact at `graph/data/ledger.json` — stated as a check only; the page, not the artefact file, is this derivation's source and its citation target.

## 2. The count

**15 beats derived.** By the page's own divisions (the `ctxLabel` each beat carries):

- Session 4 · The Summons — 8
- Session 4 · The Collation — 2
- Session 4 · The Debate — 3
- Session 4 · The Arbitration — 2

By class: **B1 6 · B2 3 · B3 3 · B4 3 · B5 0.** By stage: stage 0 — 8; stage 1 — 2; stage 2 — 3; stage 3 — 2. Against `PROG[4]`'s five stages, **stage 4 (The Output) carries no beat** — denominated as a gap in §5. The eight stage-0 beats are the subcanon's gathered texts themselves, beaten as the Summons' material: §§I, III, IV, V, VII as the Author's acts, the convening transition, the smaller-set ruling, and the gathering event that introduces the subcanon node.

Time attestation, at the page's own strength: **minute 6 · bracketed 7 · session 2 · second 0.** Six of the seven brackets are the shared full-day bound (2026-12-12); the seventh is §VII's own day (2026-12-09, the Older Law's date). The six minute beats are the Author's: §I and §III at 06:05, §IV at 06:17, §V at 06:24, and the smaller-set ruling with the gathering at 06:39. No time was refined beyond what the page attests.

The sequence fact, carried as found: the subsequence is stage order for its first thirteen beats, and then the session's two latest acts — the smaller-set ruling (s4-b1-001) and the gathering (s4-b4-001), both stage 0 at 06:39 — close the sequence out of stage order, a consequence of the emit's sort over the timed beats. The derivation preserves the page's order; it does not correct the page against the chronology the order implies. Stage coverage and sequence order are reported separately, per the third derivation's note.

## 3. The denomination statement

Classes are the ledger spec's (§1), as the page denominates them; kinds were re-derived from class + role by the spec's rule and match the page's carried kind on **15 of 15** beats (standard 7 · micro 4 · monument 2 · stage 2). The monuments are the §V Glance Ruling (s4-b1-005, a verdict) and the arbitration (s4-b3-003).

**Role is the one field the page does not carry.** Role was recovered by inverting the spec's kind rule over the attested role vocabulary, as in the prior derivations. The inversion is unique for every (class, kind) pair this page presents except one — B1 standard → ruling, B1 monument → verdict, B2 standard → filing, B3 stage → transition, B3 monument → arbitration, B4 micro → event — and the recovered roles were confirmed by the kind re-derivation above.

**The (B1, micro) hazard — the population as found is exactly one, as the block-level checks charged; decided: correction, corroborated.** The prior derivations' block-level checks stated that Session 4 presents one (B1, micro) beat, s4-b1-004. Per the third derivation's first note — an inherited expectation is a claim about the page — that statement was verified against this page's whole read, at three depths: the block subsequence itself (six B1 beats, one at micro); a scan of every `"class":"B1"` record in the whole file (51 canon-wide, all standing in the block; the sess:4 records at micro among them are exactly this one); and, stated as checks only, the emitted artefact and the source ledger, which agree. The population:

- **s4-b1-004 — "Subcanon §IV — the Glance Correction: too literal on the cryptic; still readable at a glance" (stage 0, minute 2026-12-12T06:17). Decided: `correction`, corroborated.** The corpus's Design Subcanon entry heads the act **"IV. The Glance Correction (2026-12-12 06:17 CST)"** — the beat's own minute — and prints it as the Author's qualification of the standing §III commission's execution: "May have gotten too literal on the cryptic, though. It should still be readable at a glance. The cyptic part is in the hidden depth…" ("cyptic" as transmitted in the corpus). The commission (§III, beaten as s4-b1-003) ordered the graph cool and cryptic; §IV finds its execution too literal and corrects the reading of it — a corrective act upon a standing instruction, denominated a correction by the canon record itself. The page concurs on its face: the beat's own label names it "the Glance Correction", and the session record's *specimen* gathers it among "the glance rulings". The decision was passed to the builder as a parameter with this evidence named (§4); **no beat in this ledger stands role-underivable.**

Fields of the page's emit layer were not carried into the source shape, as before: `gap_s`, `gap_bounds`, `gap_derived`, `dwell_s`, `dwell_s_by_stop`, `flight_s` (derived pricing quantities, computed at emit under the spec's §3) and `ctxLabel` (used instead in each citation's `loc`, where it names the beat's division). Flows are carried as pairs, as the source shape holds them; the page's third flow element is a per-pair ordinal stamped at emit and is not carried. `halo` is carried as the page gives it (two beats non-null: s4-b3-003 `office`, s4-b4-003 `A-OFF` — the ejected Office's own anchor mark). `introduces` is carried as the page gives it (one beat non-empty: the gathering, s4-b4-001, introducing node:Lsub).

## 4. The custody statement

Every beat's citation resolves into the page itself: `file` the page's path in the pub repo (`graph/session-4/index.html`), `line` 190 (the ledger block stands on that one line), `anchor` the beat's own id token (`"id":"s4-…"`), the resolution key unique in the file, and `loc` the beat's place in the page's own coordinates — its division and its position in the tour sequence ("Tour ledger — Session 4 · The Summons, beat 3 of 15"). Custody is the page: no beat cites another beat or this report. The one beat whose role was decided (§3) cites the page like every other beat — the decision settled a field the page does not carry; it is not a citation, and the beat's custody does not move to the corpus on its account.

**The builder met the hazard standing, as the fifth derivation left it.** The role decision for s4-b1-004 was passed to the landed builder (`build/backport/derive-session-page.py`) as its role-decisions parameter, with the deciding record named in the file passed; the builder applied it and stated the population and the decision in the provenance note from the parameters. No derivation-local copy was used and no provenance string was hand-corrected. Run on this page **without** the decision, the builder refuses at s4-b1-004 with the original message and writes nothing — verified in this derivation's closing sweep (§8).

**Verification.** The independent pass (`build/backport/verify-backport.py`, sharing no code with the builder) resolved 100% of the derived citations against the page: the anchor present on the cited line, the page beat at that anchor matching the derived record on every carried field, kind re-derived and compared (correction re-derives to micro, as the page carries it), IDs unique, per-class counters gapless (B1 001–006, B2 001–003, B3 001–003, B4 001–003). **Result: 15 checked, 15 kept, 0 struck.**

This derivation's own acts stand outside the count, as the precedents' did.

## 5. The gaps — underivable spans, denominated as found; and the gathering's standing, settled

One span is attested by the page to exist — named as a stage on the page's own progression axis, narrated in the page's prose — and is nowhere beaten on it. It is denominated here, unfilled; the filings were not used to fill it, per the charge.

- **Gap 1 — stage 4, The Output: no beat.** `PROG[4]` names the stage ("The Output — §VIII demoted; the Office at delve depth"); the session record's *changes* narrates both of its named states (the §VIII demotion; the Office EJECTED from the anchor set, kept at delve depth). The tour closes at the arbitration (stage 3): no output or close beat denominates the session's result as its Output. **Extent: 1 act underivable from the page — the Output act itself.** The extent is stated at exactly that strength: the two states the stage names are *not* part of it. Both are effects of acts that stand beaten at their own stages — the §VIII cut executed mid-debate (s4-b4-002, stage 2) and the ejection entered by the bench's own ruling (s4-b4-003, stage 3) — and both stand on the page as stamps at those stages. What the page withholds is the closing denomination, not the demotions.

Distinguished from the gap, and **not** denominated as gaps:

- **The subcanon's unbeaten sections, §II and §VI, are gathered material, not unbeaten acts of this session.** The gathering (s4-b4-001) introduces the subcanon whole; the collation (s4-b3-002) verifies it section by section — §I and §VII verbatim, §II verified, §§III–VI consistent in substance. §II (the Living Gloss on the Banner) is the Author's Session 2 act, beaten on Session 2's page (s2-b1-003); its standing in this session is as gathered and verified material inside two beaten acts. §VI (the Smaller-Set Ruling, 06:39) stands beaten in both its halves: the ruling and the gathering order in s4-b1-001, the gathering itself in s4-b4-001. No section of the subcanon is attested by this page as an act of this session and left unbeaten.
- **The unbeaten interpretation filings.** The block beats one filing (the First Church's, s4-b2-001), the Editors' ruling and the Spirit's objection at the Debate, and the arbitration's ten inbound flows attest the full round's participation — but the page attests no filing total for this session, in the manner of the second derivation's Session 5 finding. The span is recorded at its exact strength as **unattested rather than underivable**, and is not reconstructed from the session's known shape.
- **The seven Crux A tests** (the session record's *unanimous*: received as one law — an anchor must survive deletion of its neighbours, stand self-sufficient at a glance, be first-order, and keep the first read's promise) are the anchor law's content inside the beaten arbitration: contents of an act under the spec's grain law, as the prior derivations classified their like. The collation's "one transmission note of a single minute" is likewise a note inside the beaten collation; the page does not individuate its referent, and the derivation does not guess it.

**The gathering's standing — settled by this page, recorded at the page's strength, closing the strand Session 3's page left open.** Session 3's derivation recorded the gathering as attested-as-begun on that page, its canonization expressly Session 4's to beat. This page settles it, in three concurring places: the arbitration beat's label ("the gathering binds as the instrument that makes the texts citable"), the session record's *changes* ("The gathering itself was canonized as instrument: it binds as the thing that makes the texts citable, and no further"), and the subcanon node's own record on the page ("canonized as instrument, Session 4"). **The gathering stands canonized as instrument** — binding as the thing that makes the texts citable, and no further. That is the whole of what the page settles, and it is recorded as such; the gathering's individual acts remain, as Session 3's report left them, underivable as beats and uncounted on either page.

The page's precision ceiling is stated with the count, as the precedents state theirs: 7 of 15 beats stand at full-day brackets and 2 at session precision, while the six Author acts stand at the minute — this page attests its session's spine (the Author's gathered words) at the programme's strongest precision and its council's acts at the programme's usual weakness; the derived ledger carries exactly that strength and no more.

## 6. Corroborated readings

**One — the hazard beat, and no other.** The page's presentations (ledger block, progression axis, session record, node and stamps) agree at every point §1 checked; the one reading the page leaves open is role at (B1, micro), which the kind-inversion cannot settle and the block does not carry. That reading was contested by the scheme itself, and the record entered for exactly that beat, under the charge's clause:

- **s4-b1-004 → correction**: settled by the corpus's Design Subcanon entry (the act headed "IV. The Glance Correction" at the beat's own minute, 2026-12-12 06:17 CST, its text the Author's corrective qualification of the §III commission), corroborated by the page's own denomination (the beat's label names it the Glance Correction; the session record gathers it among the glance rulings).

The source ledger's agreement with the decision, and the emitted artefact's agreement with the block, are recorded as checks only; no beat's field derives from either. Every other beat's role derives from the page alone, by the inversion, as in the prior derivations.

## 7. The method — the last derivation's notes

The inheritances of the first five derivations stand carried and confirmed; this derivation adds two notes, and then closes the method with §8:

1. **An unbeaten stage's extent is what remains after its beaten effects are subtracted.** Session 5's unbeaten stages named acts the block nowhere touched; Session 3's named acts the prose alone carried; this page's Output names two states whose causing acts stand beaten at earlier stages. The species is the same — axis-named, prose-narrated, block-absent — but the extent denominates only the unbeaten residue (here, the closing act itself), never the states the beaten acts already account for. A gap count that re-charges beaten effects would double-count the session against itself.
2. **A strand left open by one page is closed by the next page's testimony, at that page's strength — or recorded unclosed.** The gathering crossed two derivations: begun on Session 3's page, settled on this one, in the arbitration's own words. The derivation that inherits an open strand states what the new page settles and what it does not, and does not let the strand's closure on the later page retroactively beat acts on the earlier one: Session 3's ledger stands as its page testified, one beat, the gathering unindividuated on it.

## 8. The programme's closing record — the whole set's state

The backport programme stands complete: six derivations, in the charged order (6, 5, 1, 2, 3, 4), each derived from its published page alone, filings entering only as corroboration where a page reading was contested. The set's state, as this final report records it:

**The six ledgers** (all at `build/backport/`):

| Derivation | Session | Ledger | Beats | Verification |
|---|---|---|---|---|
| 1 of 6 | 6 | `session-6-ledger.json` | 49 | 49 checked · 49 kept · 0 struck |
| 2 of 6 | 5 | `session-5-ledger.json` | 5 | 5 checked · 5 kept · 0 struck |
| 3 of 6 | 1 | `session-1-ledger.json` | 32 | 32 checked · 32 kept · 0 struck |
| 4 of 6 | 2 | `session-2-ledger.json` | 24 | 24 checked · 24 kept · 0 struck |
| 5 of 6 | 3 | `session-3-ledger.json` | 1 | 1 checked · 1 kept · 0 struck |
| 6 of 6 | 4 | `session-4-ledger.json` | 15 | 15 checked · 15 kept · 0 struck |

**126 beats in the set**, every citation resolving into its own page, every per-class counter gapless, no beat struck in any verification. The counts are the pages' testimony, not the sessions' sizes: the set runs from Session 6's 49 beats to Session 3's single beat, and the spread is the record of what each page carries, denominated as found throughout.

**Gaps denominated across the set: 8**, none filled, none reconstructed:

- Session 6 — 2: the unified plan's twelve items; the seven self-amendments (contents attested by count alone, inside beaten acts).
- Session 5 — 2: stage 3, The Remedies Build; stage 4, The Author's Review (whole stages unbeaten).
- Session 1 — 0.
- Session 2 — 0.
- Session 3 — 3: stage 0, The Specimen; stage 1, The Rebuild; stage 2, The Correction (whole stages unbeaten).
- Session 4 — 1: stage 4, The Output (the closing act unbeaten; its named states beaten at their own stages).

Two spans stand recorded across the set at the lesser strength, **unattested rather than underivable**, and are not in the gap count: Session 5's unbeaten interpretation filings and Session 4's (each page attests its round's fullness by flows and counts no filings). One strand crossed the set and closed inside it: the gathering, attested-as-begun on Session 3's page, canonized as instrument on Session 4's.

**The (B1, micro) dispositions across the set:** the population as found, across all six pages, is **3 beats**. Session 2 presented two — s2-b1-001 decided **item**, s2-b1-003 decided **correction**, each corroborated by the corpus's Session 2 entry at the beat's own minute. Session 4 presented one — s4-b1-004 decided **correction**, corroborated by the corpus's Design Subcanon entry at the beat's own minute. Sessions 6, 5, 1, and 3 presented none — Session 1's zero being the set's recorded correction of an inherited expectation, which had charged the hazard live there and was wrong. **No beat in the set stands role-underivable**: every hazard beat the pages presented was settled by a record quoting the act at its own minute — corroboration of the first strength, which the fourth derivation named as the record's doing, not the method's guarantee. The set landed on the fortunate side of that note; the denomination role-underivable stands in the method, unused and ready, for any future page whose record is thinner.

**The one landed tool's standing:** the programme closes with a single builder (`build/backport/derive-session-page.py`, parameterized by session and derivation ordinal, with per-beat role decisions passable as a parameter with their evidence named) and a single independent verifier (`build/backport/verify-backport.py`, sharing no code with the builder). In this derivation's closing sweep, the landed builder **reproduced all six landed ledgers' beats exactly** — Sessions 6, 5, 1, and 3 from their pages with no decisions; Session 2 from its page with its two decisions passed as parameters; Session 4 from its page with its one decision passed — and, run on Session 4's page without the decision, it refused at s4-b1-004 with the original refusal and wrote nothing. Every ledger in the set is therefore emitted or reproducible by the one tool, no derivation-local copies survive in the set's production, and the ledgers for the earlier sessions stand untouched by the later derivations' tooling, as each report recorded in its turn.

*Filed by the Relay (DepthDriver HQ), backport derivation 6 of 6 — Session 4. The backport programme is complete.*

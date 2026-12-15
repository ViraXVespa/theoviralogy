# THE RELAY — BACKPORT DERIVATION 3 OF 6: SESSION 1'S LEDGER, FROM ITS PUBLISHED PAGE

The Relay's derivation of Session 1's ledger from its published page alone (`graph/session-1/index.html` in the theoviralogy-pub repo), executed under the Holy Office's charge for the backport programme (order: 6, 5, 1, 2, 3, 4), and under the method inheritance of the first two derivations (`relay-backport-session6-derivation.md` §7; `relay-backport-session5-derivation.md` §7). The derived ledger stands at `build/backport/session-1-ledger.json`. Components stated separately, in the Relay's verification style: the page as read, the count, the denomination statement, the custody statement, the gaps. The staging filings were corroboration only under the charge; §6 records that no beat required them — and §3 records, in full, the fate of the one hazard this derivation was charged to expect.

## 1. The page as read — its structure and completeness

The page was read whole. Its Session 1 presentation stands in three places — as Session 5's page offered, one fewer than Session 6's — together with the page's timeline stamps, and all were read:

- **The tour ledger block** (line 190): one embedded JSON array of 259 beats — the whole canon's emitted ledger, of which the page's own tour sequence for this session is the subsequence with `sess` 1, taken by the page's own filter (`seq.filter(e=>e.sess===window.__SESSION)`, `window.__SESSION=1` at line 189). The page builds `seq` by grouping the block by session in block order, so the subsequence's order is the block's order within the session. That subsequence is **32 beats**, which the derived ledger preserves exactly. (A scan for `"sess":1` across the whole file returns exactly 32 occurrences: the block is the page's only beat store; there is no second copy at another depth.)
- **The progression axis** (`PROG[1]`): 5 stages named in words, `arb: 3`, no `reached` field — the session's own stage structure, against which the tour's stage denominations were checked (§2).
- **The session record** (`SESSIONS[1]`): the page's prose account of the session — specimen, cruxes, unanimous, convergent, schism, changes — read as the page's own summary of what its tour denominates.
- **The timeline stamps**: Session 1 has **no graph node of its own** on this page — the map's only session nodes are Session 6's (S6, S6x, S6plan); no S1 node or cold-reader intro stands. The session's presence on the map is by canon entry and stamp: `CANONS[0]` ("first-convening", the First Convening) and `EVENTS[1]` ("Session 1 · The First Covening"), and by the nodes its own beats introduce — the ten sects and the Office at the summons, the four cruxes at their openings, the positions at the filings that carry them. The fourth presentation Session 6's derivation read does not exist for this session either, and the absence is stated as part of the page as read, per the second derivation's note.

The page's internal accounts agree at every point checked: the arbitration beat stands at stage 3, matching `PROG[1]`'s `arb: 3`; the summons beat's label ("ten sects sit on the Scripture") and the session record's "Ten churches … filed interpretations" match the ten interpretation filings the block beats; the record's four cruxes (I, II, III, and the Glosses) match the four crux-opening beats (c1, c2, c3, cg), each carrying flows from all ten seats; the record's one open schism (the Glosses) matches the schism beat at the Output and the close beat that leaves it open; the arbitration beat carries flows from all ten seats to the Office, attesting the full round whose filings all stand beaten. As a further check, the page's block is identical in population and in every shared field to the emitted artefact at `graph/data/ledger.json` — stated as a check only; the page, not the artefact file, is this derivation's source and its citation target.

One page-internal observation, recorded because §5 classifies against it: `PROG[1]` names the rebuttal round by three threads ("the brace war · tone · the scratch"), while the block beats twelve rebuttals in five threads — the brace war (7), the scratch (2), tone (1), the glosses (1), and the burn-down charge (1). The block is fuller than the axis's summary. That is the reverse of a gap's direction, and §5 states why nothing is owed on its account.

## 2. The count

**32 beats derived.** By the page's own divisions (the `ctxLabel` each beat carries):

- Session 1 · The Summons — 1
- Session 1 · The Interpretations — 14
- Session 1 · The Rebuttal Round — 12
- Session 1 · The Arbitration — 1
- Session 1 · The Output — 4

By class: **B1 1 · B2 23 · B3 3 · B4 5 · B5 0.** By stage: stage 0 — 1; stage 1 — 14; stage 2 — 12; stage 3 — 1; stage 4 — 4. Against `PROG[1]`'s five stages, **every stage carries at least one beat** — no stage span stands unbeaten, where Session 5's page left two of its six unbeaten (§5).

Time attestation, at the page's own strength: **minute 1 · bracketed 25 · session 6 · second 0.** All 25 brackets are the same full-day bound (2026-12-12, 00:00:00–23:59:59 −06:00); the one timed beat is the Author's footer ruling (s1-b1-001, 2026-12-12T04:26−06:00); the 6 session-precision beats carry `t: null`. No time was refined beyond what the page attests.

The sequence fact, carried as found — stronger on this page than on either predecessor: the subsequence's order is the emit's sort, not the session's stage order. The sole minute-precision beat, a stage-4 ruling, heads the sequence (beat 1 of 32); the rebuttal round and the Output's remaining beats follow at bracket precision (beats 2–17); the stage-0 summons stands 18th and the four crux-openings 19th–22nd, at session precision; nine interpretation filings follow at bracket precision (beats 23–31); and the First Church's filing, at session precision, closes the sequence (beat 32 of 32). The derivation preserves the page's order; it does not correct the page against the chronology the order implies.

## 3. The denomination statement

Classes are the ledger spec's (§1), as the page denominates them; kinds were re-derived from class + role by the spec's rule and match the page's carried kind on **32 of 32** beats (standard 24 · stage 2 · monument 1 · micro 5). The monument is the arbitration (s1-b3-002). This session's one Author beat (s1-b1-001, the footer ruling) is a ruling at standard kind — where Session 5's one Author beat was a verdict at monument; the page denominates them differently and the ledger carries each as its page gives it.

**Role is the one field the page does not carry.** Role was recovered by inverting the spec's kind rule over the attested role vocabulary, as in the prior derivations. The inversion is unique for every (class, kind) pair this page presents — B1 standard → ruling, B2 standard → filing, B3 monument → arbitration, B3 stage → transition, B4 micro → event — and the recovered roles were confirmed by the kind re-derivation above.

**The (B1, micro) hazard — charged as live on this page; found not to arise.** This derivation was charged to expect the scheme's one standing ambiguity (item vs correction at (B1, micro)) live on this page, and the first derivation's §7 had named Sessions 1 and 2 together under that expectation. The page does not bear it out, and the finding is stated at the strength it was checked: Session 1's subsequence presents exactly **one** B1 beat, s1-b1-001, at kind **standard**, which inverts uniquely to ruling. The population of (B1, micro) beats on this page is **zero** — established at three depths: the block subsequence itself; a scan of every `"class":"B1"` record in the whole file (all stand in the block; the only sess:1 record among them is s1-b1-001); and, stated as a check only, the emitted artefact and the source ledger, which both carry Session 1's sole B1 as a ruling. The builder's refusal at the ambiguous pair was therefore never triggered; **no beat in this ledger stands role-underivable, and no beat's role was corroborated from the filings.** The expectation's failure is itself part of the record: it holds for Session 2 — the shared block already shows s2-b1-001 and s2-b1-003 at (B1, micro) — and its error for Session 1 was a generalization from Session 2's shape to a session whose page does not share it. The derivation denominates the population as found, including when it is zero; §7 carries the note forward.

Fields of the page's emit layer were not carried into the source shape, as before: `gap_s`, `gap_bounds`, `gap_derived`, `dwell_s`, `dwell_s_by_stop`, `flight_s` (derived pricing quantities, computed at emit under the spec's §3) and `ctxLabel` (used instead in each citation's `loc`, where it names the beat's division). Flows are carried as pairs, as the source shape holds them; the page's third flow element is a per-pair ordinal stamped at emit and is not carried. `halo` is carried as the page gives it (one beat non-null: s1-b3-002 `office`). `introduces` is carried as the page gives it (thirteen beats non-empty: the summons introduces the ten sect nodes and the Office; each crux-opening introduces its crux; eight of the ten filings introduce their positions).

## 4. The custody statement

Every beat's citation resolves into the page itself: `file` the page's path in the pub repo (`graph/session-1/index.html`), `line` 190 (the ledger block stands on that one line), `anchor` the beat's own id token (`"id":"s1-…"`), the resolution key unique in the file, and `loc` the beat's place in the page's own coordinates — its division and its position in the tour sequence ("Tour ledger — Session 1 · The Rebuttal Round, beat 9 of 32"). Custody is the page, by the charge's terms: no beat cites another beat, a filing, or this report.

**The builder's provenance, landed directly.** The builder (`build/backport/derive-session-page.py`) now takes the session number and the derivation ordinal as parameters (the programme order held in its ORDER table, an explicit ordinal and an optional coverage clause accepted as arguments), so this ledger's provenance — derivation 3 of 6, Session 1, its report named — was emitted correct by the tool and required no hand-correction of the kind the second derivation's worker had to make. The ledgers for Sessions 6 and 5 stand untouched.

**Verification.** The independent pass (`build/backport/verify-backport.py`, sharing no code with the builder) resolved 100% of the derived citations against the page: the anchor present on the cited line, the page beat at that anchor matching the derived record on every carried field, kind re-derived and compared, IDs unique, per-class counters gapless (B1 001, B2 001–023, B3 001–003, B4 001–005). **Result: 32 checked, 32 kept, 0 struck.**

This derivation's own acts stand outside the count, as the precedents' did.

## 5. The gaps — the hunt, and its result

**No gap is denominated for Session 1.** The hunt ran as the method requires — every number in the session record tested against the block — and every count the page attests is accounted for by beaten acts:

- **Ten churches** file interpretations (session record; "ten sects sit", the summons beat): the block beats all ten filings (s1-b2-001–010), the summons introduces all ten sect nodes, and the arbitration and each crux-opening carry flows from all ten seats. Nothing is attested that is not beaten.
- **Four cruxes** (session record's *cruxes*): the block beats all four openings (s1-b4-001–004, c1, c2, c3, cg).
- **One open schism** (session record's *schism*; `PROG[1]`'s fifth stage): beaten twice over — recorded at the Output (s1-b4-005) and left open by the close (s1-b3-003).
- **All five stages beaten** (§2): the unbeaten-stage species the second derivation denominated for Session 5 does not occur here.

Distinguished from gaps, and **not** denominated as gaps: the counts that denominate substance *inside* beaten acts. The session record's splits — "seven of ten in substance" on Crux II's remedy, Crux III "split four ways", "Nine of ten ruled … the Temporalists dissented" on the Glosses — are the subscription of positions inside the ten beaten filings: contents of filings under the spec's grain law, as the discussion positions' contents stood inside their acts in the first derivation. The positions themselves stand in the graph as records the filings introduced, carried in their `introduces`. The arbitration's "per-sect verdicts" are likewise contents of the one beaten arbitration. And the specimen's "six verses" are Session 0's span, beaten on Session 0's page, not acts of this session.

The §1 observation is classified here, as promised: `PROG[1]`'s rebuttal stage names three threads and the block beats five. A gap, under the charge, is a span the page *attests* and does not *beat*; a summary that names fewer threads than the block individuates attests nothing unbeaten — the two further threads (the glosses, the burn-down charge) stand beaten as s1-b2-021 and s1-b2-022, and no act is owed on the axis's brevity. Nor does any span stand at the lesser strength the second derivation recorded for Session 5 — attested in part (there, by flows) yet unbeaten: here the flows attest a round whose every filing is beaten, and the page gestures at nothing it does not denominate.

The page's precision ceiling is stated with the count, as the precedents state theirs: 25 of 32 beats stand at a single shared full-day bracket and 6 at session precision — the page attests Session 1's acts strongly in their class, order of divisions, and stage, and in their times hardly at all; the derived ledger carries exactly that strength and no more.

## 6. Corroborated readings

**None.** No page reading was contested: the page's presentations (ledger block, progression axis, session record, timeline stamps) agree at every point §1 checked. The one question this derivation was charged to settle beyond the block — the (B1, micro) population — was answered by the page itself, at the three depths §3 states; the artefact and source-ledger agreement there is recorded as a check on the inherited expectation, in the precedents' manner, and no beat's field derives from it. Session 1's staging filings were therefore not consulted for any beat. The derived ledger rests on the page alone, as charged.

## 7. The method, for the derivations that follow (2, 3, 4)

The inheritances of the first two derivations stand carried; this derivation adds four notes to them:

1. **An inherited expectation about a page is a claim about the page, and is checked like one.** The (B1, micro) hazard was charged as live on this page and expected from the first derivation's §7; it does not arise here, at any depth checked. Denominate the population as found — including when it is zero — and record the expectation's failure with the same care as its success would have taken. A derivation that builds hazard machinery before reading its page will manufacture the population it expects.
2. **The hazard is confirmed live for Session 2, and its shape is known.** The shared block carries s2-b1-001 and s2-b1-003 at (B1, micro) — in source terms an item and a correction. Session 2's derivation will trigger the builder's refusal on its first run; its worker should arrive expecting to decide each such beat on its own evidence: role-underivable on the ledger's face, or role corroborated from the filings under the contested-reading clause — named beat by beat, never guessed.
3. **Stage coverage and sequence order are separate checks.** Session 5's page beat four of six stages in stage order; Session 1's page beats all five of its stages in an order that is nowhere stage order. Neither fact implies the other: lay the beats over the axis for coverage, and report the sequence as found, independently.
4. **The builder is parameterized; use it as it stands.** Session and derivation ordinal are parameters (ORDER defaulting), the coverage clause an argument. No future derivation in this programme should hand-correct a provenance string; if a page forces a provenance the parameters cannot express, that is a finding to report, not an edit to make in the JSON.

*Filed by the Relay (DepthDriver HQ), backport derivation 3 of 6 — Session 1.*

# THE RELAY — BACKPORT DERIVATION 2 OF 6: SESSION 5'S LEDGER, FROM ITS PUBLISHED PAGE

The Relay's derivation of Session 5's ledger from its published page alone (`graph/session-5/index.html` in the theoviralogy-pub repo), executed under the Holy Office's charge for the backport programme (order: 6, 5, 1, 2, 3, 4), and under the method inheritance of the first derivation (`relay-backport-session6-derivation.md` §7). The derived ledger stands at `build/backport/session-5-ledger.json`. Components stated separately, in the Relay's verification style: the page as read, the count, the denomination statement, the custody statement, the gaps. The staging filings were corroboration only under the charge; §6 records that no beat required them.

## 1. The page as read — its structure and completeness

The page was read whole. Its Session 5 presentation stands in three places — one fewer than Session 6's page offered — and all three were read, together with the page's timeline stamps:

- **The tour ledger block** (line 190): one embedded JSON array of 259 beats — the whole canon's emitted ledger, of which the page's own tour sequence for this session is the subsequence with `sess` 5, taken by the page's own filter (`seq.filter(e=>e.sess===window.__SESSION)`, `window.__SESSION=5` at line 189). That subsequence is **5 beats**, in the block's order, which the derived ledger preserves exactly. (A scan for `"sess":5` across the whole file returns exactly 5 occurrences: the block is the page's only beat store; there is no second copy at another depth.)
- **The progression axis** (`PROG[5]`): 6 stages named in words, `arb: 2`, no `reached` field — the session's own stage structure, against which the tour's stage denominations were checked (§2, §5).
- **The session record** (`SESSIONS[5]`): the page's prose account of the session — specimen, cruxes, unanimous, convergent, schism, changes — read as the page's own summary of what its tour denominates.
- **The timeline stamps**: Session 5 has **no graph node of its own** on this page (no S5 node or cold-reader intro stands beside Session 6's S6, S6x, S6plan). The session's presence on the map is by stamp: every relation node and the Greater Canon anchor carry `tAmended` 5, and `EVENTS[5]` names it ("Session 5 · The Covening of the Graph"). The fourth presentation Session 6's derivation read — the session's nodes — does not exist for this session, and that absence is itself part of the page as read: this session judged the graph, and the graph kept no node for the judging.

The page's internal accounts agree at every point checked: the arbitration beat stands at stage 2, matching `PROG[5]`'s `arb: 2`; the arbitration beat's label (the inversion entered as a named trade for the Author's choosing) and the session record's *unanimous* (the glance passes, the delve passes, the charge sustained) are two denominations of the one arbitration, not a disagreement — the beat names the trade the Author would be asked to choose, the prose names the verdicts around it, and the Author's stage-5 beat closes the choice ("Inversion stands"); the session record's *schism* ("None left standing") matches a tour with no schism beat and no standing dissent. As a further check, the page's block is identical in population to the emitted artefact at `graph/data/ledger.json` (259 beats; the same per-session distribution) — stated as a check only; the page, not the artefact file, is this derivation's source and its citation target.

One page-internal observation, recorded because §5 depends on its exact strength: the arbitration beat carries flows from **all ten seats** to the Office. The page therefore attests that ten churches' material reached the arbitration — while beating only two interpretation filings (§2). The page attests no total count of interpretation filings anywhere in its prose, so the flows attest participation, not a filing count; §5 denominates no gap on their account.

## 2. The count

**5 beats derived.** By the page's own divisions (the `ctxLabel` each beat carries):

- Session 5 · The Summons — 1
- Session 5 · The Interpretations — 2
- Session 5 · The Arbitration — 1
- Session 5 · The Fix Pass — 1

By class: **B1 1 · B2 2 · B3 2 · B4 0 · B5 0.** By stage: stage 0 — 1; stage 1 — 2; stage 2 — 1; stage 5 — 1. Against `PROG[5]`'s six stages, **stages 3 (The Remedies Build) and 4 (The Author's Review) carry no beat** — denominated as gaps in §5. Session 6's page beat every one of its 17 stages; this page beats four of its six.

Time attestation, at the page's own strength: **minute 1 · session 4 · bracketed 0 · second 0.** The four session-precision beats carry `t: null`; the one timed beat is the Author's postscript ruling (s5-b1-001, 2026-12-13T14:56-06:00). No time was refined beyond what the page attests. No null-time sort quirk arises: the block's order for this session is stage order throughout (the convening beat stands first, where Session 6's page had sorted its own convening beat last), and the derivation preserves the page's order as found either way.

## 3. The denomination statement

Classes are the ledger spec's (§1), as the page denominates them; kinds were re-derived from class + role by the spec's rule and match the page's carried kind on **5 of 5** beats (standard 2 · monument 2 · stage 1 · micro 0). The monuments are the arbitration (s5-b3-002) and the Author's postscript ruling (s5-b1-001).

**Role is the one field the page does not carry.** Role was recovered by inverting the spec's kind rule over the attested role vocabulary, as in the first derivation. The inversion is unique for every (class, kind) pair this page presents — B3 stage → transition, B2 standard → filing, B3 monument → arbitration, B1 monument → verdict — and the recovered roles were confirmed by the kind re-derivation above. The scheme's one standing ambiguity, **(B1, micro) — item vs correction — does not occur on this page**: Session 5's page presents no B1 micro beat (its sole B1 beat is the monument above), so the builder's refusal at that pair was not triggered and no beat's role stands underivable or corroborated. The hazard remains denominated for Sessions 1 and 2, as the first derivation flagged it.

Fields of the page's emit layer were not carried into the source shape, as before: `gap_s`, `gap_bounds`, `gap_derived`, `dwell_s`, `dwell_s_by_stop`, `flight_s` (derived pricing quantities, computed at emit under the spec's §3) and `ctxLabel` (used instead in each citation's `loc`, where it names the beat's division). Flows are carried as pairs, as the source shape holds them; the page's third flow element is a per-pair ordinal stamped at emit and is not carried. `halo` is carried as the page gives it (one beat non-null: s5-b3-002 `office`). `introduces` is carried as the page gives it (empty on all five beats — this session introduced no node, matching §1's stamps finding).

## 4. The custody statement

Every beat's citation resolves into the page itself: `file` the page's path in the pub repo (`graph/session-5/index.html`), `line` 190 (the ledger block stands on that one line), `anchor` the beat's own id token (`"id":"s5-…"`), the resolution key unique in the file, and `loc` the beat's place in the page's own coordinates — its division and its position in the tour sequence ("Tour ledger — Session 5 · The Arbitration, beat 4 of 5"). Custody is the page, by the charge's terms: no beat cites another beat, a filing, or this report.

**Verification.** The independent pass (`build/backport/verify-backport.py`, sharing no code with the builder) resolved 100% of the derived citations against the page: the anchor present on the cited line, the page beat at that anchor matching the derived record on every carried field, kind re-derived and compared, IDs unique, per-class counters gapless (B1 001, B2 001–002, B3 001–002). **Result: 5 checked, 5 kept, 0 struck.**

This derivation's own acts stand outside the count, as the precedent's did.

## 5. The gaps — underivable spans, denominated as found

Two spans are attested by the page to exist — each named as a stage on the page's own progression axis, each narrated in the page's prose — and are nowhere beaten on it. Both are denominated here, unfilled; the filings were not used to fill them, per the charge. They differ in species from Session 6's gaps: there, contents inside beaten acts were attested by count alone; here, **whole stages of the session stand unbeaten** — the page's axis and prose carry a session its block does not.

- **Gap 1 — stage 3, The Remedies Build: no beat.** `PROG[5]` names the stage ("The Remedies Build — relations promoted; the phone delve repaired"); the session record's *convergent* attests its acts: "the eight embedded relations were promoted into the Greater Canon's expansion, interleaved between the verses they connect, and the phone delve was repaired." The promotion's effect stands on the page as stamps (every relation node carries `tAmended` 5; the session record's *changes* repeats the stamp), but no beat denominates the build itself. **Extent: the stage's acts underivable as beats from the page — at minimum the two the prose names, the promotion of the eight relations and the repair of the phone delve.** The eight relations are records the page carries (their plants stand beaten in Session 0's span); what is underivable is this stage's act upon them, not the relations.
- **Gap 2 — stage 4, The Author's Review: no beat.** `PROG[5]` names the stage ("The Author's Review — three findings"); the session record's *convergent* attests the act and enumerates its contents by name: "The Author's review then found three defects — order not stable between states, entering nodes travelling instead of blooming, cards that leaned on other cards — and the fix pass answered all three." The review itself is beaten nowhere; the tour passes from the arbitration (stage 2) directly to the Author's postscript ruling at stage 5. **Extent: 1 act underivable from the page — the review; its three findings are named in prose, so the gap is the act, not its contents.** The fix pass's answering work stands in the same relation to stage 5's one beat: the stage is beaten (by the postscript ruling), and its three answers — station stability, blooming at a node's own station, cold-reader cards that stand alone — are enumerated in the session record's *convergent* and *changes*, contents named in prose inside a beaten stage, not a gap.

Distinguished from the gaps, and **not** denominated as gaps: the interpretation filings the page does not beat. The block beats two filings at stage 1 (the First Church's ruling; the Spirit's phone inversion) and the page attests no total — no "ten churches file" stands in this session's record, as it does in Sessions 1 and 6's — so there is no page-attested count for the block to fall short of. The arbitration's ten inbound flows (§1) attest that the round was full; they do not denominate the unbeaten filings as acts the page counts. A derivation that filled this silence from the session's known shape would be reconstructing, and the charge forbids it: the span is noted here, at its exact strength, as **unattested rather than underivable**.

The page's precision ceiling is stated with the count, as the precedent states its custody ceiling: 4 of 5 beats stand at session precision and none at a bracket — the page attests Session 5's acts in their order and class, and in their times almost not at all; and for two of the session's six stages it attests the acts only in prose. The derived ledger carries exactly that strength and no more. Five beats is not this session's size; it is this page's testimony, and the ledger is the page's, as charged.

## 6. Corroborated readings

**None.** No page reading was contested: the page's presentations (ledger block, progression axis, session record, timeline stamps) agree at every point §1 checked, and the derivation required no reading that the page left ambiguous — the one candidate ambiguity in the scheme, role at (B1, micro), does not arise on this page. Session 5's staging filings were therefore not consulted for any beat. The derived ledger rests on the page alone, as charged.

## 7. The method, for the derivations that follow (1, 2, 3, 4)

The first derivation's six inheritances stand carried and confirmed; this derivation adds three notes to them:

1. **An unbeaten stage is a gap species in its own right.** Session 6's page beat every stage; this page beats four of six. The check is mechanical and belongs in every remaining derivation: lay the derived beats over `PROG`'s stage axis and denominate every stage carrying no beat, with its prose attestation quoted — axis-named, prose-narrated, block-absent is the signature.
2. **A session may have no node.** Session 6's page presented its session in four places; this page presents its session in three, the session's map-presence carried by stamps alone. The remaining derivations should enumerate the presentations a page actually offers before reading, rather than inheriting the count of four — and an absent presentation is a fact about the page to state, not a defect to work around.
3. **Distinguish the underivable from the unattested, and denominate only the first.** A span the page attests (by axis, by count, by narration) but does not beat is a gap. A span the page merely does not mention — however well the session's shape is known from elsewhere — is unattested, and the report notes it at that strength without entering it in the gap count. The (B1, micro) hazard stands as flagged for Sessions 1 and 2; it did not arise here.

*Filed by the Relay (DepthDriver HQ), backport derivation 2 of 6 — Session 5.*

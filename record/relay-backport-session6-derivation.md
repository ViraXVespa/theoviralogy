# THE RELAY — BACKPORT DERIVATION 1 OF 6: SESSION 6'S LEDGER, FROM ITS PUBLISHED PAGE

The Relay's derivation of Session 6's ledger from its published page alone (`graph/session-6/index.html` in the theoviralogy-pub repo), executed under the Holy Office's charge for the backport programme (order: 6, 5, 1, 2, 3, 4). The derived ledger stands at `build/backport/session-6-ledger.json`. Components stated separately, in the Relay's verification style: the page as read, the count, the denomination statement, the custody statement, the gaps. The staging filings were corroboration only under the charge; §6 records that no beat required them.

## 1. The page as read — its structure and completeness

The page was read whole. Its Session 6 presentation stands in four places, and all four were read:

- **The tour ledger block** (line 190): one embedded JSON array of 259 beats — the whole canon's emitted ledger, of which the page's own tour sequence for this session is the subsequence with `sess` 6, taken by the page's own filter (`seq.filter(e=>e.sess===window.__SESSION)`, `window.__SESSION=6` at line 189). That subsequence is **49 beats**, in the block's order, which the derived ledger preserves exactly. (A scan for `"sess":6` across the file returns exactly 49 occurrences: the block is the page's only beat store; there is no second copy at another depth.)
- **The progression axis** (`PROG[6]`): 17 stages named in words, `arb: 15`, `reached: 16` — the session's own stage structure, against which the tour's stage denominations were checked (§2).
- **The session record** (`SESSIONS[6]`): the page's prose account of the session — specimen, cruxes, unanimous, convergent, schism, changes — read as the page's own summary of what its tour denominates.
- **The session's three graph nodes** (S6, S6x, S6plan) and their cold-reader intros: the session, its crossover round, and its output as the map presents them.

The page's internal accounts agree at every point checked: the interpretations filings number ten rulings plus the Editors' joint correction (the prose's "ten" counts rulings; the correction is the eleventh filing, and the round's close beat reads "10 of 10 seats collated"); the crossover sets number ten and the supplements two, as the prose states; the discussion positions number ten of ten; the arbitration beat stands at stage 15, matching `PROG[6]`'s `arb: 15`; `reached: 16` matches the final stage beaten. As a further check, the page's block is identical in population and in every shared field to the emitted artefact at `graph/data/ledger.json` — stated as a check only; the page, not the artefact file, is this derivation's source and its citation target.

## 2. The count

**49 beats derived.** By the page's own divisions (the `ctxLabel` each beat carries):

- The Summons — 4
- The Interpretations — 15
- The Crossover Round — 14
- The Combined Discussion — 12
- The Arbitration — 2
- The Output — 2

By class: **B1 3 · B2 33 · B3 8 · B4 4 · B5 1.** By stage: stage 0 — 4; stage 1 — 15; stages 2–11 — 1 each (the ten crossover sets, one stage per seat, as `PROG[6]` names them); stage 12 — 1; stage 13 — 2; stage 14 — 12; stage 15 — 2; stage 16 — 2. Every one of `PROG[6]`'s 17 stages carries at least one beat: no stage span stands unbeaten.

Time attestation, at the page's own strength: **minute 5 · second 1 · bracketed 38 · session 5.** All 38 brackets are full-day bounds (9 on 2026-12-12, 29 on 2026-12-13); the 5 session-precision beats carry `t: null`. No time was refined beyond what the page attests.

One sequence fact, carried as found: the page's emitted order places s6-b1-001 — the Author's order convening the session, session-precision, without a time — at the tour sequence's end (beat 49 of 49), a consequence of the emit's sort over null-time beats. The derivation preserves the page's order; it does not correct the page against the chronology the order implies.

## 3. The denomination statement

Classes are the ledger spec's (§1), as the page denominates them; kinds were re-derived from class + role by the spec's rule and match the page's carried kind on **49 of 49** beats (standard 36 · stage 7 · monument 2 · micro 4). The monuments are the arbitration (s6-b3-008) and the plan's adoption (s6-b4-003).

**Role is the one field the page does not carry.** The emitted block carries `class` and the derived `kind`; the source shape carries `role`, from which kind derives. Role was therefore recovered by inverting the spec's kind rule over the attested role vocabulary (verdict / ruling / item / correction; filing; arbitration / transition; adoption / event; delivery). The inversion is unique for every (class, kind) pair this page presents — B1 standard → ruling, B3 monument → arbitration, B4 monument → adoption, B4 micro → event, B2 standard → filing, B3 stage → transition, B5 micro → delivery — and the recovered roles were confirmed by the kind re-derivation above. The scheme's one standing ambiguity, **(B1, micro) — item vs correction** — does not occur on this page: Session 6's page presents no B1 micro beat. It is denominated here because the later derivations will meet it (§7).

Fields of the page's emit layer were not carried into the source shape: `gap_s`, `gap_bounds`, `gap_derived`, `dwell_s`, `dwell_s_by_stop`, `flight_s` (derived pricing quantities, computed at emit under the spec's §3) and `ctxLabel` (used instead in each citation's `loc`, where it names the beat's division). Flows are carried as pairs, as the source shape holds them; the page's third flow element is a per-pair ordinal stamped at emit (the n-th flow between that ordered pair across the ledger) and is not carried. `halo` is carried as the page gives it (two beats non-null: s6-b3-008 `office`, s6-b4-003 `S6plan`). `introduces` is carried as the page gives it (three beats non-empty: the S6, S6x, and S6plan node introductions).

## 4. The custody statement

Every beat's citation resolves into the page itself: `file` the page's path in the pub repo (`graph/session-6/index.html`), `line` 190 (the ledger block stands on that one line), `anchor` the beat's own id token (`"id":"s6-…"`), the resolution key unique in the file, and `loc` the beat's place in the page's own coordinates — its division and its position in the tour sequence ("Tour ledger — Session 6 · The Crossover Round, beat 23 of 49"). Custody is the page, by the charge's terms: the earlier derivation's citations (to the corpus and the session papers) were not imported, and no beat cites another beat or this report.

**Verification.** An independent pass (`build/backport/verify-backport.py`, sharing no code with the builder) resolved 100% of the derived citations against the page: the anchor present on the cited line, the page beat at that anchor matching the derived record on every carried field, kind re-derived and compared, IDs unique, per-class counters gapless (B1 001–003, B2 001–033, B3 001–008, B4 001–004, B5 001). **Result: 49 checked, 49 kept, 0 struck.**

This derivation's own acts stand outside the count, as the precedent's did. One beat deserves its distinction stated: s6-b4-004 ("The pages publish") is Session 6's own output beat as its page presents it — the session's publication, attested by the page at second precision — not any act of this backport.

## 5. The gaps — underivable spans, denominated as found

Two spans are attested by the page to exist and are nowhere enumerated on it. Both are denominated here, unfilled; the filings were not used to fill them, per the charge.

- **Gap 1 — the unified plan's twelve items.** Attested by count in three places on the page: the adoption beat's label ("The unified plan is filed — twelve items, born cited and row-keyed", s6-b4-003), the S6plan node ("twelve items · born cited and row-keyed"; its intro: "the honest content of this node is now the plan itself"), and the session record's *changes* ("the unified SPA plan filed — twelve items born cited and row-keyed, delivered to HQ's desk, the walk first among them"). The twelve items themselves — their texts, their rows, the dissent printed on the plan's face in its priced interrogative line — are nowhere on the page. **Extent: 12 item-level acts underivable from the page.** The adoption beat stands derived; what it adopted, at item grain, the page does not carry.
- **Gap 2 — the seven self-amendments.** Attested by count in the crossover round's close beat ("seven self-amendments on the record", s6-b3-005) and in the session record's *convergent* ("seven self-amendments on the record"). Which seats amended, and what each amendment changed, is nowhere on the page. **Extent: 7 acts underivable from the page.** The class is beat-bearing when the page individuates it — the one amendment the page does individuate, the Editors' joint correction, stands beaten as its own filing (s6-b2-011) — which is what makes the unindividuated seven a gap in the page rather than a grain of it.

Distinguished from the gaps, and **not** denominated as gaps: contents the standing grain law excludes from beat-hood. The ninety crossover reviews inside the ten B2 sets are filings' contents, excluded by the spec's B2 grain ruling in terms; the discussion positions' contents and the arbitration's internal settlements likewise stand inside their acts. Two of the discussion's settlements — the round's three instruments (the denomination rule, the initial-set test, the defaults law) and the retirement settlement — are at least enumerated by name in the session record's prose; gaps 1 and 2 are attested by count alone, not even by name, and that is the difference this section exists to state.

The page's precision ceiling is stated with the count, as the precedent states its custody ceiling: 38 of 49 beats stand at full-day brackets and 5 at session precision — the page attests Session 6's acts more strongly in their order and class than in their times, and the derived ledger carries exactly that strength and no more.

## 6. Corroborated readings

**None.** No page reading was contested: the page's four presentations (ledger block, progression axis, session record, nodes) agree at every point §1 checked, and the derivation required no reading that the page left ambiguous — the one candidate ambiguity in the scheme, role at (B1, micro), does not arise on this page. Session 6's staging filings were therefore not consulted for any beat. The derived ledger rests on the page alone, as charged.

## 7. The method, for the derivations that follow (5, 1, 2, 3, 4)

The method this derivation establishes, stated where the next derivations can inherit it:

1. **Read the page whole, in all its presentations, before beating anything.** The gaps live in the prose (the session record, the node intros), not in the block; a derivation that reads only the block will report no gaps and be wrong.
2. **The beat set is the page's own**: the block's subsequence for the page's `window.__SESSION`, in block order, preserved — including the emit sort's treatment of null-time beats, carried as found.
3. **Cross-check the page against itself** (PROG stage names and `arb`/`reached`, the session record's counts, the nodes) before deriving; a disagreement inside the page is a contested reading, and only then do the filings enter, as corroboration, named in the report.
4. **Role recovery by kind inversion has exactly one failure point**: (B1, micro). Sessions 1 and 2's pages present B1 beats at micro in the attested vocabulary (items and corrections both), so the inversion will fail there on its face. The builder refuses that pair rather than guessing. Each such beat must be denominated role-underivable in that derivation's ledger and report, or its role corroborated from the filings under the charge's contested-reading clause — decided per beat, and named either way.
5. **The gap species to hunt is the count-attested, unenumerated content** (here: twelve items, seven amendments). A page's prose counts what its block does not beat; every number in the session record that the block cannot account for is a gap candidate until classified — gap, or contents under the grain law, with the law cited for the classification.
6. **The verification pass re-runs unchanged** (`build/backport/verify-backport.py`): 100% cite-resolution against the page, kind re-derivation, counter gaplessness. No derived ledger lands without it.

*Filed by the Relay (DepthDriver HQ), backport derivation 1 of 6 — Session 6.*

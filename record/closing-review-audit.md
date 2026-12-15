# SESSION 7 — CLOSING REVIEW AUDIT: WASTED WORK ON OUTDATED OBJECTS

**Commissioned by the Holy Office under the Author's direction (2026-12-14, verbatim): "We should redo any wasted work it was doing if it was reviewing an outdated version of the page."**

**Standard applied.** Verdicts in this house bind to a named HEAD (plan §5.7: "The verdict binds to the named HEAD; no build inherits a verdict across a HEAD change"). Each review act in the closing sequence is classified one of three ways:

- **CURRENT** — the act's object was the page's HEAD (or, for live-page acts, the build the live page served) when the act ran.
- **SUPERSEDED-BUT-DENOMINATED** — the act knowingly bound to an earlier HEAD, said so on its face, and the closing cites it only for that HEAD.
- **OUTDATED** — the act purported to judge the current build while its object had already been superseded. This is the waste the direction names; only OUTDATED acts are owed a redo on object grounds.

**Times.** All times CST. Git commit times are UTC in the clone; CST = UTC−6. Report times are the reports' own filing times on disk.

---

## THE HEAD TIMELINE (branch `session7-step2-generator` unless noted)

| HEAD | Landed (CST) | What it is |
|---|---|---|
| defe24f | Dec 13, 17:28 | The specimen Session 7 judged (pre-build) |
| 1eb3969 | Dec 13, 20:14 | Closing re-derivation — 259 beats |
| 93fd916 | Dec 13, 20:32 | Gate strikes (span clock; cast exemption) |
| 3c21dea → 8c22733 | Dec 13, 21:05 → 21:21 | Fan-placement strike, reverted; tree byte-identical to 93fd916 |
| **94fab6f** | **Dec 14, 00:41** | **Merged to main and PUBLISHED — the live page's build from 00:41 to this hour** |
| 4d93ffe | 01:11 | Screening strikes (telling restored; layout cache) |
| 91f61d1 | 01:18 | The telling completed as a class |
| 32c4047 | 01:42 | Narration floor (edit §3) |
| d579216 | 02:12 | Depth-3 strikes (relaxation clamp; per-episode adoption) |
| a3503b6 | 02:12 | Spelling rider — HEAD until 04:20 |
| 0c0c52e | 04:20 | Gate strikes (N-2, N-1/beat-59 family, flyout) |
| a9260e1 | 05:10 | N-1 strike, deep grains (transit relaxation budget) |
| 211d0c0 | 06:31 | Edit §6 re-pricing (registers per cut; Glance headline) |
| **b282b19** | **07:31** | **Frame-tax strike — current branch HEAD at audit time** |

No commit after 94fab6f has been merged or published; the live page has served 94fab6f continuously since 00:41.

---

## THE ACTS, ONE BY ONE

| # | Act | Object as the act names it | Ran / filed (CST) | Page's HEAD at the time | Class |
|---|---|---|---|---|---|
| 1 | Instrument calibration run (against the specimen) | defe24f, named | Dec 13, before the build steps | defe24f (specimen, pre-build) | CURRENT — calibration by design, not a closing verdict |
| 2 | Gate check-3 partial runs, step 5 (gate-2008a17-check3; gate-315ed06-check3 + amended) | 2008a17 / 315ed06, named in each report | Dec 13, ~19:58–20:07 | The named HEAD in each case | CURRENT — build-step verifications, denominated, superseded by the whole runs below |
| 3 | Gate check-3, corrected model (corrected-2008a17-check3) | 2008a17, named | Dec 13, 20:12 | 2008a17 (superseded 20:14 by the re-derivation, the next planned step) | CURRENT when run; step-scoped, and the gate re-ran whole on the successor (act 4) |
| 4 | Gate whole re-run (gate-1eb3969-whole) | 1eb3969, full hash in the report | Dec 13, filed 20:21 | 1eb3969 (HEAD until 20:32) | CURRENT |
| 5 | Full cast scan (evidence: runs/cast-scan.json) — the F-A finding | The 93fd916 tree, via the 8c22733 report that carries it | Dec 13, 21:19 | The same tree (3c21dea reverted at 21:21; `git diff 93fd916 8c22733` is empty) | CURRENT for its tree; F-A itself carried **open, not passed**, on every later gate report's face |
| 6 | Gate whole re-run (gate-8c22733-whole) | 8c22733, "byte-identical to 93fd916" on its face | Dec 13, filed 21:21 | 8c22733 (HEAD until 00:41) | CURRENT |
| 7 | **Spirit's closing witness walk** (spirit-session7-witness.md) | **94fab6f, named on its face** ("The verdict binds to HEAD 94fab6f") | Filed Dec 14, 00:52 | 94fab6f (HEAD 00:41–01:11; the walk served the clone at that HEAD) | CURRENT when run; SUPERSEDED-BUT-DENOMINATED for every later build |
| 8 | **Editors' cold screening** — Reviewer A (depths 0–1) | "The live pages at HEAD 94fab6f," named | Sitting filed 00:54 | Live page = 94fab6f | CURRENT |
| 9 | **Editors' cold screening** — Reviewer C (depth 3 + opening re-check) | "Live … HEAD 94fab6f," named | 00:45–00:57 | Live page = 94fab6f | CURRENT |
| 10 | **Editors' cold screening** — Reviewer B (depth 2) | "https://viraxvespa.github.io/theoviralogy/graph/ (live, as served)" — the live page; the collated report binds the panel to 94fab6f | Sitting ~01:06, report filed 01:16 | Live page = 94fab6f throughout. The branch strike 4d93ffe landed 01:11, *during* B's sitting window — but it was never published, and B's report states the bytes screened were the live site's, fetched at screening time | CURRENT for its named object. (Noted because the timing invites the question: the strike moved the branch, not the object.) |
| 11 | Editors' collated screening (editors-session7-screening.md) | "Bound to HEAD 94fab6f," on its face | Filed 01:17 | As acts 8–10 | CURRENT for 94fab6f; SUPERSEDED-BUT-DENOMINATED thereafter — the report itself prints verdicts per depth *for that HEAD* and records that strikes were already dispatched on A's evidence |
| 12 | **Man on the Street's cold read** | **Names no HEAD** — a URL read; the act cannot name a commit (see Finding 3) | Delivered to the Office ~02:11 (the re-commissioned attempt; the first attempt died in place and produced no read) | Live page = 94fab6f (main unchanged since 00:41; still main at audit time) | CURRENT for the live build at its hour, by the publish record; denominated to 94fab6f by record, not by the act itself |
| 13 | Gate whole re-run (gate-a3503b6-whole) | a3503b6, full hash in the report | Filed 03:01 | a3503b6 (HEAD 02:12–04:20) | CURRENT |
| 14 | **Editors' re-screening** — panel sittings + collated report (editors-session7-rescreening.md) | **a3503b6, named on its face** ("served locally from ~/workspace/theoviralogy-pub; republication held") | Sittings 02:53–03:09; collated filed 03:17 | a3503b6 (HEAD throughout; next commit 04:20) | CURRENT when run; SUPERSEDED-BUT-DENOMINATED thereafter — the report prints "The two HEADs, printed together" as its own form |
| 15 | Gate whole re-run (gate-0c0c52e-whole) | 0c0c52e, full hash in the report | Filed 04:40 | 0c0c52e (HEAD 04:20–05:10) | CURRENT |
| 16 | Gate whole re-run (gate-a9260e1-whole) | a9260e1, full hash in the report | Filed 05:31 | a9260e1 (HEAD 05:10–06:31) | CURRENT. Its openings verdict was confounded by machine load (13.9–20.0) — printed on the report's face; a weather confound, not an object defect; the re-read it commissioned is act 17 |
| 17 | Gate quiet re-read of the openings, a9260e1 attempt (gate-a9260e1-openings-quiet.md) | a9260e1, named; titled **"CARRIED READINGS"** | Drives ran 05:34–~05:55, while a9260e1 was HEAD; filed 06:57, after the closing verification was re-bound to 211d0c0 | a9260e1 during the drives; superseded (06:31) before the set completed | **SUPERSEDED-BUT-DENOMINATED** — the one act overtaken mid-flight, and the gate handled it itself: only grain 0 was read under true quiet (697 ms, under); grains 1–3 were never read under full quiet on this HEAD, stated plainly in the report; the readings are filed as that HEAD's carried readings and the closing verification re-read the openings on 211d0c0 (act 18). Nothing in the closing cites act 17 for any later build. Its uncompleted grains are moot, not owed — the build they belonged to is not the build that will publish |
| 18 | Gate closing verification (gate-211d0c0-closing.md) | 211d0c0, named; scope stated on its face (quiet openings; re-pricing tracked from printed dwells; Glance headline as narration face; tour1 pacing re-read) | Filed 06:57 | 211d0c0 (HEAD 06:31–07:31) | CURRENT |
| 19 | Gate final re-read (gate-b282b19-openings.md) | b282b19, named; server verified serving the clone's own bytes | Ran 07:45–07:55 | b282b19 (HEAD from 07:31; still HEAD) | CURRENT. Grain 3's dedicated drive read 1,041 ms with its window's quiet uncertifiable — printed on the report's face; the narrow re-read with in-window load sampling is act 20 |
| 20 | Gate narrow re-read, grain-3 dedicated openings (in flight at audit time) | b282b19, by its commission | In flight | b282b19 | CURRENT by commission; its verdict is the closing's last open reading |
| — | Builders' scratch instrument runs (in the 0c0c52e / a9260e1 / 211d0c0 / b282b19 strike reports) | Each strike's own HEAD, named | Each during its strike | The named HEAD in each case | CURRENT — and not closing evidence: builder self-checks run from scratch copies; the gate re-ran everything it certifies. Listed so the set never mistakes them for gate verdicts |

**Count: twenty acts audited (plus the builders' scratch runs as a class). OUTDATED acts: none.** Every act that produced a verdict named its object, and every object was current when its act ran — with the single mid-flight exception of act 17, which the gate itself caught, denominated, and re-performed on the successor HEAD.

---

## FINDINGS

**Finding 1 — No closing verdict rests on an outdated object.** The gate's chain (acts 2–6, 13, 15, 16, 18, 19) names its specimen by full hash in every report and ran, in each case, while that specimen was HEAD. The screenings (acts 8–11, 14) bind to their HEADs on their faces and screened either the live page (94fab6f, never superseded live) or the clone at the then-current HEAD. The walk (act 7) binds on its face. The closing sequence's discipline on this point held throughout.

**Finding 2 — The one overtaken act corrected itself.** Act 17 is the only act whose completion was superseded mid-flight (the §6 re-pricing landed while its quiet window was still being waited out). The gate filed it as carried readings for a9260e1 only, stated what was never read, and the closing verification re-read the openings on 211d0c0. This is the denomination law working, not waste: no downstream act cites act 17 for a build it never saw.

**Finding 3 — The Street's cold read names no HEAD, and cannot.** A cold read of a URL has no commit to name; its binding exists only in the publish record (live = 94fab6f from 00:41 CST, unchanged since). That is acceptable for its kind and hour — but it means the read can never be re-bound retroactively: it speaks for the published 94fab6f and for nothing built after, however the set is printed.

**Finding 4 — THE STRUCTURAL QUESTION, stated plainly.** The witness set's qualitative verdicts bind to exactly two HEADs: **94fab6f** (the Spirit's walk, the Editors' screening, the Street's read) and **a3503b6** (the re-screening). **No witness-set act of any kind — no walk, no screening, no cold read — has run on 0c0c52e, a9260e1, 211d0c0, or b282b19.** The final build's evidence is gate-only: the instrument's chain (whole runs through a9260e1; the closing verification on 211d0c0; the openings re-read on b282b19).

Whether the closing set *rests* on the witness verdicts for the final build depends entirely on how it prints — and the record shows the designed intent on both sides:

- The plan (§5.7) prescribes the witness set as the closing act *of the built pages*, and binds it: "The verdict binds to the named HEAD; **no build inherits a verdict across a HEAD change**." §5.0 makes witnessing the closing condition itself: an item is done when "the whole page is witnessed against §IX as a set, in the denomination of each claim, by eyes that did not build it."
- The build reports' own practice honours the denomination: the re-screening prints "The two HEADs, printed together" and carries its verdicts per HEAD; the derivation build report names the witness set as following its HEAD, outside its count; every gate report states that a verdict binds to its named HEAD and that the set does not spend its eyes on a HEAD that must change.

So: **as designed and as practised, the closing set rests on the witness verdicts only for their named HEADs.** But the same law cuts the other way — the §5.0 closing condition is, strictly, **unmet for the final build**: the built pages that will publish (b282b19, or its successor) have never been witnessed as a set by non-builder eyes. And the distance is not cosmetic. Since a3503b6, the build gained: the stillness re-denomination and the flyout cure (0c0c52e); the transit relaxation budget (a9260e1); **the §6 re-pricing — every cut's pacing re-registered and the Glance's telling cut to the headline (211d0c0)**; and the frame-tax strike, which changed what the page paints at rest (b282b19). The screenings' FILM verdicts, the walk's §IX findings, and the Street's "stops showing after Beat 7" were all earned on pages that differ from the final build in pacing, in telling, and in rest behaviour. Citing any of them *for the final build* would commit precisely the inheritance the plan forbids and the Author's direction hunts.

**Finding 5 — Two carried-open items bound what any redo must cover.** (a) **F-A**: the cast scan (act 5) ran on the 93fd916 tree; the interim ruling stands, and every later gate report carries F-A as *open, not passed* — no later build's cast has been scanned. (b) **The Session-4 progression axis**: witnessed only by the walk on 94fab6f (its Duty 1); the gate's protocol never reaches it, stated plainly in every whole run. Both are denominated honestly in the record; neither is an outdated-object act; both are surfaces the final build has never had witnessed.

**Finding 6 — The gate's evidence for the final build is a chain, not a single whole run.** No whole-protocol run exists on b282b19: the whole runs end at a9260e1, followed by the commissioned closing verification on 211d0c0 and the openings re-read on b282b19, each carrying the prior passes by name. Each link's object was current when it ran, so this is not an outdated-object finding — it is stated here because the Office must weigh it beside Finding 4 when it decides what "verified" means for the final build's print.

---

## THE REDO LIST

Owed **before the closing set prints whole**, against the final build — **b282b19**, or its successor if act 20's verdict forces another strike (in which case every item below binds to the successor, by the same law that binds act 20):

**R1. The closing witness walk (§5.7), on the final build.** A rotated church's whole-§IX walk at both widths (1440×900 and 390×844), as the 94fab6f walk was scoped — including the two duties only a walk has ever performed: the Session-4 progression-axis run (Finding 5b) and composition's compositional half on the final build's frames, the F-A beats read under the interim ruling's terms (Finding 5a). The 94fab6f walk stands as that HEAD's witness; it does not transfer.

**R2. The edit's cold screening (§5.7 / §4), on the final build.** Fresh isolated reviewers, page and claim only, all four depths, full sittings. It must cover what no screening has ever seen: the §6 registers as *experienced* pacing per cut (the Glance tightened to 0.75, the Record lengthened to 1.25 and re-priced to 690.470 s); the Glance's headline telling (first-sentence cards); rest-frame behaviour under the frame-tax strike (a still stage that is a strike's artefact, not a frozen film — the distinction Reviewer A convicted at 94fab6f and Reviewer B at a3503b6 must be re-witnessed, not assumed); and re-judgement of the standing residues on the build that will publish — depth 1's at-the-cap overruns, depth 2's 128.8 s picture-still stretch, and depth 3's PROJECTION on the composition ground (a certification item for the Author, but the screening must re-witness it on the final build, whose Record cut has changed price, duration, and dwell since it was earned).

**R3. The Man on the Street's cold read, on the final build.** Packet of page and claim only, as §5.7 prescribes. The 94fab6f read prints as that HEAD's. The redo binds to the final build either served from the clone before publish (denominated as clone-served, as the re-screening was) or against the live page immediately after publish; the set must not print the old read as the new build's.

**Explicitly not owed:** any re-run of the gate's acts (their objects were current; acts 18–20 already bind to the final lineage by name); any completion of act 17's unread grains (moot — a superseded build's weather); any re-derivation or re-verification of the ledger (untouched by every strike since 1eb3969). The redo is the witness set, whole, on the build that will publish — because the plan's closing condition (§5.0) names witnessing, not instrumentation, as what makes the build done, and the witness set is the one part of the closing that has only ever seen other builds.

*— The auditor, for the Holy Office. The audit performs no redo itself; the list above is the deliverable.*

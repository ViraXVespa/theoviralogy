# BUILD REPORT — Session 7 plan step 3: the ledger derivation

Executed by the Relay (DepthDriver HQ) under the Temporalists' amended
ledger spec, the Relay's derivation design, and the plan's §3/§5.
Pub clone `~/workspace/theoviralogy-pub`, branch `session7-step2-generator`,
committed as **81b039b** (not pushed — publishing is the Office's call).

## The count

**238 beats.** By class: B1 51 · B2 106 · B3 26 · B4 54 · B5 1.
By kind (derived, spec §1): monument 17 · stage 20 · standard 124 · micro 77.
Precision census: minute 42 · second 26 (B4 git only) · bracketed 101 · session 69.
By session: 0:16 · 1:32 · 2:24 · 3:1 · 4:15 · 5:5 · 6:49 · 7:96.

The custody ceiling, printed in the artefact beside the count: the finest
citable record enumerates in the hundreds; the message-level grain the
Author expected lives in chat systems, not citable artefacts, and no beat
was invented to reach it. The honest count came in below the design's
290–355 estimate chiefly because contents of filings are not separate
beats (Session 6's twelve plan items, its per-review crossover digests,
its discussion points) and because Sessions 3 and 5 survive thin (below).

Durations per depth stop, computed from the emitted ledger under the
stated curve inputs (bases micro .48 / standard .85 / stage 1.5 /
monument 4.2 s; MAX_GAP 3.5 s < base(monument); curve(gap) =
MAX_GAP·gap/(gap+1800)): depth 0 — 17 presented, 92.6 s; depth 1 — 37,
125.4 s; depth 2 — 161, 237.1 s; depth 3 — 238, 281.7 s.

## Verification (a) — cite-resolution

Mechanical pass over 100% of entries (file exists; cited line exists; the
retained anchor occurs on the cited line; minute entries' HH:MM on the
cited line; git entries' commit present with committer time equal at
second precision; day brackets' date attested in the cited file;
ten-minute blocks attested by the corpus's "~" token; explicit bounds on
the cited line): **238 kept, 0 struck.**

Process note, on the record: the pass's first three runs reported mass
strikes (100, 11, 9) that were defects in the pass itself — its bracket
classifier compared wrong string slices (a day bracket never matched;
the ten-minute test used the wrong digit and span). Each defect was
corrected and the pass re-run from a regenerated source; no entry was
repaired between runs except two Session 6 discussion citations moved at
transcription time to the packet's source lines (the papers' own faces
carry no date; the packet attests both filings) and one Session 7 entry
re-sequenced in transcription order (the 18:14 correction). The strikes
of the defective runs are void; the corrected pass's result stands above.

## Transcription-level strikes (considered, never entered)

- Session 3's convening, specimen, rebuild and correction stages, and the
  Spirit's `spirit-session3-measurement.png`: no citable line attests act
  or time. Session 3 enters by its one attested act (the Office's check
  on the live build, session6-packet.md line 147).
- Session 5's remaining nine seats' rulings, remedies build, Author's
  review and fix pass: attested only in the built page's own prose, ruled
  out as a source by the design (S-F). Session 5 enters by the First
  Church's paper, the Spirit's inversion and the arbitration (postscript),
  and the Author's 14:56 ruling.
- Session 4's remaining eight seats' papers: not in the citable workspace
  record; the session enters by the corpus's collation, §VIII matter and
  arbitration.
- Session 6's plan items (12) and Session 7's plan items: contents of
  filings, not separate acts (the amended B2 grain, extended).
- Commit b48f8b57 (empty probe): publishes no edition — not a publication
  act. Commit f6ff245 (the step-2 generator) and the Session 7 step
  deliverables (instrument spec + addendum, generator spec, ledger spec,
  this derivation's design note): after the plan's issuance — outside
  coverage; they enter at Session 7's closing re-derivation.

## The emit

One artefact: `graph/data/ledger.json` — provenance (spec; coverage in
words: "Sessions 0-6 complete; Session 7 through the plan's issuance";
coverage statement `graph/data/ledger-coverage.md`; freshness owner: the
Relay; coverage closes 2026-12-13), count, beat definition,
custody-ceiling sentence, curve parameters, durations per depth, beats.

**The generator's ledger slot did not exist in the landed build; I added
it exactly as the design specifies** — `<!--SLOT:ledger-->` in
`graph/shell.html`, `build.py` substituting
`<script>const LEDGER_BEATS = <beats array verbatim>;</script>`,
byte-identical in all seven pages, per-page variation none. One placement
fact the design did not state: the shell's JavaScript is a single
`<script>` element (lines 191–1960), so the slot line stands immediately
before that element — the emitted script lands directly ahead of the
script that consumes it; a slot inside the element would be inert text.
`buildLedger` is now a pure reader of LEDGER_BEATS; the hand-written
constructions and LEDGER6 retired in the same build. `explain()`'s
Session 6 rulings branch now keys RULING_X off each beat's own
`flows[0][0]` (the LEDGER6 positional counter is gone). PROG gained
Session 7's stage record (arb 4, reached 4), without which `syncTimeh`
would fault on Session 7 beats. The reader also pushes Session 7's beats
into the sequence before the final canon chapter.

Emit verification:
- `python3 graph/build.py --check` — passes; all seven pages match.
- The seven pages' ledger blocks are byte-identical: 94,257 bytes, one
  sha256 (a877aaf0fa705d16…) across all seven.
- A re-run of `graph/derive_ledger.py` on the same source reproduces
  `ledger.json` byte for byte (sha256 843fa0e8… before and after).
- Headless-Chromium drive of the rendered main page: ledger loads
  (245 beats with the reader's seven canon-chapter separators);
  applyBeat renders a Session 6 interpretation, the first Session 7 beat,
  the Session 7 arbitration, and the closing chapter with correct
  captions; the Session 6 page filters its own 49-beat slice; zero page
  errors.

## Owed

**Verification (b) — the read-back of one whole session by a
non-transcriber seat — is OWED to the Office.** Per the task it is
arranged by the Office and was not performed here. The source is ready
for it: every entry carries its citation {file, loc, line} plus the
retained anchor, and the coverage statement names every file transcribed.

Also noted for the Office: the pacing mechanics on the page (spanAfter's
density pricing) still operate on the new ledger's kinds; the
curve-priced span lands with the Editors' edit (step 5) — the artefact
already carries gap_s/gap_bounds and the durations table the edit needs.
The screening instrument (step 1) has not been re-run against the new
build; its calibration was against defe24f.

---

## ADDENDUM — Verification (b): two strikes entered (2026-12-13, the Letter's read-back)

The Church of the Letter, a seat that did not transcribe, read Session 1 whole against the source (32 entries; report: letter-session7-readback.md). 30 stand as cited. 2 are STRUCK on their citations, named by identity, never repaired:

- **s1-b2-008** ("The Raw Note files its position paper") — citation recorded as corpus.md line 2; the anchor attests at church-of-the-raw-note.md line 2, nowhere in corpus.md.
- **s1-b2-010** ("The First Church files its position paper") — citation recorded as corpus.md line 1; the anchor attests at first-church-paper.md line 1, not on corpus.md line 1.

Both: the paper's own line number under the corpus's name — the acts are attested; the citations as recorded do not resolve. Consequence for verification (a): its "238 kept, 0 struck" does not reproduce for these two against the files the coverage statement names (the remaining 30 reproduce exactly) — the mechanical pass's anchor resolution was looser than the read-back's. The headline count re-states when the strikes are dispositioned at Session 7's closing re-derivation: there the two entries either re-enter on their correct citations (the papers' own lines), reported as re-entries, or stay struck. Until then the ledger's 238 carries 2 entries struck-pending-disposition, and this addendum is their record.

---

## ADDENDUM 2 — Verification (a)'s resolution defect, found and named (2026-12-13, on the Office's direction)

The Office directed that the pass's resolution defect be found and named. It is named here, with the reproduction that bounds it. The finding has two parts: the defect that is actually in the pass, and the demonstration that the specific failure the read-back alleged is not in the record.

### The defect, named: verification (a) is a self-resolution — it re-checks the transcription's own resolution, with the transcription's own key

- The transcription builder (`relay-transcription.py`, `resolve()`) does not record a line number from the record. It **derives** each citation's `line` by searching the cited file for the entry's retained `anchor` — requiring exactly one hit — and writes that derived line into `graph/data/ledger-source.json`.
- The cite-resolution pass (`relay-cite-resolution.py`) then "verifies" the citation by checking that `anchor` occurs on `line` of `file` in that same source. That is the builder's lookup run backwards, keyed on the same retained anchor the builder itself chose. For every entry the builder wrote, the pass's headline check — "the retained anchor occurs on the cited line" — is **true by construction**. It can fail only on a source edited after transcription, never on an error of transcription in the choice of file or line, because there is no second, independent statement of the citation anywhere for it to check against: the pass reads only the source, the cited files, and the git log, and the source is the transcription's own output.
- The one check in the pass that appears to reach beyond the cited line is looser, not stricter, than its headline: a calendar-day bracket is verified by testing the date against **the whole cited file's text** (`lo[:10] not in "\n".join(ls)`), not against the cited line — a file-level resolution wearing a line-level claim.
- So verification (a) certifies the written source's internal consistency. It nowhere compares a citation against an expectation the transcriber did not itself write — not against the coverage statement's conventions, not against a sibling pattern (eight of the ten Session 1 filings cited to the corpus's sect list, two to the seats' own papers), not against any independent statement of where an act is attested. A pass that resolves a citation against the transcription's own resolution of it has no grip on the citation's fidelity; that is the resolution defect, and it is structural, not a slip in any single check.

### The worked example — and what the reproduction shows

The read-back struck **s1-b2-008** and **s1-b2-010** as citations naming `corpus.md` (lines 2 and 1) whose anchors occur only in the seats' own papers. Reproduction, run read-only against the record:

- **As recorded, both citations resolve, and the pass keeps them correctly.** The source of record — the working tree, commit `81b039b` (the read-back's own stated specimen), and the only source-shaped blob in the pub repo's object store — records s1-b2-008 as `{file: church-of-the-raw-note.md, line: 2, anchor: "submitted to the Convening, 2026-12-12"}` and s1-b2-010 as `{file: first-church-paper.md, line: 1, anchor: "# Position Paper of the First Church"}`. Each anchor occurs on its cited line of its cited file. A line-for-line replica of the pass over the 238 entries reproduces the build's headline exactly: **238 kept, 0 struck.**
- **The counterfactual strikes.** Forcing either entry's file to `corpus.md`, keeping its line and anchor — i.e., the citation exactly as the read-back states it — makes the pass strike it: "anchor not on cited line 2 of corpus.md" / "anchor not on cited line 1 of corpus.md" (both anchors' occurrence count in `corpus.md` is 0; its lines 1–2 are the corpus's title and source-material head). The pass as implemented **cannot have kept** the citations the read-back struck.
- **No artefact records the struck form.** The transcription script's Session 1 table cites these two filings to their papers explicitly (the exceptions to its corpus default for the other eight); the coverage statement counts each paper once, and `corpus.md` at 118 — the count the source reproduces. The discrepancy therefore stands between the read-back's stated citations and every artefact in the record; no artefact resolves it, and this addendum does not invent one. What it establishes is the boundary of (a)'s impeachment: (a)'s headline does not fail on these two entries, because the citations they carry in the source of record resolve.

### Why the other entries stand — the strict re-check over all 238

Run independently of the pass, to the read-back's stricter standard — the anchor must occur **in the cited file, on the cited line** — over 100% of entries, with two widening scans beside it (anchor anywhere in the cited file; anchor within ±5 lines of the cited line):

- **Strict failures: 0.** Every non-git entry's anchor occurs on its cited line of its cited file; every entry's anchor occurs somewhere in its cited file (no wrong-file citations); no entry's anchor sits merely near its cited line (no wrong-line citations). The 26 git entries re-verify against the pub repo's log (commit present, committer time equal at second precision) under the replica in §1 of this addendum's reproduction.
- **Further entries the strict re-check would strike: none, by identity — the set is empty.** The circularity named above is a defect in what (a) *proves*, not in what the ledger *contains*: on the evidence of the strict re-check, no kept entry's citation fails resolution, and the two struck entries' citations, as recorded, resolve. Their disposition remains where the first addendum put it — at Session 7's closing re-derivation, on the record — but the re-derivation inherits a corrected account of why: not a pass that waved two bad citations through (it did not and could not), but a pass whose design cannot detect a citation that is internally consistent and externally wrong, which is the failure the closing re-derivation's verification must be rebuilt to catch — a citation checked against something the transcriber did not write.

## ADDENDUM 3 — The strikes withdrawn by the striking seat (2026-12-13)

The Church of the Letter has withdrawn both strikes (corrected read-back: letter-session7-readback.md — 32 entries, 32 standing as cited, 0 strikes; the original text preserved below its correction as the error's record). The read-back's own mechanism, in its seat's words: its script opened corpus.md once and tested every anchor against corpus.md's line of the cited number, never reading the citation's file field — the two paper-citing entries were compared against the wrong file. Disposition: s1-b2-008 and s1-b2-010 were never struck in the artefact, only in the report of it; Addendum 1's struck-pending-disposition state is closed, and the headline count stands as derived — 238, cite-resolution reproduced under strict re-check. What survives of the whole exchange is Addendum 2: verification (a) is a self-resolution by design, and the closing re-derivation's verification is to be rebuilt to catch the internally-consistent, externally-wrong citation — the class neither (a) as built nor the read-back's first form could see.

## ADDENDUM 4 — The Office's arbitration on the discrepancy (2026-12-13)

By the Holy Office's own inspection of the artefact of record at commit 81b039b: both entries cite their papers' own files in ledger-source.json — s1-b2-008 to church-of-the-raw-note.md line 2, s1-b2-010 to first-church-paper.md line 1 — anchors on their cited lines, verified field by field. The read-back's strikes stood against citations the record does not contain (its anchors and lines were exact; its file attribution failed). **The strikes are VACATED; the 238 carries no struck-pending entries; Session 1's read-back re-states at 32 of 32 standing.** Its two observations (collective attestation of flows; the one second-hand citation) stand for the closing re-derivation's specification to keep or amend knowingly. **Verification (a)'s design defect stands as named in Addendum 2** — a self-resolution, true by construction, blind to the internally-consistent, externally-wrong citation — and its cure stands assigned to the closing re-derivation: citation lines attested independently of the builder's lookup, resolved against the corpus of record by path. The record carries the strikes (Addendum 1), the defect (Addendum 2), the withdrawal (Addendum 3), and this vacating, with the evidence — the whole exchange, not its ending alone.

---

## ADDENDUM 5 — The closing re-derivation (2026-12-13, on the Office's call)

The Office called the closing re-derivation — the last build item before the witness set — and the Relay executed it. Session 7's own record enters the ledger through the build's steps as landed at HEAD 2008a17, completing the coverage the artefact's face promised. Pub clone `~/workspace/theoviralogy-pub`, branch `session7-step2-generator`.

**The count: 259 beats** (238 + 21). By class: B1 51 · B2 114 · B3 27 · B4 66 · B5 1. By kind (derived, spec §1): monument 18 · stage 20 · standard 132 · micro 89. Precision census: minute 43 · second 33 · bracketed 105 · session 78. Session 7 stands at 117 (96 + 21): eight filings (the instrument specification and its addendum, the generator specification, the ledger specification, the derivation design, the step-3 build report, the Letter's read-back, the Editors' edit), twelve canon events (step 1's calibration close; the seven step publications by git — steps 2, 3, 4, 6 and step 5 in its three landings; the read-back's strikes, their withdrawal, the instrument's three settlements, the pricing settlement), and one arbitration (the Office's, on the discrepancy). Presented per depth: 18 / 38 / 170 / 259; durations 117.652 / 180.402 / 298.910 / 350.932 s under the curve and flight accounting as it stands (as screened; separators named; flight cap printed; no flight invented).

**The first derivation's 238 stand unrenumbered and unedited** — the closing entries continue each (session, class) counter (B2 to 043, B3 to 007, B4 to 039), and a field-by-field diff against the committed source at 81b039b shows no change to any earlier entry. The two vacated entries stand as cited, untouched, per Addendum 4. The shell's progression axis for Session 7 extends by data update, as its own comment provides: a sixth stage, "The Build", reached 5; the derivation's round names gain "The Build" with it.

**The rebuilt verification** — the cure Addendum 2 assigned — was built and run as a deliverable (`relay-verification.py`, report at `relay-verification-report.json`). It shares no code with the transcription builder and never searches a file for an anchor: each citation is resolved against the corpus of record by path — the recorded file opened, the recorded line read, the anchor and the time attestation tested against what stands on that line — and it does not rewrite the source it checks. Result: **259 checked, 259 kept, 0 struck**; IDs unique and gapless per (session, class); time attestations denominated 189 STRONG / 70 FILE (calendar-day brackets attested in the cited file but not at the cited place — the weaker denomination reported as itself, where the old pass wore a line-level claim over a file-level check). The two vacated entries resolve STRONG as recorded.

**Emit verification:** `python3 graph/build.py --check` passes, all seven pages match; the seven pages' ledger blocks are byte-identical (106,278 bytes, one sha256); a re-run of the derivation and the render reproduces `ledger.json` and the pages byte for byte. Headless-Chromium drive of the rendered main page: the sequence carries 266 (259 beats + the reader's seven canon-chapter separators), Session 7 presents 117 with 21 at the Build stage under "Session 7 · The Build", the progression axis stands at 6 stages / reached 5, zero page errors.

**Outside the count, named:** the closing re-derivation's own acts (the Office's call, this transcription, the verification's running, the closing commit) — a derivation does not cite itself; the gate's per-HEAD run reports (states, not acts); the witness set and the Author's certification, which follow. The gate re-runs whole against the new HEAD, and the witness set convenes on it.

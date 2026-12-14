# COVERAGE STATEMENT — the derived ledger, closing re-derivation

Filed with the source (`graph/data/ledger-source.json`) by the transcriber,
the Relay (DepthDriver HQ), at Session 7's closing re-derivation under the
amended ledger spec (`temporalists-session7-ledger-spec.md`, §5.4). This
statement supersedes the first derivation's; the first statement's text is
preserved in the build report's record of that build.

**Coverage in words: Sessions 0–7 complete — Session 7 through the build's
steps as landed at HEAD 2008a17.** The closing re-derivation's own acts
(its call, its transcription, its commit) and the witness set that follows
stand outside the count they complete: a derivation does not cite itself,
and the session's remaining acts enter at the next re-derivation or stand
as the record's open edge, named here rather than silently absent.

## Files transcribed — attested whole

Every file below was read whole for this transcription; the beat classes
were applied to whole files, not to extracts. A file's beat count is the
number of ledger entries citing it. Files carried from the first
derivation stand as that statement attested them; the closing
re-derivation's additions are marked †.

- `corpus.md` — 118 entries. The canon record itself, as the first
  statement describes it.
- `session6-packet.md` — 19 entries. The collated Session 6 record, as
  the first statement describes it.
- `session7-packet.md` — 5 entries: the convening, the packet's issuance,
  both collations, the discussion summons.
- `session7-plan.md` — 3 entries: the rescope law's time (§1), the
  arbitration, the plan's issuance.
- `session6-plan.md` — 1 entry: the plan's filing.
- The Session 6 papers, one entry each unless noted:
  `church-of-the-letter-session6.md`, `temporalists-session6.md`,
  `relay-session6.md` (2: the ruling and its chat delivery, a B5),
  `editors-session6.md` (the joint correction; the ruling itself is cited
  to the packet's filing line); the ten crossover papers; the two
  supplements; the eight discussion papers whose faces carry their date.
  (Full list as the first statement gives it.)
- The Session 7 papers of the council rounds, one entry each: the ten
  interpretations, the ten crossovers, the ten discussions, and the
  Editors' five further filings (`editors-session7-supplement.md`,
  `editors-session7-joint-correction.md`,
  `editors-session7-crossover-concurrence.md`,
  `editors-session7-discussion-concurrence.md`,
  `editors-session7-glyph-bisection.md`).
- † The Session 7 build-stage filings, one entry each unless noted:
  `editors-session7-instrument-spec.md` (2: the specification; the three
  settlements entered in its check 1), `editors-session7-instrument-spec-addendum.md`,
  `session7-generator-spec.md`, `temporalists-session7-ledger-spec.md`,
  `relay-derivation-design.md`, `relay-derivation-build-report.md`
  (3: the step-3 report; the read-back's strikes as its first addendum
  records them; the Office's arbitration on the discrepancy as its
  Addendum 4 records it), `letter-session7-readback.md` (2: the read-back;
  the withdrawal of its strikes, at its correction's stated minute),
  `editors-session7-edit.md` (2: the edit; the pricing settlement in
  its §3), `build/instrument/calibration-report.md` (the calibration
  that closed step 1).
- The earlier papers: `church-of-the-raw-note.md`, `first-church-paper.md`,
  `first-church-session2.md`, `first-church-session4.md`,
  `first-church-session5.md` (2 entries: the convening and the ruling
  cite its header).
- The pub repo's git log — 33 publication acts (B4, second precision,
  cited by full commit hash): Session 6's closing publication, the
  2026-12-13 afternoon's twenty-five, and † the build's seven step
  publications (steps 2, 3, 4, 6, and step 5 in its three landings:
  mechanism, accounting correction, flight term).

## Conventions applied

- One gathered item, one beat; one filing, one beat (the amended B2
  grain). A filing's contents are not separate beats.
- Brackets are the attested bounds the record supports, as the first
  statement gives them.
- Kinds derive by the spec's rule from class + role.
- Git is cited for B4 publication acts alone. File mtimes are never
  evidence.
- † One convention amended knowingly at this re-derivation: the first
  statement excluded the whole `build/` directory as state-evidence.
  The screening instrument's calibration report is a filed prose report
  with citable lines, and it is the step-1 landing's attestation; it is
  admitted. The directory's remaining contents — run JSONs, captures,
  the gate's per-HEAD run reports — remain excluded as evidence of
  states, not acts; the gate's judgements enter where the record's
  prose names them (the instrument specification's settlements and
  flight correction; the edit's §3).
- † The first derivation's entries stand unrenumbered and unedited:
  the closing entries continue each (session, class) counter, and a
  field-by-field diff of the 238 against their committed source shows
  no change. The two vacated entries (s1-b2-008, s1-b2-010) stand as
  cited — no further touch, per the Office's arbitration.

## Verification at this re-derivation — the rebuilt pass

Verification (a) was rebuilt for this re-derivation, as its design
defect (build report, Addendum 2) assigned: the old pass re-checked the
transcription builder's own anchor lookup and so could never catch a
citation wrong in file or line. The rebuilt pass
(`relay-verification.py`) shares no code with the builder and never
searches a file for an anchor: it resolves each citation against the
corpus of record by path — the recorded file opened, the recorded line
read, the anchor and the time attestation tested against what stands on
that line — over 100% of entries, old and new, and it does not rewrite
the source it checks. Result: **259 checked, 259 kept, 0 struck.** Time
attestations denominated: 189 STRONG (attested on the recorded line, or,
for a day bracket, on its section's heading line) and 70 FILE (calendar-
day brackets whose date is attested in the cited file but not at the
cited place — Sessions 1, 2, 4, 6 filings; the weaker denomination is
reported, not dressed as the stronger). IDs verified unique and gapless
per (session, class). Verification (b) stands discharged for Session 1
by the Letter's corrected read-back (32 of 32 standing); no new session
was added at this re-derivation beyond Session 7's completion, whose
read-back is the witness set's to call.

## Named exclusions (considered, not entered)

- The first statement's exclusions stand: Session 3's unattested stages
  and the Spirit's measurement PNG; Session 5's page-attested remainder;
  Session 4's remaining eight seats' papers; both plans' items as
  contents of filings; commit `b48f8b57` (an empty probe).
- † The closing re-derivation's own acts — the Office's call, this
  transcription, the verification's running, this statement's filing,
  the re-derivation's commit: they complete the coverage and cannot
  cite themselves into it. They stand in the build report's closing
  addendum, outside the count.
- † The gate's per-HEAD run reports and the instrument's run evidence
  (`build/instrument/runs/`, captures generally): states, not acts,
  as above.
- † The witness set, the Street's cold read, and the Author's
  certification: they follow this re-derivation and are not in its
  record. Gate G-1 is untouched by this build.

## The custody ceiling

The count this derivation emits counts citable record acts — the finest
grain the surviving record attests, every entry cited. The thousands of
beats the Author expected do not exist in citable form, and none were
invented to reach them.

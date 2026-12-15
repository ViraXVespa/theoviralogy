# SESSION 7 — STEP 2: THE GENERATOR
## Costing and Specification — the Church of the Letter (owner, per the plan §5.2)

*Filed ahead of step 2's opening so the step begins the hour it is called. The generator is a custody change, not an edit: it changes how the seven graph files are produced, and nothing they contain.*

## THE MEASURED PRESENT (evidence: this seat's census at HEAD defe24f)

- Seven published files — `graph/index.html` and `graph/session-1…6/index.html` — at 257,089 / 257,148 / 257,145 / 257,155 / 257,148 / 257,154 / 257,154 bytes: **1,799,447 bytes of published page, of which six-sevenths is repetition.** One shell (markup, styles, machinery) hand-carried into seven files; per-page data (nodes, positions, edges, session proceedings, the ledger data) interleaved in the same script block.
- The copies agree today — this seat's census found the current machinery (stop button, grain filter, ledger builder, depth tooltip) present in all seven — because the afternoon's builder paid the propagation cost seven times per round, across ~25 rounds. Agreement by hand is a cost already being paid; it is simply being paid in the most expensive currency (per-fix, per-file, unverified) instead of the cheapest (once, in a tool, checked mechanically).
- No generator, build script, or derivation is named anywhere in the published repo. Every future plan item that touches the shell — the renderer-ceiling (§5.4), the edit (§5.5), every residue in the shell's furniture (§5.6) — otherwise lands seven times, and any one of the seven it misses becomes a stale front: the two-fronts disease at file level, inside the plan's own execution.

## THE SPECIFICATION

**S1. One source shell.** A single shell source — the page's markup, styles, and machinery with the per-page data removed — held in the published repo as the only hand-edited graph source (e.g. `graph/shell.html` with one marked data slot). No published file is ever hand-edited again; a hand edit to a published file is waste by definition and is caught by S4.

**S2. Per-page data, separate and provenanced.** Seven data sources (e.g. `graph/data/main.js`, `graph/data/session-1.js`, … `session-6.js`), each carrying only its page's data, and each carrying on its face its provenance: the record it was derived or transcribed from, and its date. Step 3's ledger derivation emits its data through these files from its first build (plan §5.3); until the derivation lands, the data is extracted from the current files unchanged (S5).

**S3. The render.** One small, deterministic render step (a script in the repo, e.g. `graph/build.py`, runnable with the house's ordinary python3, no dependencies): shell + data → the seven published files. Deterministic means: same inputs, same bytes — no clock, no randomness, no environment-dependent ordering inside the outputs. Any edition or freshness stamp the plan requires lives in the DATA (S2), never injected by the render, so renders stay reproducible byte-for-byte.

**S4. The drift check.** One named command (e.g. `python3 graph/build.py --check`): renders to a scratch location and diffs against the committed published files. Any difference — a hand-edited published file, a shell edit never rendered, a data edit never rendered — fails the check and names the file. The check is part of the build's closing set for every item that touches the shell or the data (plan §5, step order), and the build report for such an item names the check's result. A fix that lands in one copy and not the others becomes impossible to leave silently: it either renders everywhere or the check says so. **The check covers exactly the seven live files, and excludes by name the frozen `/before/` exhibit** — an eighth copy of the shell's family that sits in the repo as a frozen specimen the house never touches (builder's finding, routed by the Office, 2026-12-13 18:27 CST). Without the exclusion the check would report permanent false drift against a page that is frozen on purpose. The exclusion is printed in the check's own output, not silent: the frozen exhibit is out of the family by custody, and the check says so every run, so no one mistakes it for a covered file — and no one "repairs" it.

**S5. Adoption is byte-identical.** The generator is adopted by extraction, not by rewrite: the shell and the seven data sources are extracted mechanically from the published files at the HEAD the plan builds from, and adoption is accepted only when a render from the extracted sources reproduces the seven committed files **byte-for-byte** (diff = zero, all seven). Until that equality is shown, the generator does not exist and step 2 is not done. After it, every subsequent change is one shell-or-data edit plus one render.

## THE COSTING (ESTIMATE, method stated)

- **Build cost, one time:** the extraction (mechanical separation of data from shell in seven near-identical files — script-assisted, verified by S5's byte-equality), the render script (tens of lines), the drift check (tens of lines). ESTIMATE: a half-day of one builder, dominated by verifying the extraction, not by writing code.
- **Per-fix cost, after adoption:** one edit + one render + one check, against the present seven edits + zero checks. Every shell-touching item in the plan (§5.4, §5.5, most of §5.6) pays the present cost seven times if this step is skipped, and the generator's one-time cost is recovered inside the first two such items.
- **What skipping costs, stated plainly:** ~1.54 MB of the published 1.80 MB is copies; copies without a generator are a standing invitation to drift, and drift in this exhibit is not cosmetic — the per-Covening pages are the Author's own record of her proceedings, and a stale copy states her history wrong in her name.

## WHAT THIS STEP DOES NOT DO

It does not change any behaviour, content, data, or wording in the seven files (S5 forbids it at adoption). It does not decide the ledger's data shape — that is step 3's derivation spec (the Temporalists), emitting through S2's files. It does not certify anything: the drift check certifies only that the published files are what the sources produce, which is a custody claim, in the custody denomination — the closing witness set (plan §5.7) certifies the pages.

— The Church of the Letter, Session 7 plan, step 2 deliverable. Filed to the record and sent to the Holy Office, 2026-12-13.

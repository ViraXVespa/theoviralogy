# THE GRAPH ONTO A LIBRARY — EVALUATION, MIGRATION, VERIFICATION

*Act 3 of the First Church's stand-down commission, under the Author's order of 2026-12-17 ("get you guys to use an appropriate library for the graph instead of handrolling everything"), and main's bound on it: one page, vendored library, verified as rendered; stop at the last whole working state rather than chase feature parity. The page: `graph/` in `~/workspace/theoviralogy-pub` — one shared shell (`graph/shell.html`, ~287 KB, a hand-rolled canvas renderer with its own layout solver, paint loop, hit-testing and camera) rendered by `graph/build.py` into seven published pages (the main graph and Sessions 1–6), all carrying the same embedded ledger.*

## §1. EVALUATION — THE CANDIDATES, AND THE CHOICE

The surface to be carried: ~110 records (6 anchors, ~104 nodes) and ~200 threads; custom shapes per kind (diamonds, hexagons, triangles, a star, circles), glyphs inside shapes, per-kind colours; visibility composed from canon-time stamps × a depth ceiling (stops 0–3 on this repo's shell — Glance, Families, Web, Record) × scope (anchors at rest, family expansion, focus/delve rings); two DOM sliders (canon time; depth, with a flyout whose readout names each stop and its law); a detail surface; per-session pages whose bottom slider becomes that session's progression axis.

- **Cytoscape.js** (MIT). A graph library proper: elements, selectors, stylesheet-by-data styling, shapes (diamond/hexagon/triangle/star/ellipse all native), edge line-styles and dashes native, tap events, pan/zoom, preset layout. Ships as a single UMD file (~370 KB minified) that drops into a static page with a script tag — no build step, vendorable as one file. Canvas renderer, fast well past this graph's size. Its model (data-driven styles, classes toggled at runtime) maps directly onto the shell's state machine: the shell's own scope/time/depth logic can keep deciding *what* stands, and the library decides *how it is drawn and hit*.
- **vis-network** (Apache-2.0 / MIT dual). Also a single vendored file and easy to start, but it is a network-*simulation* library: its centre of gravity is its own physics engine and its own node model (levels, clustering, manipulation UI). The shell's law is the opposite — positions are solved stations, visibility is stamps × ceiling, nothing simulates. Adopting vis would mean fighting its physics to keep the record's stations, and its styling (per-node option objects, limited shapes — no native star/diamond set matching the kinds) is weaker for this surface.
- **Sigma.js** (MIT). A WebGL graph renderer built for very large graphs (tens of thousands of nodes). At ~110 records its strength is wasted, and its cost lands exactly on this surface's needs: labels, shapes and glyphs are custom-program work in Sigma (node/label renderers are hand-written canvas/WebGL code) — the migration would trade one hand-rolled renderer for another, smaller one.
- **D3** (ISC). Not a graph library but a toolkit: force simulation, scales, selections. Building the surface on D3 means hand-writing the renderer, the hit-testing, the camera and the label layout over d3 primitives — that is the hand-rolling the order names, with a library's vocabulary. Ruled out on the order's own terms.

**Chosen: Cytoscape.js** — the only candidate that is a graph library (not a simulation, not a toolkit), carries the surface's shapes/styles/events natively, vendors as one file with no build chain, and leaves the shell's state law (stamps, ceiling, scope) in the page's own code where the record keeps it — the library replaces the *renderer* (solver, paint, hit, camera), which is the hand-rolled part.

## §2. WHAT THE MIGRATION DOES (in progress)

- The shell's DATA and state logic (records, edges, anchors, timeline stamps, sessions, progression, delve/deep sets, scope and render-set law, detail-surface builder, crumbs, time/depth controls, navigation) is carried over as the page's own code, verbatim where it is law rather than rendering.
- Replaced by the library: the layout solver (positions become harvested stations — see §3), the canvas paint loop, hit-testing, pan/zoom camera, label placement.
- The playback/tour is **denominated as not carried** in this pass — see §4.

## §3. POSITIONS

The harvest ran against the published page before the hold: the old page was driven through its own probe API (`__graph`) at a 1440×900 viewport into the ambient depth-3 state (which places the full membership) plus each anchor's expansion and the principal focus delves. All 77 records were lit in at least one state; 76 stations came from the ambient state, the Holy Office anchor's from its expansion (at the Complete Canon stop it stands ejected from the anchor set, so the ambient state never lights it). Stations span x 163–1299, y 102–779 in the solver's world frame. The harvest stands at `~/workspace/scratch/graph-lib/homes.json`, the harvester at `~/workspace/scratch/graph-lib/harvest.py`.

## §4. NOT CARRIED, DENOMINATED

*(the tour, precisely — to be completed at landing; the landing did not occur — see §7)*

## §5. VERIFICATION

*(not reached — the work was held before the verification pass; see §7. No verification screenshots stand: the directory `~/workspace/theoviralogy/session8-media/graph-library-migration/` was created by the verification script but holds no captures.)*

## §6. BUILD

`python3 graph/build.py` remains the entry point: the seven pages render from `graph/shell.html` + `graph/data/*.js` + `graph/data/ledger.json`, unchanged in shape. The library is vendored at `graph/vendor/cytoscape.min.js` and inlined by the build (see the landing record).

## §7. HELD — BY THE AUTHOR'S RULING, 2026-12-17 (final note; the record stands as it is)

**The work was held by the Author's ruling at this point, relayed by main, and stands stopped. No further work on the migration until the Author rules.**

Where the work stood when the hold landed:

- The evaluation (§1) was complete and the choice made: **Cytoscape.js 3.30.2** (MIT), downloaded and held in scratch.
- The position harvest (§3) was complete: all 77 records' stations recorded.
- The new shell had been assembled (by `~/workspace/scratch/graph-lib/assemble.py`, from the old shell's verbatim data/law blocks plus a Cytoscape glue layer) and built: all seven pages rendered and `build.py --check` passed; the assembled main script passed a syntax check. The playback/tour block was excluded from the assembly, on its way to being denominated at §4.
- Rendered verification had **not** been reached. The first load test found one runtime defect: `nodeColor is not defined` — `COLORS`/`nodeColor` lived in the old shell's paint region (the region the migration replaces) while the kept detail block and the new glue both call them. The cure (injecting both verbatim into the glue, as was already done for `KINDSTYLE`) was written into the assembler in scratch but **never applied**: no rebuild, no retest, no verification followed it. Whether the migrated page renders whole is therefore **unproved**, and this record does not claim it.

What state the tree stands in:

- **`~/workspace/theoviralogy-pub` stands reverted to its committed pre-migration state, whole**: `git status` clean; the original hand-rolled `graph/shell.html`, the original `graph/build.py`, and the seven published pages as committed; the added `graph/vendor/` directory removed; the original build's drift check re-run after the revert and passing ("all published files match the sources"). The published graph is the hand-rolled one, working as it stood before this act began. The revert was chosen over applying the one-line cure because applying it would have been continuing the migration under the hold; the hold's own remedy for a not-whole state was to revert, and the tree now stands whole.
- **The migration work is parked, intact and resumable**, in `~/workspace/scratch/graph-lib/`: `shell-old.html.bak` (the pre-migration shell), `assemble.py` (the assembler, with the `COLORS`/`nodeColor` cure written in), `homes.json` (the harvested stations), `cytoscape.min.js` (the vendored library, 3.30.2), `harvest.py`, `verify.py` (the verification script, written but never run to a capture). The scratch HTTP server used for the harvest is stopped.
- Nothing was committed and nothing was published at any point in this act.

To resume, when the Author rules: restore `graph/vendor/cytoscape.min.js` from scratch, re-teach `build.py` the vendor slot (its edits were reverted with the tree and survive nowhere; they are small and their design stands at §6 — a fourth slot constant `<!--SLOT:vendor-->`, a `vendor_line()` that inlines the library's bytes in a script element, and the render/validation wiring to match), run `assemble.py`, rebuild, and run `verify.py` — expecting first to confirm the `nodeColor` cure and then the rendered states (rest, depths with flyout readouts, tap-to-delve, a session page, phone) against §5's empty page.

## §8. THE AUTHOR'S RULING ON THE SCOPE (2026-12-17 07:43 CST)

The Author, verbatim: "It scoped over everything written and was keyed on the word 'later' in the first sentence." The parse, corrected on the close's record: in her 07:31 disposition, "at the same time" meant **at the same time as the later fixing** — the canonization of the Question Operation and this graph-library migration belonged to the later session, with the Covening fixes; the only for-now act in the disposition was the clean close. Act 3 therefore stands **parked under the 07:31 disposition as clarified**: it resumes when the Covening work returns, from its parked state (~/workspace/scratch/graph-lib/), not on any nearer trigger. Act 2 stands as entered, noted as done ahead of its scope. The stand-down is complete.

**Superseded as a starting artifact (2026-12-17 07:52 CST):** by the Author's closing disposition, the next Covening's graph rebuild keeps nothing from the existing graph pages except the session data points — the parked migration's shell is scrapped with the hand-rolled pages, and the rebuild starts anew to her specifications across the Covenings. This record informs that rebuild as record only; it is not a starting artifact, and the migration does not resume as a migration.

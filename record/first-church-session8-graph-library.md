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

*(to be filled by the harvest record)*

## §4. NOT CARRIED, DENOMINATED

*(the tour, precisely — to be completed at landing)*

## §5. VERIFICATION

*(screenshots and what they show — to be completed at landing)*

## §6. BUILD

`python3 graph/build.py` remains the entry point: the seven pages render from `graph/shell.html` + `graph/data/*.js` + `graph/data/ledger.json`, unchanged in shape. The library is vendored at `graph/vendor/cytoscape.min.js` and inlined by the build (see the landing record).

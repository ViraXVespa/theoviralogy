# CODE MAP — playback, ledger, depth, and the time row in graph/index.html at defe24f

*Groundwork for Session 7 plan §5 steps 1, 3, 4, 5. All references are to `graph/index.html` in the clone at HEAD defe24f (2,027 lines; the session pages are the same file ±2 lines — see build/survey.md). Line numbers are ±3 unless quoted. Nothing was edited.*

The page is one HTML file: CSS in the head (lines 9–168), markup (169–192), and one script (193–2025): data (197–~560), state & visibility (~640–730), the layout solver (~730–1120), draw (~1120–1420), interaction (~1420–1540), time controls (~1545–1615), depth controls (~1590–1615, interleaved), and the playback system (~1619–1990), closing with the probe API `window.__graph` (~1995–2025).

## 1. The ledger — where buildLedger gets its data, and what was discarded

**`buildLedger()` ≈ lines 1656–1792.** It constructs the beat list in code, session by session, from the shell's static data:

- The prelude and Sessions 1–5 are **hand-written beat constructions** in the function body: literal `ev(sess, stage, time, kind, label, opt)` calls whose labels, `intro` node lists, `flows`, and `halo` targets are written out in the source, reading node/position/edge data from `NODES`, `POSITIONS`, `EDGES` (e.g. positions iterate `POSITIONS.filter(...)`, rebuttals iterate `EDGES.filter(e => e.kind === "rebuttal")`).
- Session 6 is data-driven from **`LEDGER6`** — a single-line JSON constant (≈ line 1636, ~14 KB) holding `rulings` (10 church ids), `crossover` (91 review records: rev/tgt/verdict, two with `supp`), `discussion` (10 churches' point lists), and `planItems` (12 strings). It was hand-extracted from Session 6's proceedings; nothing in the repo derives it.
- After construction, beats are re-sequenced into canon order (per-session blocks each followed by a canon-chapter beat), then `explain(seq)` (≈ lines 1690–1770) attaches each beat's story text (`e.x`) by pattern-matching its label against hand-written tables (CHAPTER_X, MON_X, STAGE_X, SUB_X, RULING_X, PLAN_X, DISC_PAT), truncating at 290 chars.
- On a session page (`window.__SESSION` set), `buildLedger()` filters to that session's beats and returns only those; `const LEDGER = buildLedger()` ≈ line 1793.

**Timestamps — what exists and what was discarded (plan §3's defect, located):**

- A beat is `{sess, stage, time, kind, label, ctxLabel, intro, flows, halo, idx}` plus `x`/`xa` from the explanation layer. **There is no timestamp field.** In every `ev()` call the `time` argument is literally the session number (`ev(0,0,0,…)`, `ev(s,1,s,…)`, `ev(3,k,3,…)`, chapter beats `time: s` and `time: 7`). The beat `time` field therefore takes exactly **8 distinct values, 0–7 — the session indices**.
- The source data has nothing finer to give: `NODES` carry `tIntro`/`tAmended` as **session indices**, assigned by node type in a stamp block ≈ lines 455–475 (verses 0, cruxes 1, office amended 4, lesser family 2, S6 6, …), plus `iStage`/`aStage` small integers within a session. `LEDGER6` records carry no times at all. The only real clock times anywhere in the data are the six verses' labels ("03:55"–"04:19") as text.
- So the discarding happened at **authoring**, not at a parse step: the proceedings' real times (which live in corpus.md and the session papers, outside this repo) were never carried into the page's data. Step 3's derivation must source timestamps from that external record — there is no in-page source to recover them from.

## 2. The depth ceiling and its two exceptions

**The ceiling: `depthCap()` ≈ line 665**, in the DEPTH state block (≈ lines 648–675) with `depthOnFlag`/`depthIdx` (defaults `false`/`1`) and `DEPTH_STOPS` (0 The Glance, 1 The Families, 2 The Web, 3 The Record). `depthClass(n)`: anchor 0, position 2, relation 2, everything else 1.

```js
function depthCap(){
  if(window.__playLive) return Math.max(depthOnFlag?depthIdx:1, window.__playFloor||0);
  return depthOnFlag?depthIdx:99;
}
```

It is a **predicate consulted at solve time, not a property of the renderer** — the plan §2 diagnosis in the code's own shape. Its call sites: `visibleRoles()` (≈ line 695 — at least six distinct gates, each formulated separately: expanded-scope positions at `depthCap()>=2`; A-GC relations gated on `depthClass(r) <= depthCap()`; delve/focus sets likewise; the ambient layer gated on `(depthOnFlag || window.__playLive)` and admitting positions at `depthCap()>=2`); `labelLines()` (≈ line 820 — branches on `depthCap()<99`, `<3`, `===2`, `>=3` to decide how much text a node carries); and `layoutKey()` (≈ line 880), which embeds `"cap"+depthCap()` in the solver's cache key.

**Exception 1 — the playback floor (`__playLive` / `__playFloor`).** During play, `depthCap()` returns the configured step (or the fallback 1) **raised to `window.__playFloor`** — a per-beat floor computed by `playScope(e)` (≈ line 1845; returns `{expanded, focusId, floor}` with floor 0/1/2 by the beat's subject) and stored by `applyBeat()` (≈ line 1907: `window.__playFloor = sc.floor`). The floor silently outranks the visitor's depth setting for any beat whose subject "needs" a deeper floor to exist — this is the mechanism by which "all beats at all depths" (her 17:24 finding) survived announced fixes. Set at `startPlay`/cleared at `endPlaySession` (≈ lines 1948/1964) via `window.__playLive`.

**Exception 2 — the hidden-beat state precedence.** `evGate(stamp, key)` ≈ line 1650, consulted by `timeVis(id)` ≈ line 487 and by `edgeOn(e)` ≈ line 1137. During the tour, a node/edge is visible only if its `evIntro` (the index of the beat that introduced it) is ≤ `evCur` — **or**, for a node no presented beat introduces, when `window.__tourLedgerPos` (the current presented beat's index in the FULL ledger, set in `applyBeat`) passes its introduction index in the full-ledger snapshot (`window.__fullIntro` / `__fullEdgeIntro`, captured by `captureIntro()` ≈ line 1771). The comment on `evGate` states it plainly: "the hidden beats move the state, not the step list." Hidden beats therefore change what the frame contains between presented beats — the second exception, and the one the scope law (§1 of the plan) must reckon with in both directions.

Two adjacent special cases the ceiling work will meet: in `timeVis`, **anchors are exempt from the event gate** (`n.type !== "anchor"` — canon time governs them; the coded exemption plan §1 strikes); and `grainDepth()` ≈ line 1807 returns `depthOnFlag ? depthIdx : 1` — the fallback grain (default step 1) when depth is unconfigured, while `depthCap()`'s unconfigured value is 99 (no ceiling). The two fallbacks are different numbers answering different questions, in different functions.

**Assignment machinery the ceiling rides on:** `assignEv(list)` ≈ line 1772 deletes and reassigns `evIntro` on the shared `NODES`/`EDGES` from a beat list; `refreshPlayList()` ≈ line 1808 re-runs it on the *presented* list (`BEATS`) whenever depth changes mid-tour, while `captureIntro()`'s full-ledger snapshot is taken once at build. Beat identity throughout is **positional** (`e.idx`, array indices) — no beat carries a stable id.

## 3. The time row — three routes to absent

The plan §5 step 4 type specimen. `#timerow` (markup ≈ line 186, inside `#timebar`) can leave the frame by **three different mechanisms**, owned by three different code paths:

1. **The `hidden` property** — `syncBarRows()` ≈ line 1609 sets `timeRowEl.hidden` from the Time toggle's `aria-pressed`; CSS `#timerow[hidden]{display:none}` ≈ line 97 honours it. This is the visitor's own toggle route.
2. **The parent's collapse** — the same `syncBarRows()` sets `#timebar`'s `style.display` to `"none"` whenever `window.__playLive` (or the row is hidden). During play the row's own `hidden` property stays **false** and the element measures 0×0 because its parent is `display:none` — the third state ("collapsed") the Editors' joint correction named: neither shown nor hidden in the element's own denomination.
3. **The lock** — `timeLock()` ≈ line 1947 (called on play/pause/end) toggles the `.locked` class on `#timerow` (CSS ≈ line 125: `opacity:.55`) and sets `timeSliderEl.disabled` while `play.live && play.playing`. The row is present, visible, dimmed, and inert — a fourth visual state, reached by a class, not a property.

`syncTimeh()` ≈ line 812 measures `#timebar.offsetHeight` (0 when display:none) into the `--timeh`/`--footh`/`--barh` custom properties — the mechanism by which the map region reclaims the strip; it is called from `applyBeat` (twice), `updateDepthUI`, `updateTimeUI`, and the play start/end paths. The beat row (`#beatrow`, `hidden` attribute + `#beatrow[hidden]{display:none}`) and `#btnStop[hidden]` (≈ line 66) use the plain property route — the time row is the only control with three.

## 4. The tour — dwell and span model

All in the playback block ≈ lines 1795–1990:

- **`grainOf(e)`** ≈ line 1806: monument → 0; stage → 0 if a canon chapter else 1; standard → 2; micro → 3. `refreshPlayList()` sets `BEATS = LEDGER.filter(e => grainOf(e) <= grainDepth())` — depth selects the presented steps.
- **`baseDwell(e)`** ≈ line 1933: a fixed per-kind table — `{micro: 480, standard: 850, stage: 1500, monument: 4200}` ms. No timestamp input exists to price from (§1 above).
- **`dwellFor(e)`** ≈ line 1934: `max(baseDwell, min(450 + words(e.x) × 205, 6200))` — a presented beat dwells for its kind's base or its story's reading time, capped at 6.2 s.
- **`spanAfter(i)`** ≈ line 1938: the sum of `baseDwell` over **every full-ledger beat strictly between** presented beats i and i+1. **`spanBeforeFirst()`** ≈ line 1939: the same sum over all ledger beats before the first presented beat. There is **no compression curve and no maximum**: at the default grain (1), `spanBeforeFirst` is the 6 verses + 8 relations at 850 ms ≈ **11.9 s of empty stage** before the designation monument lands (the mute opening, mechanised: `startPlay` pre-rolls the stage to the opening state and sets `play.leadWait = spanBeforeFirst()`); between session-stage beats at shallow grains, a whole session's micro beats (480 ms each; Session 6 alone has ~150) sum into spans measured on the record at ~25–40 s.
- **`playLoop()`** ≈ line 1940: per presented beat — `applyBeat` → `waitSettle` (settle-gated: all visible nodes within arrival tolerance, sustained ~18 frames, 6 s cap; camera-settle required for stage/monument beats) → `waitMs(dwellFor(beat) + spanAfter(idx))` → advance. `applyBeat` ≈ line 1907 sets the beat's session/time state, its scope (`playScope`), its story card, and `directCamera(e)` ≈ line 1876 (frames the beat's subjects' label boxes, push-in capped at 1.35× the current state's own fit scale).
- `launchFlows(e.flows)` ≈ line 1827 renders the transfer pulses (drawn in `draw()` ≈ line 1330); flows are filtered by the depth cap at launch (`depthCap()` consulted again — one more call site for step 4).

## 5. Seams the later steps will cut along

- Step 3 (derivation) replaces: the `LEDGER6` constant, the hand-written `ev()` constructions in `buildLedger()`, and the `explain()` pattern tables — and must preserve `buildLedger()`'s session-filter contract and the beat object shape (`sess/stage/time/kind/label/ctxLabel/intro/flows/halo/x/xa`) that `applyBeat`, `grainOf`, `playScope`, and `__graph.playState` consume.
- Step 4 (renderer-ceiling) replaces: `depthCap()` and its call sites in `visibleRoles`/`labelLines`/`launchFlows`, the `__playFloor` write in `applyBeat`, the `evGate` fallback in `timeVis`/`edgeOn`, and the anchor exemption in `timeVis` — with `layoutKey()`'s `"cap"` component and the label-shedding ladder as downstream dependents.
- Step 5 (the edit) replaces: `baseDwell`/`dwellFor`/`spanAfter`/`spanBeforeFirst` and the `playLoop` wait — the pacing arithmetic lives in exactly these five functions.

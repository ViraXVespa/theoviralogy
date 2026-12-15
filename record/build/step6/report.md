# Session 7, plan §5 step 6 — THE RESIDUES, ONE CLASS

**Build:** branch `session7-step2-generator`, on HEAD 95e5761. All changes
through the generator's source shell (`graph/shell.html`); the seven pages
re-rendered by `graph/build.py`; drift check passes on all seven. No page
errors on any of the seven pages (Playwright console/pageerror capture,
after-state run). Scope/renderer/curve law from steps 4–5 untouched.

**Evidence:** `build/step6/before/` and `build/step6/after/` — measures.json
(DOM/FRAME readings), screenshots at desktop (1280×800) and phone (390×844),
`prose-current.json` (the instrument's standing-prose inventory re-run on
each state), `scan_dup.py` output (all presented beats, all depths),
`measure9.py` (station-keeping). This report states mechanism, not
conformance; the instrument re-runs at the Relay's gate.

---

## 1. The beat readout's doubled line — measured closed at this HEAD; no code change

The calibration's mechanism (16 findings on defe24f: for stage beats the
caption head was built from a ctxLabel that contained the caption line) does
not exist on the derived ledger. Full scan of the page's own presented beats
at every depth, driven through `playTo` (the beat slider's route), reading
caption head, caption line, and story card per beat:

- Depth 0: 24 beats, 0 head↔line containment, 0 shared runs.
- Depth 1: 44 beats, 0.
- Depths 2/3: 168 / 245 beats, 0 head↔line containment. The scan's only
  flags are in the story layer, a different surface and a different class:
  ten Session 6 crossover beats whose story text is the record's own digest
  *quoting* the filing's title ("The review, in the round's own digest:
  'the Structuralists reviews the other nine rulings.'") — the record
  quoting itself inside the explanation layer, not the readout restating
  the caption. Left as found: editing the record's quoted words is not a
  register fix, and the item names the readout.

Live-tour capture (after/desktop-tour-stagebeat.png): head "Beat 2 of 44 —
Session 1 · The Arbitration", line "The Holy Office arbitrates the First
Convening — closing notes and per-sect verdicts", story a third, distinct
sentence. Head, line, and story each carry their own matter.

## 2. The thrice-said node name — the self-crumb struck

Before (capture: before/desktop-nodetap.png), tapping the Letter node put
its name in three places at once: the map label ("Letter"), the ancestry
bar's current crumb ("Church of the Letter"), and the detail panel's
heading ("Church of the Letter"). The crumb was the restatement: clicking
it was already a no-op (`id!==focusId` guard), and the bar's own charter is
ancestry — the way back up.

Mechanism: `renderCrumbs` now renders `chainOf(focusId)` minus its last
element — ancestors only; the `cur` styling went with the self-crumb (no
crumb is the current node). The name stands in the panel (its place of
reading, in full) and as its label on the map (its identity among nodes,
in short form). After (after/desktop-nodetap.png): crumbs read "The Ten
Churches ✕"; heading and map label unchanged.

## 3. The flyout tooltips — the timing-model block struck; the levels speak plainly

Before, the flyout carried two prose blocks under the readout: the level's
meaning (71 px) and a second block (66 px) restating the timing model —
"At this depth the playback presents 44 beats; the spans between them
elapse on the full record's timing — all 245 beats of it." — at every stop.

Mechanism: `#depthTipBeats` struck entire — element, its style rule, and
its assignment in `updateDepthUI`. The flyout now carries the stop's name
(the readout) and what that stop shows (the tip), per her 15:19 sentence.
The four tips stand as the levels' plain-words meanings; the one
instruction tail among them (stop 1's "— tap a crux to descend to them")
was trimmed to description, the page's instruction register having been
struck with the hint line. The tour's beat count at a depth is said in its
place: the beat row's "Beat N of M" while the tour runs. After inventory:
tip renders at 53 px; no beats block at any stop (verified stops 0–3).

## 4. "Release the axis" — the furniture's register; the false clause struck

Before: a worded pill, 234 px wide — "Release the axis — the map
unconfigured" — the second clause false since step 4 (the ceiling stays in
force at its stop in every scope; there is no unconfigured state).

Mechanism: the button now carries the depth glyph's single sheet (the
resting scope's one layer, against the toggle's three) plus the short
label "Release"; its full name rides the title/aria ("Release the axis —
disengage the depth layer"). 82×25 px after. Function verified unchanged:
click → `depthOn` true→false, flyout closes, the stop itself untouched
(depthIdx stays 1 — the ceiling is not the scope's to release).

## 5. The Session 6 progression slider — its own stage labels, at last

Mechanism found by capture, not by reading: `updateTimeUI` already carried
the swap ("Session N · first stage" / "Session N · last stage"), but it
queried `.timeEnd` unscoped and guarded on `ends.length===2` — the page
carries four `.timeEnd` elements (the beat row's "First beat"/"Last beat"
are two of them), so the guard never fired and the swap was dead code. On
the Session 6 page the progression slider (0–16, the session's stages)
stood flanked by "The Greater Canon" / "The Complete Canon" — canon names
for an axis that replays one Covening's stages (before/session6-strip.png).

Fix: the query is scoped to `#timerow .timeEnd`; the code's own strings
now land. After (after/session6-strip.png): "SESSION 6 · FIRST STAGE —
Session 6 · The Output — the unified SPA plan — FILED (twelve items) —
SESSION 6 · LAST STAGE". The main page's ends are unchanged (the canon's
names on the canon's axis), and every session view reached from the main
slider gets the same correction. §7's bound kept: no Session 6 redesign —
the label only.

## 6. Standing prose — the inventory, accounted item by item

The instrument's inventory re-run on this HEAD before the build matched
the calibration's exactly: **15 items at rest, 21 with the flyout open**.
After the build: **6 at rest, 11 with the flyout open** (after/
prose-current.json). Every calibration item, by name:

At rest —
1. **Θ** (B, 13 px) — *placed*: item 8; now 17 px, the title's own mark.
2. **THEOVIRALOGY** (.mname) — *placed*: the wordmark.
3. **— THE GRAPH** (.marksub) — *placed*: the lockup's second line (on
   session pages, the session's own name stands here).
4–11. **VERSE · RELATION · SECT · CRUX · OFFICE · CRUX · SIZED BY LEADING
   POSITION · LESSER CANON · GNOSTIC** (the legend strip, 11 px each) —
   *folded*: struck from the standing strip; the same eight items, same
   words, same dots, stand at the foot of the navigation sidebar
   (`#snLegend`), on demand — the exhibit's reference furniture in the
   drawer built for it (capture: after/desktop-sidenav.png).
12. **#hint** ("tap an anchor to expand — the map remaps · tap a node to
    delve") — *struck*: element, both style rules, and all four script
    references removed. The map shows its interactions; nothing on the
    page instructs them.
13. **The Greater Canon** (.timeEnd) — *placed*: the time axis's left end.
14. **The Complete Canon — the current complete canon, with Session 6
    complete and its plan filed** (readout B, 35 px) — *placed*: the time
    axis's readout, in its row, in full words.
15. **The Complete Canon** (.timeEnd) — *placed*: the axis's right end.

Flyout-open additions —
16. **Depth readout** ("Depth 1 · The Families — every family open, as of
    this stop", 35 px) — *placed*: the flyout's readout of the stop.
17. **#depthTipText** (71 px) — *placed*: the level's meaning in plain
    words (item 3); renders 53 px after the trim.
18. **#depthTipBeats** (66 px) — *struck*: item 3.
19. **#depthRelease** (24 px) — *placed*, in the furniture's register:
    item 4.
20–21. **.dlab "0" / "3"** (11 px each) — *placed*: the depth slider's own
    end numerals.

## 7. The bottom strip's tax — the standing band above the bar is freed

Heights, measured (timebar offsetHeight; --timeh follows it):

| | desktop (1280×800) | phone (390×844) |
|---|---|---|
| bar alone, before | 59 px | 106 px |
| bar alone, after | 59 px | 106 px |
| standing band above the bar, before | legend 11 px at +8 above the bar; hint 13 px at +10 (on phone the legend was already hidden; the hint stood wrapped, two lines) | |
| standing band above the bar, after | **0 — nothing stands above the bar** | **0** |
| bottom furniture's whole claim, before → after | ≈82 px → **59 px** | ≈129 px → **106 px** |

The bar itself carries only placed things (the axis's ends, its slider,
its readout) and did not shrink; the tax the residues freed was the band
of standing prose floating over the map's lower edge, and it is gone
entire. (Beside the strip: the flyout's prose fell from two blocks to one
and its release pill from 234 px to 82 px wide; the panel's outer height
is set by the slider column, 240 → 228 px.)

## 8. The Θ sigil — composed as the title's own; at narrow widths it joins the hiding

Before: an 11×13 px CSS disc at x=58, 10 px right of the navigation
button's edge — at counter size it read as a "0" (her 16:19 report; the
Editors' bisection: pixel-identical across all states, a constant of the
lockup). At ≤600 px the wordmark's name and sub-line hid and the disc
stood alone beside the control (instrument, phone phase: 11×13 px at
x=58; before/phone-header.png).

Mechanism, both halves of the bisection's disposition:
- *Composed as the title's own:* the disc is now 15×17 px with a 1.8 px
  stroke, sitting in the title's line at the lockup's head — sized and
  spaced as a mark, not a counter (after/desktop-header.png: the Θ reads
  as a theta in "Θ THEOVIRALOGY — THE GRAPH").
- *It joins the wordmark's hiding:* at ≤600 px `.mark b{display:none}`
  stands beside `.mark .mname{display:none}` — the whole lockup yields,
  and the navigation button stands alone with no glyph beside it
  (after/phone-header.png; DOM: sigil display none, 0×0).

The invariant holds in both widths: no unexplained glyph beside a
control — at desktop the mark is explained by the title it heads; at
phone there is no mark.

## 9. The Office's station-keeping — the count, as found

Measured on the final build (measure9.py; the drawn frame, ca > .05, the
draw loop's own threshold; the time slider stepped through all eight
canon stations in each configuration):

- **Resting scope** (anchors only, nothing expanded): the Office stands
  at **0 of 8** stations — it is a family member, and no family member
  stands in the resting scope.
- **Depth engaged, families open — stops 1, 2, and 3 alike**: the Office
  stands at **7 of 8** stations — stations 1 through 7, every station
  from its constitution (Session 1; stamp tIntro 1) through the Complete
  Canon, including after Session 4's amendment (tAmended 4) moved it
  under the cruxes: it keeps its station under its new parent, it does
  not blink. Its one absence is station 0, the Greater Canon, where the
  record has not yet constituted it — an absence of the state law, not
  of the rendering.

Against the old ledger's one-of-eight: on the derived ledger the Office's
station-keeping is continuous from its introduction in every
configuration that admits family members at all. (Its anchor A-OFF's own
arc is the stamps': the anchor stands at stations 1–3 and is dissolved
with the ejection at Session 4 — the record's act, rendered as recorded.)
No station was invented, added, or moved; this item changed no code.

---

*Built by the builder's hands under plan §5.6; certification is the
gate's and the Author's, not this report's.*

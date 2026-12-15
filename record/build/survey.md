# SURVEY — the seven graph files at defe24f

*Groundwork for Session 7 plan §5 step 2 (the generator). Measured 2026-12-13 on the clone at HEAD `defe24f` ("Graph: the story is back in its own area; the cleared strip stays clear"), working tree clean. Nothing in the clone was edited.*

## Headline numbers

| File | Bytes | Lines |
|---|---|---|
| `graph/index.html` (main) | 257,089 | 2,027 |
| `graph/session-1/index.html` | 257,148 | 2,028 |
| `graph/session-2/index.html` | 257,145 | 2,028 |
| `graph/session-3/index.html` | 257,155 | 2,028 |
| `graph/session-4/index.html` | 257,148 | 2,028 |
| `graph/session-5/index.html` | 257,154 | 2,028 |
| `graph/session-6/index.html` | 257,154 | 2,028 |

**The seven files are one file.** A full diff of each session page against the main page is exactly 6 diff lines — two changes, nothing else:

1. **Line 8 — the `<title>`.** Main: `<title>Theoviralogy — The Graph</title>`. Sessions: `<title>Theoviralogy — Session N · <name></title>`, with names: 1 · The First Convening; 2 · The Lesser Canon; 3 · The Implementation Council; 4 · The Design Subcanon; 5 · The Covening of the Graph; 6 · The Covening of the DD UI.
2. **Line 190 (session files only) — one injected line**, inserted after main's line 189 (between the storycard div and the detail aside, ahead of the main `<script>`): `<script>window.__SESSION=N</script>`. The main page has no such line; `window.__SESSION` is simply undefined there.

Everything else — all CSS, all markup, the entire data corpus (CANONS, NODES, EDGES, POSITIONS, SESSIONS, PROG, LEDGER6), the solver, the renderer, the tour — is **byte-identical across all seven files**. First differing byte in every session file is byte 248 (inside the title); last differing region ends 238,664 bytes before EOF (the injected line).

- Shared shell: 257,089 bytes of main, of which only the 44-byte title line is page-specific → **99.98% of the main page is common shell**.
- Per session page: page-specific content is the title line (57–66 bytes) plus the 36-byte injection → **≥ 99.97% of every session page is the shared shell**, and the per-page delta over main is +56 to +66 bytes total.

## How the per-page difference works at runtime

The two deltas are the whole per-page input surface:

- `window.__SESSION` (undefined on main, 1–6 on session pages) is the single switch. It drives: the session-page bootstrap at the end of the script (body class `sessionpage`, the wordmark's sub-line rewritten to "— SESSION N · ITS OWN GRAPH", `sessionView`/`timeIdx` initialised to N, the progression axis loaded); `buildLedger()` returning only that session's beats; `leaveSession()` navigating to `../`; the nav builder's `../` base prefix and current-page marking; and the "This Covening's record" nav row, present only on session pages.
- The `<title>` is static text; nothing in the script reads it.

Notably, everything a reader would call "the session's own content" — SESSIONS[n] (specimen, cruxes, settlements), PROG[n] (its stage names), its ledger beats — lives **inside the shared shell's data**, present in all seven files. A session page is the whole canon's data with one integer flipped.

## What a generator needs as inputs per page

Exactly two fields per page:

| Input | Main | Session N |
|---|---|---|
| `title` | `Theoviralogy — The Graph` | `Theoviralogy — Session N · <session name>` |
| `session` | *(absent — no injection)* | integer 1–6 |

The session names needed for the titles already exist in the shell's own data (SESSIONS[n].title carries them in long form; the short names in the titles are a separate small table the generator's page config must hold — they do not appear verbatim anywhere else in the file).

## Scope notes

- There is **no existing build tooling** in the repo: no Makefile, script, or generator; the seven files are hand-carried copies (which is how they stayed identical — and how any future hand edit would silently fork them; the Letter's seven-times tax is currently paid by discipline, not by mechanism).
- Out of the seven, and out of the generator's scope: `before/graph/index.html` (the frozen /before/ exhibit — never touched), `covenings/index.html`, the root `index.html`, `mormons/`, `study/` — separate pages, not copies of this shell.
- The published tree is the repo itself; the seven paths above are live URLs. A generator must emit to these exact paths.

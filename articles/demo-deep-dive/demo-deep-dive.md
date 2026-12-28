# The Demo Deep-Dive — What the Demo Repo's History Actually Holds

**Commissioned** by the Author in the Marketing chat, 2026-12-20 19:40 CST — "Like, you can go wild with this. Spend an hour or two on it. Send out multiple workers. Approach it from different angles. Analyze deep." — and dug the same evening by four parallel read-only workers (code movement, PR archaeology, her thought in order, conformance), assembled here by the coordinating seat.

**Ground:** the demo clone `~/workspace/clones/WhatDwellsBelow-demo` (remote `ViraXVespa/WhatDwellsBelow-demo`), git history 2026-08-19 → 2026-12-17 — 511 commits on the main line (514 across all refs), 100 pull requests. The Author (Vira) built a complete agent-working system there, solo, over four months, alongside the game it served. On 2026-12-07 she froze it as the referential base and the house began porting it into GameRight. The port carried the tools and dropped the system. This record is what the system's own history says — recovered for three consumers: the interim-divergences packet (whose thought and conformance sections lift from §§3–4 here), the words-page rework (whose direct input is the Beat Map, §2), and — through main — the Course Correction Plan's refinement and the Refactorer packet, where §3's propositions are the standard the restoration answers to.

**How to read the classes.** Every claim of motive or belief in this record is classed. **STATED** = carried in words in a record (the demo's protocol text, a PR body, her transmitted words in the house record). **RECONSTRUCTED** = the artifacts carry the pattern consistently; the motive or belief is the dig's reading of them, labelled, and a question is logged where her word could settle it. One refinement the conformance worker established and this record keeps: inside the demo repo there is no chat record, so a proposition classed STATED there means *stated in the demo's own protocol text* — which in that repo is the strongest form of statement that exists.

**The headline, in one paragraph.** The system was not designed top-down and it was not vague. It was built by a repeating move the record shows at least five times: build the smallest interpretive form, watch an agent (or the Author) misread it, replace that surface with a mechanically checkable one. A monolith GDD became an addressable database (2026-08-30); prose routing failed and was *burnt down* — her words in the commit body — and replaced by `routes.yaml`, routing as validated data (2026-09-16); body-reading became summary-only offload with a stop-and-propose gate (2026-09-12 → 09-16); path-blurred sessions became three paths with separate read lists, write lists, and stop conditions (2026-09-12). By the freeze, twelve load-bearing rules stand stated in the demo's own text (§3) — every one of them checkable, most of them enforced by a hook, a checker, or a refusal. The port dropped precisely the layer that made the rules *hold*: the enforcement and the logic, keeping the shapes.

---

## §2 — Beat Map: what the Author thought was happening

*Written for the words-page rework seat to lift whole. For each of the tale's standing beats: what the Author believed the system beneath her words was doing at that moment, and why that belief followed from what she had built. Evidence addresses per beat; stated vs reconstructed marked per claim, as elsewhere in this record.*

### Beat 1 — The founding lift (2026-12-07)

**What she thought was happening:** that "port the demo system" named a definite, findable thing. She had spent 2026-08-19 → 2026-12-07 building it in the open: the address form as validated data (`design/routes.yaml`, first at `da3eed2a`, 2026-09-16), the refusal posture (protocol by 2026-09-12; "no main fallback" at `9c400db3`, 2026-10-04), the maintained index with its delta log, the printed door card of `slice.py start`, bounded summary returns (catalog at `accc9c4d`, 2026-09-12; skill at `df04a3f1`, 2026-09-16). That same morning she froze the demo and declared it, in the freeze PR's body, "the frozen vertical slice and **the referential base for the rebuild**" (PR #109, `5c7ba3b2`, 2026-12-07; §5). She believed the reference could not be ambiguous, because it was written down, machine-checked where it mattered, and frozen.

**Why the belief followed:** in the system she built, a reference is not a description — it is an address that either resolves or fails a check (§3, P1/P12). She had no working model of a port that would carry a reference's *shape* while leaving its *resolution* behind, because nothing in her system could do that silently: a route that does not resolve refuses (P4).

**Classes:** the system's content — STATED (§3, P1–P12). The freeze's referential-base declaration — STATED (PR #109 body, §5). Her belief that the port would carry the system — RECONSTRUCTED from the artifacts and from the ask's own record (GameRight's founding commits, 2026-12-07, speak in port language from the first morning; the lift is stated in the skeleton README's words, quoted in the words tale's reworked Chapter 1).

### Beat 2 — The Dec 13 ruling (door/row)

**What she thought was happening:** that in adopting the house's door/row derivation she was adopting a form of her own door system. Her later words settle what she had believed: "Yeah, and I didn't know that at the time." and "The door.job stuff was supposed to remain." (house record; carried in the words tale). She believed the word "door," in the house's mouth, still pointed at the thing it pointed at in hers — a door that owns a system, with `door.job` selecting one part (`design/build-job-cycle.md`, first at `bf999921`, 2026-09-18; §4).

**Why the belief followed:** in her system a name is an address. The load graph is machine-checked (`tools/check_load_graph.py`, created `f2515f6d`, 2026-09-16; P12); a term whose referent had been swapped would fail the check, not pass quietly for six days. She had built a world in which shared words *cannot* silently diverge — so she listened for divergence with an ear her own system had trained.

**Classes:** her belief and its correction — STATED (her transmitted words, house record). The claim about why the belief was natural — RECONSTRUCTED from P12 and the load-graph evidence (§4, §5 of Angle C).

### Beat 3 — The Dec 14 filings (GR #544, GR #550)

**What she thought was happening:** that the filings were gap-lists measured against a shared baseline. GR #544 says GUIP never migrated; GR #550 says the slice machinery has no counterpart. In her vocabulary those words denoted specific machinery: the slice is "the User-opened worktree/session," opened by `slice.py open`, briefed by the printed door card, fed by one gather and one packet (§4, §6c/§7); the work cycle is the job cycle of `design/build-job-cycle.md`. She believed she was naming *absences in a copy*, the way a diff names them — both sides looking at the same original.

**Why the belief followed:** her whole filing practice in the demo ran on addressed, checkable units — one task file per task with `owner`/`status`/`done-when` (§3, P7), one PR per batch with the decisions written in the body (§5). A filing, in her system, is read against the thing it cites. She had no precedent for a filing being read against the reader's private derivation instead.

**Classes:** what the demo's terms denoted — STATED (§3 P7, §4 §6c/§7). Her belief about how the filings would be read — RECONSTRUCTED.

### Beat 4 — The Dec 18 commission, and the root-cause sentence

**What she thought was happening:** she ordered the correction — "Now we need to pause everything except the GPU chain and Signal page work, then come up with a plan to course correct everything to work the way it was intended to work." (2026-12-18 12:13 CST, plan of record) — and when the plan's first form started its fix at DepthDriver, she corrected its aim in one sentence (13:56 CST): "I don't see how your 'How' can start at DepthDriver when the root cause would have to be in not carrying over the proper stuff into tge GameRight repo in the first place." ("tge" as transmitted.) She believed the failure had a location: the copying step. Everything downstream was symptom.

**Why the belief followed:** it is her method, stated in her own freeze: the demo is *the referential base*; a divergence from a frozen, checkable reference is located where the copy was made, not where the copy later misbehaves. Her design logic had run this way since August — a surface that misreads gets replaced at the surface (§4 §8). She was applying the same diagnosis to the house that she had applied to her own system for four months.

**Classes:** the commission and the sentence — STATED (plan of record). The reasoning chain connecting them to the freeze — RECONSTRUCTED from PR #109 / `design/freeze.md` and the method record (§4 §8).

### Beat 5 — The Dec 19 re-ask, and the preservation sentence

**What she thought was happening:** the direction ended, "It should peeserve the work flow and protocol routing design, though." (transmission mark as transmitted.) She believed a scoped exclusion with a preservation clause would be read at its grain — the exclusion covering what it covered, the clause preserving what it named. She was, by then, re-asking for a thing she had already asked for on Dec 7 and ruled on since; the sentence was her attempt to fence the re-ask so the *rest* of the design would survive it.

**Why the belief followed:** every instrument she built honours grain mechanically. A candidate without a `when:` is refused, not approximated (§3, P2). The Approach is "the edit, in the order to type it" — scope is the substance (§3, P3). Boot reads are capped per surface and a door opens only on a matching trigger (P12). In her system, a clause's scope is not a matter of the reader's care; it is enforced by the form. She wrote the sentence in the grammar her system had taught her — and the house's instrument for carrying it was a relay summary, the one form in either system with no grain at all.

**Classes:** the sentence — STATED (her transmitted words). Her belief about how it would be carried — RECONSTRUCTED from P2/P3/P12.

### Beat 6 — Tonight's handover (2026-12-20)

**What she thought was happening:** that handing the restoration to Grok Bot — the Refactorer packets standing at `packets/refactorer-commission-2026-12-20/` in the GameRight repo (PR #1649), the prompt carried by her hand, the law stated in the commission's opening lines this time — would put the doctrine where the work is, in the form that had worked before. Because it had: in the demo, the mandate lived exactly there. PR #1's body (2026-09-12) carries the Grok Bot mandate in words — refactor-only sweeps, size floors, one cluster per branch+PR (§5). PR #29's body (2026-10-02) opens with a correction stated as law: "Design decisions: ask, never decide" (§5). The demo's agents worked under written mandates at the head of the work for four months, and the work held.

**Why the belief followed — and the open edge the record names:** in the demo, the written mandate was never the only thing holding. Behind the words stood the intercept layer denying the default tools (P6), the role-scoped surfaces (P9), the load-graph check in the same change (P12), the bounded retry budget (P11). The statements held because a checker stood behind them. Whether tonight's commission carries its own enforcement — whether the restoration will be *checked against §3's propositions* rather than merely *told about them* — is the conformance question the handover leaves open, and it is the question this record exists to make askable.

**Classes:** the demo pattern (mandate in the body, enforcement behind it) — STATED (PR #1 and #29 bodies, §5; P6/P9/P11/P12, §3). Its application to tonight — RECONSTRUCTED, and the open edge is named as this record's own inference, not as her oversight: she commissioned the packets before this dig existed; the propositions that would let the commission *check* its restoration are §3, written tonight.

---

---

## §3 — The System's Logic, as Conformance


Source tree: `~/workspace/clones/WhatDwellsBelow-demo` (settled tree at freeze, version 1.0.3).
Scope of this yield: the settled artifacts in that tree, read directly, plus the commit-subject
list for 2026-08-19 → 2026-12-17 obtained at the start of the dig.

**Method note / limitation (read first):** midway through the dig the demo clone failed an
execution-risk check in this environment, after which no git commands were run inside it and
no file in it was executed, opened in an editor, or copied out. All evidence below the commit
list is from plain text reading of files in the tree. Commit evidence is therefore limited to
hashes, dates and subjects from the one log listing taken before the stop (e.g. `1198d1d2`,
`9c400db3`, `dca404dc` below); no `git show` / diff-level archaeology was performed. Where a
proposition would need a diff to be settled, it is classed RECONSTRUCTED and the gap is named.

**Classes.** STATED = the rule/motive is carried in words in the record itself (a protocol doc,
a tool's docstring, a hook's denial text). RECONSTRUCTED = the artifacts carry the pattern
consistently but no text in the record states the rule or its motive. "Stated in the record"
is not the same as "in the Author's own words in chat" — no chat record exists in this repo,
so STATED here means stated in the demo's own protocol text.

---

## The propositions

### P1 — One address for work: `door.job`
**Proposition:** Every unit of topic work resolves through exactly one address of the form
`door.job` (or a bare `door`), and every routing surface — the route card, the smoke phases,
the shot flows, the unit queue, the slice start — is keyed by that same address, with the job
key winning over its door key where both exist. A restoration conforms if a job can be named
in this form and every subsystem answers to that name; it visibly fails if any subsystem needs
a second, parallel address for the same work.
**Evidence:**
- `design/routes.yaml` — the `doors:` map: each door has one `file:` and a `jobs:` map of
  job-name → sibling file; the separate `job_read_when:` map is keyed literally `door.job`
  (e.g. `input.platforms_gamepad`, `ui.recap`); header: "Agent navigation only."
- `design/routes.yaml`, `smokes:` — "numbered smoke phases per door or door.job (job key wins
  over its door)"; `shot_flows:` — "A job maps only to its own key"; `unit_queue:` /
  `unit_docs:` / `unit_files:` / `shot_states:` all keyed `door.job`.
- `design/build-job-cycle.md` §1: "A route **door** owns a system, and `door.job` selects one part."
- `design/tools-lookup.md`: `find.py route --job door.job`; `design/tools-build.md`:
  `slice.py start --job door.job`; `design/tools.md`: `gate.py build --batch [--visual door.job]`,
  `shots.py flow --job door.job`.
- Commit: `1198d1d2` 2026-10-07 "design/tasks: one task system for Web, Build and Bot" (the
  period in which the routes/tasks form settled; subject-level evidence only).
**Scope caveat (part of the proposition):** the address form governs *topic work*. The same
`routes.yaml` carries three other, separate namespaces — `gates:`, `bot_jobs:`, `skills:` —
and the Bot's jobs are addressed by the table in `BOT.md`, not by `door.job`. A restoration
that forced Bot jobs or gates into `door.job` would *not* conform to the demo.
**Class: STATED** (the form and the precedence rule are written in the artifacts).

### P2 — Memory is a maintained index plus a delta log; bodies are bought per item, with a stated why
**Proposition:** A session's memory is an index file (`session-plan.md`), not a transcript:
above a marker, a small set of kept heads; below it, an index of items each of which is either
Core (expanded into the packet, with a why-note) or a Candidate (listed only with a `when:`
condition, body bought on demand by naming its id). Every change to the index is one logged
operation appended to a delta log (`_logs/gather/delta.jsonl`), and a re-seed replays the delta
rather than discarding it. The packet stays small because items enter Core only with a why and
Candidates carry no body at all. A restoration conforms if context is assembled this way; it
fails if bodies are pasted without an index entry, if a candidate lacks a condition, or if
index changes are unlogged / not replayable.
**Evidence:**
- `tools/lib/slice/plan_index.py` (module docstring, verbatim): "The session-plan index: the
  gathered half of session-plan.md below `<!-- gathered -->`… `### Core` — C1 func
  `scripts/x.gd:build` (L12-58) — why (always expanded into the packet); `### Candidates` —
  K1 doc `design/x.md#Heading` — when: condition (listed with the condition, opened on demand)."
  And: "`slice.py adjust` mutates it (with `_logs/gather/delta.jsonl`); `slice.py expand`
  turns it into the packet."
- `tools/lib/slice/session_plan.py`: the mechanical seed caps the index — `MAX_SCRIPTS = 12`,
  `MAX_PATHS = 30`, `MAX_CANDS = 12` ("code-map candidates per system; the gather agent prunes
  or adds"); its selftest asserts "the seed is an index: no pasted doc or code bodies."
- `tools/lib/slice/plan_adjust.py`: a candidate without `--when` is refused ("a candidate
  needs --when (read if / read when)"); "Every op appends one line to
  _logs/gather/delta.jsonl"; `replay()` re-applies logged ops after a re-seed; a `--dry-run`
  writes no delta rows.
- `design/build-job-cycle.md` §1: "When the working set moves, `slice.py adjust` changes the
  index below `<!-- gathered -->`… Do not paste a transcript of files you read."
- `design/pc-offload.md`: "Do not list names or xref `^func` to rebuild a plan the Approach
  already states."
**Class: STATED.**

### P3 — The plan file has two write disciplines, split by section (revised — see Dropped)
**Proposition:** In `session-plan.md`, the kept heads *above* the marker (Outcome, Open
questions, Changed files, Latest results) are written directly, in the same turn a fact lands;
the two things below/through the tool — the index below the marker and the `## Approach`
section — are written *only* through `slice.py adjust`. The Approach's required substance is
the edit itself, in the order to type it: non-empty, at most 4000 characters, containing no
`## ` heading and no gathered marker; a refused Approach leaves the previous text untouched.
A restoration conforms if hand-editing the index or the Approach is impossible/refused and
the Approach gate above is enforced; it fails if the Approach is free-form prose or editable
by hand.
**Evidence:**
- `tools/lib/slice/session_plan.py` (INTRO, verbatim): "Write Outcome, Open questions,
  Changed files and Latest results above the marker in the same turn a fact lands. Approach
  is the edit in the order to type it. Write it only with `python tools/slice.py adjust
  approach`. Below the marker is the context index: change it with `python tools/slice.py
  adjust`, never by hand."
- `tools/data/gather/build-first.md`: "Change the index and the Approach only with
  `tools/slice.py adjust`."
- `tools/lib/slice/plan_adjust.py`: `APPROACH_CAP = 4000`; `approach_text_of()` refuses empty
  text, text over the cap, and text containing a `## ` heading or the marker; its selftest
  asserts "a refused approach must leave the previous Approach text."
- `tools/data/gather/packet-refined.md`: the Approach is "(edit order, what must stay true,
  the prove command)".
**Class: STATED.**

### P4 — Refusal posture: tools name the valid route and refuse otherwise; the base/default is never the fallback
**Proposition:** When a request falls outside the sanctioned route, the system's response is
a refusal that *names the valid alternative*, not a degraded execution: an invalid area fails
before anything launches, a halt or failed check refuses a launch, a missing required asset
fails loudly, and a fallback of any kind exists only with the User's explicit OK — never as
the silent default, and never the main checkout / base tree as a substitute worktree. A
restoration conforms if each refusal carries its valid route; it fails on any silent fallback,
catch-all, or "proceed on main/default anyway."
**Evidence:**
- `AGENTS.md` (demo root): "A missing or invalid required asset fails loudly; a fallback
  needs the User's OK."
- `design/prove.md`: "**No silent fallback.** A required asset or file that is missing or
  invalid fails loudly (error plus stop). A fallback exists only with the User's explicit OK."
- `design/tools-build.md`, `slice.py open`: "A halt file or a failed check refuses the
  launch… an area that is not a door or job fails before any grok command."
- `design/grok-build.md` §1: "A `route=in-worktree` failure means this is not a slice; do not
  create a replacement checkout."
- `design/tools-build.md`, `release.py week-start`: "Off `main`, `RESULT FAIL
  reason=not-main`: check out `main` and resume at step 1; do not read the other branch to
  diagnose it."
- Commit: `9c400db3` 2026-10-04 "Build protocol: retry forks the gather session, no main
  fallback, changelog ownership, Bot-only checks (#64)" — the "no main fallback" clause is in
  the subject itself.
**Class: STATED.**

### P5 — Offload returns are bounded summaries, never raw floods
**Proposition:** Every tool run and every offloaded read returns a bounded summary — a short
stdout (at most 30 lines, lists folded to first rows plus a count), one terminal `RESULT
<PASS|FAIL|INFO> … summary=<path>` line, and the full output behind a handle/path that is
read once, through the summary tool, with filters — never by opening the raw log. This bound
is a contract enforced by a checker, not a habit. A restoration conforms if the line cap,
the fold, and the RESULT line are machine-checked; it fails if any tool can dump raw logs or
unbounded lists into a session.
**Evidence:**
- `design/tools.md`, Contract: "Stdout is a short summary, at most 30 lines (a `--list` run
  60): long lists fold to the first rows plus a count (`agent_log.fold`)… The last line is
  always `RESULT <PASS|FAIL|INFO> k=v … summary=<repo-relative path>`." Contract is "enforced
  by `check.py tool-cli`."
- `design/tools.md` rule 4: "Read the `RESULT` line, then the summary once (`session.py
  summary JOB`), not raw logs or module bodies."
- `design/pc-offload.md`: "Do not use tree dumps, whole-file inventories or raw git output…
  read `python tools/session.py summary JOB` once… Do not read raw `_logs/` files."
- `design/tools-lookup.md`, `session.py summary`: "A `.jsonl` path with no filter is
  refused"; "`--files --read` prints a capped text slice of each and skips images."
- `tools/lib/slice/plan_adjust.py`: "applied ops fold after 12 (`--verbose` prints all);
  errors always print in full."
**Class: STATED.**

### P6 — At the machine boundary sits an intercept layer that denies the default tools and substitutes bounded ones
**Proposition:** Between the agent and the machine there is an enforcing layer, not advice:
a pre-tool hook denies the platform's default tools for the jobs the repo's tools own (tree
listing, directory grep, shell search, `git status|log|diff|show`, `python -c`, raw `_logs/`
reads, in-repo image reads/generation), and every denial names the sanctioned replacement
(`wdb__lookup` action or the `tools/` command). The MCP front-end is the same layer in
read form: replies page at ~60 lines with a handle for the rest, checks return only
`summary:` and `handle:`, and off-catalog commands, `_logs/` paths, images and `notes/` are
refused. A restoration conforms if bypass is denied at the boundary (including disguised
commands and cwd tricks); it fails if the bounded tools are merely recommended.
**Evidence:**
- `.grok/hooks/bin/wdb-pretool.py` (docstring): "PreToolUse hook. Deny default tools the
  pc-offload skill replaces." Denial texts, verbatim samples: "Git status/log/diff/show is
  denied. Use wdb__lookup action=changed when it is connected; otherwise python
  tools/find.py changed." / "Reading _logs/ is denied. Use wdb__lookup action=summary…" /
  "python -c is denied…" Its selftest enumerates ~50 allow/deny cases.
- `design/pc-offload.md`: "The repository hook enforces these defaults. Do not disguise a
  command, change cwd or use arbitrary inline Python to avoid it."
- `design/tools-mcp.md`, Contract: "pages of about 60 lines, `budget=N`… `check` replies
  `summary:` and `handle:` only… Refused: commands off the caller's catalog surface (Surf;
  Build is D), `_logs/` paths (use `action=summary`), images, `notes/`."
- `design/isolated-media.md`: "The repository hook denies in-repo Imagine/I2V… do not move
  cwd, rename tools or generate around the denial."
**Naming caveat:** the word "Intercept" appears nowhere in the demo record found; the layer
exists as the PreToolUse hook plus the MCP front-end. The discipline is supported; the name
is the house's, not the demo's.
**Class: STATED** (the denials and the contract are written, and self-tested, in the artifacts).

### P7 — The session/handoff boundary: a session carries continuity; a handoff carries an assignment; only the User crosses it by launching
**Proposition:** Three distinct carriers, never substituted for each other: (a) the *task
file* is the assignment — it survives sessions, carries intent, decisions, failed attempts
and open questions, and is compacted (not archived) as units complete; (b) the *session
plan* is same-worktree, same-session continuity across a context break only — it "does not
replace the task file or a survey handoff"; (c) a *survey handoff* exists only when a broad
survey has not begun implementation, and crossing into a new session happens only when the
User runs the launcher (`slice.py open` / the task's `resume:` line) — an agent never runs
that launcher, never forks a second implementation session, and a post-compact turn resumes
in the same session with one packet read, not a re-start. A restoration conforms if each
carrier stays in its lane and launches are User-only; it fails if a session plan is used as
a pickup system for a new session, or an agent launches/forks a session.
**Evidence:**
- `tools/lib/slice/session_plan.py` (docstring): "It does not replace the task file or a
  survey handoff."
- `design/build-handoff.md`: "Use a survey handoff only when a broad survey has not begun
  implementation; it is not a retry or a compaction mechanism." / "`session-plan.md` is only
  the same-worktree compact resume, not a second pickup system for a User-opened session."
- `design/grok-build.md`: "Only the User launches sessions with `slice.py open`. Do not fork,
  launch a second implementation session or edit the main checkout." / "A post-compact turn
  in this same worktree is one `action=packet all=true`, then continue. Do not re-run
  `slice.py start`."
- `design/build-job-cycle.md`: "a planned compact stop is mandatory… The worktree plan is
  same-session continuity, not the survey handoff."
- `design/tasks/README.md`: a task's `resume:` line "is the User's launcher… A Build session
  never runs or prints it"; on completion the task file is *deleted* and dependants lose it
  from `needs` — "Never mark a task done in place; there is no archive"; compaction keeps
  "Vira's words, decisions, open questions, open units and resume/handoff."
**Class: STATED.**

### P8 — One writer door per slice; a second door is read-only, asked about, or excluded by the conflict map
**Proposition:** Implementation in a slice has exactly one writer door. A second door may be
read freely; making it a second *writer* requires the User to name its owner first, and if
`routes.yaml`'s `conflicts_with` lists the pair, the second core is not implemented in that
slice at all. (Build is the stated exception in the other direction: it must *read* every
door a multi-system job touches before changing anything.) A restoration conforms if the
one-writer rule and the conflict pairs are enforced at slice start; it fails if two cores
are written in one slice by default.
**Evidence:**
- `design/web-session.md`: "Implementation default is one writer door… Second topic door:
  ask the User to name the owner first. That is the second *writer*. If `conflicts_with`
  lists the pair, do not implement the second core in this slice. Reading both is allowed."
- `design/routes.yaml`, `conflicts_with:` — symmetric pairs (inventory↔gear_ui/ui, hub↔
  interactables, player↔combat/content_pipeline, plus shared-write-file pairs
  `dungeon.stream`↔`graphics.volume`, `hub.bake`↔`graphics.buffer`, with the shared files named).
- `AGENTS.md` (demo root): "**Multi-system job:** list every system and read each one's doc
  and code-map row before changing anything."
- `design/load-graph.md`: "conflicts_with: web does not implement both cores of a listed
  pair in one slice. Build reads every door a multi-system job touches."
**Class: STATED.**

### P9 — Work is role-scoped: each surface (Gather, Build, Web, Bot) gets a disjoint, minimal tool surface
**Proposition:** Authority is allocated by role, not by trust: the gather role may not edit
or write at all — its shell is only the gather tools and its MCP only `wdb__lookup` /
`wdb__protocol`, and it changes the index solely through `slice.py adjust`; Build alone
loads the pc-offload skill (Bot, web/chat and isolated children do not); the Bot runs only
catalog commands flagged `A=Y` and only the one Job file its boot prints; web/chat writes
only through the one scratch the User runs. A restoration conforms if each role's surface
is enforced by the boundary layer (P6); it fails if roles share a general-purpose surface.
**Evidence:**
- `.grok/hooks/bin/wdb-pretool.py` (docstring): "WDB_ROLE=gather (the `slice.py open` gather
  agent): no edits or writes, shell only the gather tools, MCP only wdb__lookup /
  wdb__protocol"; `gather_reason()` denies write tools with "gather role: no edits. Change
  the index with python tools/slice.py adjust."
- `.grok/skills/pc-offload/SKILL.md`: "Not for Grok Bot, web/chat or isolated media/review
  children… This skill grants no new machine, runtime or network permissions."
- `design/tools.md`: "Catalog surface keys: **B** Bot, **W** web/chat, **D** Build; **A=Y**
  permits Bot execution"; rule 1: "The Bot runs only `A=Y` commands."
- `BOT.md`, Boot: "Open only that Job file… Job files do not restate this file."
- `design/web-session.md`: "After Phase 3, one `tools/_scratch.py` is the whole remaining
  action… The User runs only `python tools/_scratch.py`."
**Class: STATED.**

### P10 — Judgment work is isolated: a child does one bounded job and returns text; the parent owns acceptance
**Proposition:** Anything that would flood or bias the main session is pushed to an isolated
child with a narrow brief, and only text comes back: image review returns a text report (the
picture itself never enters the session without a scoped, expiring, read-only reference
grant), media generation runs in a scratch outside the git tree, verified isolated before it
starts, one child performing one media call with no retry/harvest/pack, and the parent —
never the child — owns seam checks, packing and acceptance. A restoration conforms if no
raw media or unreviewed generated result can enter the main session or the live tree; it
fails if a child can install its own output.
**Evidence:**
- `.grok/hooks/bin/wdb-pretool.py`, `IMAGE_READ`: "Reading an image into this session is
  denied. Use python tools/shots.py review PNG --question Q (only the text report comes
  back)."
- `design/tools-build.md`, `slice.py references`: grants are "Exact content-bound read-only
  images, original session/unit, 2-hour expiry; no shell or generation exception."
- `design/isolated-media.md`: "The runner stages a scratch directory outside the git tree
  and verifies isolation with `grok inspect` before generation… A successful inspect reports
  `inspect=ok instructions=0`; otherwise generation is refused… One child performs one media
  call and copies its output; it does not retry, harvest, pack or composite… never install
  an unreviewed result as a fallback."
- `design/grok-build.md`: "Use isolated `shots.py review` when a text assessment is
  sufficient; use `shots.py show` for the User."
- Commit: `dca404dc` 2026-11-14 "Build: gather agent in slice.py open + read-only wdb MCP
  (P1-P5) (#85)"; `c08f8b34` 2026-11-16 "Build sim: bug-report menu fixes + gather/MCP fixes
  (#86)" (subject-level evidence for the gather/MCP build-out).
**Class: STATED.**

### P11 — Verification is the cheapest sufficient check, run bounded times, and reported as gates — never as proof
**Proposition:** Proof discipline is itself a conformance surface: choose the cheapest check
that would fail if the outcome were wrong; prove against the stated intent and a
User-confirmed reference, not against a prior run of the same code; a red prove permits one
small corrective edit and one rerun, then stop and report the log path (at most 2 gate reruns
per task); and results are reported as "gates pass," with visual/audio acceptance explicitly
unverified until the User confirms. A restoration conforms if the retry budget and the
report wording are enforced; it fails on loop-until-green or on "proved" claims from gates.
**Evidence:**
- `design/prove.md`: "Choose the cheapest check that would fail if the change were wrong,
  run once, reported as command plus `RESULT` line plus counts." / "Prove against intent,
  not yourself." / 'Report "gates pass", not "proved".'
- `AGENTS.md` (demo root): "Report "gates pass", never "proved"; visuals and audio stay
  unverified until the User confirms."
- `design/tools.md` rule 10: "At most 2 gate reruns per task… a red prove allows one small
  corrective edit and one re-run, then stop and report the log path… Two fixes that do not
  move the metric mean the cause is unnamed: improve the instrumentation, not a third fix."
- `design/build-job-cycle.md` §3: "Prove is one small corrective edit and one rerun; still
  red, stop and report the log path."
**Class: STATED.**

### P12 — Reading is rationed by the route, not by curiosity: boot is a fixed small set, and a door is opened only on a matching trigger
**Proposition:** What a session reads is determined by `routes.yaml`, not by exploration:
boot is capped per surface (`boot_max`: AGENTS + the path file + the plan pair; Bot: AGENTS
+ BOT.md), each gate/door doc is opened only when its `when:` / `read_when:` matches the
work, topic bodies must not name design paths ("`See also:` is forbidden"), and already-loaded
files are never re-fetched. A restoration conforms if the load graph is machine-checked
(`check.py load-graph` must pass in the same change as any doc edit); it fails if sessions
boot by walking the tree or if routing lives in prose cross-references.
**Evidence:**
- `design/routes.yaml`: `boot_max:` per surface; every gate carries a `when:`; every door a
  `read_when:`; header: "Topic bodies must not name design/*.md paths."
- `AGENTS.md` (demo root): "Navigation is only `design/routes.yaml`. `See also:` is
  forbidden." / "Do not fetch this file again."
- `design/load-graph.md`: "1. Boot is at most AGENTS + path file + (web/Build) protocol +
  constraints… 3. No mutual See also. 4. One job phrase belongs to one door."
- `design/protocol.md`: "Open a topic door only when its `Read when` matches, a Job table
  names it, or the User names that work."
- `design/prove.md` (Docs row): "`check.py load-graph` in the same change. RESULT PASS is
  required before the change is reported done. It is not deferred to ship."
**Class: STATED.**

---

## Dropped / revised candidates

1. **Candidate 3's "weighing as required substance" for the Approach — DROPPED.**
   No text in the demo makes the Approach carry a weighing of alternatives. Its required
   substance is the edit in typing order (P3): `session_plan.py` INTRO, "Approach is the
   edit, in the order to type it"; `packet-refined.md`, "(edit order, what must stay true,
   the prove command)"; the only gates in `plan_adjust.py` are non-empty, ≤4000 chars, no
   `## ` heading, no marker. The judgment/weighing act exists, but it lives elsewhere: the
   gather role's `slice.py adjust report --text TEXT`, whose argument is described in
   `plan_adjust.py` as "report: the door/job judgment" and which writes
   `_logs/gather/report.md` (delta summary + the text), optionally with `--halt`. The
   candidate fused two different artifacts; the restoration standard should keep them apart.
2. **Candidate 1's unscoped "every job" — REVISED, not dropped.** `door.job` governs topic
   work only; gates, Bot jobs and skills are separate namespaces in the same `routes.yaml`
   (see the scope caveat in P1). Stated unscoped, the proposition is false against the record.
3. **Candidate 6's name "Intercept" — NOT IN THE RECORD.** The discipline is fully supported
   (P6), but no file found in the tree uses that name; the artifacts say "PreToolUse hook"
   and "progressive front-end" (MCP). Flagged so the restoration does not import a name and
   mistake it for a demo artifact.
4. **Candidates 5 and 6 as fully separate mechanisms — KEPT SEPARATE, with the seam named.**
   They overlap in effect (bounded returns) but the record keeps them apart: P5 is the
   *output contract of the tools themselves* (checked by `check.py tool-cli`), P6 is the
   *boundary enforcement against the platform's default tools* (the hook + MCP refusal
   surface). Collapsing them would lose the conformance test that matters for P6: a system
   can satisfy P5 and still fail P6 by merely recommending the bounded tools.

No other starting candidate was dropped: 1, 2, 4, 5, 6 (discipline), and 7 are all supported
by the record, 3 in revised form. P8–P12 are additions the dig surfaced as load-bearing
(each is enforced by a checker, a hook, or a refusal in the tree — the test used for
"load-bearing" throughout).

---

## Evidence index (files read for this yield)

`AGENTS.md`, `BOT.md`, `design/routes.yaml`, `design/grok-build.md`,
`design/build-job-cycle.md`, `design/build-handoff.md`, `design/protocol.md`,
`design/constraints.md`, `design/prove.md`, `design/pc-offload.md`, `design/tools.md`,
`design/tools-build.md`, `design/tools-lookup.md`, `design/tools-libs.md`,
`design/tools-mcp.md`, `design/doc-library.md`, `design/code-map.md`,
`design/load-graph.md`, `design/web-session.md`, `design/isolated-media.md`,
`design/tasks/README.md`, `.grok/skills/pc-offload/SKILL.md`,
`.grok/hooks/bin/wdb-pretool.py`, `tools/lib/slice/plan_index.py`,
`tools/lib/slice/session_plan.py`, `tools/lib/slice/plan_adjust.py`,
`tools/data/gather/build-first.md`, `tools/data/gather/packet-seed.md`,
`tools/data/gather/packet-refined.md` — all under
`~/workspace/clones/WhatDwellsBelow-demo/`. Commit subjects cited: `9c400db3`
(2026-10-04), `1198d1d2` (2026-10-07), `dca404dc` (2026-11-14), `c08f8b34` (2026-11-16).

---

## §4 — Her Thought, In Order


**Scope and method.** Read-only dig of `~/workspace/clones/WhatDwellsBelow-demo`, git history 2026-08-19 → 2026-12-17, 514 commits (`git rev-list --all --count`). Authorship on the record: 316 commits as `Vira <viraxvespa@gmail.com>`, 195 as `github-actions[bot]` (version stamps / archives — machinery, not thought), 2 as `Muse (WDB hub)`. Everything below is grounded in a commit hash, a file state at a named commit, or a verbatim quote. Where the artifacts do not settle *why* she changed her mind, this section says so and puts the question in §8 instead of reconstructing it. Inference is labelled **[inference]** wherever it appears.

**A correction to the brief's premise, on the record.** The brief names "the founding design doc dated 2026-09-12." No design doc in this repo is first created on 2026-09-12. What 2026-09-12 actually is: the day the *agent-working system* was founded — three PRs in one day retiring Copilot and installing the Grok Bot session protocol, PC offload, and documentation-facade routing (`e39cdefb`, `accc9c4d`, `144c6682`, all 2026-09-12). The founding *game* design document is earlier: `Demo_GDD.md`, created 2026-08-23 (`2c5e5f81`), and the founding *design-database* act is 2026-08-30 (`55aacfbd`). The brief also dates the pc-offload skill to 2026-09-16/17; the catalog `design/pc-offload.md` is 2026-09-12 (`accc9c4d`) and the skill form `.grok/skills/pc-offload/SKILL.md` is 2026-09-16 (`df04a3f1`). These datings matter because the order is the argument of this section: **the game design came first, the split into a database second, and the agent protocol third — all within three weeks.**

---

## 1. 2026-08-19 → 2026-08-26 — A game first; the document arrives after the slice exists

The repo opens with code, not design. First commit:

> `21ae4d40` 2026-08-19 — "Initial commit: What Dwells Below vertical slice (Godot 4.7)."

Nineteen commits follow on 2026-08-19 alone, all in her hand, all game-facing ("Polish slice art, collision, void, and gamepad menus"; "Lock demo answers; vendor, finds, bonuses, recap, swings"; `8098c9ad`). The design document is written *about a thing that already runs*:

> `2c5e5f81` 2026-08-23 — "Create Demo_GDD.md" — commit body, verbatim: **"Added GDD to repo."** 910 lines added.

Its first lines state its own epistemic status:

> "**What Dwells Below — Demo Game Design Document** / **Version 1.1** / (Compiled from all locked decisions + final sprite pipeline)"

And its acceptance criterion already contains the seed of everything later in this repo:

> "A fresh Grok Build instance can recreate the entire demo from this document + the public repository."

**[inference]** The document's job, from its first version, is not to inspire a human team — it is to be *sufficient for an agent instance that has never met her to rebuild the work*. That is the load-bearing premise the rest of the history keeps tightening.

The GDD then lives as a single edited file for a week: at least fifteen "Update Demo_GDD.md" commits 2026-08-23 → 2026-08-26 (`d644b936`, `c166a1e8`, `478bdd61`, `0213962a`, `100d9005`, `9b38fa29`, `4b30be60`, `6fe8ced9`, `52c6539a`, `0bdca9ea`, `a5c6a009`, `0400fa4c`, `a324e3f2`, `7bd1724a`). The record shows the *cadence* (revise the one document, repeatedly, in her hand) but the individual diffs were not all read for this section; what each micro-revision changed in her thinking is **not settled by the reads taken here** — see Question Q1.

Two other firsts in this window:

- `5f03c518` 2026-08-26 — "Create AGENTS.md": the agent-facing instruction file appears three days after the GDD.
- `85be7278` 2026-08-26 — "Rebuild from Demo_GDD.md": the GDD's acceptance criterion is exercised almost immediately — the document is used as a rebuild source, not shelved as reference.

## 2. 2026-08-30 — The founding design act: one document becomes a database

> `55aacfbd` 2026-08-30 — "Documentation rework" (commit body is a Grok share link, no prose reasoning).

**Both states, from the commit's own stat:**

- **Before:** `Demo_GDD.md`, a single file that had grown past 1,600 lines; no `design/` tree.
- **After:** `Demo_GDD.md | 1614 +----------------------------------------------` (i.e. gutted to a stub) and 25 new files: `design/README.md` (80), `design/overview.md` (106), `design/protocol.md` (66), `design/constraints.md` (52), `design/coverage.md` (81), `design/tunables.md` (151), `design/ui.md` (134), `design/debug.md` (168), `design/art-pipeline.md` (259), plus one file per game topic (combat, dungeon, enemies, hub, input, inventory, player, skills, save-tech, camera, feel, edge-cases, archives, audio-visual). 2,228 insertions across 26 files.

The new `design/README.md` names what the thing now is — and is not:

> "This folder is the documentation database for humans and agents. It is not one Game Design Document."

And it legislates against regression, in the house rules for editing the files:

> "Keep one concern per file." / "Put numbers in `tunables.md`, not buried in paragraphs." / "Mark live-only behavior under **Live snapshot**." / **"Do not reintroduce a single 100KB GDD."**

The same commit creates `design/protocol.md` in a form worth quoting because later revisions narrow it. At `55aacfbd` the protocol is addressed to one kind of agent ("You are operating as a Grok Build coding agent") and its core discipline is already complete in embryo:

> "MUST implement only what this database explicitly requires. MUST NOT invent systems, skills, rarities, hub upgrades, meta-progression, or co-op scaffolding." … "This database remains the source of design intent across context compaction, tool calls, or new sessions. The live tree remains the source of truth for shipping code."

**Direction of the revision [inference, from the stat and the texts]:** the change is not editorial tidying. A monolith an agent must ingest whole is replaced by addressable units an agent can open selectively — one concern per file, numbers quarantined in one file, intent vs. live-behaviour explicitly typed ("Binding design" / "Live snapshot" / "Protocol" — the Document kinds table in `design/README.md`). Every later mechanism in this repo (doors, routes, packets, offload summaries) is this same move applied again at a smaller scale.

## 3. 2026-09-02 → 2026-09-11 — Sessions acquire boundaries before they acquire tools

- `9947f8d7` 2026-09-02 — "Agent Behavior Update" creates `design/web-session.md` (first appearance of the web/chat session file). The session, not the chat, becomes the unit: a session has phases, a start, and an end.
- `36fb882c` 2026-09-02 — "Grok Build Week 2" touches `design/sessions.md`: the leave-off record exists by the second week. (Its exact first-creation commit was not isolated in this dig; it is present in the tree and referenced as the Build leave-off by 2026-09-12 — see Q2.)
- The week itself becomes a container: "Grok Build Week N" commits recur from Week 2 (2026-09-02) through Week 15 (`94d62d04`, 2026-12-05). **[inference]** Work is being organised into bounded campaigns with a pin/close ritual at each end, weeks before the versioning doc formalises "new week" as a user-spoken trigger (see §6).

## 4. 2026-09-12 — The system day: three load-bearing choices land in one day

This is the densest reasoning day in the repo. Three PRs, all authored by Vira, each replacing a named before-state.

### 4a. The session/handoff boundary is drawn by *path* — `e39cdefb`, 2026-09-12, "Retire Copilot; add Grok Bot session protocol (#1)"

**Both states:**

- **Before:** one agent path (Copilot) with `design/copilot-session.md` (100 lines); `design/protocol.md`, `design/refactor.md`, `design/grok-build.md`, `design/web-session.md`, `design/versioning.md`, `design/README.md` all written against Copilot.
- **After:** `design/copilot-session.md` deleted; `design/grok-bot-session.md` added (150 lines); every one of those files retargeted (the PR's own bullet list, verbatim: "Docs: retarget design/protocol.md from Copilot to Grok Bot", and likewise for refactor, grok-build, web-session, versioning, README); plus "add 0.3.9 changelog; require squash-merge + changelog for Grok Bot PRs".

The retargeted `design/protocol.md` (state at `e39cdefb`) states the boundary principle that the house later lost and is now recovering:

> "Path is **Grok Build (CLI)**, **web / chat**, or **Grok Bot**. Recognize the path from `AGENTS.md`. Follow that path's session file. **MUST NOT treat another path's deliverable rules as a license to skip your own.**"

And each path gets a different memory:

> "Grok Bot: follow `design/grok-bot-session.md` and `design/refactor.md`. **Do not read topic files, `design/sessions.md`, `design/session-log.md`, or `design/changelog/`.**" / "Grok Bot … MUST NOT write `design/sessions.md`, `design/session-log.md`, or `design/changelog/`."

> "Web / chat: one goal per session. After Phase 7 in `design/web-session.md`, stop. The next goal is a new session." / "Grok Build: one session family per development week… A mid-week new CLI chat is a catch-up, not a new week." / "Grok Bot: one sweep session. After the User ends the sweep or the legal worklist is empty, stop."

**The thought, as evidenced:** a session boundary is not "when the chat ends." Each path has (i) its own read list, (ii) its own write list, (iii) its own definition of *done/stop*, and (iv) an explicit prohibition on importing another path's rules. The handoff surfaces are likewise path-owned: `design/sessions.md` + `design/session-log.md` are, verbatim, "not the web / chat or Grok Bot hand-off."

### 4b. PC offload: the machine measures, the agent reads a summary — `accc9c4d`, 2026-09-12, "Grok Bot batch: PC offload, folder moves, changelog archive (#6)"

The PR bullet, verbatim:

> "tools: PC offload catalog for Bot + Build — Add summarize_scripts, check_script_cap, list_facade_cluster, and run_build_gate **so agents measure/inventory/verify via _logs summaries instead of reading bodies**. Shared catalog in design/pc-offload.md; Build may write tool summaries under _logs (still gitignored)."

First state of `design/pc-offload.md` (at `accc9c4d`), verbatim core:

> "Run heavy inventory / Godot / smoke work on the **User's PC** via these tools. Agents should **read only the `_logs/*/summary.txt` files** those tools write - not raw Godot logs, not whole script bodies just to measure or inventory."

> Rules: "1. Prefer filesystem `Length` (dir / Get-Item / Get-ChildItem) over reading file contents to measure size. 2. After a preferred runner finishes, open **only** its summary path below. 3. Do not dump whole `.gd` files into chat unless editing them or the User asked."

The catalog form is fixed from birth: **Job | Command | Summary (read only this)** — ten rows in the first version (housekeep, oversize inventory, func-level inventory, facade cluster, script cap gate, import/compile, phase smokes, hostify lint, post-split gate, build gate).

**Before-state:** nothing — there was no offload discipline; an agent that needed a size or an inventory read the body. **After-state:** measurement is a local tool's job, and the agent's read is contractually bounded to one summary file per job. This is the packet-smallness principle (§7) in its first, purest form: *the return, not the work, is what must be small.*

### 4c. The door is invented — for documents — `144c6682`, 2026-09-12, "Grok Bot: documentation facade routing (0.3.12) (#7)"

The PR bullet, verbatim:

> "Add design/doc-refactor.md and expand Bot mandate so **fat topic design docs split like art-pipeline doors**. Pilot: ui, debug, input, inventory **as doors with job tables**; siblings hold heavy sections. Add tools/list_oversize_docs.ps1 (read _logs/oversize-docs/summary.txt)."

First state of `design/doc-refactor.md` (at `144c6682`), verbatim:

> "Grok Bot may refactor **topic design markdown** the same way it facades scripts: **one door file plus siblings opened only when the job matches**. Goal: cut routing tokens without losing binding comprehension."

> Model: "`design/art-pipeline.md` is the template: 1. Facade keeps Status / Read when / See also / Code (if any). 2. Facade states it is the door and has a **Job → Open** table. 3. Sibling files hold the heavy sections. 4. **Callers keep linking the facade path (`design/ui.md`) unless they need one sibling.**"

Caps, same file: door "Prefer under **4KB** — Job table + non-negotiables only; no live-snapshot dumps"; sibling "Prefer under **8KB**"; hard stop "~12KB". Token rules: "After inventory, open **one** facade and **only** the sibling for the active job. Do not concatenate all siblings into chat 'for context.'"

**Both states, quantified from the commit stat:** `design/debug.md` 296 lines mostly deleted → door + `debug-menu.md`, `debug-playtest.md`, `debug-anim-browser.md`, `debug-smokes.md`; `design/ui.md` 274 lines mostly deleted → door + six siblings; `design/input.md` 231 → door + five siblings; `design/inventory.md` 204 → door + four siblings.

Note the template's origin, stated in the file itself: the door pattern was *copied from code* — scripts had already been facaded ("facade keeps the original public path; helpers take host/pt/ui/p" — `design/README.md` code-map rules), and `art-pipeline.md` had already become a door for art work. On 2026-09-12 she applies the code pattern to the documentation. **[inference]** The door is not a docs idea that later reached code, nor a code idea that later reached docs — by this date it is one pattern she is deliberately running in both media, and `doc-refactor.md` says so in terms ("the same way it facades scripts").

## 5. 2026-09-15 → 2026-09-16 — The read loop is attacked repeatedly, then the routing is burnt down and rebuilt

The commit subjects in her hand tell this stretch without any gloss:

- `55b05539` 2026-09-15 — "Read Loop Cleanup Pt. 1" (touches `design/protocol.md` ±47 lines, `design/grok-build.md` ±92, `design/README.md`, `design/sessions.md`, and ~35 more files — a system-wide tightening of who reads what, when).
- `270c074c` 2026-09-15 — "Even More Optimizations"
- `c1779a66` 2026-09-16 — "(Yes, Even) More Docs Optimizing"
- `8aa14224` 2026-09-16 — "Final Docs Optimization Pass (Hopefully)"
- `da3eed2a` 2026-09-16 — "New Routing Logic" — commit body, verbatim, in her hand:

> **"Last optimization attempt failed, so I burnt it all down and made a new system."**

That sentence is the clearest "what changed her mind looks like" specimen in the repo: not an incremental patch note but a recorded verdict on the previous approach, followed by replacement rather than repair. (Compare the freeze rule she later writes for the whole repo, §7 — fixes move forward; here the *system* is what moves forward, by being replaced.)

### The replacement: `design/routes.yaml` — first appearance `da3eed2a`, 2026-09-16

**Before-state:** routing lived in prose — `design/README.md`'s topic table plus `See also:` lines plus per-file "Read when" headers, i.e. an index a reader had to interpret. The pre-burn README (at `da3eed2a^`) already shows strain: "This file is the **topic index** only. Do not open this file's topic table 'for context.' … `See also:` lines and index rows are not a read list."

**After-state (first version of `design/routes.yaml`, verbatim head):**

> "# Agent navigation only. Topic bodies must not name design/*.md paths.
> # Human topic index stays in design/README.md and is not a boot file.
> version: 1
>
> boot:
>   agents: AGENTS.md
>   paths:
>     web: design/web-session.md
>     build: design/grok-build.md
>     bot: design/grok-bot-session.md
>
> requires:
>   web: [design/protocol.md, design/constraints.md]
>   build: [design/protocol.md, design/constraints.md]
>   bot: []
>
> indexes:
>   topics: design/README.md
>   live: design/code-map.md
>   graph: design/load-graph.md"

And the address form itself, same file:

> "doors:
>   input:
>     file: design/input.md
>     read_when: "gamepad, keyboard/mouse, web touch, rebinding, prompts, aim-line"
>     jobs:
>       platforms_gamepad: design/input-gamepad.md
>       rebind_prompts: design/input-rebind-prompts.md
>       kb_mouse: design/input-kb-mouse.md
>       web_touch: design/input-web-touch.md
>       live_snapshots: design/input-live.md"

**This is the first appearance of the door→job address structure as data:** a named door, a `read_when` condition, and named jobs each resolving to exactly one file. The same commit adds the machine check for it: `tools/load_routes.py` (216 lines, new) and a rewritten `tools/check_load_graph.py` (448 lines changed). **[inference]** The reasoning step is: prose routing failed (her verdict, above), so routing becomes a *file a tool can validate* — the address either resolves or the check fails; there is no interpretive middle. That is the refusal posture (§6) arriving first as a data format.

The same day, the offload discipline is promoted from catalog to *skill*:

> `df04a3f1` 2026-09-16 — "New Tools for PC Offloading" — creates `.grok/skills/pc-offload/SKILL.md` and `.cursor/skills/pc-offload/SKILL.md` (40 lines each).

The skill's operative text (at `df04a3f1`), verbatim:

> "Read `design/pc-offload.md` and follow it. That file is binding. … 1. Pick the catalog row that matches the job. 2. Run that command from the repo root. 3. Read **only** that row's `_logs/*/summary.txt` … 4. **If no row exists and the work would be expensive in-session, propose a new runner and wait. Implement it only when the User has approved that runner.**"

And the catalog it points at gains the rule in its expanded form (at `df04a3f1`): "**New runner:** if the next step would open many untouched files, ingest a raw Godot log, grep the tree into chat, or hand-count bytes, stop. Use a catalog row when one exists. If none exists, propose a runner (name, command, summary path, what tokens it saves) and wait."

**Direction [inference]:** between 2026-09-12 and 2026-09-16 the offload rule hardens from *preference* ("prefer Length", "read only the summary") to *gate* ("stop… propose… and wait"). The expensive act is no longer merely discouraged; it is interrupted.

One more same-week specimen of staged, self-aware building, quoted because the commit body is hers and carries no technical content at all:

> `f2515f6d` 2026-09-16 — "Staged docs rework (#9)" — bullets verbatim: "* Wave 1 — Wee! * Wave 2 — AHHHHHH!!!! * Wave 4 — MEOW! * Wave 4 — MOO! * Wave 5 — Ooooh! * Final commit."

The rework itself (207 insertions, 120 deletions across 23 files, incl. `routes.yaml` +28 and a 73-line expansion of `tools/check_load_graph.py`) was executed in named waves. The record shows the wave structure; it does not say what each wave contained — see Q3.

## 6. The refusal posture, stated as law — and the maintained index with its delta log

Two mechanisms the brief asks about are best evidenced in their mature, final-tree form, with their first appearances dated as closely as this dig could isolate them.

### 6a. Named routes or refuse; the base is never the fallback

Final-tree statements, verbatim:

- On launching work (`design/tools-build.md`, `slice.py open` row): "**an area that is not a door or job fails before any grok command**"; "A halt file or a failed check refuses the launch."
- On the week branch (`design/versioning.md`): "With no week branch (and no `--ref`) `slice.py open` and `slice.py start` fail: Build tells the User a new week has not started (step 1); **main is never the fallback**." And: "Build never touches `main`, and `main` stays untouched while Build work is going on."
- On retry (`9c400db3`, 2026-10-04, PR title verbatim): "Build protocol: **retry forks the gather session, no main fallback**, changelog ownership, Bot-only checks (#64)" — bullet: "Retry/START use documented grok forms (worktree create + --cwd -r --fork-session); every PR ships a changelog entry; **main untouched during Build work**."
- On missing assets (`design/ui-style.md`): "A missing asset fails loudly; no fallback texture or color."
- On the packet (§7): a route or job that cannot be gathered does not silently widen the read; the session closes the seed itself or stops.

**First appearance of the posture [evidence-bounded]:** the posture exists in embryo on 2026-09-12 — Grok Bot "MUST NOT invent systems… MUST NOT invent numbers" (`design/protocol.md` at `e39cdefb`), i.e. *absent a named authority, the act is prohibited, not improvised*. It becomes structural on 2026-09-16 when `routes.yaml` makes an unnamed area unresolvable. The explicit "never the fallback" phrasing for `main` first appears at `9c400db3`, 2026-10-04, "Build protocol: retry forks the gather session, no main fallback, changelog ownership, Bot-only checks (#64)" (`git log --reverse -S 'main is never the fallback'`), and stands in the final tree's `versioning.md` §2: "With no week branch (and no `--ref`) `slice.py open` and `slice.py start` fail: Build tells the User a new week has not started (step 1); main is never the fallback." The direction across all specimens is one-way: every revision found *narrows* what happens on a miss (interpret → check-fails → fail-before-any-command), none widens it.

### 6b. The maintained context index and its delta log

**First appearance:** the pair is already protocol by 2026-09-12. `design/README.md` at `e39cdefb`, verbatim:

> "End of a Grok Build session: **update `design/sessions.md`, prepend `design/session-log.md`**, and write the series-open changelog file when the User commits `0.N.0`."

- `design/sessions.md` = the maintained index of *where work stands* (the leave-off). `design/protocol.md` guards its limits in the same era: "MUST NOT treat `design/sessions.md` as a substitute for git / live-tree inspection."
- `design/session-log.md` = the delta log, **prepended** — newest first, append-only in effect, never rewritten as a summary.
- The third maintained index is the code map: at 2026-08-30 it lives inside `design/README.md` ("When live scripts are split under the 10KB cap, update this code map in the same slice"); by 2026-09-16 it is its own routed file (`indexes: live: design/code-map.md` in `routes.yaml`), updated *in the same slice* as the change it records — the rule survives to the final tree (`design/build-job-cycle.md` §4: "Update affected docs, code-map rows and any changed tunable documentation").

**The thought [inference]:** three different temporal shapes are kept separate on purpose — current state (`sessions.md`, rewritten), history (`session-log.md`, prepended, never edited into a narrative), and structure (`code-map.md`, edited in the same act as the code). No one of them is allowed to do another's job; `sessions.md` is explicitly forbidden from substituting for the live tree.

### 6c. The card — it is a printed door card, not a file (late correction to this dig's first pass)

The brief names "the card's form" as a load-bearing choice. No `*card*` design *file* exists, which is why a file search missed it: **the card is the printed output of `slice.py start`.** Final-tree evidence, verbatim:

- `design/tools-build.md`, `slice.py start` row: "First command inside a slice worktree: **the door card (phases, shot flows, STEP 0 note, job cycle, first-message rules, session facts)**. First run writes `_logs/slice-state.json`… A named door or job also writes the `session-plan.md` seed when missing… `--door D` / `--job door.job` / `--task ID`".
- `design/routes.yaml` (unit-queue comment): "slice.py start --door D picks the first not done (`--unit-done` marks it done at Complete…), and **the card prints only that unit's flow, state, docs and files**."
- `design/routes.yaml` (prove comments): "Build prove: numbered smoke phases **per door or door.job (job key wins over its door)**" and shot flows likewise "per door or door.job. A job maps only to its own key (its door's flows are shown as 'door-level, maybe not this screen', never as the job's)."
- `design/build-job-cycle.md`: "follow **the start card's** load/import steps" and "A **route card** or file inventory is navigation, not source review."

**The card's form, as evidenced:** one card per slice start, scoped to exactly one door or `door.job`, containing only that unit's phases, shot flows, first-message rules and session facts — the bounded, addressed briefing an agent session opens with. Its first-appearance commit was not isolated in this dig (the `slice.py` file history begins at `bf999921`, 2026-09-18, the same commit that first carries `build-job-cycle.md`); whether the card predates the tool in a chat surface is Q5.

The other candidate the brief may mean is the **task file**:

- First system form: `1198d1d2` 2026-10-07 — "design/tasks: one task system for Web, Build and Bot".
- Final form (`design/tasks/README.md`), verbatim fields: "The lines above the first `## ` heading: `id` (the file name), `owner` (build, web or bot: who picks it up), `status` (open, active or blocked), `done-when`, optional `needs` (ids it waits on; set while blocked). Build handoffs also carry `area`, **`door`, `job`**, `units` and `done`…"
- Its lifecycle enforces smallness and non-archival: on completion the file is **deleted**, dependants lose it from `needs`, and "one line goes into the branch's changelog entry. Never mark a task done in place; **there is no archive**." Compaction rule, same file: "each done unit becomes one line (label, sha, result) and its tried/failed/baseline lines go; **Vira's words, decisions, open questions, open units and resume/handoff stay**."

Also in the final Build docs, the words do occur: "follow the start card's load/import steps" and "A route card or file inventory is navigation, not source review" (`design/build-job-cycle.md`). Whether her "card" is the task file, the start card, or something that lived outside this repo is **not settled by this record** — Q5.

## 7. 2026-09-18 → 2026-12-07 — The packet, the job cycle, and the freeze

- `bf999921` 2026-09-18 — "Relic lang (#12)" is the commit under which `design/build-job-cycle.md` first appears (`--diff-filter=A`). Its final form defines the vocabulary the whole late system runs on, verbatim: "A **slice** is the User-opened worktree/session; a **unit** is one piece of its task. A route **door** owns a system, and **`door.job` selects one part**." — This is the first file-level home of the literal `door.job` address form found by this dig; the structure it names (doors with named jobs) dates to `routes.yaml`, 2026-09-16 (§5). The exact first commit containing the literal string `door.job` was not isolated — Q4.
- The packet, final form (`design/build-job-cycle.md` §1 and `design/grok-build.md`), verbatim discipline:
  > "One gather. A refined packet is **one `wdb__lookup action=packet all=true`** (core bodies, candidates; write the Approach if absent). **Do not page it** or file-read `session-context.md`." … "On any post-compact turn, one `wdb__lookup action=packet all=true` from the current `session-plan.md` index. **Do not re-walk the repo or repeat lookups the packet holds.**"
  > "Outcome is **one measurable line**. Open questions lists **only what is still unanswered**. … Latest results is **replaced, not appended**… **Do not paste a transcript of files you read.**"
  And the MCP contract (`design/tools-mcp.md`): "`lookup action=packet` with no `budget` returns **the whole packet in that reply** (Approach, core, candidates), **not a 60-line page**."
  
  **Dating note:** the packet machinery's strings arrive late in the record — `session-plan` first at `01c4e43e`, 2026-11-09 ("Grok Build Week 11 (#83)"), `session-context` first at `dca404dc`, 2026-11-14 ("Build: gather agent in slice.py open + read-only wdb MCP (P1-P5) (#85)") — i.e. the packet is a November formalisation of the September disciplines (bounded reads, maintained index), not a September artifact. The `door/job` slash form, by contrast, is present from `01559f25`, 2026-09-16, the routes.yaml day.

  **The packet's smallness, precisely [evidence]:** the packet is small not because it is truncated — explicitly the opposite, it must arrive whole, unpaged — but because its *index* is curated: a maintained `session-plan.md` index (the `<!-- gathered -->` section, changed only via `slice.py adjust`), an Approach written once and corrected against code ("If the Approach disagrees with the code, trust the code and `slice.py adjust approach`, then edit"), and kept sections that are replaced rather than accumulated. Smallness is a property of the *selection*, enforced by forbidding re-gathering.
- The handoff boundary, final form (`design/build-handoff.md`, first appearing as its own file at `ba42afc4`, 2026-11-07, "Build docs cleanup… (#80)"), verbatim: "A normal task continues in its current session. Context breaks resume there too. **Use a survey handoff only when a broad survey has not begun implementation; it is not a retry or a compaction mechanism.**" … "`session-plan.md` is only the same-worktree compact resume, **not a second pickup system** for a User-opened session." … "The tool prints the launch command for the User. Stop; **do not launch it** or implement from the survey session." — Three continuity mechanisms (resume-in-session, compaction packet, survey handoff) are kept rigidly distinct, each forbidden from doing the others' work — the 2026-09-12 path-boundary principle (§4a) applied inside a single path.
- The end of the record: `5c7ba3b2` 2026-12-07 — "Freeze the demo repo and move the version line to 1.0.0 (#109)". `design/freeze.md`, verbatim: "This repo is the finished vertical slice, frozen… **the referential base** for the full-game rebuild in the new `WhatDwellsBelow` repo and the tools rebuild in `WhatDwellsBelow-tools`. Development happens there, not here." What never lands again: "New features… Refactors, cleanups, and reorganizations. Balance, feel, or design changes." Exceptions "need the User's explicit say-so, named in the change itself." The last substantive commit, `40947cfe` 2026-12-17, is a support patch (licence, CI residue, spelling) — upkeep, exactly as the freeze permits.

## 8. The order she built things in, as a reasoning sequence

Per the record (each step's address above):

1. **A running game** (2026-08-19) — the artifact precedes every document.
2. **A document sufficient to rebuild it** (`Demo_GDD.md`, 2026-08-23) — sufficiency-for-a-fresh-instance is stated as an acceptance criterion in v1.1.
3. **An agent instruction file** (`AGENTS.md`, 2026-08-26) and an immediate rebuild-from-the-document (same day).
4. **The document split into an addressable database** (2026-08-30) — one concern per file; numbers quarantined; intent/live/protocol typed. *This had to exist before anything else agent-facing could be routed.*
5. **Session boundaries** (web-session 2026-09-02; week containers from 2026-09-02) — work acquires starts, stops, and leave-offs.
6. **Path separation + prohibition-by-default** (2026-09-12, `e39cdefb`) — three paths, three read/write lists, "must not invent."
7. **Bounded returns from the local machine** (2026-09-12, `accc9c4d`) — the agent reads summaries, not bodies. *This had to exist before scale: it is what makes the database and the codebase cheap enough to work in.*
8. **The door pattern generalised to documents** (2026-09-12, `144c6682`) — copied explicitly from script facades; doors get job tables and size caps.
9. **Routing as validated data, after the prose version failed** (`routes.yaml`, 2026-09-16, `da3eed2a`) — her verdict on the failure is in the commit body; the replacement is machine-checked (`load_routes.py`, `check_load_graph.py`).
10. **The offload gate hardened into a skill** (2026-09-16, `df04a3f1`) — preference becomes stop-and-propose.
11. **The job cycle and the `door.job` address in prose law** (`build-job-cycle.md`, first at `bf999921`, 2026-09-18) — Gather-once, packet, kept-sections discipline.
12. **One task system across all three paths** (2026-10-07, `1198d1d2`) — with `door`/`job` as task header fields; tasks delete on completion, no archive.
13. **Refusal codified for the branch itself** (2026-10-04, `9c400db3`: no main fallback; final `versioning.md`: "main is never the fallback").
14. **Handoff vs. resume vs. compaction formally separated** (`build-handoff.md`, 2026-11-07).
15. **The whole repo frozen as a referential base** (2026-12-07) — the system ends by making itself the specification for its successors.

**[inference — the through-line]:** every step replaces an *interpretive* surface with an *addressable* one, and every replacement is triggered by a recorded failure of the interpretive version (the monolith GDD, prose routing, body-reading, path-blurred sessions). She does not design the system top-down in these artifacts; she builds the smallest form that works, watches where an agent (or she) misreads it, and replaces that surface with one that can be checked mechanically. The two verbatim specimens of the trigger are "Last optimization attempt failed, so I burnt it all down and made a new system." (`da3eed2a`) and the freeze's forward-only posture. Whether she would describe the method that way is Q6.

## §5 — PR Archaeology: The Unflattened Record


**Subject repo:** `ViraXVespa/WhatDwellsBelow-demo` (local clone `~/workspace/clones/WhatDwellsBelow-demo`).
**Method:** `gh pr list --state all` (full census), `gh api` per-PR commit and comment pulls (paginated), and `git log origin/main` in the clone to match PRs to their main-line landing commits. Read-only on every repo. Scratch data: `~/workspace/scratch/2026-12-20-prarch/` (`prs.json` via `/tmp/prarch/prs.json`, `pr_detail.json`, `comments.txt`).
**The Author's warning, as handed to this angle:** "a lot of data on main may be hidden in PRs due to how the squash anx merge stuff was done during the demo development" ("anx" as transmitted). This angle tests that warning against the record. It holds — with one refinement the record itself supplies (§4).

---

## 1. The PR census

| Measure | Count | Address / basis |
|---|---|---|
| PRs, all states | **100** | `gh pr list --repo ViraXVespa/WhatDwellsBelow-demo --state all --limit 1000` |
| PR numbers | 1–113 | The 13 missing numbers (75, 78, 81, 82, 87, 90, 91, 93, 96, 100, 106, 110, 111) are exactly the repo's **13 issues** — the numbering is complete; nothing is hidden in the gaps |
| Merged | **69** | PR state field |
| Closed unmerged | **31** | PR state field — but see §3: every one landed by consolidation |
| PR span | **2026-09-12 → 2026-12-17** | First PR #1 created 2026-09-12T08:02Z; last PR #113 merged 2026-12-17T17:07Z |
| Commits carried by all PRs | **2,243** | Per-PR `pulls/N/commits`, paginated (seven PRs exceed the 100-commit first page: #24: 128, #63: 131, #69: 165, #71: 195, #72: 135, #74: 121, #94: 110) |
| Commits in merged PRs | 2,109 (in 69 PRs) | Same |
| Commits in closed PRs | 134 (in 31 PRs) | Same |
| Multi-commit PRs | **81 of 100** | 19 PRs carried a single commit |
| PR body text, total | **291,131 characters** | Sum of body fields; 192,952 chars in merged PRs alone; 7 PRs have empty bodies |
| Conversation comments | **34** | All by ViraXVespa; all are consolidation/closing notes (§3) |
| Reviews / review comments | **0 / 0** | `pulls/N/reviews`, `pulls/N/comments` — the record is bodies, not threads |
| PR authorship | All 100 PRs under the `ViraXVespa` account | Author field on every PR |
| Commit authorship inside PRs | **Grok Bot 1,154** (+2 as "Grok-Bot"), **Vira 1,082**, Muse (WDB hub) 2, Muse 1, github-actions[bot] 2 | Commit author names across all 2,243 PR commits |

**Main's side of the ledger:** `origin/main` carries **511 commits**, 2026-08-19 → 2026-12-17. The first **194** of them (through 2026-09-11) predate the PR system entirely — direct-to-main work from "Initial commit: What Dwells Below vertical slice (Godot 4.7)" (2026-08-19). The PR era is only the second half of the repo's life.

**How the 69 merged PRs appear on main:**

- **63** as squash commits with a `(#N)` suffix — one commit per PR, however many commits the PR carried.
- **1** as a true merge commit: #112, `c6906d08` "Merge pull request #112 from ViraXVespa/demo-lists-skills-array" (2026-12-12).
- **5** merged PRs — **#24, #66, #73, #95, #97** — have **no `(#N)` marker anywhere on main**. Their work is on main under bare titles (e.g. #66's landing commit `1198d1d2`, 2026-10-07, "design/tasks: one task system for Web, Build and Bot", no suffix). A reader searching main's log for the PR number finds nothing; only the PR's own page connects the two. *(Inference, labelled: these five were most likely merged in a way that dropped the suffix, or their head work was folded in through another branch; the API records them MERGED, and their content is on main, but the exact mechanism is not recorded in what this angle read.)*

---

## 2. Significant PRs — what the PR carried vs what main says

Main's representation of a merged PR is one subject line. The "commits carried" column is what that one line replaced.

| PR | Dates (2026) | State | Commits carried | Title (= the squash subject on main, where one exists) |
|---|---|---|---|---|
| #1 | Sep 12 → Sep 12 | MERGED | 16 | Retire Copilot; add Grok Bot session protocol |
| #2 | Sep 12 → Sep 12 | MERGED | 97 | Grok Bot Refactoring |
| #6 | Sep 12 → Sep 12 | MERGED | 7 | Grok Bot batch: PC offload, folder moves, changelog archive |
| #11 | Sep 18 → Sep 18 | MERGED | 1 | Grok Bot parallel surface |
| #24 | Sep 28 → Sep 28 | MERGED | 128 | Grok Build Week 5 *(no `(#24)` on main)* |
| #29 | Oct 2 → Oct 2 | MERGED | 4 | Build protocol pass: classify-first, shot gap process, smoke map, hub entry events, stale refs |
| #63 | Oct 4 → Oct 4 | MERGED | 131 | Shared image library, bindings, localization and all overnight work (single squash-merge from main) |
| #64 | Oct 4 → Oct 4 | MERGED | 5 | Build protocol: retry forks the gather session, no main fallback, changelog ownership, Bot-only checks |
| #66 | Oct 7 → Oct 7 | MERGED | 2 | design/tasks: one task system for Web, Build and Bot *(no `(#66)` on main)* |
| #69 | Oct 14 → Oct 14 | MERGED | 165 | Grok Build Week 7 |
| #70 | Oct 17 → Oct 21 | CLOSED | 7 | Size sweep: five scripts under 10KB (balance.gd left, needs a call) |
| #71 | Oct 21 → Oct 21 | MERGED | 195 | Grok Build Week 8 |
| #74 | Nov 3 → Nov 3 | MERGED | 121 | Refactorer catchup *(empty body)* |
| #85 | Nov 14 → Nov 14 | MERGED | 12 | Build: gather agent in slice.py open + read-only wdb MCP (P1-P5) |
| #89 | Nov 21 → Nov 22 | MERGED | 55 | Week 13: controls, transitions, minimap, torches, gates, web perf |
| #94 | Nov 28 → Nov 28 | MERGED | 110 | Grok Build Week 14 |
| #97 | Dec 5 → Dec 5 | MERGED | 3 | Retire wip *(no `(#97)` on main; −77,545 lines, 172 files)* |
| #98 | Dec 5 → Dec 5 | MERGED | 92 | Grok Build Week 15 |
| #99 | Dec 6 → Dec 6 | MERGED | 70 | gdhealth sweep: split long/complex functions, fix signal refs |
| #102 | Dec 6 → Dec 6 | MERGED | 90 | gdhealth: complexity sweep + prove-failure fixes + Grok Bot size splits (stacked on #99) |
| #104 | Dec 6 → Dec 6 | MERGED | 11 | Repair the App dependency cycle (audit cuts C1-C6) |
| #109 | Dec 7 → Dec 7 | MERGED | 2 | Freeze the demo repo and move the version line to 1.0.0 |
| #112 | Dec 12 → Dec 12 | MERGED | 1 | lists.yaml: skills map → key array (DD #1417 pin compat) *(the one true merge commit)* |
| #113 | Dec 17 → Dec 17 | MERGED | 1 | Support patch 1.0.3: Apache-2.0, CI residue cured, GameRight shot spellings, CC0 journal font |

**The cadence the titles reveal:** the working unit was the *week*. "Grok Build Week 5" (#24) through "Week 15" (#98) — #24, #65 (Week 6), #69 (Week 7), #71 (Week 8), #73 (Week 9), #76 (Week 10), #83 (Week 11), #88 (Week 12), #89 (Week 13), #94 (Week 14), #98 (Week 15) — each a single PR carrying a week of work, 39–195 commits at a time. Main's log reads as eleven quiet lines; the PRs are eleven weeks of a working system running at full tilt.

**What the PR record adds, per significant PR:**

- **#63 is the single deepest flattening in the repo.** It absorbed an entire stack of 27 open PRs (#36–#62 — see §3) plus "every earlier overnight branch" (its body's words), and landed as one commit, `43a5a46d`, +14,634/−7,050 across 558 files. Its own body is 24,773 characters — the largest in the repo — organised by theme (gameplay/balance, input, …) in a way no commit list reproduces.
- **#71 "Grok Build Week 8"** is main's blandest line and the repo's largest PR: 195 commits, +10,715/−7,990, 1,131 files. Inside it, commit subjects in the Author's hand show the week as lived: "Updated tasks to not be stupid." (`b4e7ebbe`), "Fixed broken Slice starter." (`1e98fba3`), "Death recap uses the Skills journal." (`c74e1988`).
- **#97 "Retire wip"** deleted **77,545 lines** across 172 files. Its entire body is: "Got rid of all the old data". On main it has no `(#97)` marker at all.
- **#74 "Refactorer catchup"** (121 commits) and **#83 "Grok Build Week 11"** (67 commits) have **empty bodies** — for these, the squash commit's bullet list is the *only* narrative that exists anywhere. The flattening there is total because the PR layer was never written.
- **#2 "Grok Bot Refactoring"** (97 commits, 231 files, +10,729/−8,036) was opened as a work-in-progress record — its body says "**Do not merge yet.** PR #2 only." and tracks a size sweep table (facade before→after sizes) with a "**Blocked:** `balance.gd` (instance vars)" line — the same `balance.gd` that PR #70, five weeks later, still leaves open ("balance.gd left, needs a call"). It merged the same day it opened.

---

## 3. The closed PRs: "closed" never meant rejected

All 31 closed-unmerged PRs carry a closing comment from the Author, and every one names a consolidation, not a rejection:

- **#3, #4, #5** (Sep 12) — each closed 2026-09-12T14:15Z with (posted twice per PR):
  > "Superseded by consolidated PR #6 (https://github.com/ViraXVespa/WhatDwellsBelow/pull/6). Closing as duplicate/extra."
  (The link points at the pre-rename repo name; #6 is "Grok Bot batch: PC offload, folder moves, changelog archive" — the three closed PRs' exact subjects, batched.)
- **#36–#62** (27 PRs, opened Oct 2–3) — each closed in a two-minute sweep, 2026-10-04 03:48–03:50 UTC, with the identical comment:
  > "Included in #63 (single squash merge from main)."
  These 27 PRs carried **122 commits** and **93,981 characters of PR bodies** — a full overnight programme (localization setup, perf pass: "hub load 8.2s to 4.5s", input sweeps, shot tooling, docs sweeps) that exists on main only inside #63's single commit.
- **#70** (Oct 17) — the one PR whose title admits an open decision ("balance.gd left, needs a call"), closed 2026-10-21 with:
  > "Merged into grok build w8 branch."
  — i.e. folded into the Week 8 PR (#71).

**Finding:** in this repo's practice, a PR was a *staging surface*, not a proposal. Work was staged in as many PRs as the work naturally made, then consolidated into one landing PR and the staging PRs closed with a pointer. Any later reader who treats "closed unmerged" as "rejected" inverts the record: **31 of 31 closed PRs landed.**

---

## 4. What the flattening actually hid — a refinement of the warning

The squash commits are not bare titles. GitHub's squash default pasted each PR's commit subjects into the squash commit body as bullets, and those bodies survive on main: #71's squash commit carries all **195** bullets for its 195 commits; #63's carries **226 lines**; #102's body preserves its gdhealth batch structure commit by commit. **Commit messages were not lost.**

What the flattening *did* hide, quantified:

1. **The PR bodies: 291,131 characters of structured record** — summaries, theme-by-theme change lists, gate results, "Not in this PR" sections, blocked items, notes for the user. None of it is reachable from main's log. The bodies are where the *reasoning* lives (§5); the bullets on main are only what changed, never why, what was decided, or what was deliberately left out.
2. **PR-level identity for consolidated work.** The 27 PRs inside #63 had their own titles, scopes, and bodies (93,981 chars). On main they are indistinguishable — one commit, one title that names none of them ("Shared image library, bindings, localization and all overnight work").
3. **The five unmarked landings** (#24, #66, #73, #95, #97): no `(#N)` string exists on main to search by.
4. **Diff boundaries.** A week's PR (#71: 1,131 files) is one diff on main; the intermediate states — what was tried mid-week and revised before the week closed — exist only in the PR commit lists.
5. **The discussion layer is thin by design:** 34 comments, 0 reviews. There are no debates settled in comment threads to recover; the Author's corrections and decisions were written into the *next PR's body* or the protocol docs, not into threads (see #64's "from Vira's decisions", #66's "following Vira's answers").

---

## 5. Verbatim record — design reasoning, decisions, corrections (with addresses)

**PR #1, "Retire Copilot; add Grok Bot session protocol", 2026-09-12** — the founding act of the agent system, invisible on main behind "+247/−160, 11 files":

> "- **Mandate:** refactor-only sweeps; 10KB ship floor + under-5KB sweep target; prefer **new shared modules** for near-identical spanning control flow; existing owners only when they already own the concern and stay under the size cap; one cluster per branch+PR."

**PR #29, "Build protocol pass…", 2026-10-02** — item 0 is a correction to how the agent had been deciding:

> "0. **Design decisions: ask, never decide** (`grok-build.md`, once; pointers in `AGENTS.md`, `protocol.md`): design/product decisions and open questions go to the User through `ask_user_question` (Grok Build's question card), batched, 2-4 options with a recommended default, even under always-allow. Always-allow covers permissions only. No committee/subagent deliberation. Reworded `protocol.md` "Player-facing ambiguity: ask / Build decides" and "All previously open design questions are closed", which gave Build no mechanism and a reason to stay silent."

The same body records where the pass came from: "Build-protocol pass from the Receptionist/How-to-Play dry-run stress test" — a protocol change earned by a stress test, a provenance main's log does not carry.

**PR #63, opening line of body, 2026-10-04:**

> "**Squash-merge this PR alone; all other PRs are closed.**"
>
> "This PR carries the whole former stack (#36-#62, every earlier overnight branch, merged into it) plus the shared image library."

**PR #64, "Build protocol: retry forks the gather session…", 2026-10-04:**

> "Build protocol fixes from Vira's decisions (tasks A-F)."

and on changelog ownership, attributed in the body:

> "- Entry rule (Vira): every PR ships a changelog entry, never omitted; player-facing in tone but not limited to player-visible changes (docs, tooling and refactor work get a short plain-language bullet)."

The same body is a worked example of the house's evidence discipline: it separates what the official Grok docs "settle" from what they "do not settle" about session/worktree behaviour, and builds the protocol only on the settled half, with a CONFIRM line to the Author on the unsettled point.

**PR #66, "design/tasks: one task system for Web, Build and Bot", 2026-10-07:**

> "One task system for Web, Build and Bot in `design/tasks/`, following Vira's answers to the proposal."

Its design, in the body and nowhere on main: one `<id>.md` per open task with `owner` / `status` / `done-when` / `resume` fields; "Finished = `task.py done ID`: the file is deleted… **There is no archive.**" And a boundary stated plainly: "It says Web and Bot create tasks for another owner only when Vira says so."

**PR #85, "Build: gather agent in slice.py open + read-only wdb MCP (P1-P5)", 2026-11-14:**

> "Implements plan phases P1-P5 of the Build gather + `wdb` MCP plan (Vira: "Defaults" to all open questions). P6 (live model runs) is not done"

— the gather-agent-plus-MCP architecture (a read-only repo MCP, a gather agent fenced by `WDB_ROLE=gather`, a session-plan context index) lands here, with its prove line: "`python3 tools/check.py prove --base 4671089c` PASS (12 ran, 0 failed…)".

**PR #109, "Freeze the demo repo…", 2026-12-07** — the freeze's reasoning, of which main shows only the version stamp:

> "- **Freeze policy** (new doc, routed in the navigation): the demo is the frozen vertical slice and the referential base for the rebuild. What still lands here is critical fixes and the upkeep that keeps the slice verifiable (nightly selftests, gates, CI repairs). Features, refactors, content, and balance changes never land here — development continues in the new WhatDwellsBelow and WhatDwellsBelow-tools repos."

**PR #113, the final PR, 2026-12-17** — a defect named rather than smoothed, in the house's own later idiom:

> "**Named dependency:** the NOTICE points at .github/FUNDING.yml, which does not stand in this repository — the demo is excluded from the donations setup. The pointer is named here rather than silently carried or quietly dropped."

---

## 6. Closing — what the flattening hid

The demo's main line is 511 commits; its PR layer is 100 staging surfaces carrying 2,243 commits and 291,131 characters of written record. The squash practice preserved the *what* (commit subjects survive as bullets in squash bodies) and erased the *why* (bodies), the *shape* (a week per PR; stacks consolidated into single landings), and in five cases the *address* (no `(#N)` on main). The two largest erasures are structural, not textual: the 27-PR overnight stack inside #63, whose individual scopes exist nowhere on main, and the protocol-founding PRs (#1, #29, #64, #66, #85) whose bodies are the only place the working system's rules are stated *with their reasons and their provenance in the Author's decisions*. The Author's warning stands, sharpened: the data hidden in the PRs is not commit data — it is decision data.

**Gaps named, not filled:**

- PR head branches are deleted and their commit objects are not in the local clone; per-commit detail beyond subject/author (diffs, full messages) was read from the GitHub API's commit lists, not from local objects. Commit *bodies* inside PRs (beyond subjects) were not enumerated — how much reasoning sits in full commit messages vs PR bodies is an open question for a deeper pass.
- The mechanism behind the five unmarked landings (#24, #66, #73, #95, #97) is not recorded in what this angle read; labelled inference in §1.
- The 13 issues interleaved in the numbering (#75–#111) were used only to prove numbering completeness; their content belongs to another angle.
- Seven PRs have empty bodies (#74 and #83 among them); for those, no PR-layer record exists to recover — the squash bullet list is the whole record.

**Questions logged:**

1. Should the five unmarked PRs (#24, #66, #73, #95, #97) get a written cross-reference somewhere durable, since main's log cannot be searched for them?
2. #70's open item — `balance.gd` over the size floor, "needs a call", first flagged as blocked in PR #2 (2026-09-12) — was it ever resolved in the successor repos, or does the call still stand?

---

## §6 — Code Movement: How the System Was Built by Moving Things


**Source:** `~/workspace/clones/WhatDwellsBelow-demo` (remote `ViraXVespa/WhatDwellsBelow-demo`), git history 2026-08-19 → 2026-12-17, 511 commits on the main line as read 2026-12-20.
**Method:** `git log` (reverse, dated), `git show --stat` on named commits, `git log -M/-C --summary` rename detection, `git log --follow`/`-S` pickaxe for first appearances, and diffs/stat for the commits cited. Evidence addresses are short hash + date + path as it stood at that commit. Statements beyond the record are labelled **[inference]**. Gaps are logged as open questions at the end, not filled.

**Scope note on verification:** the excavation below rests on the git reads completed for this angle. One later batch of verification reads (exact first-commit pinpoints for `design/routes.yaml`, the gather packet files, and any "card" subsystem) did not complete, so those three items are carried as open questions rather than asserted dates. Everything else is tied to a commit read in this dig.

---

## 1. Chronological movement narrative

### Phase 0 — The game arrives whole; the system does not exist yet (2026-08-19 → 2026-08-25)

- `21ae4d40` 2026-08-19 — "Initial commit: What Dwells Below vertical slice (Godot 4.7)." `scripts/`, `scenes/`, and a `tools/` directory are present from the first commit. At this point `tools/` is game-build tooling, not an agent system — no design tree, no routes, no session protocol.
- 2026-08-19 alone carries ~17 substantive commits (slice polish, LOS/HP/smashables `90ae0d6b`, demo reframing `0cf6f6ba`, hub naming `f2491a53`). The motion is entirely *inside the game*: features accrete in place, nothing is extracted.
- `2c5e5f81` 2026-08-23 — `Demo_GDD.md` created, then edited in at least 13 commits through 2026-08-26 (`d644b936`, `c166a1e8`, `478bdd61`, `0213962a`, `100d9005`, `9b38fa29`, `4b30be60`, `6fe8ced9`, `52c6539a`, `0bdca9ea`, `a5c6a009`, `0400fa4c`, `a324e3f2`, `7bd1724a`). **The first design artefact is a single monolithic document at the repo root** — the ancestor the later `design/` tree is a reaction against. [inference: the sheer edit count on one file is the pressure that later produces the split design tree; the split itself is documented in Phase 3.]

### Phase 1 — First agent-facing surface, and the first refactor wave (2026-08-26 → 2026-09-11)

- `5f03c518` 2026-08-26 — `AGENTS.md` created. This is the first file in the repo addressed to an *agent* rather than to the game. Same day: `85be7278` "Rebuild from Demo_GDD.md" — the GDD is already being treated as a spec to rebuild from, not just documentation.
- 2026-08-29 → 2026-08-30 — the first named refactor sequence: `9c83e26c` "Smoke refactor" (08-29), then on 08-30 `10878b96` "Refactor Part 1", `4e8e7e88` "More refactoring", `a108864f` "Refactor 3", `27d532b9` "Refactor completion", `edfe0d0c` "Refactor Fixes". Direction: consolidation after the slice's accretion — the first time motion is *reorganisation* rather than addition.
- `55aacfbd` 2026-08-30 — "Documentation rework": first appearance of the `design/` prefix in the history (per `--diff-filter=A` on `design/`). The design layer begins here, twelve days after the game, initially as documentation reorganisation.
- `42d5b536` 2026-09-01 — "Copilot refactor": an agent (Copilot) is the named subject of a refactor commit. Agent-specific session material exists by now as `design/copilot-session.md` (its deletion in `e39cdefb`, Phase 3, is the evidence it existed before 2026-09-12).
- `39592d5e` 2026-09-05 — "New Tools": `tools/` begins growing as a distinct concern in commit subjects.
- `0da1ccde` 2026-09-05 — "Agents rework" (plural). By early September the repo's motion is already dual-track: game commits and agent-system commits interleaved, with version-stamp commits (`chore: stamp 0.2.x [skip ci]`) beginning to bracket nearly every substantive commit from 2026-09-04 (`bc43962b`, stamp 0.2.11) onward.

### Phase 2 — Pre-system churn: the game is rebuilt around the docs (2026-09-09 → 2026-09-11)

- `e7a9d2cf` 2026-09-09 — "Grok Build Week 3"; `1eeb15fb` 2026-09-10 — "Post-Grok Build bugfixes"; `19629569` 2026-09-10 — "Made the code squeaky clean." Weekly Grok Build batches are an established rhythm *before* the formal session protocol lands — the practice precedes its own protocol document by at least one weekly cycle.
- `bd52bb43`/`37e56cdf` 2026-09-11 — "Forging Update Pt. 1 / Pt 2": still game-feature motion on the eve of the system turn.

### Phase 3 — THE SYSTEM TURN: 2026-09-12, four landings in one day

This is the single densest movement day in the repo's history and the hinge of this angle. Four substantive commits, in order:

1. **`e39cdefb` 2026-09-12 — "Retire Copilot; add Grok Bot session protocol (#1)"**
   - `design/copilot-session.md` **deleted** (100 lines) → `design/grok-bot-session.md` **created** (150 lines). A rename-by-replacement: the session protocol changes owner and name in the same act.
   - Also touched: `design/protocol.md` (±24), `design/refactor.md` (±50), `design/versioning.md` (±26), `design/web-session.md`, `design/grok-build.md`, `design/session-log.md`, `design/README.md`, `AGENTS.md`. 11 files, +247/−160.
   - **The session layer is born here as a named, owned protocol** — replacing a predecessor that was named for a different agent.
2. **`90bb9417` 2026-09-12 — "Grok Bot Refactoring (#2)"** — the great code split (see §3). Monolith scripts are cut into facade + helper files across `scripts/app.gd`, `scripts/combat/`, `scripts/data/`.
3. **`accc9c4d` 2026-09-12 — "Grok Bot batch: PC offload, folder moves, changelog archive (#6)"**
   - `design/pc-offload.md` **created** (52 lines) — the pc-offload design doc's first appearance.
   - `design/changelog/*.md` (the 0.2.x series, ~30 files) → `design/changelog/archive/0.2/*.md`, with a new `design/changelog/archive/README.md`. The changelog is *archived by moving*, establishing the pattern that old material is relocated, not deleted.
   - Folder moves in code: `scripts/combat/sfx.gd` → `scripts/audio/sfx.gd`; `scripts/combat/debug_menu.gd` → `scripts/debug/debug_menu/debug_menu.gd` (first cluster-folder move — see §3).
4. **`144c6682` 2026-09-12 — "Grok Bot: documentation facade routing (0.3.12) (#7)"** — the design tree gets the same facade treatment the code got in (#2):
   - `design/debug.md` 296 → ~40 lines, spawning `design/debug-anim-browser.md` (87), `design/debug-menu.md` (62), `design/debug-playtest.md` (112), `design/debug-smokes.md` (40).
   - `design/input.md` 231 → small facade, spawning `input-gamepad.md`, `input-kb-mouse.md`, `input-live.md`, `input-rebind-prompts.md`, `input-web-touch.md`.
   - `design/inventory.md` 204 → facade, spawning `inventory-bag.md`, `inventory-gear.md`, `inventory-live.md`, `inventory-meta.md`.
   - `design/ui.md` 274 → facade, spawning `ui-gear-entry.md`, `ui-hud.md`, `ui-pause.md`, `ui-run-flow.md`, `ui-theme.md`, `ui-title-web.md`.
   - `design/doc-refactor.md` created (63 lines) — the refactor gets its own design doc in the same act that performs it.
   - First tools of the routing era: `tools/list_oversize_docs.ps1`, `tools/run_agent_py.ps1`, `tools/write_utf8_file.py`.
   - 34 files, +1409/−967.

**What the day shows:** in one day the repo acquires (a) a named session protocol, (b) a facade+helper code architecture, (c) a pc-offload doc, (d) a facade-structured design tree, and (e) an archive-by-move convention. None of these existed on 2026-09-11. [inference: this reads as a designed system landing in prepared batches, not as gradual drift — the commit subjects are numbered PRs (#1, #2, #6, #7) with batch language.]

### Phase 4 — Routing becomes the spine; pc-offload becomes a skill (2026-09-15 → 2026-09-18)

- `6695b278` 2026-09-15 — "Grok Bot Refactor Planning"; `bc9121ea` 2026-09-15 — "Grok Bot: reuse-map extract batch (0.3.22) (#8)": extraction continues, now driven by a *reuse map* — `scripts/ui/plate_chrome.gd`, `scripts/ui/tip_place.gd`, `scripts/world/billboard_spr.gd` extracted as shared helpers; 34 files, +311/−337 (net-negative: extraction as shrinkage).
- `5c13255e` 2026-09-15 — "Media Generation Skills for Grok Build"; `68562a86` 2026-09-15 — "Grok Build Capability Unlock": skills as a delivery form appear.
- `da3eed2a` 2026-09-16 — "New Routing Logic": `design/routes.yaml` **expanded by 179 lines** in one commit, with small conforming edits across ~60 design files (each losing/gaining 2–16 lines — the routing change propagates through the whole tree at once). `routes.yaml` existed before this commit (it is edited, not created, in `f2515f6d` the same day), so this is the routing system's *consolidation*, not its birth — see open question Q1.
- `f2515f6d` 2026-09-16 — "Staged docs rework (#9)": `.grok/skills/` becomes a real tree (i2v-isolated, imagine-isolated SKILL.md files moved into it); `design/gdscript-law.md` created (37 lines); `tools/check_load_graph.py` created (73 lines) — the load graph gets a checker in the same act the docs are reworked. `AGENTS.md` shrinks by ~60 lines: the root agent file is being *thinned* as the design tree absorbs its content.
- **`df04a3f1` 2026-09-16 — "New Tools for PC Offloading"**: `.grok/skills/pc-offload/SKILL.md` **and** `.cursor/skills/pc-offload/SKILL.md` created together (40 lines each — the same skill delivered to two agent surfaces in one commit); `design/pc-offload.md` expanded; new tools `tools/list_changed.ps1`, `tools/list_code_map_row.py`, `tools/list_scenes.ps1`, `tools/list_xref.ps1`, `tools/next_changelog_label.py`, `tools/sync_agent_skills.ps1`. 15 files, +772/−12. **Pc-offload moves in four days: design doc (09-12) → skill on two surfaces + inventory tooling (09-16).**
- `027135d8` 2026-09-18 — "New Tools for Concurrent Agents": the session layer becomes tooling — `tools/agent_log.ps1` (212) + `tools/agent_log.py` (176), `tools/stage_patch.ps1` (183), `tools/promote_patch.ps1` (182), `tools/grok_session_lib.py` expanded; `design/protocol.md` +17. Concurrency is the trigger: one agent needs a protocol; several need *tools*.
- `f94b17d4` 2026-09-18 — "Build rework (#10)": counter-movement — `design/session-log.md` (130 lines) and `design/sessions.md` (95 lines) **deleted**, `design/park-build-week.md` and `design/park-closeout-harness.md` deleted, `tools/stage_patch.ps1`/`tools/promote_patch.ps1` deleted *the same day-cycle they were created* (in `027135d8`). `.grok/hooks/bin/wdb-pretool.py` created (160 lines) — enforcement moves from documents into a hook. `design/pc-offload.md` rewritten (±64).
- `1d2fbbe3` 2026-09-18 — "Grok Bot parallel surface (#11)": `BOT.md` (50 lines) and `GROK-BOT.md` (78 lines) created at root; `.github/workflows/bot-gate.yml` created (98 lines); `tools/bot_status.py` created (298 lines), `tools/check_script_cap.py` (158), `tools/bot_allow.txt` (42). The Bot becomes a *parallel surface with its own entry documents and its own gate* — a second front door beside `AGENTS.md`.

### Phase 5 — Extraction industrialises; the tools acquire a contract (2026-09-19 → 2026-10-02)

- `ab1189cf`/`f3058779` 2026-09-19 — size sweeps as named PRs: "dungeon_map under 10KB (#13)", "dungeon_stream under 5KB (#14)" — file-size caps are now a stated target with a number in the commit subject.
- `6527f7da` 2026-09-19 — "Docs facade: Multisplit (#16)": the facade pattern, applied to code on 09-12 and docs the same day, is now a *named reusable operation*.
- `e58f6d24` 2026-09-19 — "opt-001: extract tools/md_format_lib for shared markdown formatting (#17)": first `tools/*_lib` extraction; `ddfa6075` 2026-09-19 — "opt-002: centralize preload literals on Autoload/flow facades (#18)". The `opt-NNN` numbering begins — optimisation work is now a *series*, not an event.
- `38433e0a` 2026-09-25 — "reuse: extract WallRects.merge from dungeon_geo_stream add_collision (#21)"; `7b567ecb` 2026-09-25 — "reuse: add WallRects.faces … (#23)": extraction vocabulary stabilises (`reuse:`, `size:`, `opt-`).
- `2e0424e1` 2026-10-02 — "size: split light_rt.gd into facade + 5 helpers (32.5KB -> 6.1KB) (#26)": the canonical statement of the pattern, with before/after sizes in the subject.
- `ec16a3ab` 2026-10-02 — "Tooling pass: uniform tool CLI contract + RESULT lines, python ports (.ps1 shims), doc_patch/code_map/tunables CLIs, media libs, tools docs (#28)": **the tools stop being a pile of scripts and become a contract** — one CLI shape, RESULT lines, PowerShell shims over Python originals.
- `107f86d7` 2026-10-02 — "Organize scripts into cluster folders: facade beside <stem>/, trimmed unique helper names (55 folders) (#30)": the cluster-folder layout, begun with one debug_menu move on 09-12 (`accc9c4d`), is applied to 55 folders at once.
- `7259e60c` 2026-10-02 — "Build docs simulation pass: route/tunables tooling + doc kinks (#35)": routes are now *tooled* (route tooling named in the subject).
- 2026-10-02 alone carries at least 11 substantive PRs (#25–#35) — the second-densest day after 09-12, and almost all of them system work, not game work.

### Phase 6 — One task system; gather arrives (2026-10-04 → 2026-11-14)

- `43a5a46d` 2026-10-04 — "Shared image library, bindings, localization … (single squash-merge) (#63)"; `9c400db3` 2026-10-04 — "Build protocol: retry forks the gather session, no main fallback, changelog ownership, Bot-only checks (#64)" — **"gather session" is protocol language by 2026-10-04**: a retry forks a gather session rather than falling back. The gather concept is present in protocol before it is present as a tool.
- `1198d1d2` 2026-10-07 — "design/tasks: one task system for Web, Build and Bot": `design/tasks/` created (`README.md`, `attack-keyframes.md`, `opt-003.md`, `receptionist-dialog.md`, `rekey-assets.md`); `design/parked-tasks.md` deleted (28 lines) — the parked-task form is *absorbed* into the task system; `design/tasks/ui-handoff.md` → `design/tasks/ui-restyle.md` (rename, §4); `tools/task.py` (94) + `tools/task_lib.py` (211) created; `tools/bot_opt.py` cut by ~476 lines. Three surfaces (Web, Build, Bot) get **one** task system — unification is the motion.
- `dca404dc` 2026-11-14 — "Build: gather agent in slice.py open + read-only wdb MCP (P1-P5) (#85)": gather becomes an *agent invoked at slice open*, and the MCP surface appears (`tools/wdb_mcp.py` line descends from this work; at HEAD `tools/wdb_mcp.py`, `tools/lib/wdb_mcp/`, `tools/data/mcp_protocol.json`).
- `c08f8b34` 2026-11-16 — "Build sim: bug-report menu fixes + gather/MCP fixes (#86)": gather/MCP are now maintained, not introduced.
- At HEAD, the gather packet material lives at `tools/data/gather/` (`packet-seed.md`, `packet-refined.md`, `build-first.md`, `skills/{follow,gap,mark,review,scout,trim}.md`) — a seed→refined packet pair with its own skill set. Its first-appearance commit was not pinpointed in this dig (Q2).

### Phase 7 — The great tools re-homing, then the freeze (2026-10-25 → 2026-12-17)

- **`c1eff150` 2026-10-25 — "Hub Fixes (#72)"** is, by rename count, the largest single movement in the repo: ~140 files renamed in one commit, in three simultaneous directions:
  - `tools/*.json|html` → `tools/data/…` (all shot-flows, baselines, `web_shell.html`, budgets, cues);
  - `tools/*.py` → `tools/lib/<family>/…` — families created in the act: `lib/bake/`, `lib/checks/`, `lib/docs/`, `lib/gates/`, `lib/imglib/`, `lib/lint/`, `lib/lookup/`, `lib/media/`, `lib/perf/`, `lib/release/`, `lib/session/`, `lib/shots/`, `lib/slice/`;
  - dead tools → `tools/retired/` (`harvest_walk.py`, `pack_walk.py`, `process_gloam.py`, …).
  - What stays at `tools/` top level is the *facade set* visible at HEAD: `bake.py`, `bot_status.py`, `check.py`, `docs.py`, `find.py`, `gate.py`, `lint.py`, `media.py`, `perf.py`, `release.py`, `session.py`, `shots.py`, `slice.py`, `wdb_mcp.py`. **The tools tree ends in exactly the facade shape the code tree got on 2026-09-12: thin named entry points, implementation in a folder beside them.**
  - Session layer included: `tools/session_lib.py` → `tools/lib/session/session_lib.py`, `tools/session_dump.py` → `tools/lib/session/…`, `grok_share.py`, `read_summary.py`, `clean_agent_logs.py` → `lib/session/`. Routes included: `tools/load_routes.py` → `tools/lib/load_routes.py`; `tools/list_route.py` → `tools/lib/lookup/list_route.py`.
- `b878604e` 2026-11-02 — "Refactorer catchup (#74)"; `4cb4c312` 2026-11-07 — "Refactorer party (#79)"; `6d2a909a` 2026-11-14 — "Refactorer cleanup (#84)": the Bot/Refactorer is now a recurring named actor with its own cadence.
- `9efed7cb` 2026-11-28 — Week 14 (#94): `scripts/data/progress/` + `progress_quest/` → merged into `scripts/data/progress_gear/` (extract.gd, progress_make.gd, restock.gd); `scripts/web_pad.gd` → `scripts/input/web_pad.gd`; `scripts/app/app_loc.gd` → `scripts/localization/app_loc.gd`. Late motion is *consolidation of siblings into one owner*.
- `94d62d04` 2026-12-05 — Week 15 (#98): `data/pipeline/wip/.gdignore` → `depthdriver/wip/.gdignore` — DepthDriver material is *promoted out of `data/` to a top-level tree* in the final build week.
- `5c5824bc` 2026-12-06 — "Tools graphs: fix the tools half and route the tools files (#101)"; `bec0c439` 2026-12-06 — "Tools graphs: open the tools page on a route map (#105)": at the end, the tools themselves are *routed* — the routing idea, born for design docs, is applied to the tool graph.
- `4a41cc2e` 2026-12-06 — "Repair the App dependency cycle (audit cuts C1-C6) (#104)".
- `5c7ba3b2` 2026-12-07 — "Freeze the demo repo and move the version line to 1.0.0 (#109)": motion stops by declaration. Two post-freeze patches only: `8a3361e0` 2026-12-12 (lists.yaml skills array) and `40947cfe` 2026-12-17 (support patch: Apache-2.0, shot spellings, journal font).

---

## 2. First-appearances table

| Subsystem / area | First appearance | Commit | Form at first appearance |
|---|---|---|---|
| Game code (`scripts/`, `scenes/`) | 2026-08-19 | `21ae4d40` | Vertical slice, whole |
| `tools/` (game tooling) | 2026-08-19 | `21ae4d40` | Present in initial commit; agent tooling comes later |
| Monolithic design doc | 2026-08-23 | `2c5e5f81` | `Demo_GDD.md` at root |
| Agent rules file | 2026-08-26 | `5f03c518` | `AGENTS.md` created |
| `design/` tree | 2026-08-30 | `55aacfbd` | "Documentation rework" |
| Session protocol (predecessor) | by 2026-09-11 (exact date Q3) | — | `design/copilot-session.md` (exists before its 09-12 deletion) |
| Session protocol (Grok Bot) | 2026-09-12 | `e39cdefb` | `design/grok-bot-session.md`, 150 lines, replaces Copilot's |
| Facade+helper code architecture | 2026-09-12 | `90bb9417` | Splits of `app.gd`, `cover.gd`, `gear_rules.gd`, `progress*.gd`, … |
| Pc-offload (design doc) | 2026-09-12 | `accc9c4d` | `design/pc-offload.md`, 52 lines |
| Changelog archive-by-move | 2026-09-12 | `accc9c4d` | `design/changelog/` → `design/changelog/archive/0.2/` |
| Documentation facade routing | 2026-09-12 | `144c6682` | `debug.md`/`input.md`/`inventory.md`/`ui.md` split into facade + children |
| Reuse-map extraction | 2026-09-15 | `bc9121ea` | Extract batch driven by a reuse map (#8) |
| Skills as delivery form | 2026-09-15 | `5c13255e` | "Media Generation Skills for Grok Build" |
| Routes (consolidation) | 2026-09-16 | `da3eed2a` | `design/routes.yaml` +179 lines; file predates this (Q1) |
| `.grok/skills/` tree | 2026-09-16 | `f2515f6d` | Isolated-media SKILL.md files moved in |
| Pc-offload **skill** | 2026-09-16 | `df04a3f1` | `.grok/skills/pc-offload/SKILL.md` + `.cursor/skills/pc-offload/SKILL.md`, same commit |
| Load-graph checker | 2026-09-16 | `f2515f6d` | `tools/check_load_graph.py` |
| Concurrent-agent tooling | 2026-09-18 | `027135d8` | `tools/agent_log.py/.ps1`, `stage_patch.ps1`, `promote_patch.ps1` |
| Pre-tool hook | 2026-09-18 | `f94b17d4` | `.grok/hooks/bin/wdb-pretool.py` |
| Bot parallel surface | 2026-09-18 | `1d2fbbe3` | `BOT.md`, `GROK-BOT.md`, `bot-gate.yml`, `tools/bot_status.py` |
| `opt-NNN` series | 2026-09-19 | `e58f6d24` | opt-001: `tools/md_format_lib` extraction |
| Uniform tool CLI contract | 2026-10-02 | `ec16a3ab` | Contract + RESULT lines + .ps1 shims over Python (#28) |
| Cluster folders (generalised) | 2026-10-02 | `107f86d7` | 55 folders, facade beside `<stem>/` (#30) |
| Gather (protocol language) | by 2026-10-04 | `9c400db3` | "retry forks the gather session" in build protocol (#64) |
| Unified task system | 2026-10-07 | `1198d1d2` | `design/tasks/` + `tools/task.py`/`task_lib.py`; `parked-tasks.md` absorbed |
| Gather agent + MCP | 2026-11-14 | `dca404dc` | Gather agent in `slice.py` open; read-only wdb MCP (#85) |
| `tools/lib/` family tree | 2026-10-25 | `c1eff150` | ~140 renames: `tools/*` → `lib/<family>/`, `data/`, `retired/` (#72) |
| Gather packet files | at HEAD; date Q2 | — | `tools/data/gather/packet-seed.md`, `packet-refined.md` |
| `depthdriver/` top-level tree | 2026-12-05 | `94d62d04` | Promoted from `data/pipeline/` (#98) |
| Freeze | 2026-12-07 | `5c7ba3b2` | Version line to 1.0.0 (#109) |

---

## 3. What was extracted from what — the split ledger

The dominant operation of the whole history. The pattern is always the same: **a file that grew too big is cut into a thin facade that keeps the name, plus named helpers beside it.**

**Code splits, 2026-09-12, `90bb9417` (#2)** — all in one commit:
- `scripts/app.gd` (138 lines changed) → + `scripts/app_boot.gd` (118 new)
- `scripts/combat/cover.gd` 230 → facade, + `cover_geom.gd` (76), + `cover_hit.gd` (140)
- `scripts/combat/debug_menu_val.gd` 156 → facade, + `debug_menu_val_page.gd` (155)
- `scripts/combat/enemy.gd` 198 → facade, + `enemy_hit.gd` (97), + `enemy_present.gd` (56), + `enemy_ready.gd` (54)
- `scripts/combat/player_hit.gd` 166 → facade, + `player_hit_atk.gd` (102), + `player_hit_fx.gd` (70)
- `scripts/data/balance_schema.gd` 302 → facade, + `balance_schema_a.gd` (151), + `balance_schema_b.gd` (152)
- `scripts/data/gear_rules.gd` 341 → facade, + `gear_rules_kit.gd` (240), + `gear_rules_norm.gd` (162)
- `scripts/data/progress.gd` → + `progress_boot.gd` (151); `progress_combat.gd` → + `progress_combat_stat.gd` (133), + `progress_combat_xp.gd` (68); `progress_forge.gd` → + `progress_forge_act.gd` (211), + `progress_forge_book.gd` (194); `progress_gear.gd` → + `progress_gear_bag.gd` (271), + `progress_gear_use.gd` (147)

**Doc splits, 2026-09-12, `144c6682` (#7):** `debug.md`, `input.md`, `inventory.md`, `ui.md` → facades + the child files listed in §1 Phase 3. The docs receive *the identical operation* as the code, on the same day, in the adjacent PR.

**Later extractions (named, dated):**
- Shared UI/world helpers out of many callers — `bc9121ea` 2026-09-15: `plate_chrome.gd`, `tip_place.gd`, `billboard_spr.gd` created; ~20 files shrink.
- `tools/md_format_lib` out of the tools — `e58f6d24` 2026-09-19 (opt-001), the first `tools/` library extraction.
- `WallRects.merge` out of `dungeon_geo_stream.add_collision` — `38433e0a` 2026-09-25 (#21).
- `light_rt.gd` 32.5KB → facade 6.1KB + 5 helpers — `2e0424e1` 2026-10-02 (#26).
- `tools/bot_opt.py` cut by ~476 lines as `tools/task_lib.py` is extracted — `1198d1d2` 2026-10-07.
- Merges (the reverse motion, late): `progress/` + `progress_quest/` → `progress_gear/` — `9efed7cb` 2026-11-28. Extraction dominates early; **merger of siblings into one owner dominates late** [inference from the two operations' dates].

---

## 4. Renames table (from → to)

A rename here is a concept changing address, owner, or status. Mechanical `.uid` companions are omitted.

| From | To | Date | Commit |
|---|---|---|---|
| `design/copilot-session.md` | `design/grok-bot-session.md` (replacement: −100 / +150 lines, not a git rename) | 2026-09-12 | `e39cdefb` |
| `design/changelog/0.2.*.md` (~30 files) | `design/changelog/archive/0.2/0.2.*.md` | 2026-09-12 | `accc9c4d` |
| `scripts/combat/sfx.gd` | `scripts/audio/sfx.gd` | 2026-09-12 | `accc9c4d` |
| `scripts/combat/debug_menu.gd` | `scripts/debug/debug_menu/debug_menu.gd` (first cluster folder) | 2026-09-12 | `accc9c4d` |
| `design/park-bot-setup.md` | deleted; function absorbed by `BOT.md` + `GROK-BOT.md` at root | 2026-09-18 | `1d2fbbe3` |
| `design/session-log.md`, `design/sessions.md` | deleted (session record forms retired in Build rework) | 2026-09-18 | `f94b17d4` |
| `tools/stage_patch.ps1`, `tools/promote_patch.ps1` | deleted the same cycle they were created in `027135d8` | 2026-09-18 | `f94b17d4` |
| `design/parked-tasks.md` | absorbed into `design/tasks/` (one task system) | 2026-10-07 | `1198d1d2` |
| `design/tasks/ui-handoff.md` | `design/tasks/ui-restyle.md` | 2026-10-07 | `1198d1d2` |
| `design/tasks/receptionist_dialog.txt`, `sprite_keying_issues.txt` | `design/tasks/receptionist-dialog.md` / task .md forms (plain-text task notes → task files) | 2026-10-07 | `1198d1d2` |
| `tools/*.json`, `tools/shot-flows/*`, `tools/web_shell.html` | `tools/data/…` (data out of the tool root) | 2026-10-25 | `c1eff150` |
| `tools/load_routes.py` | `tools/lib/load_routes.py` | 2026-10-25 | `c1eff150` |
| `tools/list_route.py` | `tools/lib/lookup/list_route.py` | 2026-10-25 | `c1eff150` |
| `tools/code_map.py`, `doc_patch.py`, `task.py`, `task_lib.py`, `tunables_lib.py` | `tools/lib/docs/…` | 2026-10-25 | `c1eff150` |
| `tools/session_lib.py`, `session_dump.py`, `grok_share.py`, `read_summary.py`, `clean_agent_logs.py` | `tools/lib/session/…` | 2026-10-25 | `c1eff150` |
| `tools/slice_lib.py`, `open_slice.py`, `commit_slice.py`, `retry_lib.py`, `handoff_lib.py`, `slice_state.py` | `tools/lib/slice/…` | 2026-10-25 | `c1eff150` |
| `tools/run_smokes.py`, `bot_smokes.py`, `bot_warnscan.py`, `run_build_gate.py`, `run_release_smoke.py` | `tools/lib/gates/…` | 2026-10-25 | `c1eff150` |
| `tools/imglib/*` | `tools/lib/imglib/*` | 2026-10-25 | `c1eff150` |
| `tools/harvest_walk.py`, `pack_walk.py`, `process_gloam.py`, `make_placeholder_audio.py`, … | `tools/retired/…` (retirement as a folder, not deletion) | 2026-10-25 | `c1eff150` |
| `scripts/sim.gd` (playtest) | copy → `scripts/debug/playtest/sim_finish.gd` (split by copy) | 2026-11-02 | `b878604e` |
| `scripts/data/progress/extract.gd`, `progress_make.gd`; `progress_quest/restock.gd` | `scripts/data/progress_gear/…` (two folders merged into one owner) | 2026-11-28 | `9efed7cb` |
| `scripts/web_pad.gd` | `scripts/input/web_pad.gd` | 2026-11-28 | `9efed7cb` |
| `scripts/app/app_loc.gd` | `scripts/localization/app_loc.gd` | 2026-11-28 | `9efed7cb` |
| `tools/lib/media/mobile_ui/{app.js,style.css}` | `tools/lib/media/mobile_ui/legacy/…` | 2026-11-28 | `9efed7cb` |
| `data/pipeline/wip/.gdignore` | `depthdriver/wip/.gdignore` (DepthDriver promoted to top level) | 2026-12-05 | `94d62d04` |
| `assets/ui/journal/ink.ttf.import` | `assets/ui/journal/kenpixel_mini.ttf.import` | 2026-12-17 | `40947cfe` |

**Rename patterns worth naming:**
1. **Retirement is a move, never a deletion** — changelogs → `archive/`, tools → `retired/`, mobile UI → `legacy/`. Deleted outright are only superseded *protocol* documents (`copilot-session.md`, `sessions.md`, `parked-tasks.md`) — and each deletion coincides with a successor landing in the same commit.
2. **Every big rename is a classification** — `tools/` → `lib/<family>` does not change what files are called; it changes *what kind of thing they are* (gate, lookup, session, slice, docs…).
3. **Root-ward moves mark promotion** — `BOT.md`/`GROK-BOT.md` to root (09-18), `depthdriver/` to top level (12-05); folder-ward moves mark demotion-to-implementation (`tools/` → `tools/lib/`).

---

## 5. Design tree vs tools tree: which led, which followed

Reading the two trees' growth against each other, by period:

| Period | Design tree | Tools tree | Who led |
|---|---|---|---|
| 08-19 → 08-29 | One root file (`Demo_GDD.md`, 08-23) | Game tooling only, from initial commit | Neither — game only |
| 08-30 → 09-11 | `design/` appears (08-30, `55aacfbd`); session docs exist in Copilot form | "New Tools" subject (09-05); no agent tooling yet | **Design led** — the tree exists ~2 weeks before agent tools |
| 09-12 (one day) | Session protocol, pc-offload doc, doc facades, doc-refactor doc | First routing-era tools (`list_oversize_docs`, `run_agent_py`, `write_utf8_file`) | **Design led, tools same-day** — every design landing carries its first tool in the same or adjacent PR |
| 09-15 → 09-18 | Routes consolidated (09-16); protocol +17 for concurrency (09-18) | Pc-offload skill + 6 inventory tools (09-16); agent_log/stage/promote (09-18); bot_status + script cap (09-18) | **Locked together** — no design change in this window lacks a tool, no tool lacks a design change |
| 09-19 → 10-02 | Facade multisplit named (09-19); build-docs simulation (10-02) | opt-001 lib extraction (09-19); CLI contract (10-02); cluster folders (10-02) | **Tools led** — the period's named operations are tool/code operations; design records them |
| 10-04 → 11-14 | Tasks unified in `design/tasks/` (10-07) | `task.py`/`task_lib.py` same commit (10-07); gather agent + MCP (11-14) | Locked together at 10-07; **tools led** at 11-14 (gather/MCP land as code, protocol language predates them from 10-04) |
| 10-25 (one commit) | — (no design change in #72) | ~140 files re-homed into `lib/` families | **Tools alone** — the largest movement in the repo is a tools-only reorganisation |
| 11-28 → 12-07 | Freeze doc (12-07) | Route map for the tools page (12-06, #101/#105) | Tools led to the end; design's last act is to stop the motion |

**Summary:** design led at the birth (tree before tools, protocol before tooling), the two locked step-for-step through the September system turn, and tools led from late September onward — design increasingly *records and routes* a system whose growth is happening in `tools/`. At HEAD the design tree holds ~170 files (counted from the tree listing: ~150 topic/facade docs plus `tasks/`, `benchmarks/`, `refs/`, `changelog/`) and the tools tree holds a 14-file facade over `lib/` families — the design tree is the larger artefact by file count, the tools tree the larger by behaviour. [File count is from the HEAD listing read in this dig, rounded; treat as approximate.]

---

## 6. What the motion shows

1. **The system was built by splitting, not by adding.** Almost every significant movement is a cut: a monolith GDD → a tree; a monolith script → facade + helpers; a monolith doc → facade + children; a flat tools folder → facade + family folders. New capability usually arrives *inside* a split (the helpers created by `90bb9417` are new files doing newly-separated jobs), not as a new top-level thing.
2. **One operation, applied recursively.** Facade + children is applied to game code (09-12), then to design docs (09-12, same day), then named as a reusable operation ("Docs facade: Multisplit", 09-19), then applied to scripts at folder scale (55 cluster folders, 10-02), then to the tools tree itself (10-25), and finally the *routing* idea is applied to the tools graph (12-06). The system's deepest habit is self-application: whatever it does to the game, it next does to itself.
3. **Practice precedes protocol, protocol precedes tooling, tooling precedes enforcement.** Weekly Grok Build batches run before the session protocol names them (Week 3 before #1); the session protocol (09-12) precedes concurrent-agent tools (09-18), which precede the pre-tool hook (09-18) and the Bot gate (09-18); gather is protocol language (10-04) before it is an agent (11-14). A port that copies only the final form misses that each layer was *earned* by the layer below failing to be enough. [inference — the ordering is in the record; the "earned by failure" reading is this angle's interpretation.]
4. **Motion direction: from agent-named to function-named.** Copilot → Grok Bot (owner change, 09-12); parked-tasks → tasks (form change, 10-07); flat tool names → family names (kind change, 10-25); `data/pipeline` → `depthdriver/` (product change, 12-05). Names move away from *who/when* toward *what it is*.
5. **Nothing is thrown away in public.** Archives, `retired/`, `legacy/` — the repo's memory is kept by relocation. The only true deletions are superseded protocols, deleted in the same commit as their successor. A reader of the final tree who does not know this will mistake the archive mass for live system.
6. **The tempo is bursty and batch-shaped.** Two days — 2026-09-12 and 2026-10-02 — carry a disproportionate share of the system's construction, each as a numbered PR series landing in sequence. Between bursts, game work continues. The system was not grown continuously; it was *landed*, in prepared batches, on top of a running game.

---

## 7. Open questions (logged, not guessed)

- **Q1 — Routes' true first appearance.** `design/routes.yaml` is edited (not created) in `f2515f6d` and expanded +179 in `da3eed2a`, both 2026-09-16. Its creation commit — and whether it began life under another name/path — was not pinpointed in this dig.
- **Q2 — Gather packet first appearance.** `tools/data/gather/packet-seed.md` and `packet-refined.md` exist at HEAD with a six-skill set (`follow/gap/mark/review/scout/trim`). Whether they arrived with the gather agent (`dca404dc`, 2026-11-14), with the 10-25 tools re-homing (`c1eff150`, as renames from another path), or separately, was not established.
- **Q3 — Session predecessor's birth.** `design/copilot-session.md` was deleted 2026-09-12 (`e39cdefb`); its creation date, and the creation dates of `design/sessions.md` / `design/session-log.md` (both deleted 2026-09-18), were not read. The session layer's pre-September history is therefore dated only as "by 2026-09-11".
- **Q4 — "Card".** The commissioning brief names a "card" among the system's parts. In the HEAD tree this dig found only game-UI card assets (`assets/ui/hud/card.png`, `design/refs/ui-png-art/title-menu_01-title-card.jpg`) and no card-named design doc, tool, or protocol file. Either "card" names something under a different filename, a form inside another doc (e.g. inside `BOT.md`'s Job files or the task files), or a part that lived and was renamed away before the freeze. Not resolved here.
- **Q5 — Counts.** Per-period commit/file counts per area were compiled qualitatively from the log; a full `--numstat` census per period was not run, so §5's lead/follow judgements rest on named-commit evidence, not on a complete numeric census.

---

## §8 — The dig record

**Sources searched.** The demo clone's full git history (`git log` dated and reverse, `--follow`, `-M/-C` rename detection, pickaxe `-S`, `git show --stat` and file states at named commits); the settled tree at the freeze (HEAD `68a80160`, 2026-12-17) read directly — the protocol and design docs, the hook, the slice tooling, the gather data files (§3's evidence index lists the 31 files read); the GitHub PR layer in full via `gh pr list --state all` and per-PR `gh api` pulls (commits, bodies, comments, reviews). Per-angle scratch: PR archaeology's pulls stand at `~/workspace/scratch/2026-12-20-prarch/`.

**Enumerations.** Commits: 511 on the main line (§6), 514 across all refs (§4) — the difference is refs beyond main's first-parent line, named here so the two figures are never quoted against each other. PRs: 100, numbers 1–113, the 13 gaps being exactly the repo's 13 issues; 69 merged, 31 closed-unmerged — and 31 of 31 closed PRs landed by consolidation (§5). PR-carried commits: 2,243. PR body text: 291,131 characters. Conversation comments: 34, all the Author's, all consolidation notes. Reviews: 0.

**Cross-resolutions inside the dig.** Three of Angle A's open questions were answered by sibling angles before assembly: the "card" (A-Q4) is identified in §4 §6c as the printed door card of `slice.py start`; the gather packet files' arrival (A-Q2) is bounded by §4 §7's dating note (the packet machinery is a November formalisation — `session-plan` first at `01c4e43e`, 2026-11-09; `session-context` at `dca404dc`, 2026-11-14); the session predecessors' pre-September dates (A-Q3) are taken up as Question 15. One conflict stands unresolved and is recorded rather than smoothed: Angle A read `design/routes.yaml` as *edited, not created*, in `f2515f6d` (2026-09-16) and so dated only its consolidation; Angle C dates the file's first appearance to `da3eed2a` the same day. Both reads agree the routing system stands as data from 2026-09-16; the creation-commit pinpoint differs between the two digs and is left as they left it.

**Corrections the dig made to its own brief.** The commissioning brief dated "the founding design doc" to 2026-09-12 and the pc-offload skill to 2026-09-16/17. The record corrects both (§4): no design doc is first created on 2026-09-12 — that date is the agent-working system's founding; the founding game design document is `Demo_GDD.md`, 2026-08-23 (`2c5e5f81`), and the founding design-database act is 2026-08-30 (`55aacfbd`). The pc-offload *catalog* is 2026-09-12 (`accc9c4d`); the *skill form* is 2026-09-16 (`df04a3f1`). The brief's candidate "the Approach carries the weighing" was dropped on the record (§3, Dropped 1): the weighing lives in the gather role's adjust-report, a different artifact. The brief's name "Intercept" appears nowhere in the demo record (§3, P6 naming caveat).

**Places that stood empty, and limits.** (i) The conformance angle (§3) hit an execution-risk stop midway in its environment: after it, no git commands were run for that angle and commit evidence rests on the one log listing taken before the stop — four commits at subject level; its propositions rest on the settled tree's text, read directly, and are classed accordingly. (ii) Commit *bodies* inside PRs, beyond subjects, were not enumerated — how much reasoning sits in full commit messages versus PR bodies is open (§5). (iii) The GDD's fifteen-plus micro-revisions (2026-08-23 → 26) were counted, not diffed one by one (§4). (iv) No full `--numstat` census per period was run; §6's design-vs-tools lead/follow judgements rest on named-commit evidence. (v) Seven PRs have empty bodies (#74, #83 among them); for those, no PR-layer record exists to recover — the squash bullet list is the whole record. (vi) No chat record exists in the demo repo; the Author's words reach this record through commit messages in her hand, PR bodies, and the protocol text — and through the house record where the beats (§2) cite her transmitted words.

**What stands ready for the consumers.** The interim-divergences packet lifts §4 (thought) and §3 (conformance) as its sections. The words-page rework takes §2 (the Beat Map) as direct input. The Course Correction Plan's refinement and the Refactorer packet take §3's twelve propositions as the conformance standard — with the one dropped candidate (§3, Dropped 1) kept in view, because a restoration built on the fused version would re-fuse what the demo kept apart.

*— Assembled 2026-12-20 (CST) from the four angle yields, which stand at `~/workspace/marketing/deep-dive/angle-a-movement.md`, `angle-b-prs.md`, `angle-c-thought.md`, and `angle-d-conformance.md`.*

---

## Completion Addendum — the second pass (2026-12-20)

**Span of this pass: 2026-12-20 19:56:15 CST → 20:02 CST** (five parallel workers plus assembly; the span is stated as it ran, not as the license imagined — the yields below are the depth evidence, and the desk can judge them against it). The first pass's text above is NOT rewritten; everything in this addendum is a confirmation, a correction, or an extension standing beside it. Angle yields updated in place, each marked SECOND PASS: `deep-dive/angle-d-conformance.md`, `angle-c-thought.md`, `angle-b-prs.md`, `angle-a-movement.md`. Full second-pass yields: `~/workspace/scratch/2026-12-20-second-pass/` (`angle-d2.md`, `gdd-diffs.md`, `pr-bodies.md`, `routes-conflict.md`, `transcripts-sample.md`).

### Re-issue: §3 (Conformance), proposition by proposition

Re-checked against the clone's history (commits and PRs), not the tree at rest. The first pass's execution-risk stop did **not** recur on this line; 514 commits were read directly. No proposition is uncheckable against history. One stated limit: weekly squash bundles (#63, #65, #83, #88) give PR-level, not intra-PR, granularity.

- **P1 (door.job) — CONFIRMED.** routes.yaml creation `da3eed2a` (2026-09-16); job-key-wins in #29/#32 and #65; task system `1198d1d2`.
- **P2 (index + delta log) — CONFIRMED.** Seed in #83 (`01c4e43e`); adjust/delta/replay created whole in #85 (`dca404dc`).
- **P3 (Approach gate) — CORRECTED.** The Approach op and `APPROACH_CAP = 4000` are not in #85: `dca404dc:plan_adjust.py` has no approach op at all. The sole `-S 'APPROACH_CAP'` hit in history is `3f0f37be` (#88, 2026-11-17), and that diff places the `## Approach` section **above** the marker — so §3's single-origin framing and its "below/through the tool" grouping are both wrong. The conformance test itself (Approach written only through the tool, gated) survives.
- **P4 (refusal / no fallback) — CONFIRMED.** #64's body (`9c400db3`) states it; prove.md created the same day in #63.
- **P5 (bounded returns) — CONFIRMED, date split.** The RESULT contract lands in #28 (2026-10-02); the exact "at most 30 lines" wording only in #72 (`c1eff150`, 2026-10-25). The proposition stands; its wording's birthday is later than the first pass implied.
- **P6 (intercept layer) — CONFIRMED, one late revision.** Hook in #10 (2026-09-18); git denial Week 9 (`01477340`); MCP in #85. But `3fea6606` (2026-11-29) added MCP **write** tooling — "the MCP front-end is the same layer in read form" is exact only until that date.
- **P7 (carriers; User-only launch) — CONFIRMED, assembly dated.** Task system `1198d1d2` (2026-10-07); build-handoff.md and "Only the User launches" both arrive in #80 (2026-11-07) — an Oct→Nov assembly, not a founding design. Its launcher's origin is in #65's commit bodies (see PR bodies below).
- **P8 (one writer door) — CONFIRMED.** `conflicts_with:` stands in routes.yaml's *creation* diff (`da3eed2a`).
- **P9 (role-scoped surfaces) — CONFIRMED.** A=Y in #28/#31; gather-role hook enforcement in #85; pc-offload scoping back to #6 (2026-09-12).
- **P10 (isolated children) — CONFIRMED.** `5c13255e` (2026-09-15) creates isolated-media.md and the runner; scoped references in #80.
- **P11 (cheapest check; "gates pass") — CONFIRMED.** All wordings enter at prove.md's creation (#63, 2026-10-04); the rerun cap is enforced in #85.
- **P12 (rationed reading) — CONFIRMED.** `boot_max:` stands in routes.yaml's creation diff; load-graph.md the same day (`c1779a66`).
- **Dropped 1 (weighing is not the Approach's substance) — CONFIRMED and sharpened.** The `report` op exists in plan_adjust.py at its #85 creation; `approach` arrives a week later in #88. Creation order disproves the fusion outright.
- **Dropped 2 (unscoped "every job") — CONFIRMED.** Separate `bot_jobs:`/`gates:` namespaces stand in routes.yaml's creation commit.
- **Dropped 3 ("Intercept" not in the record) — CORRECTED.** True of the settled tree (HEAD grep finds none), false of history: `b6114c13` (2026-09-17) introduced "Intercept (raw tool is a failed lookup, not a fallback)" in the pc-offload skill, and `ba42afc4` (#80, 2026-11-07) removed the line. "Intercept" is a **retired demo term**, not a house invention. A restoration that avoids the word as foreign would be avoiding the demo's own early vocabulary.
- **Dropped 4 (P5/P6 kept separate) — CONFIRMED.** Three independent landings: #10 (hook), #28 (contract), #85 (MCP).

### Re-issue: §2 (Beat Map), beat by beat

- **Beat 1 (founding lift) — CONFIRMED, one pinpoint corrected.** routes.yaml's first appearance is `da3eed2a` (2026-09-16), as §2 states (see the conflict resolution below).
- **Beat 2 (door/row) — CONFIRMED.** P8/P12 evidence deepened (conflict pairs and boot caps stand in the creation diff itself).
- **Beat 3 (Dec 14 filings) — CONFIRMED.** P7's carriers confirmed against history.
- **Beat 4 (Dec 18 commission) — CONFIRMED.** No second-pass evidence touches it.
- **Beat 5 (preservation sentence) — CONFIRMED.** P2/P3/P12 stand; P3's correction (the gate arrived in #88, a week after the index machinery) does not touch the beat's claim — if anything it sharpens the grain point: even inside the demo, the Approach gate was a later, separate act.
- **Beat 6 (tonight's handover) — CONFIRMED, one nuance added.** The enforcement-behind-the-words pattern stands (P6/P9/P11/P12). The nuance: the demo's own vocabulary for that layer once included the word "Intercept" and retired it (Dropped 3, corrected) — the handover's language question is subtler than §2 states, and the beat's open edge (will the restoration be *checked* against the propositions?) stands unchanged.

### The GDD's micro-revisions, diffed (§4 §1–2 extended)

Settled count: **16 commits** touch `Demo_GDD.md` in the founding window — creation `2c5e5f81` (2026-08-23) + **15 revisions** through 2026-08-26; version 1.1 → 2.0; 909 → 1,612 lines. **All 15 revisions carry load-bearing changes — 66 enumerated (L1–L66 in the yield); none is purely cosmetic.** Diffed, the week is six distinct operations, not one repeated "update" act: pipeline hardening (×3: the reference Bible fenced to style-only in `c166a1e8`, the 128×128 canvas and locked Bible in `478bdd61`, the layout discipline in `0213962a`); system additions (§22 Archived Builds, `100d9005`); a **genre change** — the document becomes an agent contract (`9b38fa29`'s "Grok Build Contract (Read First)"; `a5c6a009`'s Agent Execution Protocol and hard-gated phases); a **full respec** (`4b30be60`: skills 6→11, weapons 1→3, both sexes, quests); **compression and restoration** (`52c6539a`'s token-cut silently deleted two design blocks; `7bd1724a`, two days later, restored them as "data that somehow got purged"); and a **workflow reversal**. Corrections to §4: (1) §4.1's hash list missed `2306609e` (2026-08-26 23:08) — the window's largest single decision, reversing archive-then-rewrite into "Orient on the live path… MUST NOT replace the live tree with a greenfield rewrite" and splitting authority (GDD for design; the live repo root for shipping code). Without it the week's arc misses that its last act reversed its contract. (2) §4's open gap on the split is partly settled: no revision announces or prepares the 2026-08-30 design-database act — the monolith grows monotonically and its last revision strengthens the monolith form. The strain preceding the split is operational, not stated: the compression that silently ate two blocks is the failure the split's form answers. Her stated reason for the split remains hers to give (§7).

### PR commit bodies, enumerated (§5 extended)

Census, with population stated: across all 100 PRs' **2,243 branch commits, 360 carry any body and 334 a substantive body** (non-empty after the subject, excluding merge-conflict annotations and link-only bodies). The seven named PRs: 443 commits, 49 substantive bodies (#1: 0, #29: 0, #63: 4, #64: 0, #69: 9, #85: 2, #94: 34). **§5's headline is refined:** reasoning density is *inverse* to PR-body length — the protocol PRs carry their reasoning in their PR bodies (#1, #29, #64 have zero commit bodies; the first pass's reliance on those bodies is complete), while the week PRs with near-empty bodies carry theirs in commit bodies. Changed readings: **#69** is not title-only — the rekey saga lives only in its bodies: three attempts explicitly not accepted against her criteria, acceptance fenced to the shopkeep halo on black only (`bc4d5fa2`). **#94**'s bodies carry the Studio approval-gate rules (`79f16919`: export needs every still/mesh approved; the hard-dirty bypass does not skip that) and a scope correction (`24a25692`: the proportion gate no longer assumes a female body). **#65's bodies** (a PR outside the named set) reverse #64's launch design — `6138e75b`: "Build never launches grok" — and install the User-run `open_slice.py` (`66fc7b14`), the actual origin of P7's User-only launcher. **#83**, which §8 paired with #74 as an empty-body PR, is not flattened at all: 43 substantive bodies, ≈27k characters, including protocol corrections; #74's reading stands. **#73**'s bodies retire the changelog archive folder and state the pretool hook's denied set (`539162c1`, `04a142c0`).

### The routes.yaml conflict — RESOLVED

Angle C was right; Angle A's inference was reversed. `design/routes.yaml` was **created** at `da3eed2a` (2026-09-16 06:55 -0500, "New Routing Logic"): `git log --follow --diff-filter=A` returns exactly that commit and the followed history terminates there — no predecessor or rename-in path. `f2515f6d` (13:02) is the file's 5th touch that day, an edit (+28), in the sequence `da3eed2a` 06:55 → `ed0b1c7e` 08:24 → `c32e9b5e` 09:34 → `01559f25` 10:49 → `f2515f6d` 13:02 → `df04a3f1` 14:54. Angle A observed correctly that f2515f6d edits rather than creates, then inferred the file predated da3eed2a; the edit proves only existence before 13:02, which the 06:55 creation satisfies. **A stop on this line, reported as it stands:** after its first log batch, this worker's environment flagged the demo clone with an execution-risk stop barring further git commands inside it, so `git show` (stat/hunks) for the two commits, a separate `-M` pass, and a differently-named-predecessor sweep beyond `--follow` were not run. The pinpoint rests on `--diff-filter=A --follow` plus the terminated followed history and does not depend on those reads; hunk-level confirmation remains available to a seat not under that stop if the desk requires it.

### The transcripts vein, sampled (bounded, as briefed)

Population: session dirs in `~/agents/` with mtimes in 2026-12-05 → 2026-12-14: **3,427** (live total 11,515→11,519 during the read; the tree grows). The stated selection rule (earliest 4, plus any dir naming the founding work) yielded **4, not 12**: all 3,427 window dirs are named `agent-<uuid>` with a sole `sessions` entry, so the naming leg found none. **The sample's plain result: it found nothing about the founding ask or the lift that the GitHub record does not carry better.** The founding ask for GameRight appears in none of the four; GameRight first appears in the longest session on 2026-12-08, already existing ("Might want to look at the GameRight tools for design documentation and the wdb demo repo as structural outlines for that."). The nearest adjacent commission is the 2026-12-07 split (WhatDwellsBelow-demo / WhatDwellsBelow-tools / WhatDwellsBelow), whose tools leg is a recreation with the demo preserved as "referential base." The only lift material is retrospective: 2026-12-10 — "The WhatDwellsBelow-demo repo had a fully implemented and tweaked coding harness that I set up over multiple months of testing. That was supposed to be preserved in GameRight and fully configured on all of our repos. I don't think it is." — an expectation stated without its original terms. The founding ask's own words remain where the first pass left them: not on any record this house can reach.

### What the record still cannot settle

Her stated reason for the 2026-08-30 split (the operational strain is now evidenced; the reason is hers to give). The founding ask's verbatim words (sampled transcripts: negative, above). Hunk-level confirmation of the routes.yaml pinpoint (stopped line, above). Nothing else in §§2–3 stands unconfirmed after this pass.

*— Second pass assembled 2026-12-20 (CST). Yields: `~/workspace/scratch/2026-12-20-second-pass/`; angle files updated in place under `~/workspace/marketing/deep-dive/`, each marked.*

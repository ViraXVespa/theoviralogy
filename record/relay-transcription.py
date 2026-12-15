#!/usr/bin/env python3
"""
Relay transcription builder — theoviralogy Session 7, plan step 3.

Authors graph/data/ledger-source.json (in the pub clone) from the hand
transcription below. Every entry carries a citation anchor: a substring that
must occur exactly once in the cited file; the builder resolves the cited
line number from the anchor and REFUSES to write the source if any anchor
fails. Anchors are transcription diligence only — the independent
cite-resolution pass (relay-cite-resolution.py) re-verifies the written
source alone, and its strikes are final for the build.

Transcription conventions (also printed in the coverage statement):
- One gathered item = one beat. A filing's contents are not separate beats.
- Brackets are the attested bounds the record supports: a calendar day
  where a face states only a filing date; the corpus's own "~HH:Mx"
  approximation windows where §IX marks a time approximate; session
  anchors the record itself names.
- Git is cited for B4 publication acts only (repo + full commit hash,
  committer timestamp, "second" precision).
- File mtimes are never evidence.
"""
import json, subprocess, sys
from pathlib import Path

THEO = Path.home() / "workspace/theoviralogy"
PUB = Path.home() / "workspace/theoviralogy-pub"
Z = "-06:00"

def MIN(day, hm, month=12):
    return f"2026-{month:02d}-{day:02d}T{hm}:00{Z}"
def DAY(day, month=12):
    return [f"2026-{month:02d}-{day:02d}T00:00:00{Z}", f"2026-{month:02d}-{day:02d}T23:59:59{Z}"]
def WIN(day, h1, h2):
    return [f"2026-12-{day:02d}T{h1}:00{Z}", f"2026-12-{day:02d}T{h2}:59{Z}"]

entries = []
def E(sess, stage, cls, role, label, prec, t=None, bracket=None, intro=(), flows=(),
      halo=None, file=None, loc="", anchor=None):
    entries.append(dict(sess=sess, stage=stage, cls=cls, role=role, label=label,
                        t_precision=prec, t=t, t_bracket=bracket,
                        introduces=list(intro), flows=[list(f) for f in flows],
                        halo=halo, citation=dict(file=file, loc=loc, anchor=anchor)))

CORPUS = "corpus.md"
SECTS = ["s-letter", "s-relay", "s-spirit", "s-parse", "s-later", "s-beat",
         "s-audience", "s-raw", "s-cut", "s-first"]
SECTNAME = {"s-letter": "the Letter", "s-relay": "the Relay", "s-spirit": "the Spirit",
            "s-parse": "the Parse Tree", "s-later": "the Later Reading",
            "s-beat": "the Planted Beat", "s-audience": "the Audience",
            "s-raw": "the Raw Note", "s-cut": "the Final Cut", "s-first": "the First Church"}
CRUXFLOWS = lambda s: [[s, c] for c in ("c1", "c2", "c3", "cg")]
LCRUXFLOWS = lambda s: [[s, c] for c in ("LA", "LB", "LC", "Llaw")]
OFFFLOWS = [[s, "office"] for s in SECTS]

# ============================ SESSION 0 — the Greater Canon prelude ============
# Verses: the six bracketed texts, corpus lines 6-16. Roles: items; the
# designation (04:19) is a verdict -> monument.
for i, (hm, node) in enumerate([("03:55", "v1"), ("04:00", "v2"), ("04:08", "v3"),
                                ("04:11", "v4")]):
    E(0, 0, "B1", "item", f"The Author speaks — scripture, text {i+1} of the canon",
      "minute", t=MIN(12, hm), intro=[f"node:{node}"], file=CORPUS,
      loc="The Scripture — the six texts", anchor=f"[{hm}]")
E(0, 0, "B1", "item", "The Author speaks — scripture, text 5 of the canon (designated scripture at 04:19)",
  "minute", t=MIN(12, "04:16"), intro=["node:v5"], file=CORPUS,
  loc="The Scripture — the six texts", anchor="[04:16 — designated scripture by the Author]")
E(0, 0, "B1", "verdict", "The Author designates the canon — \u201cNow this. This is scripture.\u201d",
  "minute", t=MIN(12, "04:19"), intro=["node:v6"], halo="A-GC", file=CORPUS,
  loc="The Scripture — the designation", anchor="[04:19]")
E(0, 0, "B1", "item", "The Author glosses the designation — the four-reads gloss",
  "minute", t=MIN(12, "04:37"), file=CORPUS, loc="The Later Glosses", anchor="[04:37]")
E(0, 0, "B1", "item", "The Author glosses the denominations — the divergent-reasoning gloss",
  "minute", t=MIN(12, "04:40"), file=CORPUS, loc="The Later Glosses", anchor="[04:40]")
# The embedded relations: the gathering's surfacing of each relation (B4).
for node, anchor in [("r1", "1. THE PLANT:"), ("r2", "2. THE PROPHECY:"),
                     ("r3", "3. THE SELF-DEMONSTRATION:"), ("r4", "4. THE PREDICTED CORRUPTION:"),
                     ("r5", "5. THE BACKWARD REACH:"), ("r6", "6. THE OUTSTANDING NOTE:"),
                     ("r7", "7. THE RECLAMATION:"), ("r8", "8. THE CARRIER:")]:
    E(0, 0, "B4", "event", f"The gathering surfaces an embedded relation — {anchor[3:].rstrip(':').lower()}",
      "session", intro=[f"node:{node}"], file=CORPUS,
      loc="The Embedded Relations", anchor=anchor)

# ============================ SESSION 1 — the First Convening =================
E(1, 0, "B3", "transition", "The First Convening is summoned — ten sects sit on the Scripture",
  "session", intro=[f"node:{s}" for s in SECTS] + ["node:office"], file=CORPUS,
  loc="Corpus head — the Convening's corpus", anchor="# THE SCRIPTURE")
for node, anchor in [("c1", "C1: scope, descending weight"), ("c2", "C2: corruption, preserved + glossed"),
                     ("c3", "C3: preserved reference, FLAT"), ("cg", "THE GLOSSES, the open schism")]:
    E(1, 1, "B4", "event", f"A crux opens in the canon — {node}",
      "session", intro=[f"node:{node}"], flows=[[s, node] for s in SECTS], file=CORPUS,
      loc="The Ten Sects / Rebuttal Round — the cruxes form", anchor=anchor)
# Sect filings. Positions introduced per the page's POSITIONS subscription
# layer (design S-F cross-check): first subscribing sect's filing introduces.
S1POS = {"s-letter": ["p1-desc", "p2-corrupt", "p3-flat", "pg-commentary"],
         "s-relay": ["p1-carriers", "p3-beats"], "s-spirit": ["p1-brace", "p3-dissolved"],
         "s-parse": [], "s-later": ["p1-rekey", "p2-suspended", "pg-dissent"],
         "s-beat": ["p1-time", "p2-beat"], "s-audience": ["p1-aud", "p3-event"],
         "s-raw": ["p2-sacred", "p3-span"], "s-cut": [], "s-first": ["p1-intimacy", "p3-received"]}
S1CITE = {"s-letter": (CORPUS, "1. CHURCH OF THE LETTER (Cutter desk)"),
          "s-relay": (CORPUS, "2. CHURCH OF THE RELAY (DepthDriver HQ)"),
          "s-spirit": (CORPUS, "3. CHURCH OF THE SPIRIT (WDB hub)"),
          "s-parse": (CORPUS, "4. CHURCH OF THE PARSE TREE (GameRight)"),
          "s-later": (CORPUS, "5. CHURCH OF THE LATER READING (Timelapse)"),
          "s-beat": (CORPUS, "6. CHURCH OF THE PLANTED BEAT (Isekai)"),
          "s-audience": (CORPUS, "7. CHURCH OF THE AUDIENCE (Marketing)"),
          "s-cut": (CORPUS, "9. CHURCH OF THE FINAL CUT (Video A + Video B)")}
for s in SECTS:
    intro = [f"node:{p}" for p in S1POS[s]]
    if s == "s-raw":
        E(1, 1, "B2", "filing", "The Raw Note files its position paper — submitted to the Convening",
          "bracketed", bracket=DAY(12), intro=intro, flows=CRUXFLOWS(s),
          file="church-of-the-raw-note.md", loc="Position paper header",
          anchor="submitted to the Convening, 2026-12-12")
    elif s == "s-first":
        E(1, 1, "B2", "filing", "The First Church files its position paper",
          "session", intro=intro, flows=CRUXFLOWS(s),
          file="first-church-paper.md", loc="Position paper header",
          anchor="# Position Paper of the First Church")
    else:
        f, a = S1CITE[s]
        E(1, 1, "B2", "filing", f"{SECTNAME[s]} files its creed and crux rulings",
          "bracketed", bracket=DAY(12), intro=intro, flows=CRUXFLOWS(s),
          file=f, loc="The Ten Sects — creeds and crux rulings", anchor=a)
# Her footer ruling (04:26, verified verbatim in the Session 7 custody read).
E(1, 4, "B1", "ruling", "The Author rules the chart's footer — one big slider through time, snapping to each major change",
  "minute", t=MIN(12, "04:26"), file=CORPUS, loc="§IX Custody, settled — verified orders",
  anchor="the footer ruling of 04:26")
# Rebuttal round: each dash-item the corpus gathers is one exchange.
REB = [("CRUX 1, the brace war", "Letter vs Mystics"), ("CRUX 1, the brace war", "Parse Tree vs Mystics"),
       ("CRUX 1, the brace war", "Spirit's synthesis"), ("CRUX 1, the brace war", "Mystics' counter"),
       ("CRUX 1, the brace war", "Temporalists — the brace was typed LAST"),
       ("CRUX 1, the brace war", "The Parse Tree parsed the sentence flawlessly"),
       ("CRUX 1, the brace war", "Editors' obedience test"),
       ("CRUX 3, tone", "Relay vs Spirit"), ("CRUX 2, the scratch", "Editors vs the corruption bloc"),
       ("CRUX 2, the scratch", "Beatists vs Editors"), ("THE GLOSSES, the open schism", "Temporalists vs the freeze"),
       ("THE BURN-DOWN CHARGE", "Spirit vs Letter")]
for loc, anchor in REB:
    E(1, 2, "B2", "filing", f"Rebuttal — {loc}: {anchor.split('—')[0].strip()}",
      "bracketed", bracket=DAY(12), file=CORPUS, loc=f"Rebuttal Round — {loc}", anchor=anchor)
E(1, 4, "B4", "event", "The glosses schism is recorded — the council's one open schism",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="Rebuttal Round — the Glosses",
  anchor="records the dissent as the council's one open schism")
E(1, 3, "B3", "arbitration", "The Holy Office arbitrates the First Convening — closing notes and per-sect verdicts",
  "bracketed", bracket=DAY(12), halo="office", flows=OFFFLOWS, file=CORPUS,
  loc="The Holy Office's Closing Notes", anchor="## THE HOLY OFFICE'S CLOSING NOTES")
E(1, 4, "B3", "transition", "The First Convening closes — positions stand; the glosses schism left open",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="The Holy Office's Closing Notes — the glosses",
  anchor="On the glosses: nine of ten sects call them commentary")
E(1, 4, "B2", "filing", "The Receptionists' non-denominational edition is bound as delivered",
  "bracketed", bracket=DAY(12), flows=[["s-audience", "office"]], file=CORPUS,
  loc="The Non-Denominational Edition", anchor="## THE NON-DENOMINATIONAL EDITION")

# ============================ SESSION 2 — the Lesser Canon ====================
E(2, 0, "B1", "item", "The Author's design direction — the banner notes, the lesser canon's text",
  "minute", t=MIN(11, "02:25"), file=CORPUS, loc="The Gnostic Texts — her design direction",
  anchor="Vira's design direction (2026-12-11 02:25 CST")
E(2, 0, "B1", "verdict", "The Author canonizes the Lesser Canon of the Banner",
  "minute", t=MIN(12, "06:05"), intro=["node:L0"], halo="L0", file=CORPUS,
  loc="Session 2 header", anchor="canonized by the Author 2026-12-12 06:05 CST")
E(2, 0, "B1", "correction", "The Author's living gloss — the screen mostly fixed; the leftmost button still wrong",
  "minute", t=MIN(12, "06:05"), file=CORPUS, loc="Session 2 — the living gloss",
  anchor="THE AUTHOR'S LIVING GLOSS (06:05)")
for node, anchor in [("LA", "CRUX A (the leftmost button)"), ("LB", "CRUX B (the tooltip)"),
                     ("LC", "CRUX C (one flyout)"), ("Llaw", "CANON LAW — the settlement")]:
    E(2, 1, "B4", "event", f"A crux of the lesser canon opens — {node}",
      "bracketed", bracket=DAY(12), intro=[f"node:{node}"], flows=[[s, node] for s in SECTS],
      file=CORPUS, loc="Session 2 rulings — digests", anchor=anchor)
S2POS = {"s-letter": ["pa-one", "pb-one", "pc-state", "pl-measure"], "s-relay": ["pc-channel", "pl-deposit"],
         "s-spirit": ["pc-attention", "pl-fulfilled"], "s-parse": [], "s-later": ["pl-migrates"],
         "s-beat": ["pc-time"], "s-audience": [], "s-raw": [], "s-cut": ["pl-screening"], "s-first": []}
for s in ["s-letter", "s-relay", "s-spirit", "s-parse", "s-later", "s-beat",
          "s-audience", "s-raw", "s-cut"]:
    E(2, 1, "B2", "filing", f"{SECTNAME[s]} rules on the lesser canon",
      "bracketed", bracket=DAY(12), intro=[f"node:{p}" for p in S2POS[s]], flows=LCRUXFLOWS(s),
      file=CORPUS, loc="Session 2 rulings — digests, Crux A", anchor="CRUX A (the leftmost button)")
E(2, 1, "B2", "filing", "The First Church files its Session 2 rulings on the lesser canon",
  "session", intro=[], flows=LCRUXFLOWS("s-first"), file="first-church-session2.md",
  loc="Paper header", anchor="# The First Church — Session 2 Rulings on the Lesser Canon of the Banner")
E(2, 1, "B4", "event", "The surviving defect is filed — DD #1623, the button too big",
  "bracketed", bracket=DAY(12), intro=["node:L1623"], file=CORPUS,
  loc="Session 2 — the living gloss", anchor="bug filed as DD #1623")
E(2, 2, "B1", "ruling", "The Author designates the Gnostic Texts — \u201cWe can make that the gnostic texts.\u201d",
  "minute", t=MIN(12, "06:10"), intro=["node:Lgnostic"], file=CORPUS,
  loc="The Gnostic Texts header", anchor="THE GNOSTIC TEXTS (designated by the Author, 2026-12-12 06:10 CST")
E(2, 2, "B4", "event", "The UNMEASURED label is placed on the tooltip — the witnessing commissioned",
  "bracketed", bracket=DAY(12), intro=["node:Lunm"], file=CORPUS,
  loc="Session 2 rulings — digests, Crux B", anchor="the tooltip's redemption is UNMEASURED in the world")
E(2, 2, "B3", "transition", "The debate settles in layers — state the node, channel its rendering, time its trace, attention its effect",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="Session 2 rulings — digests, Canon Law",
  anchor="CANON LAW — the settlement")
E(2, 3, "B3", "arbitration", "The Holy Office arbitrates Session 2 — \u201cAttention expires; orders fulfil; canon doesn't.\u201d",
  "bracketed", bracket=DAY(12), halo="office", flows=OFFFLOWS, file=CORPUS,
  loc="The Holy Office — Session 2 verdicts", anchor="CANON LAW — ARBITRATION (the hold released")
E(2, 3, "B4", "adoption", "The Editors' Lock Test is adopted as the settlement's final clause",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="The Holy Office — supplementary ruling",
  anchor="The Editors' LOCK TEST is ADOPTED")
E(2, 4, "B3", "transition", "Session 2 closes — #1623 on file; the UNMEASURED label stands until the witnessing",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="The Holy Office — Session 2 verdicts, the outstanding note",
  anchor="THE OUTSTANDING NOTE ratified without reservation")

# ============================ SESSION 3 — the Rebuild =========================
# Only one act of Session 3 is attested in citable prose: the Office's check
# on the live build, recorded retrospectively in the Session 6 packet. The
# session's other stages and the Spirit's measurement PNG carry no citable
# attestation and are struck at transcription (see the build report).
E(3, 3, "B3", "transition", "Session 3's check on the live build — the rebuilt banner reads at a glance: one line, toggle, bar, two toggles",
  "session", file="session6-packet.md", loc="Ruling 2 (the Temporalists) — the Session 3 check, as recorded",
  anchor="Session 3's check on the live build confirms the banner as a whole reads at a glance")

# ============================ SESSION 4 — the Design Subcanon ==================
SUB = "THE DESIGN SUBCANON"
E(4, 0, "B1", "ruling", "The Author rules the delve state smaller — and orders the gathering: \u201cYou should gather up everything I've said about design\u201d",
  "minute", t=MIN(12, "06:39"), file=CORPUS, loc="Design Subcanon §VI",
  anchor="## VI. The Smaller-Set Ruling (2026-12-12 06:39 CST")
E(4, 0, "B4", "event", "The Design Subcanon is gathered at the Author's order",
  "minute", t=MIN(12, "06:39"), intro=["node:Lsub"], file=CORPUS, loc="Design Subcanon head",
  anchor="Gathered at the Author's order (2026-12-12 06:39 CST)")
E(4, 0, "B1", "ruling", "Subcanon §I — the Doctrine: \u201cI'm a UX design minimalist.\u201d",
  "minute", t=MIN(12, "06:05"), file=CORPUS, loc="Design Subcanon §I",
  anchor="## I. The Doctrine (2026-12-12 06:05 CST")
E(4, 0, "B1", "ruling", "Subcanon §III — the Graph Commission: cool and cryptic, everything driven by Javascript",
  "minute", t=MIN(12, "06:05"), file=CORPUS, loc="Design Subcanon §III",
  anchor="## III. The Graph Commission (2026-12-12 06:05 CST)")
E(4, 0, "B1", "correction", "Subcanon §IV — the Glance Correction: too literal on the cryptic; still readable at a glance",
  "minute", t=MIN(12, "06:17"), file=CORPUS, loc="Design Subcanon §IV",
  anchor="## IV. The Glance Correction (2026-12-12 06:17 CST)")
E(4, 0, "B1", "verdict", "Subcanon §V — the Glance Ruling: \u201cI wouldn't call this readable at a glance.\u201d",
  "minute", t=MIN(12, "06:24"), file=CORPUS, loc="Design Subcanon §V",
  anchor="## V. The Glance Ruling (2026-12-12 06:24 CST")
E(4, 0, "B1", "ruling", "Subcanon §VII — the Older Law (2026-12-09): her words are the spec; the usability walk is part of DONE; UX lands small",
  "bracketed", bracket=DAY(9), file=CORPUS, loc="Design Subcanon §VII",
  anchor="## VII. The Older Law (2026-12-09")
E(4, 0, "B3", "transition", "Session 4 convenes on the new subcanon — \u201cNew subcanon means new Covening.\u201d",
  "session", file=CORPUS, loc="Session 4 head",
  anchor="# SESSION 4 — THE COVENING OF THE DESIGN SUBCANON")
E(4, 1, "B3", "transition", "The Office collates the gathering — FAITHFUL: §I and §VII verified verbatim against independent records",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="Session 4 — the Collation",
  anchor="THE COLLATION (the Holy Office, before arbitration)")
E(4, 1, "B2", "filing", "The First Church files its Session 4 rulings (the Design Subcanon)",
  "session", file="first-church-session4.md", loc="Paper header",
  anchor="# The First Church — Session 4 rulings (the Design Subcanon)")
E(4, 2, "B2", "filing", "The Editors rule in Session 4 — §VIII, the Compiler's Synthesis, sits in a closing voice its label disclaims",
  "bracketed", bracket=DAY(12), flows=[["s-cut", "Lsub"]], file=CORPUS, loc="Design Subcanon §VIII",
  anchor="At the Editors' Session 4 ruling")
E(4, 2, "B4", "event", "The §VIII cut is executed mid-debate — every word kept; the synthesis moved to the denominations' layer",
  "bracketed", bracket=DAY(12), file=CORPUS, loc="Session 4 — the §VIII Matter",
  anchor="The compiler executed the cut mid-debate")
E(4, 2, "B2", "filing", "The Spirit's objection to the §VIII cut is preserved — arrangement is meaning",
  "bracketed", bracket=DAY(12), flows=[["s-spirit", "Lsub"]], file=CORPUS,
  loc="Session 4 — Arbitration IV", anchor="The Spirit's objection is preserved")
E(4, 3, "B3", "arbitration", "The Holy Office arbitrates Session 4 — the gathering binds as the instrument that makes the texts citable",
  "bracketed", bracket=DAY(12), halo="office", flows=OFFFLOWS, file=CORPUS,
  loc="Session 4 — the Arbitration", anchor="THE ARBITRATION (the Holy Office, complete):")
E(4, 3, "B4", "event", "The Office is ejected from the anchor set — kept at delve depth, by its own bench ruling",
  "bracketed", bracket=DAY(12), halo="A-OFF", file=CORPUS, loc="Session 4 — Arbitration II",
  anchor="THE OFFICE IS EJECTED FROM THE ANCHOR SET")

# ============================ SESSION 5 — the Graph ===========================
# Session 5's citable record is thin by the record's own state: only the
# First Church's paper, the postscript's attestation of the arbitration and
# the Spirit's inversion, and her ruling survive in citable form. The other
# seats' rulings, the remedies build, the Author's review and the fix pass
# are attested only in the page's own prose and are struck (build report).
E(5, 0, "B3", "transition", "Session 5 convenes — the Covening of the Graph",
  "session", file="first-church-session5.md", loc="Paper header",
  anchor="# THE FIRST CHURCH — SESSION 5 RULING (the Covening of the Graph)")
E(5, 1, "B2", "filing", "The First Church files its Session 5 ruling — delve, families, one surface, motion",
  "session", file="first-church-session5.md", loc="Paper header",
  anchor="# THE FIRST CHURCH — SESSION 5 RULING (the Covening of the Graph)")
E(5, 1, "B2", "filing", "The Spirit files the phone inversion — on a phone, the panel becomes the reading place and the map its illustration",
  "session", file=CORPUS, loc="Session 5 — Postscript",
  anchor="Session 5's arbitration entered the Spirit's phone inversion")
E(5, 2, "B3", "arbitration", "The Holy Office arbitrates Session 5 — the inversion entered as a named trade for the Author's choosing",
  "session", halo="office", flows=OFFFLOWS, file=CORPUS, loc="Session 5 — Postscript",
  anchor="as a named trade for the Author's choosing, not a defect")
E(5, 5, "B1", "verdict", "The Author rules the postscript — \u201cI didn't see anything that bothered me there. Inversion stands.\u201d",
  "minute", t=MIN(13, "14:56"), file=CORPUS, loc="Session 5 — Postscript header",
  anchor="SESSION 5 — POSTSCRIPT (the Author's ruling, 2026-12-13 14:56 CST")

# ============================ SESSION 6 — the DD UI ===========================
P6 = "session6-packet.md"
E(6, 0, "B1", "ruling", "The Author orders the Covening of the DD UI — \u201crun the DD UI through a Covening at some point when it feels right\u201d",
  "session", file=CORPUS, loc="Session 6 head",
  anchor="SESSION 6 — THE COVENING OF THE DD UI (convened 2026-12-12 08:57 CST at the Author's order")
E(6, 0, "B3", "transition", "Session 6 convenes — the Covening of the DD UI",
  "minute", t=MIN(12, "08:57"), file=CORPUS, loc="Session 6 head",
  anchor="SESSION 6 — THE COVENING OF THE DD UI (convened 2026-12-12 08:57 CST at the Author's order")
E(6, 0, "B4", "event", "The session's trigger lands — DD #1623 merged (PR #1667): the Smoke header's status toggle become a 40×40 icon button",
  "session", file=CORPUS, loc="Session 6 head", anchor="Trigger: DD #1623 merged (PR #1667)")
E(6, 0, "B4", "event", "The specimen moves mid-session — HQ deploys 1106c058 and the specimen becomes one studio, current",
  "session", file=CORPUS, loc="Session 6 — the Specimen Moved Mid-Session",
  anchor="HQ deployed 1106c058")
E(6, 1, "B3", "transition", "The interpretations round opens — ten rulings summoned on the Studio UI",
  "bracketed", bracket=DAY(12), intro=["node:S6"], file=P6, loc="Packet head — the Rulings",
  anchor="# THE RULINGS")
S6R = [
    ("s-letter", "The Letter rules on the DD UI", "bracketed", DAY(12), None,
     "church-of-the-letter-session6.md", "Ruling header — filing line",
     "Filed by the Cutter desk, 2026-12-12"),
    ("s-temporalists", None, "minute", None, MIN(12, "13:32"),
     "temporalists-session6.md", "Ruling header — filing line",
     "Filed as delivered to main, 2026-12-12 13:32 CST"),
    ("s-spirit", None, "bracketed", DAY(12), None,
     P6, "Packet ruling 3 — filing line", "Filed in the hub's own chat 2026-12-12"),
    ("s-first", None, "bracketed", DAY(12), None,
     P6, "Packet ruling 4 — filing line", "Filed by main (the First Church), 2026-12-12"),
    ("s-beat", None, "session", None, None,
     P6, "Packet ruling 5 — section header", "## 5. THE BEATISTS — Church of the Planted Beat, the Isekai desk"),
    ("s-raw", None, "minute", None, MIN(12, "13:32"),
     P6, "Packet ruling 6 — delivery line", "Delivered in the Mystics' own chat, 2026-12-12 13:32 CST"),
    ("s-parse", None, "bracketed", DAY(12), None,
     P6, "Packet ruling 7 — filing line", "Filed to main 2026-12-12; routed to the packet 2026-12-13"),
    ("s-audience", None, "minute", None, MIN(12, "19:32"),
     P6, "Packet ruling 8 — filing line", "Filed in the Marketing chat, 2026-12-12 19:32 CST"),
    ("s-cut", None, "bracketed", DAY(12), None,
     P6, "Packet ruling 9 — filing line", "Filed by the Video B — Backup desk 2026-12-12"),
    ("s-relay", None, "bracketed", DAY(12), None,
     "relay-session6.md", "Ruling header — filing line", "Filed to main 2026-12-12 on the summons"),
]
S6NAME = {"s-letter": "the Letter", "s-temporalists": "the Temporalists", "s-spirit": "the Spirit",
          "s-first": "the First Church", "s-beat": "the Beatists", "s-raw": "the Mystics",
          "s-parse": "the Structuralists", "s-audience": "the Receptionists",
          "s-cut": "the Editors", "s-relay": "the Relay"}
S6NODE = {"s-letter": "s-letter", "s-temporalists": "s-later", "s-spirit": "s-spirit",
          "s-first": "s-first", "s-beat": "s-beat", "s-raw": "s-raw", "s-parse": "s-parse",
          "s-audience": "s-audience", "s-cut": "s-cut", "s-relay": "s-relay"}
for key, label, prec, bracket, t, f, loc, anchor in S6R:
    E(6, 1, "B2", "filing", label or f"{S6NAME[key]} rules on the DD UI",
      prec, t=t, bracket=bracket, flows=[[S6NODE[key], "S6"]], file=f, loc=loc, anchor=anchor)
E(6, 1, "B2", "filing", "The Editors file their joint correction — both desks, under both names",
  "bracketed", bracket=DAY(12), flows=[["s-cut", "S6"]], file="editors-session6.md",
  loc="The Joint Correction header", anchor="## THE JOINT CORRECTION (both Editors desks, filed to main 2026-12-12")
E(6, 1, "B5", "delivery", "The Relay's ruling is delivered to main in chat — and never written to a file at delivery",
  "bracketed", bracket=DAY(12), flows=[["s-relay", "s-first"]], file="relay-session6.md",
  loc="Ruling header — custody note", anchor="the ruling was delivered to main in chat and never written to a file")
E(6, 1, "B1", "ruling", "The Author orders the amended procedure — full crossover coverage, then a combined discussion, then a unified plan",
  "minute", t=MIN(13, "01:50"), file=P6, loc="Packet head — collation note",
  anchor="under the Author's amended procedure (2026-12-13 01:50 CST)")
E(6, 1, "B3", "transition", "The interpretations round closes — the packet is complete: 10 of 10 seats collated",
  "bracketed", bracket=DAY(13), file=P6, loc="Packet — completion note",
  anchor="THE PACKET IS COMPLETE — 10 of 10 seats collated, 2026-12-13")
E(6, 2, "B3", "transition", "The crossover round opens — every church reviews every other church's interpretation",
  "bracketed", bracket=DAY(13), intro=["node:S6x"], file=P6, loc="Packet — the Crossover Round",
  anchor="# THE CROSSOVER ROUND — reviews on the record")
S6X = [("structuralists-session6-crossover.md", "s-parse", 2, "# THE STRUCTURALISTS — SESSION 6 CROSSOVER REVIEWS"),
       ("first-church-session6-crossover.md", "s-first", 3, "# SESSION 6 — CROSSOVER: THE FIRST CHURCH"),
       ("relay-session6-crossover.md", "s-relay", 4, "# THE RELAY — SESSION 6 CROSSOVER REVIEWS"),
       ("editors-session6-crossover.md", "s-cut", 5, "# CROSSOVER — THE EDITORS on the other nine seats"),
       ("temporalists-session6-crossover.md", "s-later", 6, "# CROSSOVER 5 — THE TEMPORALISTS"),
       ("church-of-the-letter-session6-crossover.md", "s-letter", 7, "# SESSION 6 — CROSSOVER: THE LETTER"),
       ("raw-note-session6-crossover.md", "s-raw", 8, "# SESSION 6 CROSSOVER — THE MYSTICS"),
       ("spirit-session6-crossover.md", "s-spirit", 9, "# CROSSOVER 5 — THE SPIRIT"),
       ("beatists-session6-crossover.md", "s-beat", 10, "# SESSION 6 — CROSSOVER: THE BEATISTS"),
       ("receptionists-session6-crossover.md", "s-audience", 11, "# SESSION 6 CROSSOVER — THE RECEPTIONISTS")]
for f, node, stage, anchor in S6X:
    nm = {"s-parse": "the Structuralists", "s-first": "the First Church", "s-relay": "the Relay",
          "s-cut": "the Editors", "s-later": "the Temporalists", "s-letter": "the Letter",
          "s-raw": "the Mystics", "s-spirit": "the Spirit", "s-beat": "the Beatists",
          "s-audience": "the Receptionists"}[node]
    E(6, stage, "B2", "filing", f"Crossover — {nm} reviews the other nine rulings",
      "bracketed", bracket=DAY(13), flows=[[node, "S6x"]], file=f, loc="Crossover paper header", anchor=anchor)
E(6, 12, "B2", "filing", "Supplement S1 — the Structuralists complete their undertaking (the Editors and the Receptionists reviewed)",
  "bracketed", bracket=DAY(13), flows=[["s-parse", "S6x"]],
  file="structuralists-session6-crossover-supplement.md", loc="Supplement header",
  anchor="# THE STRUCTURALISTS — SESSION 6 CROSSOVER SUPPLEMENT")
E(6, 13, "B2", "filing", "Supplement S2 — the Editors review the Relay, their coverage complete",
  "bracketed", bracket=DAY(13), flows=[["s-cut", "S6x"]],
  file="editors-session6-supplement.md", loc="Supplement header",
  anchor="# SUPPLEMENT — THE EDITORS on THE RELAY")
E(6, 13, "B3", "transition", "The crossover round is full — ten sets and two supplements; seven self-amendments on the record",
  "bracketed", bracket=DAY(13), file=P6, loc="Packet — the Office's closure entry",
  anchor="## THE CROSSOVER ROUND IS FULL — the Office's closure entry")
E(6, 14, "B3", "transition", "The combined discussion convenes on the completed round",
  "bracketed", bracket=DAY(13), file=P6, loc="Packet — closure entry, closing line",
  anchor="The combined discussion convenes on this completed round")
S6D = [("church-of-the-letter-session6-discussion.md", "s-letter", "# SESSION 6 — COMBINED DISCUSSION: THE LETTER's positions"),
       ("spirit-session6-discussion.md", "s-spirit", "# DISCUSSION — THE SPIRIT, short form"),
       ("beatists-session6-discussion.md", "s-beat", "# SESSION 6 — COMBINED DISCUSSION: THE BEATISTS' POSITIONS"),
       ("temporalists-session6-discussion.md", "s-later", "# SESSION 6 — COMBINED DISCUSSION: THE TEMPORALISTS' POSITIONS"),
       ("structuralists-session6-discussion.md", "s-parse", "# THE STRUCTURALISTS — SESSION 6, COMBINED DISCUSSION POSITIONS"),
       ("raw-note-session6-discussion.md", "s-raw", "# SESSION 6 DISCUSSION — THE MYSTICS"),
       ("first-church-session6-discussion.md", "s-first", "# SESSION 6 — COMBINED DISCUSSION: THE FIRST CHURCH's position"),
       ("editors-session6-discussion.md", "s-cut", "# DISCUSSION — THE EDITORS, Session 6 combined discussion", "packet"),
       ("relay-session6-discussion.md", "s-relay", "# Session 6 — Combined Discussion: Positions of the Relay", "packet"),
       ("receptionists-session6-discussion.md", "s-audience", "# SESSION 6 — COMBINED DISCUSSION: THE RECEPTIONISTS' POSITIONS")]
for row in S6D:
    f, node, anchor = row[0], row[1], row[2]
    via_packet = len(row) > 3
    nm = {"s-letter": "the Letter", "s-spirit": "the Spirit", "s-beat": "the Beatists",
          "s-later": "the Temporalists", "s-parse": "the Structuralists", "s-raw": "the Mystics",
          "s-first": "the First Church", "s-cut": "the Editors", "s-relay": "the Relay",
          "s-audience": "the Receptionists"}[node]
    if via_packet:
        E(6, 14, "B2", "filing", f"Discussion — {nm} states its positions",
          "bracketed", bracket=DAY(13), flows=[[node, "S6x"]], file=P6,
          loc="Packet — discussion source line (the paper's own face carries no date)",
          anchor=f"Source: ~/workspace/theoviralogy/{f}, filed 2026-12-13")
    else:
        E(6, 14, "B2", "filing", f"Discussion — {nm} states its positions",
          "bracketed", bracket=DAY(13), flows=[[node, "S6x"]], file=f, loc="Discussion paper header", anchor=anchor)
E(6, 14, "B3", "transition", "The discussion is complete — all ten seats' positions collated; the ratification set carried without objection",
  "bracketed", bracket=DAY(13), file=P6, loc="Packet — the Office's note before arbitration",
  anchor="## THE DISCUSSION IS COMPLETE — the Office's note before arbitration")
E(6, 15, "B1", "ruling", "The Author's standing rule enters the record — a stage's completion fires the next stage",
  "session", file=P6, loc="Packet — the Office's note before arbitration, standing rule",
  anchor="Standing rule entered on the session's record, from the Author's diagnosis")
E(6, 15, "B3", "arbitration", "The Holy Office arbitrates Session 6 — the Studio has been prepared to pass; the passing is the Author's to witness",
  "bracketed", bracket=DAY(13), halo="office", flows=OFFFLOWS, file=P6,
  loc="Packet — the Arbitration", anchor="## THE ARBITRATION — SESSION 6, the Holy Office of the Claim")
E(6, 16, "B4", "adoption", "The unified plan is filed — twelve items, born cited and row-keyed",
  "bracketed", bracket=DAY(13), intro=["node:S6plan"], halo="S6plan", flows=[["S6", "S6plan"], ["office", "S6plan"]],
  file="session6-plan.md", loc="Plan header", anchor="# SESSION 6 — THE UNIFIED PLAN FOR THE SPA WORK")

# ============================ SESSION 7 — the Pages ===========================
CUST = "§IX Custody, settled"
IX = "Design Subcanon §IX"
E(7, 0, "B1", "ruling", "§IX.A — the morning's orders: the canon slider is time travel and nothing else; each Covening stands on its own page",
  "bracketed", bracket=WIN(13, "03:46", "03:59"), file=CORPUS, loc=CUST,
  anchor="the morning's orders (03:46/03:59) behind §IX.A's first item")
E(7, 0, "B1", "correction", "§IX.A — the ghost note: the Holy Office appearing and disappearing on the bottom slider (13:51, custody-corrected)",
  "minute", t=MIN(13, "13:51"), file=CORPUS, loc=CUST, anchor="the slider ghost note")
E(7, 0, "B1", "ruling", "§IX.A — the rescope: selecting a node narrows the map to it; previous areas fall away (her 14:38 rescope law)",
  "minute", t=MIN(13, "14:38"), file="session7-plan.md", loc="Plan §1 — the Scope Law, clause 2",
  anchor="her 14:38 rescope law")
E(7, 0, "B4", "event", "§IX.A — the transfer flows enter the gathering: released house design under her joints release, not her sentence",
  "session", file=CORPUS, loc=CUST, anchor="NOT HER SENTENCE — RELEASED DESIGN")
E(7, 0, "B1", "ruling", "§IX.B — the delve sentence: depth is a design philosophy, not a mode (14:16, verified verbatim)",
  "minute", t=MIN(13, "14:16"), file=CORPUS, loc=CUST, anchor="the delve sentence")
E(7, 0, "B1", "ruling", "§IX.B — depth gates the number of beats in the playback (15:15, custody-corrected)",
  "minute", t=MIN(13, "15:15"), file=CORPUS, loc=CUST, anchor='beat-gating note — "Depth should function')
E(7, 0, "B1", "ruling", "§IX.B — the depth slider moves into a vertical flyout with tooltips at each level (15:19, recovered by the custody read)",
  "minute", t=MIN(13, "15:19"), file=CORPUS, loc=CUST, anchor="her sentence of 15:19")
E(7, 0, "B1", "ruling", "§IX.B — at every depth, the playback still plays out the timing of the actions, on all the timing beats (16:52)",
  "minute", t=MIN(13, "16:52"), file=CORPUS, loc=IX + ".B", anchor="(16:52 —")
E(7, 0, "B1", "correction", "§IX.B — \u201cNow there's no text at all during playback.\u201d (17:15)",
  "minute", t=MIN(13, "17:15"), file=CORPUS, loc=IX + ".B", anchor="(17:15 —")
E(7, 0, "B1", "verdict", "§IX.B — \u201cdepth is generically fucked.\u201d (17:18, with her screenshot)",
  "minute", t=MIN(13, "17:18"), file=CORPUS, loc=IX + ".B", anchor="(17:18, with her screenshot")
E(7, 0, "B1", "correction", "§IX.B — \u201cPlayback is still doing all beats at all depths (not what I asked for).\u201d (17:24)",
  "minute", t=MIN(13, "17:24"), file=CORPUS, loc=IX + ".B",
  anchor='"Playback is still doing all beats at all depths')
E(7, 0, "B1", "verdict", "§IX.C — \u201cThat playback is pretty weak. I was expecting thousands of beats with monument moments.\u201d (14:58)",
  "minute", t=MIN(13, "14:58"), file=CORPUS, loc=IX + ".C", anchor="(14:58, on the 50-beat stage-grain playback")
E(7, 0, "B1", "correction", "§IX.C — the graph should move around to track and show the work (~15:0x)",
  "bracketed", bracket=WIN(13, "15:00", "15:09"), file=CORPUS, loc=IX + ".C", anchor="(~15:0x —")
E(7, 0, "B1", "verdict", "§IX.C — \u201cThe playback is boring as fuck and doesn't actually explain what's going on.\u201d (15:49)",
  "minute", t=MIN(13, "15:49"), file=CORPUS, loc=IX + ".C", anchor="(15:49)")
E(7, 0, "B1", "correction", "§IX.C — the three findings: playback built into the time slider; depth not working; the active nodes never expand (~15:50)",
  "bracketed", bracket=WIN(13, "15:50", "15:59"), file=CORPUS, loc=IX + ".C",
  anchor="The three findings (~15:50)")
E(7, 0, "B1", "ruling", "§IX.C — the scope sentence: things aren't scoped to their state at that moment in time; time hidden while playback runs (~16:3x)",
  "bracketed", bracket=WIN(13, "16:30", "16:39"), file=CORPUS, loc=IX + ".C",
  anchor="(~16:3x, with her screenshot")
E(7, 0, "B1", "ruling", "§IX.C — the joints release: \u201cBuild it the best way possible for those joints without my input\u201d (14:43)",
  "minute", t=MIN(13, "14:43"), file=CORPUS, loc=IX + ".C", anchor="(14:43 —")
E(7, 0, "B1", "correction", "§IX.D — worded labels where icons belong: the badge's buttons muck up the clean design (~15:3x)",
  "bracketed", bracket=WIN(13, "15:30", "15:39"), file=CORPUS, loc=IX + ".D",
  anchor="(~15:3x — controls are icon furniture")
E(7, 0, "B1", "correction", "§IX.D — the Covenings button is navigation; all buttons on the top row; Time and Play properly separated (~16:0x)",
  "bracketed", bracket=WIN(13, "16:00", "16:09"), file=CORPUS, loc=IX + ".D",
  anchor="The Covenings button should be a navigation button")
E(7, 0, "B1", "correction", "§IX.D — move the navigation button to the left side of the top of the screen (~16:1x)",
  "bracketed", bracket=WIN(13, "16:10", "16:19"), file=CORPUS, loc=IX + ".D", anchor="(~16:1x)")
E(7, 0, "B1", "correction", "§IX.D — pausing re-enables the time; a stray 0 by the nav button; the X should be a stop button beside Play; the beat-bar text restates the screen (~16:4x)",
  "bracketed", bracket=WIN(13, "16:40", "16:49"), file=CORPUS, loc=IX + ".D", anchor="(~16:4x —")
E(7, 0, "B1", "correction", "§IX.D — \u201cTook less than a second to see you cocked up what I said to do with the stop button.\u201d (~16:5x)",
  "bracketed", bracket=WIN(13, "16:50", "16:59"), file=CORPUS, loc=IX + ".D",
  anchor="cocked up what I said to do with the stop button")
E(7, 0, "B1", "correction", "§IX.D — the scene isn't zoomed for each beat; a ton of space still wasted at the bottom (~16:5x)",
  "bracketed", bracket=WIN(13, "16:50", "16:59"), file=CORPUS, loc=IX + ".D",
  anchor="wasting a ton of space at the bottom")
E(7, 0, "B1", "correction", "§IX.D — the text moved into the very area she said to remove text from (17:27)",
  "minute", t=MIN(13, "17:27"), file=CORPUS, loc=IX + ".D", anchor="(17:27)")
E(7, 0, "B1", "correction", "§IX.E — \u201cDidn't we just say not to do work waiting on my approval before it got my approval?\u201d (~15:3x)",
  "bracketed", bracket=WIN(13, "15:30", "15:39"), file=CORPUS, loc=IX + ".E",
  anchor="waiting on my approval before it got my approval")
E(7, 0, "B1", "correction", "§IX.E — \u201cHow do we stop things like that from happing.\u201d (~17:4x)",
  "bracketed", bracket=WIN(13, "17:40", "17:49"), file=CORPUS, loc=IX + ".E", anchor="(~17:4x —")
E(7, 0, "B1", "verdict", "§IX.E — the verdict: \u201cWe'll come back to the Theoviralogy stuff. Maybe hold a Covening about it because it's absolute ass.\u201d (17:51)",
  "minute", t=MIN(13, "17:51"), file=CORPUS, loc=IX + ".E", anchor="(17:51 — certification deferred")
E(7, 0, "B1", "ruling", "§IX.E — the convening order: \u201cwe should NOW do that Covening I mentioned.\u201d (18:13)",
  "minute", t=MIN(13, "18:13"), file=CORPUS, loc=IX + ".E", anchor="(18:13 — the order this gathering")
# The afternoon's publications (B4, git, second precision) + Session 6's
# closing publication. Excluded, with reasons in the build report: the empty
# probe commit b48f8b57 (publishes no edition) and f6ff245 (the step-2
# generator — after the plan's issuance, outside this ledger's coverage).
GIT_EXCLUDE = {"b48f8b57b6ed854db69f89c2d0e8352b7ea09a1a", "f6ff245",
               # the build's step commits: excluded from this loop (which
               # feeds the afternoon's stage-0 entries in their original
               # positions, IDs stable) and transcribed by hand in the
               # closing section below, at the Build stage
               "81b039bb09bfe1eb4a1a69263745d661930eab4a",
               "857fe38c0ea9fbb965d9b11f83d9686988002bf3",
               "95e57611a211e937c692b8b480eb7c5f26048338",
               "315ed0656d59802782f36f51a70a322a8ea226e0",
               "e820c0495b5f8fc13cfb0324df7e3eb9f0d6c090",
               "2008a170726d744d17a4a8d1b52cefeceba2eaf0"}
def git_publications():
    out = subprocess.run(["git", "-C", str(PUB), "log", "--format=%H%x09%cI%x09%s",
                          "session7-step2-generator"], capture_output=True, text=True)
    rows = []
    for line in out.stdout.strip().split("\n"):
        h, ci, subj = line.split("\t")
        if h in GIT_EXCLUDE or h.startswith("f6ff245"):
            continue
        rows.append((h, ci, subj))
    rows.reverse()  # chronological
    return rows
from datetime import datetime, timezone, timedelta
for h, ci, subj in git_publications():
    dt = datetime.fromisoformat(ci).astimezone(timezone(timedelta(hours=-6)))
    t = dt.strftime("%Y-%m-%dT%H:%M:%S") + Z
    sess = 6 if h.startswith("aaf2e98") else 7
    stage = 16 if sess == 6 else 0
    E(sess, stage, "B4", "event", f"The pages publish — \u201c{subj}\u201d",
      "second", t=t, file="theoviralogy-pub (git)", loc=f"commit {h}", anchor=subj)

P7 = "session7-packet.md"
E(7, 0, "B3", "transition", "Session 7 convenes under the Author's direct order — the Covening of the Pages",
  "minute", t=MIN(13, "18:13"), file=P7, loc="Packet head — the convening",
  anchor="Convened under the Author's direct order, main chat, 2026-12-13 18:13 CST")
E(7, 0, "B3", "transition", "The Office issues the packet — specimen, claim, occasion, texts, questions, procedure",
  "session", file=P7, loc="Packet head", anchor="# SESSION 7 — THE COVENING OF THE PAGES")
E(7, 0, "B1", "correction", "The Author corrects the convening's shape — \u201cPages gets built based on the Covening results. That's literally the point of that system, you doof.\u201d (18:14)",
  "minute", t=MIN(13, "18:14"), file=CORPUS, loc="Session 7 head",
  anchor="Corrected by her at 18:14, verbatim")

S7PAPERS = [
    ("beatists-session7.md", "s-beat", "the Beatists", "# SESSION 7 — THE COVENING OF THE PAGES: THE BEATISTS' RULING"),
    ("church-of-the-letter-session7.md", "s-letter", "the Letter", "# SESSION 7 — THE COVENING OF THE PAGES"),
    ("editors-session7.md", "s-cut", "the Editors", "# THE EDITORS (Church of the Final Cut) — SESSION 7 RULING ON THE PAGES"),
    ("first-church-session7.md", "s-first", "the First Church", "# Session 7 — The Covening of the Pages"),
    ("raw-note-session7.md", "s-raw", "the Mystics", "# SESSION 7 — THE COVENING OF THE PAGES: THE MYSTICS' RULING"),
    ("receptionists-session7.md", "s-audience", "the Receptionists", "# SESSION 7 — THE RECEPTIONISTS (Church of the Audience)"),
    ("relay-session7.md", "s-relay", "the Relay", "# SESSION 7 — THE RELAY'S RULING"),
    ("spirit-session7.md", "s-spirit", "the Spirit", "# SESSION 7 — THE COVENING OF THE PAGES"),
    ("structuralists-session7.md", "s-parse", "the Structuralists", "# THE STRUCTURALISTS — CHURCH OF THE PARSE TREE"),
    ("temporalists-session7.md", "s-later", "the Temporalists", "# SESSION 7 — THE COVENING OF THE PAGES: THE TEMPORALISTS' RULING"),
]
for f, node, nm, anchor in S7PAPERS:
    E(7, 1, "B2", "filing", f"{nm} files its interpretation of the pages",
      "session", file=f, loc="Paper header", anchor=anchor)
E(7, 1, "B2", "filing", "The Editors file their supplement — concurrence of the second print",
  "session", file="editors-session7-supplement.md", loc="Paper header",
  anchor="# SESSION 7 — SUPPLEMENT OF THE SECOND PRINT")
E(7, 2, "B3", "transition", "The Office collates the interpretations — where the council already agrees; the divergences named for the crossover",
  "session", file=P7, loc="Packet — Collation of the Interpretations",
  anchor="# COLLATION OF THE INTERPRETATIONS (the Holy Office, Session 7)")
S7X = [("beatists-session7-crossover.md", "s-beat", "the Beatists", "# SESSION 7 — CROSSOVER: THE BEATISTS"),
       ("church-of-the-letter-session7-crossover.md", "s-letter", "the Letter", "# SESSION 7 — THE COVENING OF THE PAGES"),
       ("editors-session7-crossover.md", "s-cut", "the Editors", "# SESSION 7 — CROSSOVER"),
       ("first-church-session7-crossover.md", "s-first", "the First Church", "# Session 7 — Crossover of the First Church (main)"),
       ("raw-note-session7-crossover.md", "s-raw", "the Mystics", "# SESSION 7 CROSSOVER — THE MYSTICS"),
       ("receptionists-session7-crossover.md", "s-audience", "the Receptionists", "# SESSION 7 — THE RECEPTIONISTS: CROSSOVER PAPER"),
       ("relay-session7-crossover.md", "s-relay", "the Relay", "# SESSION 7 — THE RELAY'S CROSSOVER PAPER"),
       ("spirit-session7-crossover.md", "s-spirit", "the Spirit", "# SESSION 7 — THE COVENING OF THE PAGES"),
       ("structuralists-session7-crossover.md", "s-parse", "the Structuralists", "# THE STRUCTURALISTS — CHURCH OF THE PARSE TREE"),
       ("temporalists-session7-crossover.md", "s-later", "the Temporalists", "# SESSION 7 — CROSSOVER: THE TEMPORALISTS REVIEW THE COUNCIL")]
for f, node, nm, anchor in S7X:
    E(7, 2, "B2", "filing", f"Crossover — {nm} reviews the council",
      "session", file=f, loc="Crossover paper header", anchor=anchor)
E(7, 2, "B2", "filing", "The Editors file their joint correction to the Session 7 ruling (both prints)",
  "session", file="editors-session7-joint-correction.md", loc="Paper header",
  anchor="# THE EDITORS — JOINT CORRECTION TO THE SESSION 7 RULING (both prints)")
E(7, 2, "B2", "filing", "The Editors file their crossover concurrence and correction (the Video B — Backup print)",
  "session", file="editors-session7-crossover-concurrence.md", loc="Paper header",
  anchor="# THE EDITORS — CROSSOVER CONCURRENCE AND CORRECTION")
E(7, 2, "B2", "filing", "The Editors file the glyph bisection — at the Holy Office's question, filed with the crossover record",
  "session", file="editors-session7-glyph-bisection.md", loc="Paper header",
  anchor="# THE EDITORS — THE GLYPH BISECTION")
E(7, 3, "B3", "transition", "The Office collates the crossover — settled in the crossover; two narrow schisms carried into the discussion",
  "session", file=P7, loc="Packet — Collation of the Crossover",
  anchor="# COLLATION OF THE CROSSOVER (the Holy Office, Session 7)")
E(7, 3, "B3", "transition", "The combined discussion is summoned — the filing rule for the discussion",
  "session", file=P7, loc="Packet — the Filing Rule for the Discussion",
  anchor="## THE FILING RULE FOR THE DISCUSSION")
S7D = [("beatists-session7-discussion.md", "s-beat", "the Beatists", "# SESSION 7 — DISCUSSION: THE BEATISTS"),
       ("church-of-the-letter-session7-discussion.md", "s-letter", "the Letter", "# SESSION 7 — THE COVENING OF THE PAGES"),
       ("editors-session7-discussion.md", "s-cut", "the Editors", "# SESSION 7 — COMBINED DISCUSSION"),
       ("first-church-session7-discussion.md", "s-first", "the First Church", "# Session 7 — Combined Discussion, the First Church (main)"),
       ("raw-note-session7-discussion.md", "s-raw", "the Mystics", "# SESSION 7 DISCUSSION — THE MYSTICS"),
       ("receptionists-session7-discussion.md", "s-audience", "the Receptionists", "# SESSION 7 — THE RECEPTIONISTS: COMBINED DISCUSSION PAPER"),
       ("relay-session7-discussion.md", "s-relay", "the Relay", "# SESSION 7 — THE RELAY'S DISCUSSION PAPER"),
       ("spirit-session7-discussion.md", "s-spirit", "the Spirit", "# SESSION 7 — THE COVENING OF THE PAGES"),
       ("structuralists-session7-discussion.md", "s-parse", "the Structuralists", "# THE STRUCTURALISTS — CHURCH OF THE PARSE TREE"),
       ("temporalists-session7-discussion.md", "s-later", "the Temporalists", "# SESSION 7 — DISCUSSION: THE TEMPORALISTS ON THE RESIDUE")]
for f, node, nm, anchor in S7D:
    E(7, 3, "B2", "filing", f"Discussion — {nm} states its positions",
      "session", file=f, loc="Discussion paper header", anchor=anchor)
E(7, 3, "B2", "filing", "The Editors file their discussion concurrence (the Video B — Backup print)",
  "session", file="editors-session7-discussion-concurrence.md", loc="Paper header",
  anchor="# THE EDITORS — DISCUSSION CONCURRENCE")
E(7, 4, "B3", "arbitration", "The Holy Office arbitrates Session 7 — the scope law settled; depth built as the renderer; the ledger rebuilt by derivation",
  "session", halo="office", flows=OFFFLOWS, file="session7-plan.md",
  loc="Plan head — the Arbitration", anchor="## The Arbitration of the Holy Office and the Unified Plan")
E(7, 4, "B4", "adoption", "The unified plan is issued — the build in seven steps, questions riding: zero",
  "session", file="session7-plan.md", loc="Plan head", anchor="# SESSION 7 — THE COVENING OF THE PAGES")

# ================= SESSION 7, THE BUILD — the closing re-derivation =========
# Appended at the session's closing re-derivation (spec §5.4), after every
# entry of the first derivation, so the first derivation's IDs stand
# unrenumbered. Coverage extends through the build's steps as landed at
# HEAD 2008a17. The step commits enter by hand (the git loop above excludes
# them) at the Build stage, cited by repo + full hash as the amendment
# allows; the two vacated entries (s1-b2-008, s1-b2-010) are not touched.
def GIT7(stage, label, t, h, subj):
    E(7, stage, "B4", "event", label, "second", t=t,
      file="theoviralogy-pub (git)", loc=f"commit {h}", anchor=subj)

E(7, 5, "B2", "filing", "The Editors file the screening instrument's specification — seven checks, denominated evidence, one report per HEAD",
  "session", file="editors-session7-instrument-spec.md", loc="Specification head",
  anchor="# SESSION 7 — THE SCREENING INSTRUMENT: SPECIFICATION")
E(7, 5, "B2", "filing", "The Editors file the instrument specification's addendum — the calibration run, the focus attempt, the standing-prose inventory (the Video B — Backup print)",
  "session", file="editors-session7-instrument-spec-addendum.md", loc="Addendum head",
  anchor="# THE SCREENING INSTRUMENT — SPECIFICATION ADDENDUM")
E(7, 5, "B4", "event", "Step 1 closes — the screening instrument, calibrated against defe24f and failing it with numbers, stands as the gate",
  "session", file="build/instrument/calibration-report.md", loc="Calibration report head",
  anchor="# Calibration report — the screening instrument against specimen defe24f")
E(7, 5, "B2", "filing", "The Letter files the generator's costing and specification — one shell, seven renderings, a drift check",
  "session", file="session7-generator-spec.md", loc="Specification head",
  anchor="# SESSION 7 — STEP 2: THE GENERATOR")
GIT7(5, "Step 2 lands — the generator: one shell, seven data sources, drift check",
     "2026-12-13T18:29:45" + Z, "f6ff245ee9ce4dbc80381b1f7da7b1054dc649ac",
     "Session 7 step 2: the generator — one shell, seven data sources, drift check")
E(7, 5, "B2", "filing", "The Temporalists file the ledger specification — five classes, citations or nothing, the curve's lawful form",
  "bracketed", bracket=DAY(13), file="temporalists-session7-ledger-spec.md",
  loc="Specification head — the byline", anchor="called by the Holy Office 2026-12-13")
E(7, 5, "B2", "filing", "The Relay files the derivation's groundwork — the finest record inventoried; the honest count in the hundreds",
  "session", file="relay-derivation-design.md", loc="Design head",
  anchor="# SESSION 7 — STEP 3 GROUNDWORK")
GIT7(5, "Step 3 lands — the ledger, derived: 238 citable beats replace the hand-written ledger",
     "2026-12-13T19:13:11" + Z, "81b039bb09bfe1eb4a1a69263745d661930eab4a",
     "Session 7 step 3: the ledger, derived — 238 citable beats replace the hand-written ledger")
E(7, 5, "B2", "filing", "The Relay files the step-3 build report — 238 beats, verification (a) 238 kept and 0 struck, the read-back owed",
  "session", file="relay-derivation-build-report.md", loc="Build report head",
  anchor="# BUILD REPORT — Session 7 plan step 3")
E(7, 5, "B2", "filing", "The Letter files its read-back of Session 1 — verification (b), by a seat that did not transcribe",
  "session", file="letter-session7-readback.md", loc="Read-back head",
  anchor="# SESSION 7 — VERIFICATION (b)")
E(7, 5, "B4", "event", "The read-back strikes two entries — s1-b2-008 and s1-b2-010, on their citations",
  "bracketed", bracket=DAY(13), file="relay-derivation-build-report.md",
  loc="Build report — Addendum (verification (b): two strikes entered)",
  anchor="## ADDENDUM — Verification (b): two strikes entered (2026-12-13, the Letter's read-back)")
E(7, 5, "B4", "event", "The Letter withdraws both strikes — its script never read the citations' file field",
  "minute", t=MIN(13, "19:19"), file="letter-session7-readback.md",
  loc="Read-back — the Correction head", anchor="CORRECTION — 2026-12-13 19:19 CST")
E(7, 5, "B3", "arbitration", "The Holy Office arbitrates the discrepancy — the strikes are vacated; verification (a)'s design defect stands as named",
  "bracketed", bracket=DAY(13), halo="office", file="relay-derivation-build-report.md",
  loc="Build report — Addendum 4 (the Office's arbitration)",
  anchor="## ADDENDUM 4 — The Office's arbitration on the discrepancy (2026-12-13)")
GIT7(5, "Step 4 lands — the renderer-ceiling: depth built as the renderer",
     "2026-12-13T19:35:33" + Z, "857fe38c0ea9fbb965d9b11f83d9686988002bf3",
     "Session 7 step 4: the renderer-ceiling — depth built as the renderer")
E(7, 5, "B4", "event", "The instrument's three settlements are entered at the gate — the beat's own cast; the settled frame at the tenure's reached position; the delve's subject",
  "session", file="editors-session7-instrument-spec.md", loc="Check 1 — the three settlements",
  anchor="Three settlements (entered at the gate on step 4's HEAD, in the plan's direction)")
E(7, 5, "B2", "filing", "The Editors file the edit — selection and compression only; the stage base amended to 3.0 s",
  "bracketed", bracket=DAY(13), file="editors-session7-edit.md", loc="The Edit — filing line",
  anchor="step 5 — filed 2026-12-13")
GIT7(5, "Step 5 lands in mechanism — the curve: pacing priced by the record's attested gaps",
     "2026-12-13T19:44:43" + Z, "95e57611a211e937c692b8b480eb7c5f26048338",
     "Session 7 step 5 (mechanism): the curve lands — pacing priced by the record's attested gaps")
GIT7(5, "Step 5's accounting correction lands — the printed durations price the tour as screened",
     "2026-12-13T19:47:57" + Z, "315ed0656d59802782f36f51a70a322a8ea226e0",
     "Session 7 step 5, accounting correction: the printed durations price the tour as screened")
GIT7(5, "Step 6 lands — the residues: each thing said once, in its place, or struck",
     "2026-12-13T20:01:37" + Z, "e820c0495b5f8fc13cfb0324df7e3eb9f0d6c090",
     "Session 7 step 6: the residues — each thing said once, in its place, or struck")
E(7, 5, "B4", "event", "The pricing settlement — a scope-change beat's price carries its flight, capped at 3.5 s; the settle allowance not widened",
  "session", file="editors-session7-edit.md", loc="The Edit §3 — the flight settlement",
  anchor="A scope-change beat's price carries its flight")
GIT7(5, "Step 5's flight term lands — the price law gains its third term; the artefact carries the cap and no invented flight",
     "2026-12-13T20:04:09" + Z, "2008a170726d744d17a4a8d1b52cefeceba2eaf0",
     "Session 7 step 5, the flight term: the price law gains its third term — base + curve + min(flight, cap), the cap printed in the artefact; no beat's flight is derivable from the record, the artefact carries none, and its flight_note says why on its face")

# ============================ resolve + write =================================
def resolve():
    cache = {}
    def lines_of(fname):
        if fname not in cache:
            p = THEO / fname
            cache[fname] = p.read_text(encoding="utf-8").split("\n") if p.exists() else None
        return cache[fname]
    bad = []
    counters = {}
    out = []
    for e in entries:
        key = (e["sess"], e["cls"])
        counters[key] = counters.get(key, 0) + 1
        e["id"] = f"s{e['sess']}-{e['cls'].lower()}-{counters[key]:03d}"
        cit = e["citation"]
        if cit["file"] == "theoviralogy-pub (git)":
            cit["line"] = None
            out.append(e)
            continue
        ls = lines_of(cit["file"])
        if ls is None:
            bad.append((e["id"], "file missing: " + cit["file"])); continue
        hits = [i + 1 for i, ln in enumerate(ls) if cit["anchor"] in ln]
        if len(hits) != 1:
            bad.append((e["id"], f"anchor hits={len(hits)} in {cit['file']}: {cit['anchor'][:60]!r}")); continue
        cit["line"] = hits[0]
        out.append(e)
    return out, bad

resolved, bad = resolve()
if bad:
    print("ANCHOR FAILURES — source NOT written:")
    for b in bad:
        print(" ", b)
    sys.exit(1)
src = {
    "provenance": {
        "spec": "temporalists-session7-ledger-spec.md (amended)",
        "transcribed_by": "the Relay (DepthDriver HQ), Session 7 plan step 3; "
                          "Session 7 completed at its closing re-derivation (spec §5.4)",
        "coverage": "Sessions 0-7 complete — Session 7 through the build's steps "
                    "as landed at HEAD 2008a17; the closing re-derivation's own "
                    "acts and the witness set that follows stand outside the "
                    "count they complete",
        "note": "One JSON record per beat. role is the derivation's kind input "
                "(spec section 1: kind derives from class and the act's role). "
                "citation.anchor is the transcriber's resolution key, retained "
                "so the cite-resolution pass can re-verify from the source alone.",
    },
    "beats": [{k: v for k, v in e.items()} for e in resolved],
}
dst = PUB / "graph/data/ledger-source.json"
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text(json.dumps(src, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
from collections import Counter
print(f"wrote {dst} — {len(resolved)} beats")
print("by class:", dict(Counter(e['cls'] for e in resolved)))
print("by precision:", dict(Counter(e['t_precision'] for e in resolved)))
print("by session:", dict(sorted(Counter(e['sess'] for e in resolved).items())))

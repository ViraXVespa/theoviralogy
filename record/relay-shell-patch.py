#!/usr/bin/env python3
"""Step-3 shell + generator patch: the ledger slot, the reader, PROG[7]."""
import re, sys
from pathlib import Path

PUB = Path.home() / "workspace/theoviralogy-pub"
SHELL = PUB / "graph/shell.html"
BUILD = PUB / "graph/build.py"

text = SHELL.read_text(encoding="utf-8")
lines = text.split("\n")

def find(pred, what):
    hits = [i for i, ln in enumerate(lines) if pred(ln)]
    assert len(hits) == 1, f"{what}: {len(hits)} hits"
    return hits[0]

# 1. LEDGER6 line -> the ledger slot
i = find(lambda ln: ln.startswith("const LEDGER6="), "LEDGER6 line")
lines[i] = "<!--SLOT:ledger-->"

# 2. The old ledger comment block -> the derivation's comment
a = find(lambda ln: ln.startswith("/* ============ THE EVENT LEDGER"), "comment start")
b = next(j for j in range(a, a + 30) if lines[j].rstrip().endswith("*/"))
new_comment = """/* ============ THE EVENT LEDGER — playback at the record's own grain ====
   The ledger is DERIVED, not written (Session 7, plan step 3): the Relay
   transcribed every citable act of the record — the Author's gathered
   acts, the filings, the stage transitions, the canon events, the named
   transfers — into graph/data/ledger-source.json, cite-resolved every
   entry against its source, and graph/derive_ledger.py emitted the beats
   substituted above from that source. Kinds, order, and gaps derive by
   the amended ledger spec's rules; nothing is invented: an act whose
   source cannot be cited has no beat. The count the page claims is the
   artefact's own count, with its definition and the custody ceiling
   carried in the artefact as data. Landmarks (the designation, a
   canonization, an arbitration, the Office's ejection, a plan filed)
   are MONUMENTS: longer settle-gated dwell, a halo, the readout naming
   them in gold. */"""
lines[a:b + 1] = new_comment.split("\n")

# 3. PROG: add the Session 7 entry after the Session 6 entry
i = find(lambda ln: ln.startswith(" 6:{arb:15"), "PROG 6 entry")
assert lines[i].rstrip().endswith("]}"), lines[i][-20:]
lines[i] = lines[i].rstrip() + ","
lines.insert(i + 1, ' 7:{arb:4,reached:4,stages:["The Summons — the Author\'s order; the packet issued","The Interpretations — ten churches read the pages","The Crossover — every church reviews every other","The Combined Discussion — two narrow schisms","The Arbitration — the scope law settled; the unified plan issued"]}')

# 4. buildLedger: constructions -> the reader; keep the tail from the
#    canon-chapters comment on.
a = find(lambda ln: ln.startswith("function buildLedger(){"), "buildLedger start")
b = find(lambda ln: ln.startswith("  /* ---- canon chapters:"), "chapters comment")
reader = """function buildLedger(){
  /* The derived ledger (Session 7, plan step 3): LEDGER_BEATS above is
     emitted by graph/derive_ledger.py from the transcribed, cite-resolved
     source. This function is a pure reader: it maps the emitted fields
     one-to-one onto the player's beat shape. The hand-written
     constructions and the LEDGER6 constant retired in the same build
     that first emitted the derived ledger — at no point do two ledgers
     live in the tree. */
  const L=LEDGER_BEATS.map(b=>({sess:b.sess,stage:b.stage,time:b.sess,kind:b.kind,label:b.label,ctxLabel:b.ctxLabel,intro:(b.introduces||[]).map(s=>s.indexOf("node:")===0?s.slice(5):s),flows:(b.flows||[]).map(f=>[f[0],f[1],f[2]?1:0]),halo:b.halo||null}));
  L.forEach((e,i)=>{e.idx=i});"""
lines[a:b] = reader.split("\n")

# 5. Session 7's beats join the sequence before the final canon chapter
i = find(lambda ln: 'time:7,kind:"stage"' in ln and "seq.push" in ln, "final chapter push")
lines.insert(i, '  (bySess[7]||[]).forEach(e=>seq.push(e));')

# 6. explain(): the rulings branch reads the beat's own flow, not LEDGER6
i = find(lambda ln: "LEDGER6.rulings" in ln, "explain rulings branch")
lines[i] = ('      if(e.sess===6&&L.indexOf("rules on the DD UI")>=0)'
            '{const ch=e.flows&&e.flows.length?e.flows[0][0]:null;'
            'if(ch&&RULING_X[ch]){e.x=RULING_X[ch];e.xa=SECTNAME[ch]+" · its interpretation of the Studio";return}}')

out = "\n".join(lines)
assert "const LEDGER6" not in out and "LEDGER6." not in out, "LEDGER6 code still present"
assert out.count("<!--SLOT:ledger-->") == 1
SHELL.write_text(out, encoding="utf-8")
print("shell.html patched")

# 7. build.py: the third slot
bt = BUILD.read_text(encoding="utf-8")
bt = bt.replace("""    graph/shell.html      the one shared shell, with two slot lines:
                          <!--SLOT:title--> and <!--SLOT:session-->
    graph/data/*.js       the seven per-page data sources (title + session)""",
"""    graph/shell.html      the one shared shell, with three slot lines:
                          <!--SLOT:title-->, <!--SLOT:session--> and
                          <!--SLOT:ledger-->
    graph/data/*.js       the seven per-page data sources (title + session)
    graph/data/ledger.json  the derived ledger (Session 7 step 3): its beats
                          array is substituted verbatim at the ledger slot,
                          byte-identical in all seven pages""")
bt = bt.replace('''SLOT_TITLE = b"<!--SLOT:title-->\\n"
SLOT_SESSION = b"<!--SLOT:session-->\\n"''',
'''SLOT_TITLE = b"<!--SLOT:title-->\\n"
SLOT_SESSION = b"<!--SLOT:session-->\\n"
SLOT_LEDGER = b"<!--SLOT:ledger-->\\n"


def ledger_line():
    """The ledger slot's substitution: the derived ledger's beats array,
    verbatim JSON, in one script line — identical for every page."""
    artefact = json.loads((DATA_DIR / "ledger.json").read_text(encoding="utf-8"))
    beats = json.dumps(artefact["beats"], ensure_ascii=False,
                       separators=(",", ":"))
    return ("<script>const LEDGER_BEATS = " + beats + ";</script>\\n").encode("utf-8")''')
bt = bt.replace("""def render(shell_lines, page):
    out = []
    for line in shell_lines:
        if line == SLOT_TITLE:""",
"""def render(shell_lines, page, ledger):
    out = []
    for line in shell_lines:
        if line == SLOT_LEDGER:
            out.append(ledger)
        elif line == SLOT_TITLE:""")
bt = bt.replace("""    if lines.count(SLOT_TITLE) != 1 or lines.count(SLOT_SESSION) != 1:
        raise ValueError("shell.html must contain exactly one title slot "
                         "and one session slot")""",
"""    if lines.count(SLOT_TITLE) != 1 or lines.count(SLOT_SESSION) != 1 \\
            or lines.count(SLOT_LEDGER) != 1:
        raise ValueError("shell.html must contain exactly one title slot, "
                         "one session slot and one ledger slot")""")
bt = bt.replace('    rendered = {p["path"]: render(lines, p) for p in pages}',
                '    rendered = {p["path"]: render(lines, p, ledger_line()) for p in pages}')
assert "SLOT_LEDGER" in bt and "ledger_line()" in bt
BUILD.write_text(bt, encoding="utf-8")
print("build.py patched")

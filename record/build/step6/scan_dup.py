#!/usr/bin/env python3
"""Scan every presented beat at every depth for text said twice across the
playback surfaces (caption head, caption line, story kicker/text/attr)."""
import json, re, sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8937"

def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def words(s):
    return norm(s).split(" ")

def shared_run(a, b, n=5):
    """True if a run of >=n consecutive words of a appears in b."""
    wa, wb = words(a), " ".join(words(b))
    if len(wa) < n:
        return None
    for i in range(len(wa) - n + 1):
        run = " ".join(wa[i:i + n])
        if run in wb:
            return run
    return None

out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(BASE + "/graph/index.html")
    pg.wait_for_timeout(2500)
    for depth in range(4):
        pg.evaluate(f"__graph.setDepth({depth})")
        pg.wait_for_timeout(300)
        n = pg.evaluate("__graph.playState().beats")
        rows, flags = [], []
        for i in range(n):
            pg.evaluate(f"__graph.playTo({i})")
            pg.wait_for_timeout(60)
            cap = pg.evaluate("""() => ({
              b: (document.querySelector('#beatCaption b')||{}).textContent || '',
              s: (document.querySelector('#beatCaption span')||{}).textContent || '',
              k: document.getElementById('storyKicker').textContent,
              t: document.getElementById('storyText').textContent,
              a: document.getElementById('storyAttr').textContent,
              storyHidden: document.getElementById('storycard').hidden })""")
            rows.append(cap)
            head = cap["b"]
            rest = head.split(" — ", 1)[1] if " — " in head else head
            line, story = cap["s"], cap["t"]
            f = []
            if line and (norm(line) in norm(rest) or norm(rest) in norm(line)):
                f.append("line<->head containment")
            r = shared_run(line, rest)
            if r: f.append(f"line/head share run: '{r}'")
            if story:
                if norm(line) and norm(line) in norm(story): f.append("line in story")
                if norm(rest) and norm(rest) in norm(story): f.append("head-rest in story")
                r = shared_run(line, story)
                if r: f.append(f"line/story share run: '{r}'")
                r = shared_run(story, line)
                if r: f.append(f"story/line share run: '{r}'")
            if cap["a"] and norm(cap["a"]) in norm(story): f.append("attr in story")
            if f:
                flags.append({"i": i, "head": cap["b"], "line": cap["s"],
                              "story": story[:110], "attr": cap["a"], "flags": f})
        out[depth] = {"beats": n, "flagged": flags}
        pg.evaluate("() => { const st = document.getElementById('btnStop'); if (st && !st.hidden) st.click(); }")
        pg.wait_for_timeout(400)
    b.close()

for d, v in out.items():
    print(f"depth {d}: {v['beats']} beats, {len(v['flagged'])} flagged")
    for f in v["flagged"][:14]:
        print("  ", f["i"], f["flags"])
        print("     head:", f["head"])
        print("     line:", f["line"])
        if f["story"]: print("     story:", f["story"])
        if f["attr"]: print("     attr:", f["attr"])

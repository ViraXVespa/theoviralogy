#!/usr/bin/env python3
"""Item 9 supplement: the Office's station-keeping across configurations.
For each depth stop (engaged) and the resting scope, step the time slider
through the eight canon stations and record whether the office node stands
in the drawn frame (ca > .05, the draw loop's own threshold)."""
import json, time
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8937"
FRAME_JS = "() => ALL.filter(n => n.ca > .05).map(n => n.id)"

def wait_stable(pg, timeout_ms=9000):
    last, stable = None, 0
    t0 = time.time()
    while (time.time() - t0) * 1000 < timeout_ms:
        cur = frozenset(pg.evaluate(FRAME_JS))
        if cur == last:
            stable += 1
            if stable >= 3:
                return set(cur)
        else:
            stable, last = 0, cur
        pg.wait_for_timeout(300)
    return set(last or [])

def stations(pg):
    out = []
    for i in range(8):
        pg.evaluate("""(i) => { const s = document.getElementById('timeSlider');
          s.value = i; s.dispatchEvent(new Event('input', {bubbles: true})); }""", i)
        fr = wait_stable(pg)
        out.append({"station": i, "office": "office" in fr, "size": len(fr)})
    pg.evaluate("""() => { const s = document.getElementById('timeSlider');
      s.value = 7; s.dispatchEvent(new Event('input', {bubbles: true})); }""")
    wait_stable(pg)
    return out

R = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(BASE + "/graph/index.html")
    pg.wait_for_timeout(2500)
    wait_stable(pg)
    R["resting"] = stations(pg)
    for stop in (1, 2, 3):
        pg.evaluate(f"__graph.setDepth({stop})")
        pg.wait_for_timeout(400)
        R[f"depth{stop}"] = stations(pg)
    # delve configuration: at the final station, delve the Office's parent crux anchor
    pg.evaluate("__graph.setDepth(3)")
    pg.wait_for_timeout(300)
    R["officeMeta"] = pg.evaluate("""() => { const n = byId['office'];
      return {tIntro: n.tIntro, tAmended: n.tAmended, parentNow: parentOf['office'],
              stamps: __graph.timeState().stamps.filter(s => s.id === 'office')}; }""")
    b.close()

for k, v in R.items():
    if isinstance(v, list):
        print(k, "office at stations:", [s["station"] for s in v if s["office"]],
              "count:", sum(1 for s in v if s["office"]), "/ 8; sizes:", [s["size"] for s in v])
    else:
        print(k, json.dumps(v))

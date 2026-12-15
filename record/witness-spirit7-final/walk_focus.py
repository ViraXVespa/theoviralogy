import json
from playwright.sync_api import sync_playwright

OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"
R = {"head": "658d241"}

def painted(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => x.id);
    }""")

def settled_focus(pg):
    # focus office, then sample until the painted set is stable twice running
    pg.evaluate("window.__graph.focus('office')")
    prev = None; stable = 0; final = None
    for i in range(16):
        pg.wait_for_timeout(300)
        cur = painted(pg)
        if cur == prev:
            stable += 1
            if stable >= 2:
                final = cur; break
        else:
            stable = 0
        prev = cur
    return final if final is not None else prev

with sync_playwright() as p:
    b = p.chromium.launch()
    # S4 axis
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto("http://127.0.0.1:28312/graph/session-4/"); pg.wait_for_timeout(4500)
    stages = []
    for i in range(5):
        pg.evaluate(f"window.__graph.setProg({i})"); pg.wait_for_timeout(1000)
        f = settled_focus(pg)
        stages.append({"stage": i, "focused_settled": f, "office": "office" in (f or [])})
        pg.evaluate("window.__graph.collapse && window.__graph.collapse('office')")
        pg.wait_for_timeout(500)
    R["s4"] = stages
    pg.screenshot(path=f"{OUT}/d-s4-stage4-settled.png")
    # main axis
    pg2 = b.new_page(viewport={"width": 1440, "height": 900})
    pg2.goto("http://127.0.0.1:28312/graph/"); pg2.wait_for_timeout(5000)
    axis = []
    for t in range(8):
        pg2.evaluate(f"window.__graph.setTime({t})"); pg2.wait_for_timeout(900)
        f = settled_focus(pg2)
        axis.append({"t": t, "focused_settled": f, "office": "office" in (f or []), "area_off": "A-OFF" in (f or [])})
        pg2.evaluate("window.__graph.collapse && window.__graph.collapse('office')")
        pg2.wait_for_timeout(500)
    R["main_axis"] = axis
    b.close()

with open(f"{OUT}/walk-focus.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("focus reads done")

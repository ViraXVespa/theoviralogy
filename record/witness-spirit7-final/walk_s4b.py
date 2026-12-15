import json
from playwright.sync_api import sync_playwright

S4 = "http://127.0.0.1:28312/graph/session-4/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"
R = {"head": "658d241", "stages": []}

def painted(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => x.id);
    }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(S4); pg.wait_for_timeout(4500)
    for i in range(5):
        pg.evaluate(f"window.__graph.setProg({i})"); pg.wait_for_timeout(1000)
        ambient = painted(pg)
        pg.evaluate("window.__graph.focus('office')"); pg.wait_for_timeout(900)
        focused = painted(pg)
        R["stages"].append({"stage": i, "ambient": ambient, "focused": focused,
                            "office_in_focus": "office" in focused})
        pg.evaluate("window.__graph.collapse && window.__graph.collapse('office')")
        pg.wait_for_timeout(400)
    # phone: middle stage focus read
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    pg2.goto(S4); pg2.wait_for_timeout(4500)
    pg2.evaluate("window.__graph.setProg(2)"); pg2.wait_for_timeout(1000)
    pg2.evaluate("window.__graph.focus('office')"); pg2.wait_for_timeout(900)
    f2 = painted(pg2)
    R["phone_stage2"] = {"focused": f2, "office_in_focus": "office" in f2}
    pg2.screenshot(path=f"{OUT}/p-s4-stage2-focus.png")
    b.close()

with open(f"{OUT}/walk-s4b.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("s4b done")

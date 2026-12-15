import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28312/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"
R = {"head": "658d241", "frames": {}}

def boxes(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => ({id: x.id, x0: x.x0, y0: x.y0, x1: x.x1, y1: x.y1}));
    }""")

def cap(pg):
    return pg.evaluate("""() => {
      const c = document.querySelector('#beatCaption');
      const ps = window.__graph.playState();
      return {caption: c ? c.textContent.trim().slice(0,100) : null, play: ps};
    }""")

TARGETS = [(0, "beat1"), (30, "arbitration"), (101, "summons"), (265, "final")]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE); pg.wait_for_timeout(5000)
    pg.evaluate("window.__graph.setDepth(3)"); pg.wait_for_timeout(500)
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(300)
    for idx, name in TARGETS:
        pg.evaluate(f"window.__graph.playTo({idx})"); pg.wait_for_timeout(1600)
        bx = boxes(pg)
        R["frames"][name] = {"idx": idx, "cap": cap(pg), "boxes": bx,
                             "viewport": [1440, 900]}
        pg.screenshot(path=f"{OUT}/d-comp-{name}.png")
    # phone: beat 1
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    pg2.goto(BASE); pg2.wait_for_timeout(5000)
    pg2.evaluate("window.__graph.setDepth(3)"); pg2.wait_for_timeout(500)
    pg2.evaluate("window.__graph.setTime(7)"); pg2.wait_for_timeout(300)
    pg2.evaluate("window.__graph.playTo(0)"); pg2.wait_for_timeout(1600)
    R["frames"]["beat1_phone"] = {"idx": 0, "cap": cap(pg2), "boxes": boxes(pg2), "viewport": [390, 844]}
    pg2.screenshot(path=f"{OUT}/p-comp-beat1.png")
    b.close()

with open(f"{OUT}/walk-comp.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("comp done")

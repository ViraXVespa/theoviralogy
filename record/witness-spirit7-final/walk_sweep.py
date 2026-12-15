import json, time
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28312/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"

def painted(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => x.id);
    }""")

def beatinfo(pg):
    return pg.evaluate("""() => {
      const cap = document.querySelector('#beatCaption');
      return {play: window.__graph.playState(), caption: cap ? cap.textContent.trim().slice(0,110) : null};
    }""")

R = {"head": "658d241", "grains": {}}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE); pg.wait_for_timeout(5000)
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(600)
    for grain in [2, 3]:
        pg.evaluate(f"window.__graph.setDepth({grain})"); pg.wait_for_timeout(600)
        mx = pg.evaluate("+document.querySelector('#beatSlider').max")
        rows = []
        for i in range(mx + 1):
            pg.evaluate(f"window.__graph.playTo({i})")
            pg.wait_for_timeout(650)
            info = beatinfo(pg)
            rows.append({"idx": i, "play": info["play"], "caption": info["caption"], "painted": painted(pg)})
        R["grains"][f"grain{grain}"] = {"presented": mx + 1, "rows": rows}
        print("grain", grain, "swept", mx + 1, flush=True)
    b.close()

with open(f"{OUT}/walk-sweep.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("sweep done")

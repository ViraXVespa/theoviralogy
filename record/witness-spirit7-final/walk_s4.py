import json
from playwright.sync_api import sync_playwright

S4 = "http://127.0.0.1:28312/graph/session-4/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"
R = {"head": "658d241"}

def painted(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => ({id: x.id, label: x.label || x.title || ''}));
    }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(S4); pg.wait_for_timeout(4500)
    n = pg.evaluate("window.__graph.progState ? window.__graph.progState() : null")
    R["progState0"] = n
    mx = pg.evaluate("document.querySelector('#progSlider') ? +document.querySelector('#progSlider').max : null")
    R["progMax"] = mx
    stages = []
    top = (mx + 1) if mx is not None else 5
    for i in range(top):
        pg.evaluate(f"window.__graph.setProg({i})"); pg.wait_for_timeout(1100)
        arr = painted(pg)
        office = [x for x in arr if 'office' in (x["id"] + x["label"]).lower()]
        stages.append({"stage": i, "painted": len(arr), "office": office})
        if i in (0, 2, 4):
            pg.screenshot(path=f"{OUT}/d-s4-stage{i}.png")
    R["stages"] = stages
    # focus read on the Office at the last stage
    R["focus_office"] = pg.evaluate("""() => {
      try { window.__graph.focus('office'); } catch(e) { return 'focus-err:' + e; }
      return 'focused';
    }""")
    pg.wait_for_timeout(1200)
    arr = painted(pg)
    R["after_focus"] = {"painted": len(arr), "office": [x for x in arr if 'office' in (x["id"] + x["label"]).lower()]}
    pg.screenshot(path=f"{OUT}/d-s4-office-focus.png")
    # slider labels on the session page (own names, not fused)
    R["labels"] = pg.evaluate("""() => {
      const s = document.querySelector('#progSlider');
      const lab = s ? (s.getAttribute('aria-label') || '') : '';
      const near = [...document.querySelectorAll('body *')].filter(e => e.children.length===0 && /session 4|first stage|last stage|stage/i.test(e.textContent||'')).map(e=>e.textContent.trim().slice(0,70)).slice(0,8);
      return {aria: lab, texts: near};
    }""")
    # phone width: rest + middle stage
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    pg2.goto(S4); pg2.wait_for_timeout(4500)
    pg2.screenshot(path=f"{OUT}/p-s4-rest.png")
    if mx is not None:
        mid = mx // 2
        pg2.evaluate(f"window.__graph.setProg({mid})"); pg2.wait_for_timeout(1100)
        arr2 = painted(pg2)
        R["phone_mid"] = {"stage": mid, "painted": len(arr2), "office": [x for x in arr2 if 'office' in (x["id"] + x["label"]).lower()]}
        pg2.screenshot(path=f"{OUT}/p-s4-mid.png")
    b.close()

with open(f"{OUT}/walk-s4.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("s4 walk done")

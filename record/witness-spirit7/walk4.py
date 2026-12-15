import json
from playwright.sync_api import sync_playwright

S4 = "http://127.0.0.1:28310/graph/session-4/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7"
R = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1440,"height":900})
    pg.goto(S4); pg.wait_for_timeout(4500)
    meta = pg.evaluate("""() => {
      const ts = window.__graph.timeState();
      return {roots: ts.roots, office: ts.stamps.map(s=>s.id).filter(i=>/office/i.test(i))};
    }""")
    R["meta"] = meta
    office = meta["office"][0] if meta["office"] else None
    n = len(pg.evaluate("window.__graph.progState().stages"))
    # find holder: at final stage, expand each root in turn
    pg.evaluate(f"window.__graph.setProg({n-1})"); pg.wait_for_timeout(900)
    holder = None
    for a in meta["roots"]:
        pg.evaluate(f"window.__graph.expand('{a}')"); pg.wait_for_timeout(1000)
        vis = pg.evaluate("window.__graph.state().visible")
        if office and office in vis: holder = a
        pg.evaluate(f"window.__graph.collapse && window.__graph.collapse('{a}')"); pg.wait_for_timeout(500)
    R["holder"] = holder
    rows = []
    for i in range(n):
        pg.evaluate(f"window.__graph.setProg({i})"); pg.wait_for_timeout(800)
        if holder:
            pg.evaluate(f"window.__graph.expand('{holder}')"); pg.wait_for_timeout(1000)
        vis = pg.evaluate("window.__graph.state().visible")
        rows.append({"stage": i, "office": (office in vis) if office else None, "visible": len(vis)})
        if holder:
            pg.evaluate(f"window.__graph.collapse && window.__graph.collapse('{holder}')"); pg.wait_for_timeout(400)
    R["s4_progression_expanded"] = rows
    b.close()
with open(f"{OUT}/walk4.json","w") as f: json.dump(R,f,indent=1,default=str)
print("walk4 done", R["holder"], [(r["stage"], r["office"]) for r in rows])

import json, time
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28310/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7"
R = {}

def visible(pg):
    return pg.evaluate("window.__graph.state().visible")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1440,"height":900})
    pg.goto(BASE); pg.wait_for_timeout(4500)

    # node ids of interest
    ids = pg.evaluate("""() => {
      const st = window.__graph.timeState().stamps.map(s=>s.id);
      return {office: st.filter(i=>/office/i.test(i)), churches: st.filter(i=>/church/i.test(i)),
              anchors: window.__graph.timeState().roots};
    }""")
    R["ids"] = ids
    office_id = ids["office"][0] if ids["office"] else None
    church_anchor = [a for a in ids["anchors"] if a != "A-GC"]
    # expand each anchor in turn at station 7 to find which holds the office
    holder = None
    for a in ids["anchors"]:
        pg.evaluate(f"window.__graph.expand('{a}')")
        pg.wait_for_timeout(1100)
        vis = visible(pg)
        if office_id and office_id in vis: holder = a
        pg.evaluate(f"window.__graph.collapse && window.__graph.collapse('{a}')")
        pg.wait_for_timeout(600)
    R["office_holder_anchor"] = holder

    # station-keeping on the time axis, depth engaged (holder expanded)
    rows = []
    for t in range(8):
        pg.evaluate(f"window.__graph.setTime({t})")
        pg.wait_for_timeout(700)
        if holder:
            pg.evaluate(f"window.__graph.expand('{holder}')")
            pg.wait_for_timeout(1100)
        vis = visible(pg)
        rows.append({"t": t, "office": (office_id in vis) if office_id else None, "visible_count": len(vis)})
        if holder:
            pg.evaluate(f"window.__graph.collapse && window.__graph.collapse('{holder}')")
            pg.wait_for_timeout(500)
    R["office_time_stations"] = rows
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(800)

    # ---- composition: grain 1 beat scan ----
    pg.evaluate("window.__graph.setDepth(1)"); pg.wait_for_timeout(500)
    pg.click("#btnPlay"); pg.wait_for_timeout(900)
    n1 = pg.evaluate("window.__graph.playState().beats")
    titles1 = []
    for i in range(n1):
        pg.evaluate(f"window.__graph.playTo({i})")
        pg.wait_for_timeout(350)
        ps = pg.evaluate("window.__graph.playState()")
        titles1.append(ps.get("beat"))
    R["grain1_titles"] = titles1
    # capture: arbitration monument + a late-session beat + final beat
    def find(sub, titles):
        return [i for i,t in enumerate(titles) if t and sub.lower() in t.lower()]
    arb = find("arbitrat", titles1)
    s6 = [i for i,t in enumerate(titles1) if t and ("Session 6" in t or "Studio" in t)]
    caps = {}
    for name, idxs in [("arb", arb[:1]), ("s6", s6[:1]), ("final", [n1-1])]:
        if idxs:
            pg.evaluate(f"window.__graph.playTo({idxs[0]})")
            pg.wait_for_timeout(1600)
            fn = f"d-beat-{name}.png"
            pg.screenshot(path=f"{OUT}/{fn}")
            caps[name] = {"idx": idxs[0], "title": titles1[idxs[0]], "file": fn}
    R["grain1_caps"] = caps
    pg.click("#btnStop"); pg.wait_for_timeout(700)

    # ---- F-A corroboration: grain 3, a multi-crux position filing ----
    pg.evaluate("window.__graph.setDepth(3)"); pg.wait_for_timeout(500)
    pg.click("#btnPlay"); pg.wait_for_timeout(900)
    n3 = pg.evaluate("window.__graph.playState().beats")
    found = None
    for i in range(n3):
        pg.evaluate(f"window.__graph.playTo({i})")
        pg.wait_for_timeout(220)
        ps = pg.evaluate("window.__graph.playState()")
        t = ps.get("beat") or ""
        if "Descending weight" in t or ("position" in t.lower() and "crux" in t.lower()):
            vis = visible(pg)
            found = {"idx": i, "title": t, "visible_positions": [v for v in vis if v.startswith("p")], "visible_count": len(vis)}
            pg.wait_for_timeout(1200)
            pg.screenshot(path=f"{OUT}/d-beat-pos.png")
            break
    R["grain3_position_beat"] = {"beats": n3, "found": found}
    pg.click("#btnStop"); pg.wait_for_timeout(700)
    b.close()

with open(f"{OUT}/walk2.json","w") as f: json.dump(R,f,indent=1,default=str)
print("walk2 done")

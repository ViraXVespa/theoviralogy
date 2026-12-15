import json
from playwright.sync_api import sync_playwright

S4 = "http://127.0.0.1:28310/graph/session-4/"
MAIN = "http://127.0.0.1:28310/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7"
R = {}

with sync_playwright() as p:
    b = p.chromium.launch()
    # ---------- Session 4 progression axis (desktop) ----------
    pg = b.new_page(viewport={"width":1440,"height":900})
    pg.goto(S4); pg.wait_for_timeout(4500)
    ps0 = pg.evaluate("window.__graph.progState ? window.__graph.progState() : 'no-prog'")
    R["s4_prog0"] = ps0
    office_id = pg.evaluate("""() => {
      const st = window.__graph.timeState().stamps.map(s=>s.id);
      const o = st.filter(i=>/office/i.test(i)); return o.length?o[0]:null; }""")
    R["s4_office_id"] = office_id
    nstages = len(ps0["stages"]) if isinstance(ps0, dict) else 0
    rows = []
    for i in range(nstages):
        pg.evaluate(f"window.__graph.setProg({i})")
        pg.wait_for_timeout(1100)
        vis = pg.evaluate("window.__graph.state().visible")
        rows.append({"stage": i, "name": ps0["stages"][i][:40], "office": (office_id in vis) if office_id else None, "visible": len(vis)})
        if i in (0, nstages-1):
            pg.screenshot(path=f"{OUT}/d-s4-stage{i}.png")
    R["s4_progression"] = rows
    # footer labels on the session page (the fused-slider residue)
    foot = pg.evaluate("""() => {
      const els = [...document.querySelectorAll('body *')].filter(e=>e.children.length===0);
      const txt = els.map(e=>e.textContent.trim()).filter(t=>/CANON|Session 4|progression/i.test(t));
      return txt.slice(0,10); }""")
    R["s4_footer_texts"] = foot
    pg.close()

    # ---------- Phone pass (390x844) ----------
    ph = b.new_page(viewport={"width":390,"height":844})
    ph.goto(MAIN); ph.wait_for_timeout(4500)
    ph.screenshot(path=f"{OUT}/p-rest.png")
    R["phone_rest"] = ph.evaluate("""() => {
      const wm = [...document.querySelectorAll('body *')].filter(e=>e.children.length===0 && /THEOVIRALOGY/.test(e.textContent||'')).map(e=>({t:e.textContent.trim().slice(0,30), vis: e.getBoundingClientRect().width>0}));
      return {wordmark: wm, stopHidden: document.querySelector('#btnStop').hidden}; }""")
    # tour at phone width, default depth
    ph.click("#btnPlay"); ph.wait_for_timeout(1500)
    ph.screenshot(path=f"{OUT}/p-tour.png")
    R["phone_tour"] = ph.evaluate("""() => {
      const ps = window.__graph.playState();
      const cap = document.querySelector('#beatCaption, [id*=aption]');
      const story = document.querySelector('#storyCard, [id*=tory]');
      return {beats: ps.beats, beat: ps.beat, cap: cap?cap.textContent.trim().slice(0,50):null,
              story: story?story.textContent.trim().slice(0,50):null, stopHidden: document.querySelector('#btnStop').hidden}; }""")
    ph.click("#btnStop"); ph.wait_for_timeout(600)
    # session 4 at phone width
    ph.goto(S4); ph.wait_for_timeout(4000)
    ph.screenshot(path=f"{OUT}/p-s4.png")
    b.close()

with open(f"{OUT}/walk3.json","w") as f: json.dump(R,f,indent=1,default=str)
print("walk3 done")

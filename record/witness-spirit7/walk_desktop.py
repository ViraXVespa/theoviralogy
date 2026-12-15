import json, time
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28310/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7"
R = {"desktop": {}}

def snap(pg):
    return pg.evaluate("""() => {
      const g = window.__graph;
      const s = g.state ? g.state() : null;
      const fb = g.frameBoxes ? g.frameBoxes() : null;
      return {
        play: g.playState ? g.playState() : null,
        depth: g.depthState ? g.depthState() : null,
        time: g.timeState ? g.timeState() : null,
        stateKeys: s ? Object.keys(s) : null,
        stateSample: s ? JSON.stringify(s).slice(0,800) : null,
        frameBoxesType: fb ? (Array.isArray(fb) ? 'array:'+fb.length : typeof fb + ':' + Object.keys(fb).length) : null,
        frameSample: fb ? JSON.stringify(fb).slice(0,800) : null
      }
    }""")

def painted_ids(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      if (Array.isArray(fb)) return fb.map(b => b.id || b.node || b.key);
      return Object.keys(fb);
    }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1440,"height":900})
    pg.goto(BASE); pg.wait_for_timeout(4500)
    R["desktop"]["initial"] = snap(pg)
    pg.screenshot(path=f"{OUT}/d-rest.png")

    # --- time stations: node sets + Office presence ---
    office_probe = pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => ({id:x.id, label:x.label||x.title||''})).filter(x => JSON.stringify(x).toLowerCase().includes('office') || JSON.stringify(x).toLowerCase().includes('holy'));
    }""")
    R["desktop"]["office_probe"] = office_probe
    stations = []
    for t in range(8):
        pg.evaluate(f"window.__graph.setTime({t})")
        pg.wait_for_timeout(1200)
        ids = painted_ids(pg)
        stations.append({"t": t, "count": len(ids), "office_present": any('office' in str(i).lower() or 'OFFICE' in str(i) for i in ids), "ids_sample": ids[:6]})
    R["desktop"]["time_stations"] = stations
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(1000)

    # --- depth flyout + stops ---
    pg.click("#btnDepth"); pg.wait_for_timeout(900)
    pg.screenshot(path=f"{OUT}/d-flyout.png")
    flyout = pg.evaluate("""() => {
      const f = document.querySelector('#depthFlyout, .flyout, [id*=epth]');
      const texts = [...document.querySelectorAll('body *')].filter(e => e.children.length===0 && /depth|glance|families|web|record/i.test(e.textContent||'')).map(e=>e.textContent.trim()).slice(0,12);
      return {texts};
    }""")
    R["desktop"]["flyout_texts"] = flyout
    stops = []
    for d in range(4):
        pg.evaluate(f"window.__graph.setDepth({d})")
        pg.wait_for_timeout(900)
        st = snap(pg)
        beatmax = pg.evaluate("document.querySelector('#beatSlider') ? document.querySelector('#beatSlider').max : null")
        ids = painted_ids(pg)
        stops.append({"depth": d, "beatSliderMax": beatmax, "painted": len(ids), "depthState": st["depth"]})
    R["desktop"]["depth_stops"] = stops
    pg.evaluate("window.__graph.setDepth(1)"); pg.wait_for_timeout(800)

    # --- delve / rescope ---
    pg.evaluate("window.__graph.expand('A-GC')")
    pg.wait_for_timeout(1500)
    ids = painted_ids(pg)
    R["desktop"]["delve_GC"] = {"painted": len(ids), "ids": ids[:20]}
    pg.screenshot(path=f"{OUT}/d-delve.png")
    pg.evaluate("window.__graph.collapse && window.__graph.collapse('A-GC')")
    pg.wait_for_timeout(1000)

    # --- tours: opening latency per grain + in-tour states ---
    tours = {}
    for grain in [1, 0, 2, 3]:
        pg.evaluate(f"window.__graph.setDepth({grain})")
        pg.wait_for_timeout(600)
        pg.evaluate("window.__graph.setTime(7)")
        pg.wait_for_timeout(400)
        t0 = time.time()
        pg.click("#btnPlay")
        opened_ms = None; open_state = None
        for i in range(120):
            ps = pg.evaluate("window.__graph.playState()")
            txt = pg.evaluate("""() => {
              const cap = document.querySelector('#beatCaption, .beat-caption, [id*=aption]');
              const story = document.querySelector('#storyCard, .story, [id*=tory]');
              return {cap: cap ? cap.textContent.trim().slice(0,60) : null, story: story ? story.textContent.trim().slice(0,60) : null,
                      stopHidden: document.querySelector('#btnStop').hidden,
                      timerow: (() => { const tr = document.querySelector('#timerow'); if(!tr) return 'absent'; const r = tr.getBoundingClientRect(); return {hidden: tr.hidden, display: getComputedStyle(tr).display, w: r.width, h: r.height}; })()};
            }""")
            if ps and (ps.get("index", 0) >= 0) and (txt["cap"] or txt["story"]):
                opened_ms = int((time.time()-t0)*1000); open_state = {"play": ps, "txt": txt}; break
            pg.wait_for_timeout(100)
        tours[f"grain{grain}"] = {"opening_ms": opened_ms, "open_state": open_state}
        if grain == 1:
            pg.wait_for_timeout(600)
            pg.screenshot(path=f"{OUT}/d-tour-open.png")
            # pause: time stays hidden?
            pg.click("#btnPlay"); pg.wait_for_timeout(700)
            paused = pg.evaluate("""() => { const tr = document.querySelector('#timerow'); const r = tr ? tr.getBoundingClientRect() : null;
              return {timerowHiddenProp: tr ? tr.hidden : null, timerowBox: r ? [r.width, r.height] : null, playState: window.__graph.playState()}; }""")
            tours["grain1"]["paused"] = paused
            pg.screenshot(path=f"{OUT}/d-tour-paused.png")
        # stop the tour
        try:
            pg.click("#btnStop", timeout=2000)
        except Exception as e:
            tours[f"grain{grain}"]["stop_err"] = str(e)[:100]
        pg.wait_for_timeout(800)
    R["desktop"]["tours"] = tours
    b.close()

with open(f"{OUT}/walk-desktop.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("desktop walk done")

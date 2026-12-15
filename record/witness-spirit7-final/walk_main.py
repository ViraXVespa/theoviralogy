import json, time, sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28312/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"
WIDTH = sys.argv[1] if len(sys.argv) > 1 else "desktop"
VP = {"width": 1440, "height": 900} if WIDTH == "desktop" else {"width": 390, "height": 844}
R = {"width": WIDTH, "head": "658d241"}

def painted(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => x.id);
    }""")

def boxes(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => ({id:x.id, x:x.x, y:x.y, w:x.w, h:x.h}));
    }""")

def furn(pg):
    return pg.evaluate("""() => {
      const q = s => document.querySelector(s);
      const tr = q('#timerow');
      const r = tr ? tr.getBoundingClientRect() : null;
      return {
        caption: (q('#beatCaption')||{}).textContent ? q('#beatCaption').textContent.trim().slice(0,90) : null,
        story: (q('#storyCard')||{}).textContent ? q('#storyCard').textContent.trim().slice(0,90) : null,
        stopHidden: q('#btnStop') ? q('#btnStop').hidden : null,
        timerow: tr ? {hidden: tr.hidden, display: getComputedStyle(tr).display, w: r.width, h: r.height} : 'absent',
        play: window.__graph.playState ? window.__graph.playState() : null
      };
    }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport=VP)
    pg.goto(BASE); pg.wait_for_timeout(5000)
    R["rest_painted"] = len(painted(pg))
    pg.screenshot(path=f"{OUT}/{WIDTH[0]}-rest.png")

    # furniture inventory: top-row buttons, labels vs icons, stray text by nav
    R["furniture"] = pg.evaluate("""() => {
      const btns = [...document.querySelectorAll('button')].map(b => ({id: b.id, text: (b.textContent||'').trim().slice(0,24), hidden: b.hidden, aria: b.getAttribute('aria-label')}));
      const nav = document.querySelector('#btnNav, [id*=nav i]');
      const bodyText = document.body.innerText.slice(0, 400);
      return {buttons: btns, bodyHead: bodyText};
    }""")

    # time stations: Office presence + painted counts (main graph canon axis)
    stations = []
    for t in range(8):
        pg.evaluate(f"window.__graph.setTime({t})"); pg.wait_for_timeout(1000)
        ids = painted(pg)
        stations.append({"t": t, "painted": len(ids), "office": any('office' in str(i).lower() for i in ids)})
    R["time_stations"] = stations
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(800)

    # mid-drag blink: drag the time slider, sampling Office presence
    drag = pg.evaluate("""() => {
      const s = document.querySelector('#timeSlider, input[type=range]');
      if (!s) return 'no-slider';
      const r = s.getBoundingClientRect();
      return {x: r.x, y: r.y, w: r.width, h: r.height};
    }""")
    if isinstance(drag, dict):
        samples = []
        x0, y, w = drag["x"] + 4, drag["y"] + drag["h"]/2, drag["w"] - 8
        pg.mouse.move(x0, y); pg.mouse.down()
        for i in range(13):
            pg.mouse.move(x0 + w * i / 12, y); pg.wait_for_timeout(110)
            ids = painted(pg)
            samples.append({"step": i, "painted": len(ids), "office": any('office' in str(j).lower() for j in ids)})
        pg.mouse.up(); pg.wait_for_timeout(600)
        R["drag_blink"] = samples
    else:
        R["drag_blink"] = drag
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(800)

    # depth flyout + stops
    try:
        pg.click("#btnDepth", timeout=3000); pg.wait_for_timeout(900)
        pg.screenshot(path=f"{OUT}/{WIDTH[0]}-flyout.png")
        R["flyout"] = pg.evaluate("""() => {
          const els = [...document.querySelectorAll('[title], [data-tip], .tip, [role=tooltip]')].map(e => e.getAttribute('title') || e.getAttribute('data-tip') || e.textContent.trim().slice(0,80)).filter(Boolean).slice(0,10);
          const vis = [...document.querySelectorAll('body *')].filter(e => e.children.length===0 && /glance|families|the web|record/i.test(e.textContent||'')).map(e=>e.textContent.trim().slice(0,60)).slice(0,10);
          return {tips: els, labels: vis};
        }""")
        pg.click("#btnDepth", timeout=3000); pg.wait_for_timeout(500)
    except Exception as e:
        R["flyout_err"] = str(e)[:120]
    stops = []
    for d in range(4):
        pg.evaluate(f"window.__graph.setDepth({d})"); pg.wait_for_timeout(800)
        mx = pg.evaluate("document.querySelector('#beatSlider') ? +document.querySelector('#beatSlider').max : null")
        stops.append({"depth": d, "beatSliderMax": mx, "presented": (mx + 1) if mx is not None else None, "painted": len(painted(pg))})
    R["depth_stops"] = stops

    # tours per grain: opening latency + furnished state; pause check at grain 1
    tours = {}
    for grain in [0, 1, 2, 3]:
        pg.evaluate(f"window.__graph.setDepth({grain})"); pg.wait_for_timeout(500)
        pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(300)
        t0 = time.time(); opened = None; state = None
        pg.click("#btnPlay")
        for i in range(150):
            f = furn(pg)
            ps = f["play"]
            if ps and ps.get("index", -1) >= 0 and (f["caption"] or f["story"]):
                opened = int((time.time() - t0) * 1000); state = f; break
            pg.wait_for_timeout(100)
        tours[f"grain{grain}"] = {"opening_ms": opened, "open_state": state}
        if grain == 1:
            pg.wait_for_timeout(500)
            pg.screenshot(path=f"{OUT}/{WIDTH[0]}-tour-open.png")
            pg.click("#btnPlay"); pg.wait_for_timeout(700)  # pause
            tours["grain1"]["paused"] = furn(pg)
            pg.screenshot(path=f"{OUT}/{WIDTH[0]}-tour-paused.png")
            pg.click("#btnPlay"); pg.wait_for_timeout(400)  # resume
        # mid-tour narration sample at grains 0 and 3
        if grain in (0, 3):
            pg.wait_for_timeout(2600)
            tours[f"grain{grain}"]["mid"] = furn(pg)
        try: pg.click("#btnStop", timeout=2500)
        except Exception as e: tours[f"grain{grain}"]["stop_err"] = str(e)[:80]
        pg.wait_for_timeout(700)
    R["tours"] = tours
    b.close()

with open(f"{OUT}/walk-{WIDTH}.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print(WIDTH, "main walk done")

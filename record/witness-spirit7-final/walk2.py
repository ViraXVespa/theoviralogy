import json, time, sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28312/graph/"
OUT = "/home/hatch/workspace/theoviralogy/witness-spirit7-final"
R = {"head": "658d241"}

def painted_ids(pg):
    return pg.evaluate("""() => {
      const fb = window.__graph.frameBoxes();
      const arr = Array.isArray(fb) ? fb : Object.entries(fb).map(([k,v])=>({id:k,...v}));
      return arr.map(x => x.id);
    }""")

def story_probe(pg):
    # structural only: id + length of long-text leaves while a tour is live
    return pg.evaluate("""() => {
      const leaves = [...document.querySelectorAll('body *')].filter(e => e.children.length===0 && (e.textContent||'').trim().length > 25 && !e.closest('script,style'));
      return leaves.map(e => ({id: e.id || '', len: e.textContent.trim().length})).filter(x => x.id).slice(0, 8);
    }""")

def cap(pg):
    return pg.evaluate("""() => {
      const c = document.querySelector('#beatCaption');
      return c ? c.textContent.trim().slice(0,100) : null;
    }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE); pg.wait_for_timeout(5000)

    # --- Office on the canon axis: focus read per station ---
    axis = []
    for t in range(8):
        pg.evaluate(f"window.__graph.setTime({t})"); pg.wait_for_timeout(900)
        r = pg.evaluate("""() => {
          try { window.__graph.focus('office'); } catch(e) { return {err: String(e).slice(0,60)}; }
          return {ok: true};
        }""")
        pg.wait_for_timeout(900)
        ids = painted_ids(pg)
        card = pg.evaluate("""() => {
          const els = [...document.querySelectorAll('body *')].filter(e => e.children.length===0 && /holy office/i.test(e.textContent||''));
          return els.length > 0;
        }""")
        axis.append({"t": t, "focus": r, "painted_focused": len(ids), "office_named": bool(card), "ids": ids[:8]})
        pg.evaluate("window.__graph.collapse && window.__graph.collapse('office')")
        pg.wait_for_timeout(400)
    R["office_axis"] = axis
    pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(700)

    # --- flyout structure (ids/boxes/booleans only) ---
    pg.click("#btnDepth"); pg.wait_for_timeout(1000)
    R["flyout_struct"] = pg.evaluate("""() => {
      const rel = document.querySelector('#depthRelease');
      const tip = document.querySelector('#depthTipText');
      const relBox = rel ? rel.getBoundingClientRect() : null;
      return {
        release: rel ? {text: rel.textContent.trim(), visible: !!(rel.offsetParent), box: relBox ? [Math.round(relBox.width), Math.round(relBox.height)] : null} : null,
        tip: tip ? {len: tip.textContent.trim().length, hasTimingWords: /\\b(ms|millisecond|seconds? per|dwell|flight)\\b/i.test(tip.textContent), hasLevelWords: /depth|level|detail/i.test(tip.textContent)} : null
      };
    }""")
    pg.screenshot(path=f"{OUT}/d-flyout.png")
    pg.click("#btnDepth"); pg.wait_for_timeout(500)

    # --- openings per grain (playState.idx key) + story presence ---
    tours = {}
    for grain in [0, 1, 2, 3]:
        pg.evaluate(f"window.__graph.setDepth({grain})"); pg.wait_for_timeout(500)
        pg.evaluate("window.__graph.setTime(7)"); pg.wait_for_timeout(300)
        t0 = time.time(); opened = None; ostate = None
        pg.click("#btnPlay")
        for i in range(200):
            ps = pg.evaluate("window.__graph.playState()")
            c = cap(pg)
            if ps and ps.get("idx", -1) >= 0 and c:
                opened = int((time.time() - t0) * 1000)
                ostate = {"play": ps, "caption": c, "story_leaves": story_probe(pg),
                          "stopHidden": pg.evaluate("document.querySelector('#btnStop').hidden"),
                          "timerow": pg.evaluate("""() => { const tr = document.querySelector('#timerow'); if(!tr) return 'absent'; const r = tr.getBoundingClientRect(); return {hidden: tr.hidden, display: getComputedStyle(tr).display, w: r.width, h: r.height}; }""")}
                break
            pg.wait_for_timeout(50)
        tours[f"grain{grain}"] = {"opening_ms": opened, "open_state": ostate}
        if grain == 3:
            pg.wait_for_timeout(400); pg.screenshot(path=f"{OUT}/d-tour-open.png")
        try: pg.click("#btnStop", timeout=2500)
        except Exception as e: tours[f"grain{grain}"]["stop_err"] = str(e)[:80]
        pg.wait_for_timeout(700)
    R["tours"] = tours

    # --- phone: panel primacy + opening at grain 1 ---
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    pg2.goto(BASE); pg2.wait_for_timeout(5000)
    pg2.screenshot(path=f"{OUT}/p-rest.png")
    R["phone_rest"] = pg2.evaluate("""() => {
      const els = [...document.querySelectorAll('body *')];
      const sigil = els.filter(e => e.children.length===0 && (e.textContent||'').trim() === 'Θ');
      return {sigilCount: sigil.length, sigilVisible: sigil.map(e => !!(e.offsetParent))};
    }""")
    pg2.evaluate("window.__graph.setDepth(1)"); pg2.wait_for_timeout(400)
    pg2.evaluate("window.__graph.setTime(7)"); pg2.wait_for_timeout(300)
    t0 = time.time(); pop = None
    pg2.click("#btnPlay")
    for i in range(200):
        ps = pg2.evaluate("window.__graph.playState()")
        c = cap(pg2)
        if ps and ps.get("idx", -1) >= 0 and c:
            pop = {"opening_ms": int((time.time() - t0) * 1000), "play": ps, "caption": c, "story_leaves": story_probe(pg2)}
            break
        pg2.wait_for_timeout(50)
    R["phone_tour"] = pop
    pg2.wait_for_timeout(400)
    pg2.screenshot(path=f"{OUT}/p-tour-open.png")
    # panel vs map geometry during the tour (boxes only)
    R["phone_geometry"] = pg2.evaluate("""() => {
      const grab = sel => { const e = document.querySelector(sel); if(!e) return null; const r = e.getBoundingClientRect(); return [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]; };
      return {story: grab('#storyCard') || grab('[id*=tory]'), canvas: grab('canvas'), svg: grab('svg')};
    }""")
    try: pg2.click("#btnStop", timeout=2500)
    except Exception: pass
    b.close()

with open(f"{OUT}/walk2.json", "w") as f:
    json.dump(R, f, indent=1, default=str)
print("walk2 done")

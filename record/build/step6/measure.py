#!/usr/bin/env python3
"""Step 6 residue measurement driver — before/after captures against the
rendered pages, in the claim's denominations (DOM / FRAME / TIMED).
Usage: measure.py <outdir> [base]
Writes <outdir>/measures.json and screenshots."""
import json, sys, time, os
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8937"
os.makedirs(OUT, exist_ok=True)
R = {}

FRAME_JS = "() => ALL.filter(n => n.ca > .05).map(n => n.id)"

def wait_stable(pg, timeout_ms=9000):
    last, stable = None, 0
    t0 = time.time()
    while (time.time() - t0) * 1000 < timeout_ms:
        cur = frozenset(pg.evaluate(FRAME_JS))
        if cur == last:
            stable += 1
            if stable >= 3:
                return set(cur)
        else:
            stable, last = 0, cur
        pg.wait_for_timeout(300)
    return set(last or [])

with sync_playwright() as pw:
    b = pw.chromium.launch()
    # ---------- DESKTOP MAIN ----------
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(BASE + "/graph/index.html")
    pg.wait_for_timeout(2500)
    frame = wait_stable(pg)
    R["rest"] = pg.evaluate("""() => {
      const tb = document.getElementById('timebar');
      const lg = document.querySelector('.legend');
      const ht = document.getElementById('hint');
      const mk = document.querySelector('.mark');
      const sig = document.querySelector('.mark b');
      const cov = document.getElementById('btnCov');
      const cs = getComputedStyle(document.documentElement);
      return {
        timebarH: tb.offsetHeight,
        timehVar: cs.getPropertyValue('--timeh').trim(),
        legendVisible: !!lg && getComputedStyle(lg).display !== 'none',
        legendH: lg ? lg.getBoundingClientRect().height : null,
        snLegendItems: document.querySelectorAll('#snLegend span').length,
        hintText: ht ? ht.textContent : null,
        markText: mk.textContent,
        sigilBox: sig ? {x: sig.getBoundingClientRect().x, y: sig.getBoundingClientRect().y, w: sig.getBoundingClientRect().width, h: sig.getBoundingClientRect().height} : null,
        covBox: {x: cov.getBoundingClientRect().x, w: cov.getBoundingClientRect().width},
        timeEnds: [...document.querySelectorAll('#timerow .timeEnd')].map(e => e.textContent),
        timeReadout: document.getElementById('timeReadout').textContent
      };}""")
    pg.screenshot(path=os.path.join(OUT, "desktop-rest.png"))
    pg.screenshot(path=os.path.join(OUT, "desktop-header.png"), clip={"x": 0, "y": 0, "width": 460, "height": 90})

    # ---------- ITEM 9: stations ----------
    stations = []
    for i in range(8):
        pg.evaluate("""(i) => { const s = document.getElementById('timeSlider');
          s.value = i; s.dispatchEvent(new Event('input', {bubbles: true})); }""", i)
        fr = wait_stable(pg)
        stations.append({"station": i, "office": "office" in fr,
                         "A-OFF": "A-OFF" in fr, "frameSize": len(fr)})
    R["stations"] = stations
    R["officeStations"] = sum(1 for s in stations if s["office"])
    pg.evaluate("""() => { const s = document.getElementById('timeSlider');
      s.value = 7; s.dispatchEvent(new Event('input', {bubbles: true})); }""")
    wait_stable(pg)

    # ---------- ITEMS 3+4: depth flyout ----------
    pg.click("#btnDepth")
    pg.wait_for_timeout(700)
    R["flyout"] = pg.evaluate("""() => ({
      readout: document.querySelector('#depthReadout b') ? document.querySelector('#depthReadout b').textContent : null,
      tipText: document.getElementById('depthTipText').textContent,
      tipBeats: document.getElementById('depthTipBeats') ? document.getElementById('depthTipBeats').textContent : null,
      releaseText: document.getElementById('depthRelease').textContent,
      releaseBox: (() => { const r = document.getElementById('depthRelease').getBoundingClientRect(); return {w: r.width, h: r.height}; })(),
      flyH: document.getElementById('depthFly').getBoundingClientRect().height
    })""")
    # all four stops' tips
    tips = {}
    for stop in range(4):
        pg.evaluate(f"__graph.setDepth({stop})")
        pg.wait_for_timeout(300)
        tips[stop] = pg.evaluate("() => document.getElementById('depthTipText').textContent + ' || ' + (document.getElementById('depthTipBeats') ? document.getElementById('depthTipBeats').textContent : '<absent>')")
    R["flyout"]["tips"] = tips
    pg.evaluate("__graph.setDepth(1)")
    pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(OUT, "desktop-flyout.png"))
    pg.click("#btnDepth")  # close flyout
    pg.wait_for_timeout(400)

    # ---------- ITEM 2: node name places ----------
    pos = pg.evaluate("""() => { const n = ALL.find(x => x.id === 's-letter');
      return n ? {x: n.cx, y: n.cy, ca: n.ca, title: n.title, label: n.label} : null; }""")
    R["nodePos"] = pos
    if pos:
        pg.mouse.click(pos["x"], pos["y"])
        pg.wait_for_timeout(1200)
    R["nodeTap"] = pg.evaluate("""() => {
      const h2 = document.querySelector('#detailBody h2');
      const crumbs = document.getElementById('crumbs');
      return {
        detailHidden: document.getElementById('detail').hidden,
        h2: h2 ? h2.textContent : null,
        kicker: document.querySelector('#detailBody .kicker') ? document.querySelector('#detailBody .kicker').textContent : null,
        crumbsHidden: crumbs.hidden,
        crumbsText: crumbs.hidden ? null : crumbs.textContent
      };}""")
    pg.screenshot(path=os.path.join(OUT, "desktop-nodetap.png"))
    pg.evaluate("() => { const c = document.getElementById('closeBtn'); if (c) c.click(); }")
    pg.wait_for_timeout(500)

    # ---------- ITEM 1: beat caption duplication ----------
    pg.click("#btnPlay")
    seen, order = {}, []
    t0 = time.time()
    while time.time() - t0 < 55 and len(order) < 14:
        cap = pg.evaluate("""() => { const b = document.querySelector('#beatCaption b');
          const s = document.querySelector('#beatCaption span');
          const ps = __graph.playState();
          return {b: b ? b.textContent : '', s: s ? s.textContent : '', idx: ps.idx, kind: ps.kind}; }""")
        key = (cap["b"], cap["s"])
        if cap["b"] and key not in seen:
            seen[key] = cap
            order.append(cap)
        pg.wait_for_timeout(200)
    pg.evaluate("() => { const st = document.getElementById('btnStop'); if (st && !st.hidden) st.click(); }")
    dups = []
    for c in order:
        head = c["b"]
        line = c["s"]
        prefix = head.split(" — ", 1)[0]
        rest = head[len(prefix) + 3:] if " — " in head else head
        if line and (line in rest or rest in line or line.split(" — ")[0] in rest):
            dups.append(c)
    R["beats"] = {"sampled": order, "duplications": dups}
    pg.screenshot(path=os.path.join(OUT, "desktop-afterstop.png"))

    # ---------- ITEM 7: strip heights, playing state was above; rest again ----------
    pg.wait_for_timeout(600)
    R["stripRest"] = pg.evaluate("""() => ({ timebarH: document.getElementById('timebar').offsetHeight,
      timehVar: getComputedStyle(document.documentElement).getPropertyValue('--timeh').trim() })""")
    pg.close()

    # ---------- SESSION 6 PAGE ----------
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(BASE + "/graph/session-6/index.html")
    pg.wait_for_timeout(2500)
    wait_stable(pg)
    R["session6"] = pg.evaluate("""() => ({
      mark: document.querySelector('.mark').textContent,
      sliderAria: document.getElementById('timeSlider').getAttribute('aria-label'),
      sliderMin: document.getElementById('timeSlider').min, sliderMax: document.getElementById('timeSlider').max,
      sliderVal: document.getElementById('timeSlider').value,
      timeEnds: [...document.querySelectorAll('#timerow .timeEnd')].map(e => e.textContent),
      readout: document.getElementById('timeReadout').textContent,
      timebarH: document.getElementById('timebar').offsetHeight
    })""")
    pg.screenshot(path=os.path.join(OUT, "session6-rest.png"))
    pg.screenshot(path=os.path.join(OUT, "session6-strip.png"), clip={"x": 0, "y": 640, "width": 1280, "height": 160})
    pg.close()

    # ---------- PHONE MAIN ----------
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(BASE + "/graph/index.html")
    pg.wait_for_timeout(2500)
    wait_stable(pg)
    R["phone"] = pg.evaluate("""() => {
      const sig = document.querySelector('.mark b');
      const mn = document.querySelector('.mark .mname');
      const ms = document.querySelector('.mark .marksub');
      const cov = document.getElementById('btnCov');
      const r = e => { const b = e.getBoundingClientRect(); return {x: b.x, y: b.y, w: b.width, h: b.height, display: getComputedStyle(e).display}; };
      return { sigil: r(sig), mname: r(mn), marksub: r(ms), cov: r(cov),
        timebarH: document.getElementById('timebar').offsetHeight,
        timehVar: getComputedStyle(document.documentElement).getPropertyValue('--timeh').trim(),
        legendDisplay: document.querySelector('.legend') ? getComputedStyle(document.querySelector('.legend')).display : '<absent>' };
    }""")
    pg.screenshot(path=os.path.join(OUT, "phone-rest.png"))
    pg.screenshot(path=os.path.join(OUT, "phone-header.png"), clip={"x": 0, "y": 0, "width": 390, "height": 110})
    pg.close()
    b.close()

with open(os.path.join(OUT, "measures.json"), "w") as f:
    json.dump(R, f, indent=1, ensure_ascii=False)
print(json.dumps({k: (v if not isinstance(v, (list, dict)) else "...") for k, v in R.items()}, indent=1))
print("officeStations:", R.get("officeStations"), "/ 8")
print("beats sampled:", len(R["beats"]["sampled"]), "duplications:", len(R["beats"]["duplications"]))

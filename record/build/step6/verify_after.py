#!/usr/bin/env python3
"""After-state functional verification: page errors on all seven pages,
the legend in its new place (sidenav open), the release button's function,
and a live-tour stage-beat capture for item 1."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8937"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "after")

with sync_playwright() as pw:
    b = pw.chromium.launch()
    errors = []
    pages = ["/graph/index.html"] + [f"/graph/session-{i}/index.html" for i in range(1, 7)]
    for path in pages:
        pg = b.new_page(viewport={"width": 1280, "height": 800})
        errs = []
        pg.on("pageerror", lambda e, errs=errs: errs.append(str(e)))
        pg.on("console", lambda m, errs=errs: errs.append(m.text) if m.type == "error" else None)
        pg.goto(BASE + path)
        pg.wait_for_timeout(2200)
        errors.append((path, errs))
        pg.close()
    for path, errs in errors:
        print(path, "errors:", errs if errs else "none")

    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(BASE + "/graph/index.html")
    pg.wait_for_timeout(2500)
    # sidenav open — the legend's place
    pg.click("#btnCov")
    pg.wait_for_timeout(600)
    print("sidenav legend:", pg.evaluate("""() => [...document.querySelectorAll('#snLegend span')].map(s => s.textContent)"""))
    pg.screenshot(path=os.path.join(OUT, "desktop-sidenav.png"))
    pg.click("#snClose")
    pg.wait_for_timeout(300)
    # release function: engage depth, open flyout, click Release
    pg.click("#btnDepth")
    pg.wait_for_timeout(500)
    print("before release:", pg.evaluate("__graph.depthState()"))
    pg.click("#depthRelease")
    pg.wait_for_timeout(500)
    print("after release:", pg.evaluate("__graph.depthState()"),
          "flyout hidden:", pg.evaluate("() => document.getElementById('depthFly').hidden"))
    pg.screenshot(path=os.path.join(OUT, "desktop-after-release.png"))
    # live tour: a stage beat's caption + story (item 1 capture)
    pg.click("#btnPlay")
    pg.wait_for_timeout(9500)
    cap = pg.evaluate("""() => ({ b: (document.querySelector('#beatCaption b')||{}).textContent || '',
      s: (document.querySelector('#beatCaption span')||{}).textContent || '',
      story: document.getElementById('storyText').textContent,
      storyHidden: document.getElementById('storycard').hidden })""")
    print("tour caption:", cap)
    pg.screenshot(path=os.path.join(OUT, "desktop-tour-stagebeat.png"))
    pg.evaluate("() => { const st = document.getElementById('btnStop'); if (st && !st.hidden) st.click(); }")
    pg.close()
    b.close()

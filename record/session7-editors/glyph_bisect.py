from playwright.sync_api import sync_playwright
OUT = "/home/hatch/workspace/theoviralogy/session7-editors/bisect"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1600, "height": 1000})
    pg.goto("http://127.0.0.1:28317/graph/", wait_until="networkidle")
    pg.wait_for_timeout(2500)
    # locate the nav button box to anchor the crop
    box = pg.evaluate("""() => {
      const btns = [...document.querySelectorAll('button')];
      const nav = btns.find(x => (x.getAttribute('aria-label')||'').toLowerCase().includes('navigation'));
      const r = nav.getBoundingClientRect();
      return {x: r.x, y: r.y, w: r.width, h: r.height, label: nav.getAttribute('aria-label')};
    }""")
    print("nav:", box)
    x0 = max(0, int(box['x'] + box['w'] - 4)); y0 = max(0, int(box['y'] - 6))
    clip = {"x": x0, "y": y0, "width": 150, "height": int(box['h']) + 12}
    print("clip:", clip)
    pg.screenshot(path=f"{OUT}/rest-full.png")
    pg.screenshot(path=f"{OUT}/s0-rest.png", clip=clip)
    # canon slider stations
    for i in range(8):
        pg.evaluate(f"""() => {{
          const s = [...document.querySelectorAll('input[type=range]')].find(x => (x.getAttribute('aria-label')||'').startsWith('Canon time'));
          s.focus(); s.value = '{i}';
          s.dispatchEvent(new Event('input', {{bubbles:true}})); s.dispatchEvent(new Event('change', {{bubbles:true}}));
        }}""")
        pg.wait_for_timeout(450)
        pg.screenshot(path=f"{OUT}/s-canon{i}.png", clip=clip)
    # back to full time, then play states
    pg.evaluate("""() => {
      const s = [...document.querySelectorAll('input[type=range]')].find(x => (x.getAttribute('aria-label')||'').startsWith('Canon time'));
      s.focus(); s.value = '7'; s.dispatchEvent(new Event('input', {bubbles:true})); s.dispatchEvent(new Event('change', {bubbles:true}));
    }""")
    pg.wait_for_timeout(400)
    pg.click("#btnPlay"); pg.wait_for_timeout(3000)
    pg.screenshot(path=f"{OUT}/s-play-open.png", clip=clip)
    pg.wait_for_timeout(12000)
    pg.screenshot(path=f"{OUT}/s-play-settled.png", clip=clip)
    pg.evaluate("() => { const b=document.querySelector('#btnPlay'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=f"{OUT}/s-paused.png", clip=clip)
    b.close()
print("DONE")

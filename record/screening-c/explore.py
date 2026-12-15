import asyncio, json
from playwright.async_api import async_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"
OUT = "/home/hatch/workspace/theoviralogy/screening-c"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, proxy={"server": "http://127.0.0.1:18080"}, args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width":1600,"height":1000}, ignore_https_errors=True)
        pg = await ctx.new_page()
        await pg.goto(URL, wait_until="networkidle")
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f"{OUT}/frames/explore_initial.png")
        els = await pg.evaluate("""() => {
          const out = [];
          const all = document.querySelectorAll('button, input, [role=button], [role=slider], a, select, [class*=btn], [id*=btn]');
          for (const e of all) {
            const r = e.getBoundingClientRect();
            out.push({
              tag: e.tagName, id: e.id || '', cls: String(e.className).slice(0,70),
              type: e.getAttribute('type') || '', role: e.getAttribute('role') || '',
              aria: e.getAttribute('aria-label') || '', title: e.getAttribute('title') || '',
              text: (e.innerText || e.value || '').slice(0,50).replace(/\\n/g,' '),
              x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
              hidden: r.width === 0 && r.height === 0, checked: e.checked,
              min: e.getAttribute('min'), max: e.getAttribute('max'), val: e.getAttribute('value')
            });
          }
          return out;
        }""")
        print(json.dumps(els, indent=1, ensure_ascii=False))
        txt = await pg.evaluate("() => document.body.innerText.slice(0, 2500)")
        print("=== BODY TEXT ===")
        print(txt)
        await b.close()

asyncio.run(main())

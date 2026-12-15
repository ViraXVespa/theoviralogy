import asyncio, json, os, base64
from urllib.parse import urlparse, unquote
from playwright.async_api import async_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(proxy={"server": "http://127.0.0.1:18080"}, args=["--no-sandbox"])
        ctx = await browser.new_context(ignore_https_errors=True, viewport={"width":1600,"height":1000})
        page = await ctx.new_page()
        await page.goto(URL, wait_until="networkidle")
        await page.wait_for_timeout(3000)
        await page.screenshot(path="/home/hatch/workspace/theoviralogy/screening-b/explore_initial.png")
        els = await page.evaluate("""() => {
          const out = [];
          const all = document.querySelectorAll('button, input, select, a, [role=button], [role=slider], label, [data-depth], [class*=depth], [class*=play], [class*=story], [id*=story], [id*=depth], [id*=play]');
          const seen = new Set();
          all.forEach(e => {
            if (seen.has(e)) return; seen.add(e);
            const r = e.getBoundingClientRect();
            const style = getComputedStyle(e);
            out.push({
              tag: e.tagName, type: e.getAttribute('type'), id: e.id,
              cls: (e.className && e.className.toString().slice(0,90)) || '',
              text: (e.innerText || e.value || e.getAttribute('aria-label') || '').slice(0,140).replace(/\\n/g,' | '),
              title: e.getAttribute('title'), aria: e.getAttribute('aria-label'),
              visible: r.width > 0 && r.height > 0 && style.visibility !== 'hidden' && style.display !== 'none',
              x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
              min: e.getAttribute('min'), max: e.getAttribute('max'), val: e.getAttribute('value')
            });
          });
          return out;
        }""")
        for e in els:
            print(json.dumps(e, ensure_ascii=False))
        print("=== BODY TEXT (first 2500) ===")
        print(await page.evaluate("() => document.body.innerText.slice(0, 2500)"))
        await browser.close()

asyncio.run(main())

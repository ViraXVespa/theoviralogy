import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--use-gl=swiftshader"])
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        await page.goto("http://127.0.0.1:8907/graph/", wait_until="load")
        await page.wait_for_timeout(2500)
        info = await page.evaluate("""() => {
          const all = [...document.querySelectorAll('[id]')];
          return all.map(e => ({id: e.id, tag: e.tagName, cls: (e.className||'').toString().slice(0,50),
            vis: !!(e.offsetWidth || e.offsetHeight),
            text: (e.textContent||'').trim().slice(0,80)})).filter(x => x.id);
        }""")
        for x in info: print(json.dumps(x))
        # canvas / svg count
        print("CANVASES:", await page.evaluate("() => [...document.querySelectorAll('canvas')].map(c => [c.id, c.width, c.height])"))
        print("SVGS:", await page.evaluate("() => document.querySelectorAll('svg').length"))
        await browser.close()

asyncio.run(main())

import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--use-gl=swiftshader"])
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        await page.goto("http://127.0.0.1:8907/graph/", wait_until="load")
        await page.wait_for_timeout(3000)
        info = await page.evaluate("""() => {
          const els = [...document.querySelectorAll('button, input, select, [role=button], [class*=btn], [id*=play], [id*=depth], [id*=Play], [id*=Depth]')];
          return els.slice(0, 80).map(e => ({
            tag: e.tagName, id: e.id, cls: (e.className||'').toString().slice(0,80),
            type: e.getAttribute('type'), text: (e.textContent||'').trim().slice(0,60),
            title: e.getAttribute('title'), aria: e.getAttribute('aria-label'),
            min: e.getAttribute('min'), max: e.getAttribute('max'), val: e.value
          }));
        }""")
        print(json.dumps(info, indent=1))
        print("TITLE:", await page.title())
        body = await page.evaluate("() => document.body.innerText.slice(0, 1500)")
        print("BODYTEXT:", body)
        await browser.close()

asyncio.run(main())

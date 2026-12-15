import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, proxy={"server": "http://127.0.0.1:18080"}, args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":1600,"height":1000})
        await pg.goto("https://viraxvespa.github.io/theoviralogy/graph/", timeout=30000)
        print("OK title:", await pg.title())
        await pg.wait_for_timeout(1500)
        print("body text head:", (await pg.evaluate("() => document.body.innerText.slice(0,200)")).replace("\n"," | "))
        await b.close()
asyncio.run(main())

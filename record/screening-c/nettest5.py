import asyncio, os
from urllib.parse import urlparse
from playwright.async_api import async_playwright

raw = os.environ.get("https_proxy")
u = urlparse(raw)
proxy = {"server": f"http://{u.hostname}:{u.port}", "username": u.username, "password": u.password}

async def main():
    async with async_playwright() as p:
        for name, args in [("no-sandbox", ["--no-sandbox"]),
                           ("no-sandbox+single", ["--no-sandbox", "--single-process"]),
                           ("no-sandbox+disable-ns-sandbox", ["--no-sandbox", "--disable-setuid-sandbox", "--in-process-gpu"])]:
            try:
                b = await p.chromium.launch(headless=True, proxy=proxy, args=args)
                pg = await b.new_page()
                await pg.goto("https://example.com/", timeout=20000)
                print(name, "OK title:", await pg.title())
                await b.close()
            except Exception as e:
                print(name, "FAIL:", str(e).split("\n")[0][:130])
asyncio.run(main())

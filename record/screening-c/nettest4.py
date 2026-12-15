import asyncio, os
from urllib.parse import urlparse
from playwright.async_api import async_playwright

raw = os.environ.get("https_proxy")
u = urlparse(raw)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True,
            proxy={"server": f"http://{u.hostname}:{u.port}", "username": u.username, "password": u.password},
            args=["--log-net-log=/tmp/netlog.json", "--net-log-capture-mode=IncludeSensitive"])
        pg = await b.new_page()
        try:
            await pg.goto("https://example.com/", timeout=20000)
            print("OK", await pg.title())
        except Exception as e:
            print("FAIL", str(e).split("\n")[0][:120])
        await b.close()
asyncio.run(main())

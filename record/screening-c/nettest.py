import asyncio, os
from urllib.parse import urlparse
from playwright.async_api import async_playwright

def proxy_cfg():
    raw = os.environ.get("https_proxy")
    u = urlparse(raw)
    cfg = {"server": f"{u.scheme}://{u.hostname}:{u.port}"}
    if u.username: cfg["username"] = u.username
    if u.password: cfg["password"] = u.password
    return cfg

async def main():
    async with async_playwright() as p:
        for name, kw in [("explicit-proxy", dict(proxy=proxy_cfg())),
                         ("env-only", dict()),
                         ("chromium-args", dict(args=["--proxy-server=" + os.environ["https_proxy"]]))]:
            try:
                b = await p.chromium.launch(headless=True, **kw)
                pg = await b.new_page()
                await pg.goto("https://example.com/", timeout=20000)
                print(name, "OK title:", await pg.title())
                await b.close()
            except Exception as e:
                print(name, "FAIL:", str(e)[:200])
asyncio.run(main())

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
        for engine_name in ["firefox", "webkit"]:
            engine = getattr(p, engine_name)
            for name, kw in [("explicit-proxy", dict(proxy=proxy_cfg())), ("env-only", dict())]:
                try:
                    b = await engine.launch(headless=True, **kw)
                    pg = await b.new_page()
                    await pg.goto("https://example.com/", timeout=25000)
                    print(engine_name, name, "OK title:", await pg.title())
                    await b.close()
                except Exception as e:
                    print(engine_name, name, "FAIL:", str(e).split("\n")[0][:160])
asyncio.run(main())

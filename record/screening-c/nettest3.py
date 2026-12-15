import asyncio, os
from urllib.parse import urlparse
from playwright.async_api import async_playwright

raw = os.environ.get("https_proxy")
u = urlparse(raw)
print("parsed host:", u.hostname, "port:", u.port, "user:", u.username, "pw len:", len(u.password or ""))

async def main():
    async with async_playwright() as p:
        for name, server in [("ipv6-literal", "http://[fd8b:4f84:7d32:99::1]:3128"),
                             ("hostname", f"http://{u.hostname}:{u.port}")]:
            try:
                b = await p.chromium.launch(headless=True, proxy={"server": server, "username": u.username, "password": u.password})
                pg = await b.new_page()
                await pg.goto("https://example.com/", timeout=25000)
                print(name, "OK title:", await pg.title())
                await b.close()
            except Exception as e:
                print(name, "FAIL:", str(e).split("\n")[0][:160])
asyncio.run(main())

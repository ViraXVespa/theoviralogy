import asyncio, json
from playwright.async_api import async_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, proxy={"server": "http://127.0.0.1:18080"}, args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width":1600,"height":1000}, ignore_https_errors=True)
        pg = await ctx.new_page()
        await pg.goto(URL, wait_until="networkidle")
        await pg.wait_for_timeout(1500)
        ids = await pg.evaluate("""() => {
          const out = [];
          for (const e of document.querySelectorAll('[id]')) {
            const r = e.getBoundingClientRect();
            out.push({id: e.id, tag: e.tagName, cls: String(e.className).slice(0,40),
                      vis: r.width>0 && r.height>0, text: (e.innerText||'').slice(0,80).replace(/\\n/g,' ')});
          }
          return out;
        }""")
        for e in ids:
            print(f"{e['id']:22s} {e['tag']:8s} vis={e['vis']} cls={e['cls']:42s} text={e['text']!r}")
        await b.close()

asyncio.run(main())

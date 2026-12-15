import asyncio, json, time
from playwright.async_api import async_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"
OUT = "/home/hatch/workspace/theoviralogy/screening-c"

READ = """() => {
  const vis = el => { if (!el) return false; const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.display !== 'none' && cs.visibility !== 'hidden'; };
  const tx = id => { const e = document.getElementById(id); return e ? (e.innerText || '').trim() : ''; };
  return { storyVisible: vis(document.getElementById('storycard')),
           story: tx('storyText'), kicker: tx('storyKicker'),
           beatCaption: tx('beatCaption'),
           depthVal: (document.getElementById('depthSlider') || {}).value,
           stopVisible: vis(document.getElementById('btnStop')) };
}"""

async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, proxy={"server": "http://127.0.0.1:18080"}, args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1600, "height": 1000}, ignore_https_errors=True)
        pg = await ctx.new_page()
        await pg.goto(URL, wait_until="networkidle")
        await pg.wait_for_timeout(2500)
        st = await pg.evaluate(READ)
        res["depth_at_load"] = st["depthVal"]
        print("depth at load (default):", st["depthVal"], flush=True)
        t0 = time.monotonic()
        await pg.click("#btnPlay")
        first_vis = None
        first_text = None
        full_at = None
        last_text = None
        stable = 0
        timeline = []
        while time.monotonic() - t0 < 30:
            el = time.monotonic() - t0
            st = await pg.evaluate(READ)
            if st["storyVisible"] and first_vis is None:
                first_vis = el
            if st["story"] and first_text is None:
                first_text = el
            if st["story"]:
                if st["story"] == last_text:
                    stable += 1
                    if stable >= 3 and full_at is None:
                        full_at = el
                        timeline.append({"t": round(el, 3), "note": "text stable x3 polls", "story": st["story"]})
                        break
                else:
                    stable = 0
                    timeline.append({"t": round(el, 3), "story": st["story"], "kicker": st["kicker"], "cap": st["beatCaption"]})
                    last_text = st["story"]
            await pg.wait_for_timeout(50)
        res.update({"first_card_visible_s": None if first_vis is None else round(first_vis, 3),
                    "first_text_s": None if first_text is None else round(first_text, 3),
                    "fully_present_s": None if full_at is None else round(full_at, 3),
                    "timeline": timeline})
        print(json.dumps(res, indent=1, ensure_ascii=False), flush=True)
        await pg.screenshot(path=f"{OUT}/frames/d1_opening.png")
        # let it run a little and grab one more frame for the record
        await pg.wait_for_timeout(4000)
        await pg.screenshot(path=f"{OUT}/frames/d1_opening_plus4s.png")
        with open(f"{OUT}/opening_depth1.json", "w") as f:
            json.dump(res, f, indent=1, ensure_ascii=False)
        await b.close()

asyncio.run(main())

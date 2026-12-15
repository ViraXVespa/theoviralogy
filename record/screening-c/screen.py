import asyncio, json, time, sys
from playwright.async_api import async_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"
OUT = "/home/hatch/workspace/theoviralogy/screening-c"
PROXY = {"server": "http://127.0.0.1:18080"}

READ_STATE = """() => {
  const vis = el => { if (!el) return false; const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.display !== 'none' && cs.visibility !== 'hidden'; };
  const tx = id => { const e = document.getElementById(id); return e ? (e.innerText || '').trim() : ''; };
  const sc = document.getElementById('storycard');
  return {
    storyVisible: vis(sc),
    kicker: tx('storyKicker'), story: tx('storyText'), attr: tx('storyAttr'),
    beatCaption: tx('beatCaption'),
    beatVal: (document.getElementById('beatSlider') || {}).value,
    beatMax: (document.getElementById('beatSlider') || {}).max,
    stopVisible: vis(document.getElementById('btnStop')),
    playVisible: vis(document.getElementById('btnPlay')),
    depthVal: (document.getElementById('depthSlider') || {}).value,
    depthReadout: tx('depthReadout'),
    timeReadout: tx('timeReadout')
  };
}"""

async def set_depth_3(pg):
    await pg.click("#btnDepth")
    await pg.wait_for_timeout(700)
    await pg.screenshot(path=f"{OUT}/frames/depth_flyout.png")
    box = await pg.evaluate("""() => { const e = document.getElementById('depthSlider');
      const r = e.getBoundingClientRect(); return {x: r.x, y: r.y, w: r.width, h: r.height}; }""")
    print("slider box:", box, flush=True)
    # click near the max end of the track
    await pg.mouse.click(box["x"] + box["w"] * 0.99, box["y"] + box["h"] / 2)
    await pg.wait_for_timeout(400)
    st = await pg.evaluate(READ_STATE)
    print("after click depth:", st["depthVal"], "|", st["depthReadout"], flush=True)
    if st["depthVal"] != "3":
        # keyboard fallback: focus and arrow right
        await pg.focus("#depthSlider")
        for _ in range(4):
            await pg.keyboard.press("ArrowRight")
            await pg.wait_for_timeout(150)
        st = await pg.evaluate(READ_STATE)
        print("after keys depth:", st["depthVal"], "|", st["depthReadout"], flush=True)
    await pg.screenshot(path=f"{OUT}/frames/depth3_set.png")
    return st

async def main():
    log = {"events": [], "samples": []}
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, proxy=PROXY, args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1600, "height": 1000}, ignore_https_errors=True)
        pg = await ctx.new_page()
        await pg.goto(URL, wait_until="networkidle")
        await pg.wait_for_timeout(2500)
        st0 = await pg.evaluate(READ_STATE)
        print("initial depth:", st0["depthVal"], "| beatMax:", st0["beatMax"], flush=True)
        await set_depth_3(pg)
        st = await pg.evaluate(READ_STATE)
        log["depth3_readout"] = st["depthReadout"]
        log["beat_max_at_depth3"] = st["beatMax"]
        print("starting tour at depth:", st["depthVal"], st["depthReadout"], "beatMax:", st["beatMax"], flush=True)

        t0 = time.monotonic()
        await pg.click("#btnPlay")
        last_key = None
        last_shot = -10.0
        burst_done = False
        end_time = None
        last_change = time.monotonic()
        while True:
            el = time.monotonic() - t0
            if el > 570:  # 9.5 min hard cap
                log["cap_hit"] = True
                break
            st = await pg.evaluate(READ_STATE)
            key = (st["story"], st["kicker"], st["beatCaption"])
            if key != last_key and (st["story"] or st["kicker"]):
                log["events"].append({"t": round(el, 2), "kicker": st["kicker"],
                                      "story": st["story"], "attr": st["attr"],
                                      "beatCaption": st["beatCaption"], "beatVal": st["beatVal"]})
                last_key = key
                last_change = time.monotonic()
            if el - last_shot >= 2.0:
                last_shot = el
                fn = f"{OUT}/frames/d3_{int(el):04d}s.png"
                try:
                    await pg.screenshot(path=fn)
                except Exception:
                    pass
                log["samples"].append({"t": round(el, 2), "beatVal": st["beatVal"],
                                        "storyVisible": st["storyVisible"], "stopVisible": st["stopVisible"]})
            # motion burst mid-tour: around elapsed 150s
            if not burst_done and el >= 150:
                burst_done = True
                log["burst_at"] = round(el, 2)
                for i in range(12):
                    await pg.screenshot(path=f"{OUT}/frames/burst_{i:02d}.png")
                    await pg.wait_for_timeout(300)
            # end detection: stop button gone AND play visible AND story hidden, after at least 30s
            if el > 30 and not st["stopVisible"] and st["playVisible"] and not st["storyVisible"]:
                end_time = el
                break
            await pg.wait_for_timeout(100)
        log["tour_end_elapsed"] = round(end_time, 2) if end_time else None
        log["total_events"] = len(log["events"])
        await pg.screenshot(path=f"{OUT}/frames/d3_end.png")
        print("tour ended at:", log["tour_end_elapsed"], "events:", len(log["events"]), flush=True)
        with open(f"{OUT}/tour_depth3.json", "w") as f:
            json.dump(log, f, indent=1, ensure_ascii=False)
        await b.close()

asyncio.run(main())

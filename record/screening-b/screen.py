import asyncio, json, time, os, hashlib
from playwright.async_api import async_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"
OUT = "/home/hatch/workspace/theoviralogy/screening-b"
FRAMES = os.path.join(OUT, "frames")
os.makedirs(FRAMES, exist_ok=True)
LOG = os.path.join(OUT, "run_log.json")

def log(ev):
    ev["wall"] = time.strftime("%H:%M:%S")
    with open(LOG, "a") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    print(json.dumps(ev, ensure_ascii=False), flush=True)

STATE_JS = """() => {
  const vis = el => { if (!el) return false; const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden'; };
  const tx = id => { const e = document.getElementById(id); return e ? (e.innerText || '').trim() : null; };
  return {
    storyVisible: vis(document.getElementById('storycard')),
    kicker: tx('storyKicker'), text: tx('storyText'), attr: tx('storyAttr'),
    beat: (() => { const e = document.getElementById('beatSlider'); return e ? +e.value : null; })(),
    beatMax: (() => { const e = document.getElementById('beatSlider'); return e ? +e.max : null; })(),
    time: (() => { const e = document.getElementById('timeSlider'); return e ? +e.value : null; })(),
    depth: (() => { const e = document.getElementById('depthSlider'); return e ? +e.value : null; })(),
    depthReadout: tx('depthReadout'),
    stopVisible: vis(document.getElementById('btnStop')),
    playVisible: vis(document.getElementById('btnPlay')),
  };
}"""

async def main():
    if os.path.exists(LOG): os.remove(LOG)
    async with async_playwright() as p:
        browser = await p.chromium.launch(proxy={"server": "http://127.0.0.1:18080"}, args=["--no-sandbox"])
        ctx = await browser.new_context(ignore_https_errors=True, viewport={"width":1600,"height":1000})
        page = await ctx.new_page()
        await page.goto(URL, wait_until="networkidle")
        await page.wait_for_timeout(2500)
        log({"ev": "loaded", "state": await page.evaluate(STATE_JS)})
        # --- set depth to 2 via the visible depth toggle + slider ---
        await page.click("#btnDepth")
        await page.wait_for_timeout(800)
        await page.screenshot(path=os.path.join(FRAMES, "depth_flyout.png"))
        slider = page.locator("#depthSlider")
        box = await slider.bounding_box()
        log({"ev": "slider_box", "box": box})
        # click at 2/3 along the track => value 2 of 0..3
        await page.mouse.click(box["x"] + box["width"] * (2/3), box["y"] + box["height"]/2)
        await page.wait_for_timeout(600)
        st = await page.evaluate(STATE_JS)
        log({"ev": "after_depth_click", "state": st})
        if st["depth"] != 2:
            # keyboard fallback: focus slider, arrows
            await slider.focus()
            cur = st["depth"]
            key = "ArrowRight" if cur < 2 else "ArrowLeft"
            for _ in range(abs(2 - cur)):
                await page.keyboard.press(key)
                await page.wait_for_timeout(250)
            st = await page.evaluate(STATE_JS)
            log({"ev": "after_depth_keys", "state": st})
        await page.screenshot(path=os.path.join(FRAMES, "depth2_set.png"))
        # --- press Play ---
        t0 = time.monotonic()
        await page.click("#btnPlay")
        log({"ev": "play_pressed", "t": 0.0})
        last = None
        last_change = 0.0
        first_story_t = None
        frame_i = 0
        next_shot = 0.0
        bursts_done = 0
        ended = False
        while True:
            now = time.monotonic() - t0
            if now > 510:  # 8.5 min cap
                log({"ev": "cap_reached", "t": round(now, 2)})
                break
            try:
                st = await page.evaluate(STATE_JS)
            except Exception as e:
                log({"ev": "poll_error", "t": round(now, 2), "err": str(e)[:120]})
                await page.wait_for_timeout(300)
                continue
            key = (st["beat"], st["kicker"], st["text"], st["storyVisible"], st["stopVisible"])
            if first_story_t is None and st["storyVisible"] and st["text"]:
                first_story_t = now
                log({"ev": "first_story", "t": round(now, 3), "kicker": st["kicker"], "text": st["text"]})
            if key != last:
                log({"ev": "change", "t": round(now, 2), "beat": st["beat"], "time": st["time"],
                     "kicker": st["kicker"], "text": st["text"], "attr": st["attr"],
                     "storyVisible": st["storyVisible"], "stopVisible": st["stopVisible"]})
                last = key
                last_change = now
                # burst sampling shortly after a few early/mid beat changes, for motion check
                if bursts_done < 6 and now > 20:
                    bursts_done += 1
                    for j in range(4):
                        await page.screenshot(path=os.path.join(FRAMES, f"burst{bursts_done}_{j}.png"))
                        await page.wait_for_timeout(300)
                    log({"ev": "burst_done", "n": bursts_done, "t": round(time.monotonic() - t0, 2)})
            if now >= next_shot:
                frame_i += 1
                await page.screenshot(path=os.path.join(FRAMES, f"f{frame_i:04d}.png"))
                next_shot = now + 2.0
            # tour end: stop button was visible, now hidden again
            if first_story_t is not None and not st["stopVisible"] and st["playVisible"]:
                log({"ev": "tour_end_detected", "t": round(now, 2)})
                ended = True
                break
            await page.wait_for_timeout(200)
        await page.screenshot(path=os.path.join(FRAMES, "final.png"))
        log({"ev": "done", "ended": ended, "first_story_t": first_story_t,
             "final_state": await page.evaluate(STATE_JS)})
        await browser.close()

asyncio.run(main())

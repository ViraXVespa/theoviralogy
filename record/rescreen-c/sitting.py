import asyncio, json, time, hashlib, sys
from pathlib import Path
from playwright.async_api import async_playwright

OUT = Path(__file__).parent
FRAMES = OUT / "frames"
WALL_CAP = 1200.0  # 20 minutes

SNAP_JS = """() => {
  const g = id => document.getElementById(id);
  const vis = e => !!e && !!(e.offsetWidth || e.offsetHeight);
  return {
    beat: g('beatSlider') ? Number(g('beatSlider').value) : null,
    beatMax: g('beatSlider') ? Number(g('beatSlider').max) : null,
    storyVisible: vis(g('storycard')),
    storyKicker: g('storyKicker') ? g('storyKicker').textContent.trim() : '',
    storyText: g('storyText') ? g('storyText').textContent.trim() : '',
    storyAttr: g('storyAttr') ? g('storyAttr').textContent.trim() : '',
    caption: g('beatCaption') ? g('beatCaption').textContent.trim() : '',
    depth: g('depthReadout') ? g('depthReadout').textContent.trim() : '',
    time: g('timeReadout') ? g('timeReadout').textContent.trim().slice(0,60) : '',
    stopVisible: vis(g('btnStop')),
    playVisible: vis(g('btnPlay')),
  };
}"""

async def main():
    log = {"events": [], "polls": []}
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--use-gl=swiftshader"])
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        t_start = time.time()
        await page.goto("http://127.0.0.1:8907/graph/", wait_until="load")
        await page.wait_for_timeout(3500)
        log["events"].append({"t": round(time.time()-t_start, 2), "ev": "loaded"})

        # --- set depth 3 via the page's own control ---
        await page.click("#btnDepth")
        await page.wait_for_timeout(800)
        slider = page.locator("#depthSlider")
        box = await slider.bounding_box()
        # click near the right end of the track -> max value
        await page.mouse.click(box["x"] + box["width"] - 3, box["y"] + box["height"]/2)
        await page.wait_for_timeout(600)
        val = await page.evaluate("() => document.getElementById('depthSlider').value")
        tries = 0
        while val != "3" and tries < 6:
            await slider.press("ArrowRight")
            await page.wait_for_timeout(300)
            val = await page.evaluate("() => document.getElementById('depthSlider').value")
            tries += 1
        readout = await page.evaluate("() => document.getElementById('depthReadout').textContent.trim()")
        log["events"].append({"t": round(time.time()-t_start, 2), "ev": "depth_set",
                              "slider": val, "readout": readout})
        print("DEPTH:", val, "|", readout, flush=True)
        await page.wait_for_timeout(1500)
        await page.screenshot(path=str(FRAMES / "f000_preplay_depth3.png"))

        # --- press Play, measure opening latency tightly ---
        t_click = time.time()
        await page.click("#btnPlay")
        latency = None
        while time.time() - t_click < 15:
            s = await page.evaluate(SNAP_JS)
            if s["beat"] and s["beat"] > 0 or (s["storyVisible"] and s["storyText"]):
                latency = time.time() - t_click
                log["first_beat_state"] = s
                break
            await page.wait_for_timeout(50)
        log["events"].append({"t": round(time.time()-t_start, 2), "ev": "play_clicked",
                              "opening_latency_s": None if latency is None else round(latency, 3)})
        print("OPENING LATENCY:", latency, flush=True)

        # --- main sitting loop ---
        last_beat = -1
        last_story_hash = ""
        last_shot = 0.0
        stall_since = None
        shot_n = 0
        while True:
            now = time.time()
            elapsed = now - t_click
            if elapsed > WALL_CAP:
                log["events"].append({"t": round(now-t_start, 2), "ev": "wall_cap_reached"})
                print("WALL CAP", flush=True)
                break
            s = await page.evaluate(SNAP_JS)
            s["t"] = round(elapsed, 2)
            sh = hashlib.md5((s["storyText"] or "").encode()).hexdigest()[:8]
            if s["beat"] != last_beat or sh != last_story_hash:
                s["storyHash"] = sh
                log["polls"].append(s)
                print(f"t={elapsed:7.1f} beat={s['beat']} storyVis={s['storyVisible']} "
                      f"kicker={s['storyKicker'][:40]!r} story={s['storyText'][:50]!r}", flush=True)
                last_beat = s["beat"]
                last_story_hash = sh
                stall_since = now
            # screenshot every 5s of wall time
            if now - last_shot >= 5.0:
                shot_n += 1
                await page.screenshot(path=str(FRAMES / f"f{shot_n:03d}_t{int(elapsed)}_b{s['beat']}.png"))
                last_shot = now
            # end detection: at/near max beat and no change for 20s
            if s["beat"] is not None and s["beatMax"] is not None and s["beat"] >= s["beatMax"]:
                if stall_since and now - stall_since > 20:
                    log["events"].append({"t": round(now-t_start, 2), "ev": "tour_finished",
                                          "final": s})
                    print("TOUR FINISHED", flush=True)
                    break
            await page.wait_for_timeout(400)
        await page.screenshot(path=str(FRAMES / "f999_final.png"))
        log["events"].append({"t": round(time.time()-t_start, 2), "ev": "done"})
        await browser.close()
    (OUT / "log.json").write_text(json.dumps(log, indent=1))
    print("LOG WRITTEN", len(log["polls"]), "state changes")

asyncio.run(main())

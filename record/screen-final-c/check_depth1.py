import json, time
from playwright.sync_api import sync_playwright

OUT = "/home/hatch/workspace/theoviralogy/screen-final-c"
STATE_JS = """() => {
  const sc = document.getElementById('storycard');
  const st = document.getElementById('storyText');
  const sk = document.getElementById('storyKicker');
  const bc = document.getElementById('beatCaption');
  const bs = document.getElementById('beatSlider');
  const vis = el => !!(el && (el.offsetWidth || el.offsetHeight));
  return {
    beat: bs ? +bs.value : null,
    beatCaption: bc ? bc.textContent.trim() : null,
    cardVisible: vis(sc),
    story: st ? st.textContent.trim() : null,
    kicker: sk ? sk.textContent.trim() : null,
    playing: (() => { const b = document.getElementById('btnStop'); return !!(b && (b.offsetWidth||b.offsetHeight)); })()
  };
}"""

with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto("http://127.0.0.1:8911/graph/", wait_until="load")
    pg.wait_for_timeout(3500)
    readout = pg.evaluate("() => document.getElementById('depthReadout') ? document.getElementById('depthReadout').textContent.trim() : null")
    log = {"depthReadoutAtLoad": readout, "events": []}
    t0 = time.time()
    pg.click("#btnPlay")
    log["clickWall"] = t0
    first_card = None
    first_beat = None
    prev = None
    end = t0 + 65
    while time.time() < end:
        s = pg.evaluate(STATE_JS)
        now = time.time()
        key = (s["beat"], s["story"], s["cardVisible"])
        if key != prev:
            log["events"].append({"t": round(now - t0, 3), **s})
            prev = key
            if first_card is None and s["cardVisible"] and s["story"]:
                first_card = now - t0
            if first_beat is None and s["beat"] not in (None, 0):
                first_beat = now - t0
        time.sleep(0.05)
    log["firstCardVisibleAt_s"] = first_card
    log["firstBeatAdvanceAt_s"] = first_beat
    pg.screenshot(path=f"{OUT}/frames/d1-opening-65s.png")
    with open(f"{OUT}/depth1_opening.json", "w") as f:
        json.dump(log, f, indent=1)
    print("firstCard:", first_card, "firstBeatAdvance:", first_beat, "events:", len(log["events"]))
    b.close()

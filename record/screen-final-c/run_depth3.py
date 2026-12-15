import json, time, sys, hashlib
from playwright.sync_api import sync_playwright

OUT = "/home/hatch/workspace/theoviralogy/screen-final-c"
LOG = open(f"{OUT}/depth3_log.jsonl", "w", buffering=1)

STATE_JS = """() => {
  const sc = document.getElementById('storycard');
  const st = document.getElementById('storyText');
  const sk = document.getElementById('storyKicker');
  const bc = document.getElementById('beatCaption');
  const bs = document.getElementById('beatSlider');
  const vis = el => !!(el && (el.offsetWidth || el.offsetHeight));
  const stop = document.getElementById('btnStop');
  return {
    beat: bs ? +bs.value : null,
    beatCaption: bc ? bc.textContent.trim() : null,
    cardVisible: vis(sc),
    story: st ? st.textContent.trim() : null,
    kicker: sk ? sk.textContent.trim() : null,
    playing: vis(stop)
  };
}"""

def emit(obj):
    LOG.write(json.dumps(obj) + "\n")

with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto("http://127.0.0.1:8911/graph/", wait_until="load")
    pg.wait_for_timeout(3500)

    # rAF rate probe (machine characterisation)
    raf = pg.evaluate("""() => new Promise(res => {
      let n = 0; const t0 = performance.now();
      const tick = () => { n++; if (performance.now() - t0 < 2000) requestAnimationFrame(tick); else res(n / ((performance.now() - t0) / 1000)); };
      requestAnimationFrame(tick);
    })""")
    emit({"type": "raf_rate", "fps": round(raf, 1)})

    # Set depth 3 via the page's own depth control (visitor route: open flyout, keyboard on slider)
    pg.click("#btnDepth")
    pg.wait_for_timeout(600)
    pg.click("#depthSlider")
    pg.keyboard.press("End")          # range 0..3 -> End should take it to max
    pg.wait_for_timeout(300)
    dv = pg.evaluate("() => document.getElementById('depthSlider').value")
    if dv != "3":
        pg.click("#depthSlider")
        for _ in range(3):
            pg.keyboard.press("ArrowRight")
            pg.wait_for_timeout(120)
        dv = pg.evaluate("() => document.getElementById('depthSlider').value")
    readout = pg.evaluate("() => document.getElementById('depthReadout').textContent.trim()")
    emit({"type": "depth_set", "slider": dv, "readout": readout})
    # close the flyout the visitor's way: try Release button, else toggle depth button
    fly_vis = pg.evaluate("() => { const e = document.getElementById('depthFly'); return !!(e && (e.offsetWidth||e.offsetHeight)); }")
    if fly_vis:
        try:
            pg.click("#depthRelease", timeout=1500)
        except Exception:
            pass
        pg.wait_for_timeout(300)
        fly_vis = pg.evaluate("() => { const e = document.getElementById('depthFly'); return !!(e && (e.offsetWidth||e.offsetHeight)); }")
    if fly_vis:
        try:
            pg.click("#btnDepth", timeout=1500)
        except Exception:
            pass
        pg.wait_for_timeout(300)
        fly_vis = pg.evaluate("() => { const e = document.getElementById('depthFly'); return !!(e && (e.offsetWidth||e.offsetHeight)); }")
    emit({"type": "flyout_visible_after_close_attempt", "visible": fly_vis})

    pg.wait_for_timeout(2500)  # let the depth-3 map settle
    pg.screenshot(path=f"{OUT}/frames/d3-preplay-fitall.png")
    emit({"type": "preplay_frame", "file": "frames/d3-preplay-fitall.png"})

    t0 = time.time()
    pg.click("#btnPlay")
    emit({"type": "play_click", "t": 0.0})
    prev_beat = None
    last_shot = 0.0
    shot_n = 0
    ended = False
    while True:
        now = time.time() - t0
        if now > 1000:
            emit({"type": "cap_reached", "t": round(now, 2)})
            break
        try:
            s = pg.evaluate(STATE_JS)
        except Exception as e:
            emit({"type": "poll_error", "t": round(now, 2), "err": str(e)[:120]})
            time.sleep(0.5)
            continue
        if s["beat"] != prev_beat:
            emit({"type": "beat", "t": round(now, 2), **s})
            prev_beat = s["beat"]
        if now - last_shot >= 2.0:
            fn = f"frames/d3-{int(now):04d}s.png"
            try:
                pg.screenshot(path=f"{OUT}/{fn}")
                emit({"type": "frame", "t": round(now, 2), "file": fn, "beat": s["beat"]})
                shot_n += 1
                last_shot = now
            except Exception as e:
                emit({"type": "shot_error", "t": round(now, 2), "err": str(e)[:120]})
        if not s["playing"] and now > 5:
            # confirm end: beat stable + play button back, sample twice
            pg.wait_for_timeout(1200)
            s2 = pg.evaluate(STATE_JS)
            if not s2["playing"] and s2["beat"] == s["beat"]:
                emit({"type": "tour_end", "t": round(time.time() - t0, 2), **s2})
                ended = True
                break
        time.sleep(0.22)
    pg.screenshot(path=f"{OUT}/frames/d3-final.png")
    emit({"type": "done", "ended": ended, "shots": shot_n})
    b.close()
print("depth3 run finished")

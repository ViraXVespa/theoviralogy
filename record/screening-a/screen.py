"""Cold screening: tours at depth 1 (default) and depth 0, visitor-real."""
import json, os, socket, sys, threading, time, hashlib
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"
OUT = "/home/hatch/workspace/theoviralogy/screening-a"
FR = os.path.join(OUT, "frames")

# ---- local relay to the egress proxy (Chromium cannot reach it directly) ----
_pu = urlparse(os.environ["https_proxy"])
_ip = socket.getaddrinfo(_pu.hostname, _pu.port, proto=socket.IPPROTO_TCP)[0][4][0]

def _relay():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 18081)); srv.listen(50)
    def pipe(a, b):
        try:
            while True:
                d = a.recv(65536)
                if not d: break
                b.sendall(d)
        except OSError: pass
        try: b.shutdown(socket.SHUT_WR)
        except OSError: pass
    def handle(c):
        try:
            fam = socket.AF_INET6 if ":" in _ip else socket.AF_INET
            u = socket.socket(fam, socket.SOCK_STREAM); u.connect((_ip, _pu.port))
            threading.Thread(target=pipe, args=(c, u), daemon=True).start()
            pipe(u, c)
        except OSError: pass
        c.close()
    while True:
        c, _ = srv.accept()
        threading.Thread(target=handle, args=(c,), daemon=True).start()

threading.Thread(target=_relay, daemon=True).start()
PROXY = {"server": "http://127.0.0.1:18081", "username": _pu.username, "password": _pu.password}

READ_STATE = """() => {
  const vis = el => !!el && !!(el.offsetWidth || el.offsetHeight);
  const tx = id => { const e = document.getElementById(id); return e ? (e.textContent||'').trim() : null; };
  const sc = document.getElementById('storycard');
  return {
    storyVisible: vis(sc),
    storyText: tx('storyText'),
    storyKicker: tx('storyKicker'),
    storyAttr: tx('storyAttr'),
    caption: tx('beatCaption'),
    captionVisible: vis(document.getElementById('beatCaption')),
    stopVisible: vis(document.getElementById('btnStop')),
    playVisible: vis(document.getElementById('btnPlay')),
    depthValue: (document.getElementById('depthSlider')||{}).value,
    depthReadout: tx('depthReadout'),
    beatValue: (document.getElementById('beatSlider')||{}).value,
    timeValue: (document.getElementById('timeSlider')||{}).value
  };
}"""

def png_hash(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def run_tour(pg, depth_label, set_depth_via_controls):
    """Returns a dict of observations for one tour."""
    obs = {"depth_label": depth_label, "events": [], "samples": [],
           "console_errors": [], "bursts": []}
    pg.goto(URL, wait_until="networkidle")
    pg.wait_for_timeout(2500)
    st0 = pg.evaluate(READ_STATE)
    obs["initial_state"] = st0
    if set_depth_via_controls is not None:
        # visitor route: open the depth flyout, focus slider, arrow keys
        pg.click("#btnDepth")
        pg.wait_for_timeout(600)
        cur = int(pg.evaluate("document.getElementById('depthSlider').value"))
        target = set_depth_via_controls
        pg.focus("#depthSlider")
        key = "ArrowRight" if target > cur else "ArrowLeft"
        for _ in range(abs(target - cur)):
            pg.keyboard.press(key)
            pg.wait_for_timeout(250)
        pg.wait_for_timeout(600)
        st = pg.evaluate(READ_STATE)
        obs["after_depth_set"] = st
        pg.screenshot(path=os.path.join(FR, f"{depth_label}-preset.png"))
    # --- press Play, measure opening at fine grain ---
    t_click = time.time()
    pg.click("#btnPlay")
    opening_ms = None
    last_story = None
    while time.time() - t_click < 20:
        st = pg.evaluate(READ_STATE)
        if st["storyVisible"] and st["storyText"]:
            opening_ms = (time.time() - t_click) * 1000
            last_story = st["storyText"]
            obs["events"].append({"t": round(time.time() - t_click, 2),
                                  "story": st["storyText"], "kicker": st["storyKicker"],
                                  "attr": st["storyAttr"], "caption": st["caption"]})
            break
        time.sleep(0.05)
    obs["opening_ms"] = opening_ms
    if opening_ms is None:
        obs["error"] = "story never appeared within 20s of Play"
        return obs
    # --- main sampling loop: screenshot + state every ~2s ---
    burst_at = {25.0, 55.0, 85.0, 115.0, 150.0}
    bursts_done = set()
    end_reason = None
    last_sample_hash = None
    static_streak = 0
    while True:
        el = time.time() - t_click
        if el > 390:
            end_reason = "exceeded 6.5 min cap"
            break
        shot = os.path.join(FR, f"{depth_label}-{int(el):03d}s.png")
        pg.screenshot(path=shot)
        st = pg.evaluate(READ_STATE)
        h = png_hash(shot)
        same_as_prev = (h == last_sample_hash)
        static_streak = static_streak + 1 if same_as_prev else 0
        last_sample_hash = h
        obs["samples"].append({"t": round(el, 2), "story": st["storyText"],
                                "caption": st["caption"], "beat": st["beatValue"],
                                "stopVisible": st["stopVisible"],
                                "storyVisible": st["storyVisible"],
                                "frame_static": same_as_prev})
        if st["storyText"] != last_story:
            last_story = st["storyText"]
            obs["events"].append({"t": round(el, 2), "story": st["storyText"],
                                  "kicker": st["storyKicker"], "attr": st["storyAttr"],
                                  "caption": st["caption"]})
        # motion burst: 4 frames, 300 ms apart
        for b in list(burst_at):
            if el >= b and b not in bursts_done:
                bursts_done.add(b)
                frames = []
                for i in range(4):
                    bp = os.path.join(FR, f"{depth_label}-burst{int(b)}-{i}.png")
                    pg.screenshot(path=bp)
                    frames.append(png_hash(bp))
                    if i < 3: time.sleep(0.3)
                obs["bursts"].append({"at_tour_t": round(el, 1),
                                      "distinct_frames": len(set(frames)),
                                      "hashes": frames})
        # end detection: stop button gone and play back, after at least 10 s
        if el > 10 and not st["stopVisible"] and st["playVisible"]:
            end_reason = "play ended (stop hidden, play visible)"
            # one last look 3 s later to confirm stability
            time.sleep(3)
            st2 = pg.evaluate(READ_STATE)
            obs["final_state"] = st2
            break
        time.sleep(1.4)  # +screenshot/eval time ~= 2 s cadence
    obs["end_reason"] = end_reason
    obs["tour_wall_s"] = round(time.time() - t_click, 1)
    return obs

results = {}
with sync_playwright() as p:
    b = p.chromium.launch(headless=True, proxy=PROXY)
    ctx = b.new_context(viewport={"width": 1600, "height": 1000},
                        ignore_https_errors=True)
    pg = ctx.new_page()
    errs = []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    print("=== TOUR depth 1 (default, untouched) ===", flush=True)
    r1 = run_tour(pg, "d1", None)
    r1["console_errors"] = errs[:]
    results["depth1"] = r1
    print("d1 done:", r1.get("opening_ms"), "ms opening,", len(r1["events"]), "beats,",
          r1.get("tour_wall_s"), "s,", r1.get("end_reason"), flush=True)
    errs.clear()
    print("=== TOUR depth 0 (via depth controls) ===", flush=True)
    r0 = run_tour(pg, "d0", 0)
    r0["console_errors"] = errs[:]
    results["depth0"] = r0
    print("d0 done:", r0.get("opening_ms"), "ms opening,", len(r0["events"]), "beats,",
          r0.get("tour_wall_s"), "s,", r0.get("end_reason"), flush=True)
    b.close()

with open(os.path.join(OUT, "observations.json"), "w") as f:
    json.dump(results, f, indent=1)
print("saved observations.json")

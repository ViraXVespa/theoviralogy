#!/usr/bin/env python3
"""The gate's last act: the openings re-read on 658d241 (the grain-3
limit-cycle strike), under the closing's standing quiet protocol.

- SET QUIET: poll /proc/loadavg every 30 s until 3 consecutive
  readings have l1 < 3.0 and l5 < 4.5 (cap 4 h from the set's first
  start; if the cap passes, the state is recorded and no drive is
  forced).
- PER-GRAIN GATE: before each grain's dedicated drive and each
  grain's probe set, wait until l1 < 3.0 (5 s polls, cap 3600 s);
  the wait is recorded.
- DEDICATED: instrument.measure_opening, verbatim — the denomination
  of record (fresh context per grain, goto, 2200 ms, as instrument
  main does). Limit 1,000 ms, unmoved.
- PROBE: five drives per grain, 20 ms poll, per-element first-present
  times (storyShown / storyText / caption / stop / complete) and the
  drive window's long-task train, fresh page per drive; depth via
  set_depth_ui except grain 1 (the visitor default, untouched), the
  same configuration law as the dedicated drive.
- SPOT-CONFIRM at grain 3 rest: over a ~5 s window after settle,
  sample every 250 ms the page's own stillness state (per-node
  _stillMs over lit nodes), the max displacement from target, the
  rAF count, and lastPaintT — the limit cycle's death read from the
  rendered state: stillness accumulating, paints at the 2 s backstop
  cadence only, positions at rest.

RESUMABLE: the first launch (14:39:39Z) was killed by an environment
event that wiped /tmp and the serving process at ~14:44Z, ten
readings into the quiet watch. This runner loads the surviving
evidence, appends a resume note to the load record, and continues
the same watch — the record stays whole and says what happened.
Evidence lands incrementally in runs/658d241/ as each part completes.
"""
import json, os, sys, time

INSTR = os.path.expanduser("~/workspace/theoviralogy/build/instrument")
sys.path.insert(0, INSTR)
from playwright.sync_api import sync_playwright
import instrument as I

URL = "http://127.0.0.1:8937/graph/index.html"
EVID_DIR = os.path.join(INSTR, "runs", "658d241")
os.makedirs(EVID_DIR, exist_ok=True)
HEAD = "658d241"
LIMIT_MS = 1000

LT_JS = """() => { window.__lt = [];
  try { const o = new PerformanceObserver(l => {
    for (const e of l.getEntries())
      window.__lt.push({start: Math.round(e.startTime), dur: Math.round(e.duration)});
  }); o.observe({entryTypes: ['longtask'], buffered: true}); } catch(e) {}
  return true; }"""

SPOT_JS = """() => {
  const lit = ALL.filter(n => n.ca > .05);
  const stills = lit.map(n => n._stillMs || 0);
  return {
    nLit: lit.length,
    stillMin: stills.length ? Math.min(...stills) : null,
    stillMean: stills.length ? Math.round(stills.reduce((a,b)=>a+b,0)/stills.length) : null,
    maxDisp: lit.length ? Math.round(Math.max(...lit.map(n => Math.hypot(n.cx-n.tx, n.cy-n.ty)))*100)/100 : null,
    lastPaintT: (typeof lastPaintT !== 'undefined') ? Math.round(lastPaintT) : null,
    rafN: window.__rafN || 0,
    nowT: Math.round(performance.now())
  };
}"""


def loadavg():
    with open("/proc/loadavg") as f:
        p = f.read().split()
    return float(p[0]), float(p[1]), float(p[2])


def nowz():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def save(name, payload):
    payload["updated"] = nowz()
    with open(os.path.join(EVID_DIR, name), "w") as f:
        json.dump(payload, f, indent=1)


def load_evid(name):
    path = os.path.join(EVID_DIR, name)
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


def wait_durable_quiet(evid, cap_s):
    streak, t0 = 0, time.time()
    while time.time() - t0 < cap_s:
        l1, l5, l15 = loadavg()
        rec = {"t": nowz(), "l1": l1, "l5": l5, "l15": l15}
        evid["quiet_record"].append(rec)
        save("openings-658d241-dedicated.json", evid)
        print(f"[quiet] {rec}", flush=True)
        if l1 < 3.0 and l5 < 4.5:
            streak += 1
            if streak >= 3:
                return True
        else:
            streak = 0
        time.sleep(30)
    return False


def wait_grain_gate(cap_s=3600):
    """Wait until the durable-quiet pair holds (l1 < 3.0 AND l5 < 4.5);
    return (gate_loadavg, wait_s) or (None, wait).

    SET 2 AMENDMENT: set 1's gates admitted on l1 alone while a
    sustained burst held l5 at 5.0-5.7 across every dedicated gate —
    the 1-minute average smoothed a load the 5-minute average
    convicted. No prior closing set ran a dedicated drive at l5 >= 5.
    Set 2 holds each grain's gate to the same pair the set-level
    durable quiet requires, so a drive is admitted only while the
    machine is quiet on both averages."""
    t0 = time.time()
    while time.time() - t0 < cap_s:
        l1, l5, l15 = loadavg()
        if l1 < 3.0 and l5 < 4.5:
            return (l1, l5, l15), round(time.time() - t0)
        time.sleep(5)
    return None, round(time.time() - t0)


def probe_drive(pg, grain):
    pg.evaluate(LT_JS)
    if grain != 1:
        I.set_depth_ui(pg, grain)
    click_perf = pg.evaluate("performance.now()")
    t0 = time.time()
    pg.click("#btnPlay")
    land = {}
    complete = None
    while (time.time() - t0) * 1000 < 5000:
        s = pg.evaluate(I.POLL_JS)
        now = round((time.time() - t0) * 1000)
        if "storyShown" not in land and not s["story"]["hidden"]:
            land["storyShown"] = now
        if "storyText" not in land and s["story"]["text"]:
            land["storyText"] = now
        if "caption" not in land and s["captionB"]:
            land["caption"] = now
        if "stop" not in land and not s["stopHidden"]:
            land["stop"] = now
        if len(land) == 4:
            complete = now
            break
        pg.wait_for_timeout(20)
    lt_all = pg.evaluate("window.__lt || []")
    try:
        pg.click("#btnStop")
    except Exception:
        pass
    pg.wait_for_timeout(400)
    lt = [e for e in lt_all
          if click_perf - 50 <= e["start"] <= click_perf + (complete or 0) + 150]
    out = dict(land)
    out["complete"] = complete
    out["longtasks"] = lt
    return out


def main():
    ded = load_evid("openings-658d241-dedicated.json") or {
        "head": HEAD, "limit_ms": LIMIT_MS, "quiet_record": [], "grains": {},
        "set_outcome": None, "started": nowz()}
    ded.setdefault("grains", {})
    ded.setdefault("resume_notes", []).append(
        {"t": nowz(), "note": "SET 2: set 1 (files *-set1-weather.json) denominated "
                               "a weather set — its gates admitted on l1 alone under a "
                               "sustained burst (l5 5.0-5.7 at every dedicated gate). "
                               "Set 2 re-takes the whole set with each grain's gate held "
                               "to the durable-quiet pair (l1 < 3.0 AND l5 < 4.5). Its "
                               "quiet cap runs 4 h from this set's own start."})
    save("openings-658d241-dedicated.json", ded)
    # the 4 h quiet cap runs from the set's first start
    started_epoch = time.mktime(time.strptime(ded["started"], "%Y-%m-%dT%H:%M:%SZ")) \
        - time.timezone
    remaining = 4 * 3600 - (time.time() - started_epoch)
    if not ded["grains"] and remaining <= 0:
        ded["set_outcome"] = ("durable quiet never arrived inside the 4 h cap; "
                              "no drives run — the state is reported, not forced")
        save("openings-658d241-dedicated.json", ded)
        print("[set] quiet cap already spent", flush=True)
        return
    if not ded["grains"]:
        if not wait_durable_quiet(ded, max(60, remaining)):
            ded["set_outcome"] = ("durable quiet never arrived inside the 4 h cap; "
                                  "no drives run — the state is reported, not forced")
            save("openings-658d241-dedicated.json", ded)
            print("[set] quiet never arrived", flush=True)
            return
        ded["set_outcome"] = "durable quiet reached; set running"
        save("openings-658d241-dedicated.json", ded)
        print("[set] durable quiet reached", flush=True)

    probe = load_evid("openings-658d241-probe.json") or {
        "head": HEAD, "limit_ms": LIMIT_MS, "grains": {}}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()

        # ---- dedicated drives, grains 0..3 ----
        for grain in range(4):
            if str(grain) in ded["grains"]:
                continue
            gate, wait_s = wait_grain_gate()
            if gate is None:
                ded["grains"][str(grain)] = {"gate_wait_s": wait_s, "opening_ms": None,
                                             "note": "grain gate timed out; drive not run"}
                save("openings-658d241-dedicated.json", ded)
                print(f"[dedicated {grain}] gate timeout", flush=True)
                continue
            ctx = browser.new_context(viewport=I.DESKTOP)
            pg = ctx.new_page()
            pg.goto(URL)
            pg.wait_for_timeout(2200)
            opening = I.measure_opening(pg, grain)
            after = loadavg()
            ctx.close()
            ded["grains"][str(grain)] = {
                "gate_loadavg": list(gate), "gate_wait_s": wait_s,
                "opening_ms": opening, "loadavg_after": list(after)}
            save("openings-658d241-dedicated.json", ded)
            print(f"[dedicated {grain}] opening={opening} gate={gate}", flush=True)

        # ---- probe sets, grains 0..3 ----
        for grain in range(4):
            if str(grain) in probe["grains"]:
                continue
            gate, wait_s = wait_grain_gate()
            entry = {"loadavg": list(gate) if gate else None,
                     "gate_wait_s": wait_s, "drives": []}
            probe["grains"][str(grain)] = entry
            if gate is None:
                entry["note"] = "grain gate timed out; probe not run"
                save("openings-658d241-probe.json", probe)
                print(f"[probe {grain}] gate timeout", flush=True)
                continue
            for d in range(5):
                pg = browser.new_page(viewport=I.DESKTOP)
                pg.goto(URL)
                pg.wait_for_timeout(2200)
                entry["drives"].append(probe_drive(pg, grain))
                pg.close()
                save("openings-658d241-probe.json", probe)
            print(f"[probe {grain}] completes="
                  f"{[dr['complete'] for dr in entry['drives']]}", flush=True)
        save("openings-658d241-probe.json", probe)

        # ---- spot-confirm at grain 3 rest ----
        if not os.path.exists(os.path.join(EVID_DIR, "spot-658d241.json")):
            spot = {"head": HEAD, "grain": 3, "samples": []}
            gate, wait_s = wait_grain_gate()
            spot["gate_loadavg"] = list(gate) if gate else None
            spot["gate_wait_s"] = wait_s
            pg = browser.new_page(viewport=I.DESKTOP)
            pg.goto(URL)
            pg.wait_for_timeout(2200)
            I.set_depth_ui(pg, 3)
            try:
                I.wait_frame_stable(pg)
            except Exception:
                pass
            pg.wait_for_timeout(4500)  # the settle the b282b19 spot allowed
            pg.evaluate("""() => { window.__rafN = 0;
              const c = () => { window.__rafN++; requestAnimationFrame(c); };
              requestAnimationFrame(c); return true; }""")
            t0 = time.time()
            while time.time() - t0 < 5.25:
                s = pg.evaluate(SPOT_JS)
                s["wall_offset_ms"] = round((time.time() - t0) * 1000)
                spot["samples"].append(s)
                save("spot-658d241.json", spot)
                time.sleep(0.25)
            pg.close()
            save("spot-658d241.json", spot)
            print(f"[spot] samples={len(spot['samples'])}", flush=True)
        browser.close()

    ded["set_outcome"] = "set complete"
    ded["finished"] = nowz()
    save("openings-658d241-dedicated.json", ded)
    print("[set] done", flush=True)


if __name__ == "__main__":
    main()

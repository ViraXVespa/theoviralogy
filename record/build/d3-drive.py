#!/usr/bin/env python3
"""Depth-3 tenure decomposition drive (Session 7, the Record).

Serves nothing itself — expects the clone at http://127.0.0.1:8943/.
Drives the real Play button at depth 3 (set through __graph.setDepth,
the same function the depth slider's handler ends in), wraps the
page's own applyBeat/waitSettle to log, per presented beat: priced
tenure (dwellFor+spanAfter, the page's own arithmetic), the settle
gate's duration, the settled frame's scope/lit-count/camera, and the
rAF frame count (for frame-rate in band). Stops at a target beat.
"""
import json, sys, time
from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8943/graph/"
TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 170
CAP_S = int(sys.argv[2]) if len(sys.argv) > 2 else 900
OUT = sys.argv[3] if len(sys.argv) > 3 else "/tmp/d3-drive.json"

INSTRUMENT = r"""
window.__log=[]; window.__frames=0;
(function count(){window.__frames++; requestAnimationFrame(count)})();
const _ab=window.applyBeat, _ws=window.waitSettle;
window.__snap=function(){
  let lit=0, held=0, moving=0;
  ALL.forEach(n=>{ if(n.ta>0.05) lit++; if(n._hold>0) held++;
    if(n.ca>0.05 && (Math.abs(n.cx-n.tx)>1.5||Math.abs(n.cy-n.ty)>1.5)) moving++; });
  return {expanded: expanded||null, focus: focusId||null, lit, held, moving,
          camk: +view.k.toFixed(3), frames: window.__frames};
};
window.applyBeat=function(i,wf){
  const settledPrev = window.__snap();
  const r=_ab(i,wf);
  const e=BEATS[i];
  window.__log.push({ev:'apply', i, t:Math.round(performance.now()),
    label:e?e.label:null, kind:e?e.kind:null, story: e?(e.x?1:0):null,
    priced: e? Math.round(dwellFor(e)+spanAfter(i)) : null,
    dwell: e? Math.round(dwellFor(e)) : null,
    span: e? Math.round(spanAfter(i)) : null,
    settledPrev, frames: window.__frames});
  return r;
};
window.waitSettle=function(run,nc){ const t0=performance.now(); const idx=play.idx;
  const p=_ws(run,nc);
  p.then(()=>{ window.__log.push({ev:'settle', settleFor: idx,
    dur: Math.round(performance.now()-t0)}); });
  return p; };
'installed'
"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(URL)
    pg.wait_for_function("window.__ledgerReady===true")
    print("instrument:", pg.evaluate(INSTRUMENT), flush=True)
    pg.evaluate("window.__graph.setDepth(3)")
    pg.click("#btnPlay")
    t0 = time.time()
    last = -1
    while time.time() - t0 < CAP_S:
        st = pg.evaluate("window.__graph.playState()")
        if st["idx"] != last:
            print(f"idx {st['idx']} beat {st['beat']!r} t={time.time()-t0:.0f}s", flush=True)
            last = st["idx"]
        if st["idx"] >= TARGET or not st["playing"]:
            break
        time.sleep(2)
    log = pg.evaluate("window.__log")
    frames = pg.evaluate("window.__frames")
    with open(OUT, "w") as f:
        json.dump({"log": log, "frames": frames, "errors": errors,
                   "wall_s": round(time.time() - t0, 1)}, f, indent=1)
    print(f"done: {len(log)} log entries, wall {time.time()-t0:.0f}s -> {OUT}", flush=True)
    b.close()

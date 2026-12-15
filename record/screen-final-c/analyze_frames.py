import json, re, sys
import numpy as np
from PIL import Image
from pathlib import Path

OUT = Path("/home/hatch/workspace/theoviralogy/screen-final-c")

def load_small(path):
    im = Image.open(path).convert("L").resize((160, 100))
    return np.asarray(im, dtype=np.float32)

ref = load_small(OUT / "frames/d3-preplay-fitall.png")

frames = []
for line in open(OUT / "depth3_log.jsonl"):
    e = json.loads(line)
    if e["type"] == "frame":
        frames.append(e)
frames.sort(key=lambda e: e["t"])

rows = []
prev = None
for e in frames:
    a = load_small(OUT / e["file"])
    ink = a > 45
    ink_frac = float(ink.mean())
    # grid occupancy 16x10
    cells = ink.reshape(10, 16, 10, 10).mean(axis=(2, 3))
    occ = float((cells > 0.004).mean())
    ys, xs = np.nonzero(ink)
    if len(xs):
        bw = (xs.max() - xs.min() + 1) / 160.0
        bh = (ys.max() - ys.min() + 1) / 100.0
        cx, cy = xs.mean() / 160.0, ys.mean() / 100.0
    else:
        bw = bh = cx = cy = 0.0
    mad_ref = float(np.abs(a - ref).mean())
    mad_prev = float(np.abs(a - prev).mean()) if prev is not None else None
    prev = a
    rows.append({"t": e["t"], "beat": e["beat"], "file": e["file"],
                 "ink": round(ink_frac, 4), "occ": round(occ, 3),
                 "bw": round(bw, 3), "bh": round(bh, 3),
                 "cx": round(cx, 3), "cy": round(cy, 3),
                 "mad_ref": round(mad_ref, 2),
                 "mad_prev": None if mad_prev is None else round(mad_prev, 2)})

json.dump(rows, open(OUT / "frame_metrics.json", "w"), indent=0)
print("frames analysed:", len(rows))
if rows:
    mads = np.array([r["mad_ref"] for r in rows])
    print("mad_ref percentiles 10/25/50/75/90:", [round(float(np.percentile(mads, q)), 1) for q in (10, 25, 50, 75, 90)])
    occs = np.array([r["occ"] for r in rows])
    print("occ percentiles 10/50/90:", [round(float(np.percentile(occs, q)), 2) for q in (10, 50, 90)])

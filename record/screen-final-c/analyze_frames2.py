import json
import numpy as np
import cv2
from PIL import Image
from pathlib import Path

OUT = Path("/home/hatch/workspace/theoviralogy/screen-final-c")

def metrics(path):
    im = Image.open(path).convert("L").resize((320, 200))
    a = np.array(im, dtype=np.uint8)
    # mask furniture: top bar, bottom beat bar, story card (bottom-left)
    a[:13, :] = 0
    a[186:, :] = 0
    a[148:186, 0:135] = 0
    ink = (a > 45).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(ink, connectivity=8)
    sizes = stats[1:, cv2.CC_STAT_AREA]
    sizes = sizes[sizes >= 3]
    # quadrant occupancy on 160x100 grid
    small = ink[::2, ::2]
    cells = small.reshape(10, 16, 10, 10).mean(axis=(2, 3))
    occ = float((cells > 0.004).mean())
    q = [float((cells[:5, :8] > 0.004).mean()), float((cells[:5, 8:] > 0.004).mean()),
         float((cells[5:, :8] > 0.004).mean()), float((cells[5:, 8:] > 0.004).mean())]
    return {
        "ncomp": int(len(sizes)),
        "med_comp": float(np.median(sizes)) if len(sizes) else 0.0,
        "max_comp": int(sizes.max()) if len(sizes) else 0,
        "occ": round(occ, 3),
        "qmin": round(min(q), 2),
    }

rows = []
for line in open(OUT / "depth3_log.jsonl"):
    e = json.loads(line)
    if e["type"] == "frame":
        m = metrics(OUT / e["file"])
        rows.append({"t": e["t"], "beat": e["beat"], "file": e["file"], **m})
json.dump(rows, open(OUT / "frame_metrics2.json", "w"), indent=0)
print("frames:", len(rows))
for probe in ("frames/d3-0177s.png", "frames/d3-0536s.png"):
    r = [x for x in rows if x["file"] == probe][0]
    print(probe, r)
nc = np.array([r["ncomp"] for r in rows])
print("ncomp pct 10/50/90:", [int(np.percentile(nc, q)) for q in (10, 50, 90)])

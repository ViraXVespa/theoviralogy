import json, re, sys
from pathlib import Path
from PIL import Image
import numpy as np

FRAMES = Path(__file__).parent / "frames"

def content_stats(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    h, w, _ = a.shape
    # background = most common corner-ish color: take median of the four corners' 20x20 patches
    corners = np.concatenate([
        a[:20, :20].reshape(-1, 3), a[:20, -20:].reshape(-1, 3),
        a[-20:, :20].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)])
    bg = np.median(corners, axis=0)
    dist = np.abs(a - bg).sum(axis=2)
    mask = dist > 40
    cov = mask.mean()
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return {"cov": 0.0, "bbox": None}
    bbox = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    bw = (bbox[2] - bbox[0]) / w
    bh = (bbox[3] - bbox[1]) / h
    return {"cov": round(float(cov), 4), "bbox": bbox, "bw": round(float(bw), 3), "bh": round(float(bh), 3)}

def main():
    files = sorted(FRAMES.glob("f*.png"))
    rows = []
    prev = None
    prev_name = None
    for f in files:
        m = re.search(r"_t(\d+)_b(\d+)", f.name)
        st = content_stats(f)
        st["file"] = f.name
        st["t"] = int(m.group(1)) if m else None
        st["beat"] = int(m.group(2)) if m else None
        # frame diff vs previous frame (downscaled)
        im = Image.open(f).convert("L").resize((350, 225))
        arr = np.asarray(im).astype(float)
        if prev is not None:
            st["diff_prev"] = round(float(np.abs(arr - prev).mean()), 2)
        prev = arr
        rows.append(st)
        print(f"{st['file']:28s} t={st['t']} beat={st['beat']} cov={st['cov']} "
              f"bw={st.get('bw')} bh={st.get('bh')} bbox={st['bbox']} diff={st.get('diff_prev')}")
    (FRAMES.parent / "frame_stats.json").write_text(json.dumps(rows, indent=1))

if __name__ == "__main__":
    main()

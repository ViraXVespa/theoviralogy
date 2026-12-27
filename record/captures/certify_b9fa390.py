#!/usr/bin/env python3
"""CORRECTED CORRESPONDENCE CERTIFICATION — the b9fa390 capture set.

The set's original correspondence sample (in capture_pass.py) re-applied
sampled live steps SPARSELY after a per-stop view reset. The shell's frame
denomination is path-dependent: a frame block that stood full re-defines in
full when arrival leaps more than the 24-step dangling threshold past its
last full standing. The sparse sampler leapt (e.g. stop 3, from ord 234 to
ord 237, 31 steps past the full standing at ord 206), so its live `denom`
at ord 237 was the FULL block while the capture — taken in tour order —
holds the COMPACT mark. One mismatch, field `denom`, stop 3 ord 237.

This re-run keeps the original sample set and the original compared fields
exactly, and corrects only the arrival: per stop, after setDepth(stop),
steps are applied SEQUENTIALLY from ord 0 upward (the capture's own
CAPTURE_JS, the tour's own order — never a leap), and the sampled ords are
read and compared as they are arrived at.

Sample set (recovered from capture_pass.py): per stop, every 37th step
plus the last step; at stop 3 additionally every frame step and ords
230-234. Fields: text, denom, caption, roster — compared field for field
against the captured records in the set's index.json.

This script reads the set and the worktree only; it modifies neither.
Exit 0 = CERTIFIED; exit 1 = NOT CERTIFIED.
"""
import json, os, socket, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capture_pass import CAPTURE_JS  # the capture's own field extraction, verbatim
from playwright.sync_api import sync_playwright

SET_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "b9fa390")
WT = os.path.expanduser("~/workspace/theoviralogy-build-wt")


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def sample_ords(stop, tour_steps, records):
    ords = list(range(0, tour_steps, 37))
    if tour_steps - 1 not in ords:
        ords.append(tour_steps - 1)
    if stop == 3:  # every frame step + the step-232 neighbourhood (original rule)
        ords = sorted(set(ords) | {r["ord"] for r in records if r["kind"] == "frame"}
                      | {230, 231, 232, 233, 234} & set(range(tour_steps)))
    return set(ords)


def denom_of(card):
    d = card["denom"]
    return None if (not d or d["hidden"]) else d["text"]


def main():
    with open(os.path.join(SET_DIR, "index.json")) as f:
        index = json.load(f)
    print(f"set bound to HEAD {index['head_full']}")

    port = free_port()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                           cwd=os.path.join(WT, "graph"),
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    page_errors = []
    mismatches = []
    per_stop = {}
    try:
        time.sleep(1.0)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            pg = browser.new_page(viewport={"width": 1440, "height": 900})
            pg.on("pageerror", lambda e: page_errors.append(str(e)))
            pg.goto(f"http://127.0.0.1:{port}/index.html")
            pg.wait_for_function(
                "typeof window.__graph !== 'undefined' && typeof computeSteps === 'function'",
                timeout=30000)
            pg.evaluate("window.__graph.playTo(0)")

            for stop in range(5):
                st = index["stops"][str(stop)]
                tour_steps = st["tour_steps"]
                wanted = sample_ords(stop, tour_steps, st["records"])
                pg.evaluate(f"window.__graph.setDepth({stop})")
                live_steps = pg.evaluate("computeSteps().length")
                assert live_steps == tour_steps, \
                    f"stop {stop}: live tour has {live_steps} steps, set records {tour_steps}"
                checked = 0
                # TOUR-ORDER ARRIVAL: every step applied in sequence from
                # ord 0; sampled ords compared as they are arrived at.
                for ord_ in range(tour_steps):
                    live = pg.evaluate(CAPTURE_JS, ord_)
                    if ord_ not in wanted:
                        continue
                    checked += 1
                    cap = st["records"][ord_]
                    for field, lv, cv in (
                            ("text", live["card"]["text"]["text"], cap["card"]["text"]["text"]),
                            ("denom", denom_of(live["card"]), denom_of(cap["card"])),
                            ("caption", live["card"]["caption"], cap["card"]["caption"]),
                            ("roster", live["card"]["roster"], cap["card"]["roster"])):
                        if lv != cv:
                            mismatches.append({"stop": stop, "ord": ord_, "field": field,
                                               "captured": cv, "live": lv})
                per_stop[stop] = checked
                print(f"stop {stop} ({st['name']}): {checked} sampled steps compared "
                      f"(tour-order arrival over {tour_steps} steps)", flush=True)
            browser.close()
    finally:
        srv.terminate()

    total = sum(per_stop.values())
    print(f"SAMPLE: {total} steps " +
          ", ".join(f"stop {s}: {n}" for s, n in sorted(per_stop.items())))
    if page_errors:
        print("PAGE ERRORS:", page_errors[:5])
    if mismatches:
        print(f"MISMATCHES: {len(mismatches)}")
        for m in mismatches:
            print(f" - stop {m['stop']} ord {m['ord']} field {m['field']}")
            print(f"   captured: {m['captured']!r}")
            print(f"   live:     {m['live']!r}")
        print("VERDICT: NOT CERTIFIED — mismatches named above")
        return 1
    print("MISMATCHES: 0")
    print("VERDICT: CERTIFIED — the sample passes entire under tour-order arrival")
    return 0


if __name__ == "__main__":
    sys.exit(main())

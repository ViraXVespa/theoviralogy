#!/usr/bin/env python3
"""Standing capture mechanism for theoviralogy review media (converted from the
one-off script that produced Set 3, 2026-12-15; the conversion act of the
Mystics' determinism census, 2026-12-17).

Serves a theoviralogy build directory locally and captures its surfaces as
rendered states: every page at desktop and phone widths (full-page), plus the
graph's depth stops at desktop width with each stop's readout recorded.

Usage:
  capture-media.py <build-dir> <out-dir> [port]

Run with a Playwright-carrying python (the DepthDriver repo venv).
The capture is deterministic: same build, same frames. Judging the frames
(rendered vs shell, legibility) is not this script's act.
"""
import asyncio
import json
import subprocess
import sys
import time

PAGES = [("landing", "/"), ("graph", "/graph/"), ("covenings", "/covenings/"),
         ("study", "/study/"), ("mormons", "/mormons/")]
WIDTHS = [(1440, 900), (390, 844)]


async def capture(base, out):
    from playwright.async_api import async_playwright
    report = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h in WIDTHS:
            pg = await b.new_page(viewport={"width": w, "height": h})
            for name, path in PAGES:
                await pg.goto(base + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                fn = f"{name}-w{w}.png"
                await pg.screenshot(path=f"{out}/{fn}", full_page=True)
                report[fn] = "captured"
            await pg.close()
        pg = await b.new_page(viewport={"width": 1440, "height": 900})
        await pg.goto(base + "/graph/", wait_until="networkidle")
        await pg.wait_for_timeout(2500)
        stops = await pg.evaluate("""() => {
          const s = document.querySelector('#depthSlider');
          return s ? {min: s.min, max: s.max} : null;
        }""")
        if stops:
            btn = await pg.query_selector("#btnDepth")
            if btn:
                await btn.click()
                await pg.wait_for_timeout(600)
            for v in range(int(stops["min"]), int(stops["max"]) + 1):
                await pg.evaluate("""(v) => {
                  const s = document.querySelector('#depthSlider');
                  s.value = v;
                  s.dispatchEvent(new Event('input', {bubbles: true}));
                  s.dispatchEvent(new Event('change', {bubbles: true}));
                }""", v)
                await pg.wait_for_timeout(1800)
                readout = await pg.evaluate("""() => {
                  const r = document.querySelector('#depthReadout');
                  return r ? r.textContent.trim() : null;
                }""")
                fn = f"graph-depth{v}-w1440.png"
                await pg.screenshot(path=f"{out}/{fn}")
                report[fn] = readout
        await pg.close()
        await b.close()
    return report


def main():
    build_dir, out_dir = sys.argv[1], sys.argv[2]
    port = sys.argv[3] if len(sys.argv) > 3 else "8321"
    server = subprocess.Popen(
        [sys.executable, "-m", "http.server", port, "--directory", build_dir],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1)
        report = asyncio.run(capture(f"http://127.0.0.1:{port}", out_dir))
    finally:
        server.terminate()
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()

"""Session 7 reconciliation screening: ONE run, BOTH instruments.
Real Play-button click at default settings; poll the page's witness API
(window.__graph) and the DOM together, 2x per second for 75 seconds."""
import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28317/graph/"
OUT = "/home/hatch/workspace/theoviralogy/session7-editors"

PROBE = """() => {
  const vis = e => !!e && e.getBoundingClientRect().width > 0 && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden';
  const sliders = [...document.querySelectorAll('input[type=range]')].map(s => ({
    aria: (s.getAttribute('aria-label')||'').split('—')[0].trim(), val: +s.value, max: +s.max, vis: vis(s)}));
  const btns = [...document.querySelectorAll('button')].map(b => (b.getAttribute('aria-label')||b.innerText||'').trim()).filter(Boolean);
  const beat = (document.body.innerText.match(/Beat \\d+ of \\d+/) || [null])[0];
  const story = [...document.querySelectorAll('[class*=story], [class*=card]')].map(e => e.innerText.trim().slice(0,60)).filter(t => t.length > 3);
  let g = null;
  try { g = window.__graph ? JSON.parse(JSON.stringify(window.__graph, (k,v) => typeof v === 'function' ? undefined : v)) : 'absent'; }
  catch(e) { g = 'unserializable'; }
  if (g && typeof g === 'object') { const s = JSON.stringify(g); g = s.length > 400 ? s.slice(0,400) + '…' : s; }
  return {sliders, hasStop: btns.some(b => /stop/i.test(b)), hasPause: btns.some(b => /pause/i.test(b)), beat, story: story.slice(0,2), graph: g};
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1280, "height": 800})
    page.goto(BASE, wait_until="networkidle")
    page.wait_for_timeout(2500)
    print("PRE :", json.dumps(page.evaluate(PROBE))[:600])
    # real click on the real Play button
    play = page.locator("button[aria-label*='Play the evolution']")
    print("play buttons found:", play.count())
    play.first.click()
    rows = []
    for i in range(50):
        page.wait_for_timeout(1500)
        s = page.evaluate(PROBE)
        ph = next((x for x in s["sliders"] if "Playhead" in x["aria"]), {})
        tm = next((x for x in s["sliders"] if "Canon time" in x["aria"]), {})
        rows.append((round((i+1)*1.5, 1), ph.get("val"), ph.get("max"), tm.get("vis"), s["hasStop"], s["hasPause"], s["beat"], bool(s["story"])))
        print(f"t={rows[-1][0]:5}s playhead={ph.get('val')}/{ph.get('max')} timeVis={tm.get('vis')} stop={s['hasStop']} pause={s['hasPause']} beat={s['beat']!r} story={bool(s['story'])}")
        if i == 0:
            print("GRAPH API at t=1.5s:", s["graph"])
            page.screenshot(path=f"{OUT}/r-early.png")
        if i == 20:
            page.screenshot(path=f"{OUT}/r-mid.png")
    page.screenshot(path=f"{OUT}/r-late.png")
    b.close()
print("DONE")

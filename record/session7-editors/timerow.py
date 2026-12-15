"""The timerow experiment: Video A's protocol, both readings, one run.
Main graph, real #btnPlay click at default settings; every 2s for 60s read
#timerow's hidden property AND computed style AND box; then depth value 0."""
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:28317/graph/"

PROBE = """() => {
  const tr = document.querySelector('#timerow');
  const out = {timerow: 'absent'};
  if (tr) {
    const cs = getComputedStyle(tr);
    const r = tr.getBoundingClientRect();
    out.timerow = {hiddenProp: tr.hidden, display: cs.display, visibility: cs.visibility,
                   boxW: Math.round(r.width), boxH: Math.round(r.height),
                   cls: (tr.className||'').slice(0,60)};
  }
  const play = document.querySelector('#btnPlay');
  out.playLabel = play ? (play.getAttribute('aria-label')||play.innerText||'').trim().slice(0,30) : 'absent';
  const stop = document.querySelector('#btnStop');
  out.stop = stop ? {hiddenProp: stop.hidden, display: getComputedStyle(stop).display} : 'absent';
  const ph = [...document.querySelectorAll('input[type=range]')].find(s => (s.getAttribute('aria-label')||'').includes('Playhead'));
  out.playhead = ph ? {val: +ph.value, max: +ph.max} : 'absent';
  const sc = document.querySelector('#storycard');
  out.storyHidden = sc ? sc.hidden : 'absent';
  return out;
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1600, "height": 1000})
    page.goto(BASE, wait_until="networkidle")
    page.wait_for_timeout(2500)
    print("PRE:", page.evaluate(PROBE))
    page.click("#btnPlay")
    for i in range(30):
        page.wait_for_timeout(2000)
        s = page.evaluate(PROBE)
        print(f"t={ (i+1)*2:3}s timerow={s['timerow']} stop={s['stop']} playhead={s['playhead']} storyHidden={s['storyHidden']} play={s['playLabel']!r}")
    # depth value 0 reading
    page.evaluate("""() => { const b=document.querySelector('#btnStop'); if(b) b.click(); }""")
    page.wait_for_timeout(600)
    r = page.evaluate("""() => {
      const d = [...document.querySelectorAll('input[type=range]')].find(s => (s.getAttribute('aria-label')||'').includes('Depth'));
      const tog = [...document.querySelectorAll('button')].find(x => (x.getAttribute('aria-label')||'').includes('Depth —'));
      if (tog) tog.click();
      return d ? {val: d.value, max: d.max, min: d.min} : 'absent';
    }""")
    print("depth slider:", r)
    page.wait_for_timeout(500)
    r2 = page.evaluate("""() => {
      const d = [...document.querySelectorAll('input[type=range]')].find(s => (s.getAttribute('aria-label')||'').includes('Depth'));
      if (!d) return 'absent';
      d.focus(); d.value = '0';
      d.dispatchEvent(new Event('input', {bubbles:true})); d.dispatchEvent(new Event('change', {bubbles:true}));
      const ph = [...document.querySelectorAll('input[type=range]')].find(s => (s.getAttribute('aria-label')||'').includes('Playhead'));
      return {depthVal: d.value, playheadMax: ph ? +ph.max : 'absent'};
    }""")
    print("depth 0:", r2)
    b.close()
print("DONE")

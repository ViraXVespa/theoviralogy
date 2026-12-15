import json, sys
from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:28310/graph/"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1440,"height":900})
    pg.goto(URL)
    pg.wait_for_timeout(4000)
    out = pg.evaluate("""() => {
      const g = window.__graph || {};
      return {
        graphKeys: Object.keys(g),
        title: document.title,
        buttons: [...document.querySelectorAll('button')].map(b=>({id:b.id, text:b.textContent.trim().slice(0,30), aria:b.getAttribute('aria-label'), hidden:b.hidden, cls:b.className})),
        inputs: [...document.querySelectorAll('input')].map(i=>({id:i.id, type:i.type, min:i.min, max:i.max, value:i.value})),
        bodyTextStart: document.body.innerText.slice(0,600)
      }
    }""")
    print(json.dumps(out, indent=1)[:4000])
    b.close()

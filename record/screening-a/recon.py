import json, os, sys
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

URL = "https://viraxvespa.github.io/theoviralogy/graph/"

import socket, threading
_pu = urlparse(os.environ["https_proxy"])
_ip = socket.getaddrinfo(_pu.hostname, _pu.port, proto=socket.IPPROTO_TCP)[0][4][0]

def _relay():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 18080)); srv.listen(50)
    def pipe(a, b):
        try:
            while True:
                d = a.recv(65536)
                if not d: break
                b.sendall(d)
        except OSError: pass
        try: b.shutdown(socket.SHUT_WR)
        except OSError: pass
    def handle(c):
        try:
            fam = socket.AF_INET6 if ":" in _ip else socket.AF_INET
            u = socket.socket(fam, socket.SOCK_STREAM)
            u.connect((_ip, _pu.port))
            threading.Thread(target=pipe, args=(c, u), daemon=True).start()
            pipe(u, c)
        except OSError: pass
        c.close()
    while True:
        c, _ = srv.accept()
        threading.Thread(target=handle, args=(c,), daemon=True).start()

threading.Thread(target=_relay, daemon=True).start()
PROXY = {"server": "http://127.0.0.1:18080",
         "username": _pu.username, "password": _pu.password}
print("relay proxy up")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, proxy=PROXY)
    ctx = b.new_context(viewport={"width": 1600, "height": 1000}, ignore_https_errors=True)
    pg = ctx.new_page()
    pg.goto(URL, wait_until="networkidle")
    pg.wait_for_timeout(2500)
    info = pg.evaluate("""() => {
      const out = {title: document.title, buttons: [], inputs: [], sliders: [], texts: []};
      document.querySelectorAll('button').forEach(el => {
        out.buttons.push({id: el.id, cls: el.className, text: (el.textContent||'').trim().slice(0,60),
          aria: el.getAttribute('aria-label'), title: el.getAttribute('title'),
          visible: !!(el.offsetWidth || el.offsetHeight)});
      });
      document.querySelectorAll('input').forEach(el => {
        out.inputs.push({id: el.id, type: el.type, min: el.min, max: el.max, value: el.value,
          cls: el.className, visible: !!(el.offsetWidth || el.offsetHeight)});
      });
      document.querySelectorAll('[class*=depth i], [id*=depth i], [class*=story i], [id*=story i], [class*=caption i], [id*=caption i], [class*=card i], [id*=card i]').forEach(el => {
        out.texts.push({tag: el.tagName, id: el.id, cls: (el.className||'').toString().slice(0,80),
          text: (el.textContent||'').trim().slice(0,120), visible: !!(el.offsetWidth || el.offsetHeight)});
      });
      out.bodyTextStart = document.body.innerText.slice(0, 800);
      return out;
    }""")
    print(json.dumps(info, indent=1)[:6000])
    pg.screenshot(path="/home/hatch/workspace/theoviralogy/screening-a/frames/recon-initial.png")
    b.close()

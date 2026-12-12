#!/usr/bin/env python3
"""Checks the hub page at 1366, 820 and 390 px: no sideways scroll, every image loads, the pixel font
loads, no requests to other sites, no 4xx, a clean console. Saves full-page screenshots and the 404 page.

    python3 tests/check.py [outdir]        (from anywhere; serves this folder's parent on a free port)

Needs Python Playwright and Chrome (CHROME=/path, default /usr/bin/google-chrome).
"""
import sys, os, threading, functools, http.server
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1] if len(sys.argv) > 1 else 'hub-shots'; os.makedirs(out, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
fails = []
def ok(n, c, i=''): print(('PASS ' if c else 'FAIL ') + n, i); c or fails.append(n)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))
    for w, h in ((1366, 768), (820, 1000), (390, 844)):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
        errs, bad, ext = [], [], []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        pg.on('request', lambda r: not r.url.startswith(f'http://127.0.0.1:{port}') and ext.append(r.url))
        pg.on('response', lambda r: r.status >= 400 and bad.append(r.url))
        pg.goto(f'http://127.0.0.1:{port}/'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(300)
        ok(f'{w}: no sideways scroll', pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), pg.evaluate('document.documentElement.scrollWidth'))
        ok(f'{w}: images loaded', pg.evaluate('[...document.images].every(i => i.complete && i.naturalWidth > 0)'))
        ok(f'{w}: pixel font', pg.evaluate("document.fonts.check('16px PS2P')"))
        ok(f'{w}: no requests to other sites', not ext, ext[:3]); ok(f'{w}: no 4xx', not bad, bad[:3]); ok(f'{w}: console clean', not errs, errs[:3])
        pg.screenshot(path=f'{out}/hub-{w}.png', full_page=True); pg.close()
    pg = b.new_page(viewport={'width': 800, 'height': 600}); pg.goto(f'http://127.0.0.1:{port}/404.html'); pg.wait_for_load_state('networkidle'); pg.screenshot(path=f'{out}/404.png')
    b.close()
srv.shutdown()
print('RESULT', 'OK' if not fails else 'FAILED ' + ', '.join(fails))
sys.exit(1 if fails else 0)

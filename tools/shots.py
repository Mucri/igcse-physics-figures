"""Render each lesson at 1000px and 375px; report horizontal overflow; save full-page screenshots.
Image URLs are pointed at the local clone so figures show before the repo is public."""
import sys, re
from playwright.sync_api import sync_playwright
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plan import filename, REPO_RAW as REPO
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
LOCAL = "file://" + os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for a in sys.argv[1:]:
        n = int(a)
        src = open(os.path.join(OUT, filename(n))).read().replace(REPO, LOCAL)
        page_html = '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head><body style="margin:0">' + src + '</body></html>'
        tmp = os.path.join(OUT, '_preview_%d.html' % n)
        open(tmp, 'w').write(page_html)
        for w in (1000, 375):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto('file://' + tmp)
            pg.wait_for_timeout(400)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            broken = pg.evaluate("Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
            # open all details so answers are visible in the screenshot
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            pg.screenshot(path=os.path.join(OUT, 'shot_%02d_%d.png' % (n, w)), full_page=True)
            print(n, w, "scrollWidth", sw, "OK" if sw <= w else "OVERFLOW", "broken imgs:", broken)
            pg.close()
    b.close()

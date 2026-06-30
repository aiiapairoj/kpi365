import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = "file:///" + os.path.join(HERE, "poster.html").replace("\\", "/")
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

# device scale factor 2 -> 2800x3960 px, crisp print quality
SCALE = 2

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1400, "height": 2160}, device_scale_factor=SCALE)
    page = ctx.new_page()
    page.goto(HTML)
    # let fonts settle
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(600)

    for n, sel in [("1", "#page1"), ("2", "#page2")]:
        el = page.locator(sel)
        el.screenshot(path=os.path.join(OUT, f"poster_page{n}.png"), type="png")
        print(f"saved poster_page{n}.png")

    browser.close()
print("DONE")

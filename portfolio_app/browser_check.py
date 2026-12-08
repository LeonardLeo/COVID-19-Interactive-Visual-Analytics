"""Run browser checks on the extracted distribution, not the source tree."""
from pathlib import Path
import json
import base64
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from playwright.sync_api import sync_playwright

ROOT=Path.cwd()
OUT=ROOT/"browser-review"
OUT.mkdir(exist_ok=True)
def screenshot(page,name):
    page.screenshot(path=str(OUT/(name+".jpg")),type="jpeg",quality=85,full_page=True)

def check_width(page):
    sizes=page.evaluate("({width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth})")
    assert sizes["scroll"]<=sizes["width"]+2,sizes
    return sizes

def start():
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(ROOT/"dist"/PACKAGE) as archive:
            archive.extractall(tmp)
        process=subprocess.Popen([sys.executable,"app.py"],cwd=tmp,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            for _ in range(60):
                try:
                    with urllib.request.urlopen(URL,timeout=1) as r:
                        if r.status==200:break
                except OSError:time.sleep(.5)
            else:raise RuntimeError("Package server did not start.")
            with sync_playwright() as pw:
                browser=pw.chromium.launch(headless=True)
                review(browser)
                browser.close()
        finally:
            process.terminate()
            process.wait(timeout=10)

PACKAGE="COVID-19-Policy-and-Outcomes-Dashboard.zip"
URL="http://127.0.0.1:8050"
def review(browser):
    page=browser.new_page(viewport={"width":1440,"height":1000})
    page.route("**/*",lambda route: route.continue_() if route.request.url.startswith(URL) else route.abort())
    page.goto(URL)
    page.get_by_role("heading",name="COVID-19 Policy & Outcomes").wait_for()
    page.wait_for_function("document.querySelector('#map .js-plotly-plot')?.layout?.title?.text?.includes('Confirmed cases')")
    page.wait_for_function("document.querySelector('#trend .js-plotly-plot')?.data?.length > 0")
    page.wait_for_function("document.querySelector('#coverage')?.innerText?.includes('/')")
    page.wait_for_function("document.querySelectorAll('#map .choroplethlayer path').length > 100")
    page.wait_for_function("document.querySelector('#reporting .js-plotly-plot')?.data?.length === 3")
    assert "coursework" not in page.locator("body").inner_text().lower()
    desktop=check_width(page)
    screenshot(page,"desktop")
    page.locator("#metric").click()
    page.get_by_text("Stringency index (0–100)",exact=True).last.click()
    page.wait_for_function("document.querySelector('#map .js-plotly-plot')?.layout?.title?.text?.includes('Stringency index')")
    page.wait_for_function("document.querySelector('#observations tbody')?.innerText?.length > 0")
    page.locator("#region").click()
    page.get_by_text("Europe",exact=True).last.click()
    page.wait_for_function("document.querySelector('#map .js-plotly-plot')?.data?.[0]?.locations?.length < 70")
    page.wait_for_function("document.querySelectorAll('#map .choroplethlayer path').length > 20")
    page.wait_for_function("document.querySelector('#reporting .js-plotly-plot')?.data?.[0]?.y?.every(v => v <= 36)")
    screenshot(page,"filter")
    page.set_viewport_size({"width":390,"height":844})
    page.wait_for_timeout(400)
    mobile=check_width(page)
    screenshot(page,"mobile")
    print("BROWSER_CHECK "+json.dumps({"desktop":desktop,"mobile":mobile,"metric_filter":"pass","region_filter":"pass","packaged_application":"pass","offline_map":"pass"}))
    page.close()
    # Public, generated previews for the documentation commit.
    for name in ("desktop","filter","mobile"):
        encoded = base64.b64encode((OUT/(name+".jpg")).read_bytes()).decode("ascii")
        for start in range(0, len(encoded), 6000):
            print(f"PREVIEW_B64 {name} {start} {encoded[start:start+6000]}")

if __name__=='__main__':start()

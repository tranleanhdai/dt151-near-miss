"""Export the slide diagram with a transparent background using installed Edge."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
source = ROOT / "docs/diagrams/six_status_workflow.svg"
target = source.with_suffix(".png")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 720, "height": 1140}, device_scale_factor=2)
    page.goto(source.as_uri())
    assert page.locator("svg text").count() == 12
    page.locator("svg").screenshot(path=str(target), omit_background=True)
    browser.close()
print(target)

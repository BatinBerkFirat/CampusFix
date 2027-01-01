"""Render the current canonical HTML report to PDF with Chromium/Playwright.

Install playwright and its browser with:
  python -m pip install playwright
  python -m playwright install chromium
Optional CHROMIUM_PATH points at another Chromium executable.
"""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

base = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
    page = browser.new_page()
    page.goto((base / "report.html").as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready")
    missing = page.evaluate("[...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.src)")
    if missing:
        raise RuntimeError(f"Missing report images: {missing}")
    page.pdf(path=str(base.parent / "report.pdf"), prefer_css_page_size=True, print_background=True)
    browser.close()

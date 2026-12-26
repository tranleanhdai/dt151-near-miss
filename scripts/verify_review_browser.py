"""Verify the standalone report displays all rows and filters escaped source text."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1000})
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.goto((ROOT/'docs/literature/review_browser.html').as_uri())
    assert page.locator('tbody tr').count()==462
    page.locator('#q').fill('MED:34564088')
    assert page.locator('tbody tr:visible').count()==13
    page.locator('#q').fill('no_record_matches_this_query')
    assert page.locator('tbody tr:visible').count()==0
    page.locator('#q').fill('')
    assert page.locator('tbody tr:visible').count()==462
    page.screenshot(path=str(ROOT/'docs/literature/review_browser.png'))
    assert not errors,errors
    browser.close()
(ROOT/'docs/literature/browser_check.json').write_text(json.dumps({'status':'passed','rows':462,'checks':['all_rows','record_filter','empty_filter_result','reset_filter','no_page_errors'],'browser':'installed Edge, headless'}),encoding='utf-8')
print('Standalone literature browser: 5 checks passed.')

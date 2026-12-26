"""Exercise the actual offline evidence browser in installed Edge."""
import csv
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
with (ROOT/'literature/original_corpus/evidence.csv').open(encoding='utf-8-sig') as f:
    evidence=list(csv.DictReader(f))
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1000})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((ROOT/'docs/literature/original_corpus_browser.html').as_uri())
    assert page.locator('tbody tr:visible').count()==len(evidence)
    page.locator('#q').fill('bib175')
    assert page.locator('tbody tr:visible').count()==9
    page.locator('#q').fill('additional_support')
    summary=json.loads((ROOT/'literature/original_corpus/comparison_summary.json').read_text(encoding='utf-8'))
    assert page.locator('tbody tr:visible').count()==summary['additional_links']
    page.locator('#q').fill('no_record_matches_this_query')
    assert page.locator('tbody tr:visible').count()==0
    page.locator('#q').fill('')
    assert page.locator('tbody tr:visible').count()==len(evidence)
    assert not errors,errors
    page.screenshot(path=str(ROOT/'docs/literature/original_corpus_browser.png'))
    browser.close()
(ROOT/'docs/literature/original_corpus_browser_check.json').write_text(json.dumps(dict(status='passed',rows=len(evidence),checks=['all_rows','source_filter','comparison_filter','no_matches','reset','no_page_errors'],browser='installed Edge headless'),indent=2),encoding='utf-8')
print('Original corpus browser: 6 checks passed.')

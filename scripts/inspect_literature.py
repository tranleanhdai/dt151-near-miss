"""Read numbered source records for manual AI-assisted screening; no decisions by keywords."""
import json
import sys
from pathlib import Path
from lxml import html
ROOT=Path(__file__).resolve().parent.parent
run=ROOT/json.loads((ROOT/'literature/latest_search.json').read_text())['run']
records=[]
for page in sorted(run.glob('page_*.json')):
    records.extend(json.loads(page.read_text(encoding='utf-8'))['resultList']['result'])
for i in map(int,sys.argv[1].split(',')):
    r=records[i]
    abstract=r.get('abstractText','')
    if abstract:
        abstract=html.fromstring('<div>'+abstract+'</div>').text_content()
    print(f"\n[{i}] {r['source']}:{r['id']} | {r.get('pubYear')} | {r.get('pmcid','')} | {r['title']}\n{abstract or 'NO ABSTRACT'}")

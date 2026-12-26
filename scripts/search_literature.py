"""Public database adaptation: immutable raw pages and conservative screening queue."""
import csv
import hashlib
import json
import re
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT/'literature'
QUERY = '(TITLE_ABS:"reporting system" OR TITLE_ABS:"reporting program") AND (TITLE_ABS:incident OR TITLE_ABS:"adverse event" OR TITLE_ABS:error OR TITLE_ABS:"near miss" OR TITLE_ABS:"sentinel event" OR TITLE_ABS:"safety accident" OR TITLE_ABS:confidential OR TITLE_ABS:"close call" OR TITLE_ABS:"near accident" OR TITLE_ABS:"accident precursor" OR TITLE_ABS:precursor) AND PUB_TYPE:review AND LANG:eng'

def main():
    run = BASE/'searches'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    run.mkdir(parents=True, exist_ok=False)
    cursor, records, pages = '*', [], []
    while True:
        params = dict(query=QUERY, format='json', resultType='core', pageSize=1000, cursorMark=cursor)
        url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urllib.parse.urlencode(params)
        data = urllib.request.urlopen(url, timeout=60).read()
        name = f'page_{len(pages)+1:03}.json'
        (run/name).write_bytes(data)
        response = json.loads(data)
        batch = response['resultList']['result']
        pages.append(dict(file=name,url=url,sha256=hashlib.sha256(data).hexdigest(),records=len(batch)))
        records.extend(batch)
        next_cursor = response.get('nextCursorMark')
        if not batch or not next_cursor or next_cursor == cursor or len(records) >= response['hitCount']:
            break
        cursor = next_cursor
    seen, rows, duplicates = {}, [], []
    for rec in records:
        doi = rec.get('doi','').lower().strip().removeprefix('https://doi.org/')
        key = 'doi:'+doi if doi else 'title:'+re.sub(r'\W+', '',rec.get('title','').casefold())+':'+str(rec.get('pubYear',''))
        rid = rec['source']+':'+rec['id']
        if key in seen:
            duplicates.append(dict(record_id=rid,duplicate_of=seen[key],key=key))
            continue
        seen[key] = rid
        rows.append(dict(record_id=rid,title=rec.get('title',''),year=rec.get('pubYear',''),doi=doi,
            pmcid=rec.get('pmcid',''),open_access=rec.get('isOpenAccess',''),
            abstract_available=bool(rec.get('abstractText')), decision='pending_title_abstract_review',
            reason='Retrieved by adapted query; eligibility not inferred from keyword match',
            full_text_decision='not_reviewed',reviewer='',source_record='https://europepmc.org/article/'+rec['source']+'/'+rec['id']))
    with (run/'screening_queue.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (run/'duplicates.json').write_text(json.dumps(duplicates,indent=2),encoding='utf-8')
    manifest=dict(database='Europe PMC',adaptation=True,query=QUERY,search_time_utc=datetime.now(timezone.utc).isoformat(),
        original_databases_executed=False,scope='title/abstract; English review filter; no date limit; keywords field not replicated',
        api_hit_count=response['hitCount'],retrieved=len(records),unique=len(rows),duplicates=len(duplicates),
        screening_pending=len(rows),full_text_included=None,pages=pages)
    assert len(records)==response['hitCount'], 'Incomplete pagination'
    (run/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    (BASE/'latest_search.json').write_text(json.dumps({'run':run.relative_to(ROOT).as_posix()},indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in manifest.items() if k!='pages'},indent=2))

if __name__=='__main__':
    main()

"""Try declared publisher/Bookshelf routes; a 200 landing page is not full-text access."""
import csv
import hashlib
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from lxml import html
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/review'
RAW=json.loads((ROOT/'literature/searches/20261012T035515864421Z/page_001.json').read_text(encoding='utf-8'))['resultList']['result']
def probe(row):
    urls=RAW[int(row['source_index'])].get('fullTextUrlList',{}).get('fullTextUrl',[])
    urls=sorted(urls,key=lambda x:x.get('availabilityCode')=='S')
    candidates=[u['url'] for u in urls if u.get('documentStyle') in ('html','pdf','doi')][:2]
    results=[]
    for url in candidates:
        result=dict(record_id=row['record_id'],url=url,checked_at_utc=datetime.now(timezone.utc).isoformat())
        try:
            response=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'DT151 literature review research'}),timeout=20)
            data=response.read()
            suffix='.pdf' if data.startswith(b'%PDF') else '.html'
            filename=row['record_id'].replace(':','_')+'_'+hashlib.sha256(url.encode()).hexdigest()[:8]+suffix
            (BASE/'access_cache'/filename).write_bytes(data)
            result.update(status='downloaded_requires_content_check',http_status=response.status,final_url=response.url,
                file='access_cache/'+filename,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
            if suffix=='.html':
                doc=html.fromstring(data)
                result['title']=' '.join(doc.xpath('//title/text()'))
        except Exception as e:result.update(status='request_failed',error=str(e))
        results.append(result)
    return results or [dict(record_id=row['record_id'],status='no_declared_route')]
def main():
    (BASE/'access_cache').mkdir(exist_ok=True)
    access=json.loads((BASE/'fulltext_access.json').read_text(encoding='utf-8'))
    unresolved={a['record_id'] for a in access if a['status']!='retrieved'}
    rows=[r for r in csv.DictReader((BASE/'screening_decisions.csv').open(encoding='utf-8-sig')) if r['record_id'] in unresolved]
    with ThreadPoolExecutor(max_workers=3) as pool:result=[x for group in pool.map(probe,rows) for x in group]
    (BASE/'publisher_access_attempts.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=True,indent=2))
if __name__=='__main__':main()

"""Record bounded public landing-page access attempts for unresolved sources.

An HTML response is not automatically classified as full text.
"""
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from lxml import html
from fetch_original_corpus import BASE

EXTRA = {
    'bib129': ['https://doi.org/10.4103/aihb.aihb_80_20'],
    'bib175': ['https://doi.org/10.20473/jaki.v9i2.2021.210-217'],
}

def probe(row):
    rid = row['record_id']
    if row['status'] == 'fulltext_retrieved':
        return dict(record_id=rid, status='already_retrieved', attempts=[])
    data=json.loads((BASE/'cache'/(rid+'.search.json')).read_text(encoding='utf-8'))
    urls=EXTRA.get(rid, [])[:]
    for m in data.get('resultList',{}).get('result',[])[:1]:
        urls += [u['url'] for u in m.get('fullTextUrlList',{}).get('fullTextUrl',[])]
    if row['doi']:
        urls.append('https://doi.org/'+row['doi'])
    attempts=[]
    for n,url in enumerate(dict.fromkeys(urls)):
        if n>=2: break
        result=dict(url=url, outcome='unassessed')
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'DT151-academic-reproduction/1.0'})
            with urllib.request.urlopen(req, timeout=15) as response:
                raw=response.read(2_000_000)
                result.update(final_url=response.url, http_status=response.status, bytes_read=len(raw))
            (BASE/'cache'/f'{rid}.probe{n}.bin').write_bytes(raw)
            if raw.startswith(b'%PDF'):
                result['outcome']='pdf_candidate_requires_identity_check'
            else:
                tree=html.fromstring(raw)
                title=' '.join(tree.xpath('//title/text()'))
                result.update(title=title, outcome='landing_page_requires_fulltext_check')
                result['pdf_links']=tree.xpath('//meta[@name="citation_pdf_url"]/@content')
                if any(s in title.lower() for s in ('just a moment','access denied','captcha')):
                    result['outcome']='access_challenge'
        except Exception as exc:
            result.update(outcome='access_failed',error=str(exc))
        attempts.append(result)
    return dict(record_id=rid,status='attempted' if attempts else 'no_resolved_public_url',attempts=attempts)

def main():
    rows=json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']
    with ThreadPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(probe,rows))
    (BASE/'publisher_access_attempts.json').write_text(json.dumps(dict(checked_at_utc=datetime.now(timezone.utc).isoformat(),records=results),ensure_ascii=False,indent=2),encoding='utf-8')
    for r in results:
        if r['attempts']:print(r['record_id'], [(a['outcome'],a.get('pdf_links',[])) for a in r['attempts']])

if __name__=='__main__':main()

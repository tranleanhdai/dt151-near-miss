"""Retrieve public OA XML; absent access is unresolved, never an exclusion reason."""
import csv
import hashlib
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from lxml import etree

ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/review'
def fetch(row):
    result=dict(record_id=row['record_id'],source_index=row['source_index'],pmcid=row['pmcid'],
        url='',status='no_pmc_identifier',error='',sha256='',license='',retrieved_at_utc='')
    if not row['pmcid']: return result
    path=BASE/'fulltexts'/(row['pmcid']+'.xml')
    url='https://www.ebi.ac.uk/europepmc/webservices/rest/'+row['pmcid']+'/fullTextXML'
    result['url']=url
    try:
        data=path.read_bytes() if path.exists() else urllib.request.urlopen(url,timeout=35).read()
        tree=etree.fromstring(data,etree.XMLParser(resolve_entities=False,no_network=True))
        assert tree.tag=='article' and tree.find('body') is not None, 'Response is not article full text'
        if not path.exists():path.write_bytes(data)
        result.update(status='retrieved',sha256=hashlib.sha256(data).hexdigest(),
            license=' '.join(' '.join(e.itertext()) for e in tree.findall('.//license')),
            retrieved_at_utc=datetime.now(timezone.utc).isoformat())
        paragraphs=[]
        for n,p in enumerate(tree.xpath('./body//p')):
            sections=[' '.join(s.find('title').itertext()) for s in p.iterancestors('sec') if s.find('title') is not None]
            paragraphs.append(dict(locator=f'body_p_{n+1:04}',xpath=tree.getroottree().getpath(p),section=' > '.join(reversed(sections)),text=' '.join(' '.join(p.itertext()).split())))
        (BASE/'fulltexts'/(row['pmcid']+'.paragraphs.json')).write_text(json.dumps(paragraphs,ensure_ascii=False,indent=2),encoding='utf-8')
    except Exception as e:
        result.update(status='retrieval_failed',error=str(e))
    return result
def main():
    (BASE/'fulltexts').mkdir(exist_ok=True)
    rows=[r for r in csv.DictReader((BASE/'screening_decisions.csv').open(encoding='utf-8-sig')) if r['decision']=='retrieve_full_text']
    with ThreadPoolExecutor(max_workers=3) as pool: results=list(pool.map(fetch,rows))
    (BASE/'fulltext_access.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps([{k:r[k] for k in ('source_index','pmcid','status','error')} for r in results],indent=2))
if __name__=='__main__': main()

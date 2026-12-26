"""Resolve the published 37-source corpus, without substituting search results.

Only DOI or exact normalized title matches are accepted automatically. Full-text
availability is not an inclusion criterion. Responses are cached for audit.
"""
import csv
import hashlib
import json
import re
import unicodedata
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from lxml import etree

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
API = 'https://www.ebi.ac.uk/europepmc/webservices/rest/'

def norm(value):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', value).lower())

def cached(url, path):
    if path.exists():
        return path.read_bytes()
    req = urllib.request.Request(url, headers={'User-Agent': 'DT151-academic-reproduction/1.0'})
    data = urllib.request.urlopen(req, timeout=30).read()
    path.write_bytes(data)
    return data

def fetch(row):
    result = dict(row, resolved=False, status='unresolved', pmcid='', source_url='',
                  match_method='', sha256='', error='', paragraphs=0)
    rid = row['record_id']
    try:
        query = 'DOI:"' + row['doi'] + '"' if row['doi'] else 'TITLE:"' + row['title'].replace('"', '') + '"'
        url = API + 'search?' + urllib.parse.urlencode(dict(query=query, format='json', resultType='core', pageSize=100))
        data = cached(url, BASE / 'cache' / (rid + '.search.json'))
        matches = json.loads(data).get('resultList', {}).get('result', [])
        result['query_url'] = url
        result['metadata_sha256'] = hashlib.sha256(data).hexdigest()
        accepted = [m for m in matches if (row['doi'] and m.get('doi', '').lower() == row['doi'].lower()) or norm(m.get('title', '')) == norm(row['title'])]
        if not accepted:
            result['candidates'] = [dict(title=m.get('title'), id=m.get('id'), doi=m.get('doi')) for m in matches[:5]]
            return result
        m = sorted(accepted, key=lambda m: bool(m.get('pmcid')), reverse=True)[0]
        result.update(resolved=True, status='metadata_only', matched_title=m['title'], matched_year=m.get('pubYear'),
                      matched_doi=m.get('doi', ''), pmcid=m.get('pmcid', ''),
                      match_method='exact_doi' if row['doi'] and m.get('doi', '').lower() == row['doi'].lower() else 'exact_normalized_title')
        if not result['pmcid']:
            return result
        pmc = result['pmcid']
        url = API + pmc + '/fullTextXML'
        result['source_url'] = url
        local = ROOT / 'literature/review/fulltexts' / (pmc + '.xml')
        dest = BASE / 'fulltexts' / (rid + '.xml')
        data = local.read_bytes() if local.exists() else cached(url, dest)
        tree = etree.fromstring(data, etree.XMLParser(resolve_entities=False, no_network=True))
        if tree.tag != 'article' or tree.find('body') is None:
            raise ValueError('Not an article with a full-text body')
        dest.write_bytes(data)
        paragraphs = []
        for n, p in enumerate(tree.xpath('./body//p'), 1):
            sections = [' '.join(s.find('title').itertext()) for s in p.iterancestors('sec') if s.find('title') is not None]
            paragraphs.append(dict(locator=f'body_p_{n:04}', xpath=tree.getroottree().getpath(p),
                                   section=' > '.join(reversed(sections)), text=' '.join(' '.join(p.itertext()).split())))
        (BASE / 'fulltexts' / (rid + '.paragraphs.json')).write_text(json.dumps(paragraphs, ensure_ascii=False, indent=2), encoding='utf-8')
        result.update(status='fulltext_retrieved', sha256=hashlib.sha256(data).hexdigest(), paragraphs=len(paragraphs),
                      license=' '.join(' '.join(e.itertext()) for e in tree.findall('.//license')))
    except Exception as exc:
        result.update(status='retrieval_failed' if result['resolved'] else 'resolution_failed', error=str(exc))
    return result

def main():
    for name in ('cache', 'fulltexts'):
        (BASE / name).mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((ROOT / 'literature/published_corpus.csv').open(encoding='utf-8-sig')))
    assert len(rows) == 37 and len({r['record_id'] for r in rows}) == 37
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(fetch, rows))
    output = dict(retrieved_at_utc=datetime.now(timezone.utc).isoformat(),
                  scope='Published Table A2 corpus; availability audit, not an independent search or screening', records=results)
    (BASE / 'access_manifest.json').write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8')
    for row in results:
        print(row['record_id'], row['status'], row['pmcid'], row['paragraphs'], row['error'])

if __name__ == '__main__':
    main()

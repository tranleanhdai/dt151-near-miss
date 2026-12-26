"""Public publisher/repository fallbacks; preserve the first API audit."""
import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from lxml import html
from fetch_original_corpus import BASE, ROOT, cached

PDFS = {
    'bib174': 'https://www.ucl.ac.uk/anaesthesia/sites/anaesthesia/files/mahajan-2010.pdf',
    'bib92': 'https://publish.kne-publishing.com/index.php/FEM/article/download/10441/9870/',
    'bib23': 'https://www.dcs.gla.ac.uk/~johnson/book/C_Johnson_Accident_Book.pdf',
    'bib95': 'https://www.air.org/sites/default/files/2021-06/review_of_sel_aviation_0.pdf',
    'bib171': 'https://cdr.lib.unc.edu/downloads/1n79hd72m',
    'bib113': 'https://academic.oup.com/intqhc/article-pdf/28/1/2/17487720/mzv100.pdf',
    'bib81': 'https://qualitysafety.bmj.com/content/qhc/25/2/71.full.pdf',
    'bib165': 'https://www.ijrte.org/wp-content/uploads/papers/v8i1C2/A11380581C219.pdf',
    'bib175': 'https://e-journal.unair.ac.id/JAKI/article/download/26962/16334',
}

def fallback(row):
    r = dict(row)
    if r['status'] == 'fulltext_retrieved':
        r.setdefault('format', 'xml')
        return r
    rid = r['record_id']
    if not r['pmcid'] and rid not in PDFS:
        return r
    try:
        url = PDFS.get(rid) or ('https://pmc.ncbi.nlm.nih.gov/articles/' + r['pmcid'] + '/')
        fmt = 'pdf' if rid in PDFS else 'html'
        path = BASE / 'cache' / (rid + '.' + fmt)
        data = cached(url, path)
        if fmt == 'html':
            tree = html.fromstring(data)
            body = tree.xpath('//section[contains(concat(" ", normalize-space(@class), " "), " main-article-body ")]')
            if len(body) != 1:
                raise ValueError('No PMC full-text body; possible access challenge')
            paras = []
            for n, p in enumerate(body[0].xpath('.//p'), 1):
                headings = []
                for sec in p.iterancestors('section'):
                    h = sec.xpath('./h2|./h3|./h4')
                    if h:
                        headings.append(' '.join(h[0].itertext()))
                paras.append(dict(locator=f'html_p_{n:04}', xpath=tree.getroottree().getpath(p),
                                  section=' > '.join(reversed(headings)), text=' '.join(' '.join(p.itertext()).split())))
            r['matched_fulltext_title'] = tree.xpath('//meta[@name="citation_title"]/@content')
        else:
            if not data.startswith(b'%PDF'):
                raise ValueError('Not a PDF')
            try:
                import pymupdf
            except ImportError:
                sys.path.insert(0, str(ROOT / 'experiments/scratch/pdf_tools'))
                import pymupdf
            doc = pymupdf.open(stream=data, filetype='pdf')
            paras = []
            for page_no, page in enumerate(doc, 1):
                for block_no, block in enumerate(page.get_text('blocks'), 1):
                    if not block[4].strip():
                        continue
                    paras.append(dict(locator=f'page_{page_no:04}_block_{block_no:03}', page=page_no,
                                      block=block_no, section=f'PDF page {page_no}', text=' '.join(block[4].split())))
            r['pages'] = len(doc)
            r['identity_validation'] = 'pending_title_page_inspection'
        if not paras:
            raise ValueError('No text extracted')
        (BASE / 'fulltexts' / (rid + '.' + fmt)).write_bytes(data)
        (BASE / 'fulltexts' / (rid + '.paragraphs.json')).write_text(json.dumps(paras, ensure_ascii=False, indent=2), encoding='utf-8')
        r.update(status='fulltext_retrieved', format=fmt, source_url=url, sha256=hashlib.sha256(data).hexdigest(), paragraphs=len(paras), error='', access_route='public_fallback')
    except Exception as exc:
        r['fallback_error'] = str(exc)
    return r

def main():
    prior = BASE / 'availability.json'
    manifest = json.loads((BASE / 'access_manifest.json').read_text(encoding='utf-8'))
    if prior.exists():
        previous={r['record_id']:r for r in json.loads(prior.read_text(encoding='utf-8'))['records']}
        manifest['records']=[previous[r['record_id']] if previous.get(r['record_id'],{}).get('status')=='fulltext_retrieved' else r for r in manifest['records']]
    with ThreadPoolExecutor(max_workers=4) as pool:
        manifest['records'] = list(pool.map(fallback, manifest['records']))
    (BASE / 'availability.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    for r in manifest['records']:
        print(r['record_id'], r['status'], r.get('format', ''), r.get('paragraphs', 0), r.get('fallback_error', ''))

if __name__ == '__main__':
    main()

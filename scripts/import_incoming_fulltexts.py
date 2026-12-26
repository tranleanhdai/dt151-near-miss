"""Import identity-checked user PDFs without inventing download provenance."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
sys.path.insert(0, str(ROOT / 'experiments/scratch/pdf_tools'))
import pymupdf

SOURCES = {
    'bib147': ('A review of medical error*', 'cross-level systems', 20),
    'bib174': ('Critical incident reporting*', 'R. P. Mahajan', 7),
    'bib113': ('intqhc_Incident*', '10.1093/intqhc/mzv100', 12),
    'bib118': ('bib118_candidate', 'Elena Lopez-Gonzalez', 13),
    'bib169': ('bib169_candidate', 'A Tale of Two Stories', 87),
    'bib130': ('Barriers to Incident Reporting_Accepted*', 'Moataz Mohamed Maamoun Hamed', 43),
}

def main():
    manifest = json.loads((BASE / 'availability.json').read_text(encoding='utf-8'))
    records = {r['record_id']: r for r in manifest['records']}
    audit = []
    for rid, (pattern, identity, pages) in SOURCES.items():
        matches = list((ROOT / 'literature/incoming').glob(pattern + '.pdf'))
        if len(matches) != 1:
            raise ValueError(f'{rid}: expected one input, found {len(matches)}')
        source = matches[0]
        data = source.read_bytes()
        doc = pymupdf.open(stream=data, filetype='pdf')
        if len(doc) != pages or identity.lower() not in doc[0].get_text().lower():
            raise ValueError(f'{rid}: identity/page check failed')
        paras = []
        for pno, page in enumerate(doc, 1):
            for bno, block in enumerate(page.get_text('blocks'), 1):
                if block[4].strip():
                    paras.append(dict(locator=f'page_{pno:04}_block_{bno:03}', page=pno,
                                      block=bno, section=f'PDF page {pno}', text=' '.join(block[4].split())))
        target = BASE / 'fulltexts' / f'{rid}.pdf'
        digest = hashlib.sha256(data).hexdigest()
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() != digest:
            raise ValueError(f'{rid}: refusing to replace different source')
        target.write_bytes(data)
        target.with_suffix('.paragraphs.json').write_text(json.dumps(paras, ensure_ascii=False, indent=2), encoding='utf-8')
        row = records[rid]
        row.update(status='fulltext_retrieved', format='pdf', pages=pages,
                   paragraphs=len(paras), sha256=digest, source_url='', error='', fallback_error='',
                   access_route='user_supplied_pdf', identity_validation='title_author_or_doi_and_page_count_checked',
                   incoming_path=source.relative_to(ROOT).as_posix(),
                   provenance_note='User supplied on 2026-10-26; original download URL and license not supplied; local research use, no redistribution grant inferred.')
        if rid in ('bib118', 'bib169'):
            attempts = json.loads((ROOT / 'literature/incoming/retrieval_attempts_20261026.json').read_text(encoding='utf-8'))
            attempt = next(x for x in attempts if x['record_id'] == rid)
            if digest != attempt['sha256']:
                raise ValueError('Downloaded source changed')
            row.update(source_url=attempt['url'], access_route='public_web_search',
                       provenance_note='Downloaded 2026-10-26; publicly accessible copy; redistribution license not established.')
            if rid == 'bib169':
                if 'Incident Reporting Systems in Medicine' not in doc[63].get_text():
                    raise ValueError('Missing target appendix')
                row['identity_validation'] = 'Billings target appendix starts on PDF page 64 within complete host report; not the whole report as coding unit'
        if rid == 'bib130':
            row.update(source_url='https://nottingham-repository.worktribe.com/output/5312825/barriers-to-incident-reporting-among-nurses-a-qualitative-systematic-review',
                       provenance_note='User supplied 2026-10-26 after opening the Nottingham repository link; accepted manuscript, 43 PDF pages; title and authors checked. Repository landing URL recorded from conversation; redistribution license not established.',
                       manuscript_version='accepted_manuscript')
        audit.append(dict(record_id=rid, pages=pages, sha256=digest, input=row['incoming_path'],
                          source_url_status='recorded' if row['source_url'] else 'unknown', coding_status='pending'))
    (BASE / 'availability.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    (BASE / 'incoming_intake_20261026.json').write_text(json.dumps(dict(imported_at_utc=datetime.now(timezone.utc).isoformat(), records=audit), ensure_ascii=False, indent=2), encoding='utf-8')
    with (ROOT / 'literature/published_corpus.csv').open(encoding='utf-8-sig', newline='') as f:
        corpus = list(csv.DictReader(f))
    missing = [r for r in corpus if records[r['record_id']]['status'] != 'fulltext_retrieved']
    with (BASE / 'missing_fulltexts_for_user.csv').open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['record_id','title','year','doi','citation'], extrasaction='ignore')
        w.writeheader(); w.writerows(missing)
    print(json.dumps({'imported': len(audit), 'available': len(records)-len(missing), 'missing': len(missing)}))

if __name__ == '__main__':
    main()

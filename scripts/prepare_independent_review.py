"""Create blank coding sheets without prior AI or published cell labels."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
OUT = BASE / 'independent_review'
FIELDS = ['record_id', 'theme', 'reviewer_id', 'reviewer_kind', 'decision',
          'scope', 'locator', 'rationale', 'source_sha256', 'completed_at',
          'prior_labels_seen']


def main():
    OUT.mkdir(exist_ok=True)
    records = json.loads((BASE / 'availability.json').read_text(encoding='utf-8'))['records']
    available = sorted((r for r in records if r['status'] == 'fulltext_retrieved'), key=lambda r: r['record_id'])
    protocol = (BASE / 'protocol.md').read_text(encoding='utf-8')
    table = protocol.split('## Codebook vận hành')[1].split('## Chỉ số')[0].strip()
    themes = [line.split('|')[1].strip() for line in table.splitlines()[2:] if line.startswith('|')]
    # Only regenerate blank templates; never overwrite returned reviewer sheets.
    for reviewer in ('A', 'B'):
        with (OUT / f'blank_reviewer_{reviewer}.csv').open('w', encoding='utf-8-sig', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            for record in available:
                for theme in themes:
                    writer.writerow(dict(record_id=record['record_id'], theme=theme,
                                         source_sha256=record['sha256']))
    with (OUT / 'sources.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['record_id', 'title', 'year', 'source_url', 'source_sha256', 'local_fulltext'])
        writer.writeheader()
        for r in available:
            writer.writerow(dict(record_id=r['record_id'], title=r['title'], year=r['year'],
                                 source_url=r['source_url'], source_sha256=r['sha256'],
                                 local_fulltext=f"../fulltexts/{r['record_id']}.{r.get('format', 'xml')}"))
    refinements = '- Case-focused' + protocol.split('- Case-focused', 1)[1].split('Ô `needs_more_evidence`')[0]
    (OUT / 'codebook.md').write_text('# Codebook dùng chung\n\n' + table + '\n\n' +
        refinements + '\n', encoding='utf-8')
    manifest = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.iterdir()
                if p.name.startswith('blank_') or p.name in {'sources.csv', 'codebook.md'}}
    (OUT / 'manifest.json').write_text(json.dumps(dict(documents=len(available), themes=len(themes),
        cells_per_reviewer=len(available)*len(themes), completed_reviews=0,
        prior_cell_labels_included=False, hashes=manifest), indent=2), encoding='utf-8')
    print(f'{len(available)} documents x {len(themes)} themes; blank sheets only')


if __name__ == '__main__':
    main()

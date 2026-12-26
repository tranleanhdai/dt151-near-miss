"""Reconstruct published Table A2; never substitute this for independent screening."""
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from lxml import html

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature'
SOURCE = BASE / 'sources/ebert_2025.html'
URL = 'https://oup.silverchair-cdn.com/article-minimal/8238596'

def clean(element):
    return ' '.join(element.text_content().split()).replace('\ufffd', ' ').strip()

def write_csv(name, rows):
    with (BASE / name).open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def main():
    doc = html.fromstring(SOURCE.read_bytes())
    tables = [t for t in doc.xpath('//table') if clean(t).startswith('Literature/theme')]
    assert tables, 'Missing Table A2'
    # Publisher repeats the same table for alternate layouts; compare data, not markup.
    matrices = [[[clean(c) for c in row.xpath('./td')] for row in t.xpath('./tbody/tr')] for t in tables]
    assert all(m == matrices[0] for m in matrices), 'Conflicting table copies'
    headers = [clean(h).rstrip(' .') for h in tables[0].xpath('./thead/tr/th')][1:]
    assert len(headers) == 14
    records, edges, matrix = [], [], []
    seen = set()
    for cells in matrices[0]:
        assert len(cells) == 15, cells
        number = cells[0].strip('[] ')
        if number == 'Total':
            totals = cells[1:]
            continue
        assert number.isdigit() and number not in seen
        seen.add(number)
        ref = doc.get_element_by_id('ref-auto-bib' + number)
        def field(css):
            nodes = ref.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," ' + css + ' ")]')
            return clean(nodes[0]) if nodes else ''
        links = ref.xpath('.//a[starts-with(@href,"https://doi.org/")]/@href')
        doi = links[0].removeprefix('https://doi.org/').lower() if links else ''
        records.append(dict(record_id='bib'+number, title=field('article-title') or field('source'), year=field('year'), doi=doi,
            citation=field('mixed-citation-compatibility'), provenance='published_Table_A2',
            independent_screening='not_performed', full_text_review='not_performed', evidence_locator='Table A2; reference '+number))
        row = dict(record_id='bib'+number)
        for theme, marker in zip(headers, cells[1:]):
            assert marker in ('', 'x'), marker
            row[theme] = int(marker == 'x')
            if marker:
                edges.append(dict(record_id='bib'+number, theme=theme, evidence_locator='Table A2, reference '+number+', column '+theme,
                    coding_origin='authors_published_mapping_not_independent_coding'))
        matrix.append(row)
    write_csv('published_corpus.csv', records)
    write_csv('published_theme_matrix.csv', matrix)
    write_csv('published_theme_evidence.csv', edges)
    counts = Counter(e['theme'] for e in edges)
    assert [counts[h] for h in headers] == [int(v) for v in totals], 'Published totals mismatch'
    summary = dict(status='published_table_reconstruction_only', generated_at_utc=datetime.now(timezone.utc).isoformat(),
        source_url=URL, source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        records=len(records), themes=len(headers), theme_assignments=len(edges), theme_counts=dict(counts),
        duplicate_layout_copies=len(tables), independent_search_records=None, independently_included_full_texts=None)
    (BASE/'reconstruction_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=True,indent=2))

if __name__ == '__main__':
    main()

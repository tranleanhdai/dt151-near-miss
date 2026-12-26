"""Versioned targeted reading supplement; does not overwrite the audited v2 corpus."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
# Manually interpreted passages, selected before comparison in this script.
CODES = [
 ('bib147','Standardization','page_0003_block_007','Define reportable events and use error taxonomies to make reporting consistent.'),
 ('bib147','Confidentiality','page_0005_block_006','Anonymous or confidential reporting protects reporters, but anonymity limits follow-up.'),
 ('bib147','Feedback','page_0011_block_005','Return report status and corrective-action information to demonstrate usefulness.'),
 ('bib147','Ease of use','page_0017_block_009','Usability, low time burden and fit with workflow contribute to reporting success.'),
 ('bib174','Competence','page_0002_block_007','Specialty and human-performance experts should jointly interpret reports.'),
 ('bib174','Standardization','page_0002_block_014','National and local analyses should use a standardized framework.'),
 ('bib174','Feedback','page_0002_block_008','Return learning to management and frontline staff to sustain participation.'),
 ('bib113','Confidentiality','page_0008_block_006','Confidentiality should coexist with dialogue needed for additional incident information.'),
 ('bib113','Impunity','page_0008_block_006','Non-punitive reporting is identified as a condition promoting reporting.'),
 ('bib113','Voluntariness','page_0008_block_006','Voluntary reporting serves learning despite possible under-reporting.'),
 ('bib113','Standardization','page_0008_block_008','Use common terminology and classification for consistent causal analysis.'),
 ('bib113','Feedback','page_0008_block_009','Feedback should communicate vulnerabilities and corrective action to reporters and staff.'),
 ('bib113','Ease of use','page_0008_block_012','Reporting forms should be clear, easy and quick to complete.'),
]

def main():
    rows = []
    for rid, theme, locator, rationale in CODES:
        raw = BASE / 'fulltexts' / (rid + '.pdf')
        paragraphs = json.loads(raw.with_suffix('.paragraphs.json').read_text(encoding='utf-8'))
        p = next(x for x in paragraphs if x['locator'] == locator)
        rows.append(dict(record_id=rid, theme=theme, locator=locator, pdf_page=p['page'],
                         paraphrase=rationale, source_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),
                         paragraph_sha256=hashlib.sha256(p['text'].encode()).hexdigest(),
                         review_status='provisional_single_AI_targeted_nonblind', human_validation='pending'))
    out = BASE / 'supplement_20261026'; out.mkdir(exist_ok=True)
    with (out / 'evidence.csv').open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with (ROOT / 'literature/published_theme_matrix.csv').open(encoding='utf-8-sig', newline='') as f:
        published = {r['record_id']: r for r in csv.DictReader(f)}
    matched = sum(published[r['record_id']][r['theme']] == '1' for r in rows)
    summary = dict(documents=3, provisional_links=len(rows), shared_with_published=matched,
                   additional_links=len(rows)-matched, unassessed_cells=42-len(rows),
                   merged_into_audited_v2=False, accuracy=None, kappa=None,
                   limitation='Targeted reading of selected body passages, not complete 14-theme assessment or independent review.')
    (out / 'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps(summary))

if __name__ == '__main__':
    main()

"""Preserve and check AI_01 revision; this is not another blind reviewer."""
import csv
import hashlib
import json
import re
from pathlib import Path
from compare_independent_review import read_sheet

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
OUT = BASE / 'independent_review/returned_AI_01_v2'


def main():
    original, _ = read_sheet(BASE/'independent_review/returned_AI_01/submitted.csv')
    path = ROOT/'reviewer_AI_revised_v2.csv'
    revised, _ = read_sheet(path)
    assert original.keys() == revised.keys()
    OUT.mkdir(exist_ok=True)
    frozen = OUT/'submitted.csv'
    if frozen.exists() and frozen.read_bytes() != path.read_bytes():
        raise ValueError('Frozen v2 differs; use a new revision directory')
    frozen.write_bytes(path.read_bytes())
    records = {r['record_id']: r for r in json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']}
    paragraphs = {}
    for rid in {k[0] for k in revised}:
        r = records[rid]
        assert hashlib.sha256((BASE/'fulltexts'/f"{rid}.{r.get('format', 'xml')}").read_bytes()).hexdigest() == r['sha256']
        paragraphs[rid] = {p['locator']: p for p in json.loads((BASE/'fulltexts'/f'{rid}.paragraphs.json').read_text(encoding='utf-8'))}
    changes, locator_checks = [], []
    for key, row in revised.items():
        old = original[key]
        assert row['source_sha256'] == old['source_sha256'] == records[key[0]]['sha256']
        fields = [k for k in row if k != 'completed_at' and row[k] != old[k]]
        if fields:
            changes.append(dict(record_id=key[0], theme=key[1], before=old['decision'],
                                after=row['decision'], changed_fields=';'.join(fields), rationale=row['rationale']))
        if row['locator']:
            if key == ('bib95', 'Impunity') and row['locator'] == 'PDF page 11, CHIRP Mission Statement paragraph':
                # Manually read page 11 and mapped the complete paragraph, preserving the submitted locator.
                locators = [f'page_0011_block_{n:03}' for n in range(10, 16)]
            else:
                locators = [re.split(r'\s|\(', row['locator'])[0]]
            assert all(loc in paragraphs[key[0]] for loc in locators), key
            text = ' '.join(paragraphs[key[0]][loc]['text'] for loc in locators)
            locator_checks.append(dict(record_id=key[0], theme=key[1], submitted_locator=row['locator'],
                mapped_locators=';'.join(locators), text_sha256=hashlib.sha256(text.encode()).hexdigest()))
    for name, rows in [('changes.csv', changes), ('locator_checks.csv', locator_checks)]:
        with (OUT/name).open('w', encoding='utf-8-sig', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0]); writer.writeheader(); writer.writerows(rows)
    summary = dict(cells=len(revised), supported=sum(r['decision']=='supported' for r in revised.values()),
        uncertain=sum(r['decision']=='uncertain' for r in revised.values()),
        decision_changes=sum(r['before'] != r['after'] for r in changes), changed_content_rows=len(changes),
        carried_forward_positive_rows=sum(r['decision']=='supported' and all(r[k]==original[key][k] for k in r if k!='completed_at') for key,r in revised.items()),
        locators_checked=len(locator_checks), source_hashes_checked=len(paragraphs),
        submission_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        revision_after_feedback=True, independent_new_reviewer=False,
        prior_labels_seen_declared=sorted({r['prior_labels_seen'] for r in revised.values()}),
        disclosure_note='The reviewer received feedback identifying earlier supported cells. The no declaration cannot mean no exposure to any prior judgments; published matrix exposure is not established.',
        kappa=None, main_corpus_modified=False)
    (OUT/'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()

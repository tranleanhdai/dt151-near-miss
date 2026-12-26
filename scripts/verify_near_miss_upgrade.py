"""Verify run hashes, repeatability, baseline preservation and empty study forms."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify():
    checks = []
    def check(name, ok):
        checks.append({'check': name, 'passed': bool(ok)})

    runs = ROOT / 'experiments/near_miss_upgrade_results'
    original = runs / 'upgrade_20261129_v1'
    repeated = runs / 'upgrade_20261129_repeat'
    for run in (original, repeated):
        manifest = json.loads((run / 'manifest.json').read_text(encoding='utf-8'))
        for entry in manifest['files']:
            path = ROOT / entry['path']
            check(f"hash:{run.name}:{entry['path']}", path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'])
    for name in ('cases.json', 'predictions.json', 'summary.json', 'report.md', 'protocol.json'):
        check(f'repeatable:{name}', (original / name).read_bytes() == (repeated / name).read_bytes())
    rows = json.loads((original / 'predictions.json').read_text(encoding='utf-8'))
    supported = {r['case_id']: r['prediction'] for r in rows if r['condition'] == 'supported' and r['variant'] == 'baseline'}
    check('all_27_supported_cases_preserve_baseline', len(supported) == 27 and all(r['prediction'] == supported[r['case_id']] for r in rows if r['condition'] == 'supported' and r['variant'] == 'guided'))
    check('756_predictions_unique', len(rows) == len({(r['case_id'], r['variant']) for r in rows}) == 756)
    docs = ROOT / 'docs/near_miss_upgrade'
    for name, key in [('reviewer_form.json', 'cases'), ('participant_response_template.json', 'responses')]:
        form = json.loads((docs / name).read_text(encoding='utf-8'))
        check(f'empty_human_form:{name}', len(form[key]) == 12 and all(r['label'] is None for r in form[key]))
    for path in docs.glob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if '://' not in target and not target.startswith('#'):
                check(f'link:{path.name}:{target}', (path.parent / target.split('#')[0]).exists())
    result = {'passed': all(c['passed'] for c in checks), 'checks': checks,
              'scope': 'Artifact integrity and reproducibility only; no human outcomes verified'}
    (docs / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'passed': result['passed'], 'checks': len(checks)}))
    if not result['passed']:
        raise SystemExit(1)


if __name__ == '__main__':
    verify()

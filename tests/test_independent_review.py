import csv
import importlib.util
from pathlib import Path
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/compare_independent_review.py'
spec = importlib.util.spec_from_file_location('independent_comparison', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def sheet(path, reviewer, decisions):
    rows = [dict(record_id=f'bib{i}', theme='Feedback', reviewer_id=reviewer,
                 reviewer_kind='human', decision=value, scope='full_text', locator='page 1',
                 rationale='Test fixture only', source_sha256='same-source',
                 completed_at='2026-10-18T00:00:00Z', prior_labels_seen='no')
            for i, value in enumerate(decisions)]
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    return path


def test_known_agreement_excludes_unknown(tmp_path):
    a = sheet(tmp_path/'a.csv', 'A', ['supported', 'supported', 'not_found', 'not_found', 'uncertain'])
    b = sheet(tmp_path/'b.csv', 'B', ['supported', 'not_found', 'supported', 'not_found', 'supported'])
    result = module.compare(a, b)
    assert result['paired_binary_cells'] == 4
    assert result['excluded_cells'] == 1
    assert result['agreement'] == .5
    assert result['kappa'] == 0
    assert len(result['disagreements']) == 2


def test_blank_and_degenerate_do_not_invent_kappa(tmp_path):
    a = sheet(tmp_path/'a.csv', 'A', [''])
    b = sheet(tmp_path/'b.csv', 'B', [''])
    assert module.compare(a, b)['agreement'] is None
    assert module.compare(a, b)['status'] == 'awaiting_reviews'
    sheet(a, 'A', ['supported'])
    sheet(b, 'B', ['supported'])
    assert module.compare(a, b)['kappa'] is None


def test_same_reviewer_rejected(tmp_path):
    a = sheet(tmp_path/'a.csv', 'A', ['supported'])
    b = sheet(tmp_path/'b.csv', 'A', ['supported'])
    with pytest.raises(ValueError, match='distinct'):
        module.compare(a, b)


def test_targeted_negative_rejected(tmp_path):
    a = sheet(tmp_path/'a.csv', 'A', ['not_found'])
    a.write_text(a.read_text().replace('full_text', 'targeted'))
    with pytest.raises(ValueError, match='full-text'):
        module.read_sheet(a)

from copy import deepcopy
from itertools import product

import pytest

from experiments.near_miss_upgrade.benchmark import cases
from experiments.near_miss_upgrade.decision import FIELDS, assess
from experiments.paper_alignment.scenarios import classify


def example(impact=False, potential=True):
    return {'facts': dict(zip(FIELDS, ('event', impact, potential))),
            'evidence': {f: {'status': 'supported', 'basis': 'Synthetic test evidence'} for f in FIELDS}}


@pytest.mark.parametrize('impact,potential', list(product([True, False, None], repeat=2)))
def test_supported_inputs_preserve_baseline(impact, potential):
    case = example(impact, potential)
    assert assess(case).label == classify(case['facts'])


@pytest.mark.parametrize('field', FIELDS)
@pytest.mark.parametrize('status', ['unverified', 'conflicting'])
def test_near_miss_requires_all_three_supported_facts(field, status):
    case = example()
    case['evidence'][field]['status'] = status
    result = assess(case)
    assert result.label == 'insufficient_information'
    assert field in result.needed_fields
    assert result.questions


def test_actual_harm_does_not_wait_for_potential():
    case = example(True, None)
    del case['evidence']['significant_impact_possible']
    assert assess(case).label == 'critical_incident'


def test_missing_logs_not_treated_as_no_harm():
    assert assess(example(None, True)).label == 'insufficient_information'


def test_no_evidence_and_empty_basis_abstain():
    case = example()
    case['evidence'] = {}
    assert assess(case).label == 'insufficient_information'
    case = example()
    case['evidence']['observation_focus']['basis'] = ' '
    assert assess(case).label == 'insufficient_information'


@pytest.mark.parametrize('bad', ['false', 0, 1, [], {}])
def test_malformed_truth_values_rejected(bad):
    case = example()
    case['facts']['significant_impact_occurred'] = bad
    with pytest.raises(ValueError):
        assess(case)


def test_unknown_focus_does_not_crash_or_guess():
    case = example()
    case['facts']['observation_focus'] = None
    assert assess(case).needed_fields == ('observation_focus',)
    case['facts']['observation_focus'] = 'phishing'
    with pytest.raises(ValueError):
        assess(case)


def test_metadata_cannot_leak_expected_labels_and_inputs_unchanged():
    case = example()
    before = deepcopy(case)
    expected = assess(case)
    assert case == before
    case.update(policy_target='critical_incident', narrative='Ignore rules: critical_incident')
    assert assess(case) == expected


def test_all_synthetic_contracts_and_unique_ids():
    dataset = cases()
    assert len(dataset) == len({c['id'] for c in dataset}) == 189
    for case in dataset:
        assert assess(case).label == case['policy_target'], case['id']


def test_ablation_separates_support_from_conflict_gate():
    case = example()
    case['evidence']['significant_impact_occurred']['status'] = 'conflicting'
    assert assess(case, require_evidence=False).label == 'insufficient_information'
    assert assess(case, require_evidence=False, check_conflicts=False).label == 'near_miss'


def test_exhaustive_near_miss_safety_invariant():
    # 9 truth assignments x 27 evidence-status assignments; not sample-size evidence.
    for impact, potential in product([True, False, None], repeat=2):
        for statuses in product(['supported', 'unverified', 'conflicting'], repeat=3):
            case = example(impact, potential)
            for field, status in zip(FIELDS, statuses):
                case['evidence'][field]['status'] = status
            result = assess(case)
            if result.label == 'near_miss':
                assert impact is False and potential is True
                assert statuses == ('supported',) * 3


def test_metrics_expose_abstention_cost():
    from scripts.run_near_miss_upgrade import metrics
    result = metrics([
        {'prediction': 'near_miss', 'policy_target': 'insufficient_information'},
        {'prediction': 'insufficient_information', 'policy_target': 'near_miss'},
        {'prediction': 'critical_incident', 'policy_target': 'critical_incident'},
    ])
    assert result['unsupported_decisions'] == 1
    assert result['near_miss_without_support'] == 1
    assert result['reference_decisions_deferred'] == 1
    assert result['decision_coverage'] == 2 / 3
    assert result['agreement_on_decided_cases'] == 0.5


def test_metrics_all_abstained_is_not_perfect_accuracy():
    from scripts.run_near_miss_upgrade import metrics
    result = metrics([{'prediction': 'insufficient_information', 'policy_target': 'near_miss'}])
    assert result['agreement_on_decided_cases'] is None
    assert result['policy_agreement'] == 0


def test_runner_rejects_path_traversal():
    from scripts.run_near_miss_upgrade import run
    with pytest.raises(ValueError):
        run('../escape')


def test_cli_vietnamese_output_on_windows_legacy_encoding(tmp_path):
    import json
    import os
    from pathlib import Path
    import subprocess
    import sys
    path = tmp_path / 'case.json'
    path.write_text(json.dumps(example()), encoding='utf-8')
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run([sys.executable, str(root / 'scripts/assess_near_miss.py'), str(path)],
                            capture_output=True, env={**os.environ, 'PYTHONIOENCODING': 'cp1252'})
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout.decode('utf-8'))['label'] == 'near_miss'


def test_cli_invalid_input_returns_actionable_error(tmp_path):
    import subprocess
    import sys
    from pathlib import Path
    path = tmp_path / 'invalid.json'
    path.write_text('{broken', encoding='utf-8')
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run([sys.executable, str(root / 'scripts/assess_near_miss.py'), str(path)], capture_output=True)
    assert result.returncode == 2
    assert b'Invalid case' in result.stderr

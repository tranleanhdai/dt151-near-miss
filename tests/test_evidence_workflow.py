from copy import deepcopy
from itertools import permutations
import json
from pathlib import Path
import subprocess
import sys

import pytest

from experiments.near_miss_upgrade.workflow import EvidenceWorkflow
from scripts.prepare_evidence_workflow import example


def replay(n=4):
    doc = example()
    doc['events'] = doc['events'][:n]
    return EvidenceWorkflow.replay(doc)


def test_lifecycle_and_replay_preserve_full_history():
    flow = replay(7)
    assert [r['result']['decision']['label'] for r in flow.history()] == [
        'insufficient_information', 'insufficient_information', 'insufficient_information',
        'near_miss', 'insufficient_information', 'near_miss', 'near_miss']
    restored = EvidenceWorkflow.replay(json.loads(json.dumps(flow.export())))
    assert restored.history() == flow.history()
    assert restored.evaluate()['excluded'] == [
        {'id': 'E5', 'reason': 'withdrawn'}, {'id': 'E6', 'reason': 'different_context'}]


def test_dynamic_questions_and_conflict_provenance():
    assert replay(1).evaluate()['next_questions'][0]['field'] == 'significant_impact_occurred'
    assert replay(3).evaluate()['next_questions'][0]['field'] == 'significant_impact_possible'
    result = replay(5).evaluate()
    assert result['fields']['significant_impact_occurred']['conflict_ids'] == ['E2', 'E3', 'E5']
    assert 'E5' in result['next_questions'][0]['question']
    assert not replay(4).evaluate()['next_questions']


@pytest.mark.parametrize('key,value', [('scope', 'different'), ('window', 'different'), ('report_id', 'different')])
def test_other_context_never_overrides_current_decision(key, value):
    flow = replay()
    event = example()['events'][4]
    event['record'][key] = value
    assert flow.append(event)['decision']['label'] == 'near_miss'


def test_no_majority_vote_or_unreviewed_suppression():
    flow = replay()
    for i in range(10):
        event = deepcopy(example()['events'][2])
        event['record']['id'] = f'duplicate-source-{i}'
        flow.append(event)
    assert flow.append(example()['events'][4])['decision']['label'] == 'insufficient_information'


def test_all_arrival_orders_same_decision_and_conflict_set():
    doc = example()
    for order in permutations(doc['events'][:5]):
        flow = EvidenceWorkflow.replay({**doc, 'events': list(order)})
        assert flow.evaluate()['decision']['label'] == 'insufficient_information'
        assert set(flow.evaluate()['fields']['significant_impact_occurred']['conflict_ids']) == {'E2', 'E3', 'E5'}


@pytest.mark.parametrize('key,value', [('value', 'false'), ('value', 0), ('value', []),
    ('reviewed', 'true'), ('basis', ' '), ('source', ''), ('field', []),
    ('observed_at', '2026-12-07T09:00:00'), ('observed_at', '2027-01-01T09:00:00Z')])
def test_bad_evidence_rejected_without_mutating_state(key, value):
    flow = replay()
    before = flow.export()
    event = example()['events'][4]
    event['record'][key] = value
    with pytest.raises(ValueError):
        flow.append(event)
    assert flow.export() == before


def test_withdrawal_reveals_missing_support_and_duplicate_id_stays_reserved():
    flow = replay()
    event = example()['events'][5]
    event['evidence_id'] = 'E3'
    assert flow.append(event)['decision']['label'] == 'insufficient_information'
    for invalid in (event, {**event, 'evidence_id': 'missing'}, {**event, 'reason': ''}):
        with pytest.raises(ValueError):
            flow.append(invalid)
    duplicate = deepcopy(example()['events'][2])
    duplicate['at'] = event['at']
    with pytest.raises(ValueError):
        flow.append(duplicate)


def test_exports_and_inputs_are_detached():
    flow = replay()
    document, history = flow.export(), flow.history()
    document['events'][0]['record']['value'] = 'weakness'
    history[0]['result']['decision']['label'] = 'fake'
    assert flow.export()['events'][0]['record']['value'] == 'event'
    assert flow.history()[0]['result']['decision']['label'] == 'insufficient_information'
    context = flow.context
    context['scope'] = 'changed'
    assert flow.evaluate()['context']['scope'] != 'changed'


@pytest.mark.parametrize('event', [None, [], {}, {'action': []}, {'action': 'delete'}])
def test_malformed_actions_rejected_cleanly(event):
    with pytest.raises(ValueError):
        replay().append(event)


def test_harm_and_direct_focus_do_not_wait_for_irrelevant_fields():
    doc = example()
    doc['events'] = doc['events'][:1]
    event = deepcopy(example()['events'][4])
    event['record']['reviewed'] = True
    doc['events'].append(event)
    assert EvidenceWorkflow.replay(doc).evaluate()['decision']['label'] == 'critical_incident'
    doc['events'][0]['record']['value'] = 'weakness'
    assert EvidenceWorkflow.replay(doc).evaluate()['decision']['label'] == 'vulnerability'


def test_null_is_not_false_and_old_events_rejected():
    flow = replay(1)
    event = deepcopy(example()['events'][2])
    event['record']['value'] = None
    assert flow.append(event)['decision']['label'] == 'insufficient_information'
    event['record']['id'] = 'later'
    event['at'] = '2026-12-07T09:59:00+07:00'
    with pytest.raises(ValueError):
        flow.append(event)


def test_cli_demo_and_append_no_overwrite(tmp_path):
    root = Path(__file__).resolve().parents[1]
    script = root / 'scripts/evidence_workflow.py'
    ledger, event, output = [tmp_path / f'{name}.json' for name in ('ledger', 'event', 'output')]
    ledger.write_text(json.dumps(replay().export()), encoding='utf-8')
    event.write_text(json.dumps(example()['events'][4]), encoding='utf-8')
    command = [sys.executable, str(script), str(ledger), '--event', str(event), '--output', str(output)]
    result = subprocess.run(command, capture_output=True, encoding='utf-8')
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)['current']['decision']['label'] == 'insufficient_information'
    original = output.read_bytes()
    assert subprocess.run(command, capture_output=True).returncode == 2
    assert output.read_bytes() == original
    demo = subprocess.run([sys.executable, str(script), str(output), '--demo', '--auto'], capture_output=True, encoding='utf-8')
    assert demo.returncode == 0 and 'BƯỚC 5' in demo.stdout

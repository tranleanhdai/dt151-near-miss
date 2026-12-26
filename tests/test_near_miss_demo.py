import json
from pathlib import Path
import subprocess
import sys

import pytest

from scripts.demo_near_miss_upgrade import evaluate, render_metrics, scenes, verified_metrics


def test_demo_progression_runs_actual_rules():
    outputs = [evaluate(s) for s in scenes()]
    assert [r['baseline'] for r in outputs] == [
        'near_miss', 'near_miss', 'near_miss', 'critical_incident', 'marginal_incident', 'vulnerability']
    assert [r['guided']['label'] for r in outputs] == [
        'insufficient_information', 'insufficient_information', 'near_miss',
        'critical_incident', 'marginal_incident', 'vulnerability']
    assert outputs[0]['input']['facts'] == outputs[2]['input']['facts']
    assert outputs[0]['input']['evidence'] != outputs[2]['input']['evidence']


def test_demo_metrics_are_saved_verified_results():
    data = verified_metrics()
    assert data['cases'] == 189
    assert data['variants']['baseline']['unsupported_decisions'] == 72
    assert data['variants']['guided']['unsupported_decisions'] == 0
    assert '84.1%' in render_metrics()
    assert '46.0%' in render_metrics()


def test_tampered_result_is_not_presented(tmp_path, monkeypatch):
    import scripts.demo_near_miss_upgrade as demo
    (tmp_path / 'manifest.json').write_text(json.dumps({'files': [
        {'path': 'summary.json', 'sha256': 'wrong_hash'}]}), encoding='utf-8')
    (tmp_path / 'summary.json').write_text('{}', encoding='utf-8')
    monkeypatch.setattr(demo, 'RUN', tmp_path)
    monkeypatch.setattr(demo, 'ROOT', tmp_path)
    with pytest.raises(ValueError, match='Checksum mismatch'):
        demo.verified_metrics()


def test_auto_demo_cli_completes_without_stdin():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run([sys.executable, str(root / 'scripts/demo_near_miss_upgrade.py'), '--auto'],
                            capture_output=True, input=b'', timeout=15)
    assert result.returncode == 0, result.stderr
    output = result.stdout.decode('utf-8')
    assert 'BUOC 6/6' in output and 'KET QUA DA LUU' in output


def test_single_case_does_not_show_other_scenes():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run([sys.executable, str(root / 'scripts/demo_near_miss_upgrade.py'), '--case', '3', '--auto'],
                            capture_output=True, input=b'', timeout=15)
    assert result.returncode == 0, result.stderr
    output = result.stdout.decode('utf-8')
    assert 'BUOC 3/6' in output and 'BUOC 1/6' not in output

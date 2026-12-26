"""Verify saved V2 contracts, source integrity, replay, and real CLI demo."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.near_miss_upgrade.workflow import EvidenceWorkflow
from scripts.evaluate_evidence_workflow import cases


def main():
    run = ROOT / 'experiments/evidence_workflow_results/v2_20261207_final'
    docs = ROOT / 'docs/near_miss_upgrade/workflow'
    checks = []

    def check(name, passed):
        checks.append({'name': name, 'passed': bool(passed)})

    for entry in json.loads((run / 'manifest.json').read_text(encoding='utf-8')):
        check('hash:' + entry['path'], hashlib.sha256((ROOT / entry['path']).read_bytes()).hexdigest() == entry['sha256'])
    dataset = json.loads((run / 'cases.json').read_text(encoding='utf-8'))
    check('dataset_reproducible', dataset == cases())
    predictions = json.loads((run / 'predictions.json').read_text(encoding='utf-8'))
    for case, saved in zip(dataset, predictions):
        flow = EvidenceWorkflow.replay(case['ledger'])
        actual = json.loads(json.dumps({'current': flow.evaluate(), 'history': flow.history()}))
        check('replay:' + case['id'], actual['current'] == saved['current'] and actual['history'] == saved['history'])
        check('contract:' + case['id'], actual['current']['decision']['label'] == case['expected'])
    check('prediction_count', len(predictions) == len(dataset) == 33)
    command = [sys.executable, str(ROOT / 'scripts/evidence_workflow.py'), '--demo']
    auto = subprocess.run(command + ['--auto'], cwd=ROOT, capture_output=True, encoding='utf-8', timeout=30)
    manual = subprocess.run(command, cwd=ROOT, input='\n' * 7, capture_output=True, encoding='utf-8', timeout=30)
    check('auto_demo', auto.returncode == 0 and 'BƯỚC 7' in auto.stdout)
    check('enter_demo', manual.returncode == 0 and 'BƯỚC 7' in manual.stdout)
    if sys.platform == 'win32':
        launcher = subprocess.run(['cmd', '/c', str(ROOT / 'DEMO_CAN_CU_V2.cmd'), '--auto'],
                                  cwd=ROOT.parent, input='\n', capture_output=True, encoding='utf-8',
                                  errors='replace', timeout=30)
        check('windows_launcher_from_parent', launcher.returncode == 0 and 'BƯỚC 7' in launcher.stdout)
    (docs / 'DEMO_DA_CHAY.txt').write_text(auto.stdout, encoding='utf-8')
    result = {'passed': all(c['passed'] for c in checks), 'checks': checks}
    (docs / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'passed': result['passed'], 'checks': len(checks)}))
    if not result['passed']:
        print(json.dumps([c for c in checks if not c['passed']]))
        raise SystemExit(1)


if __name__ == '__main__':
    main()

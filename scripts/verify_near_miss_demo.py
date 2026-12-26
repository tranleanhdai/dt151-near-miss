"""Run the demo/Windows launcher and save presentation fallback artifacts."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.demo_near_miss_upgrade import evaluate, scenes


def main():
    destination = ROOT / 'docs/near_miss_upgrade/demo'
    checks = []
    def check(name, passed):
        checks.append({'check': name, 'passed': bool(passed)})

    command = [sys.executable, str(ROOT / 'scripts/demo_near_miss_upgrade.py'), '--auto']
    result = subprocess.run(command, capture_output=True, input=b'', cwd=ROOT.parent, timeout=20)
    check('auto_cli_exit_zero', result.returncode == 0)
    transcript = result.stdout.decode('utf-8')
    check('all_six_scenes_and_metrics', all(f'BUOC {i}/6' in transcript for i in range(1, 7)) and 'KET QUA DA LUU' in transcript)
    if result.returncode == 0:
        (destination / 'DEMO_DA_CHAY.txt').write_text(transcript, encoding='utf-8')
    if os.name == 'nt':
        launcher = subprocess.run(['cmd.exe', '/d', '/c', str(ROOT / 'DEMO_CUOI_KY.cmd'), '--auto'],
                                  capture_output=True, input=b'\r\n', cwd=ROOT.parent, timeout=20)
        launcher_text = launcher.stdout.decode('utf-8', errors='replace')
        check('windows_launcher_runs_from_different_directory', launcher.returncode == 0 and 'BUOC 6/6' in launcher_text and 'KET QUA DA LUU' in launcher_text)
    outputs = [evaluate(scene) for scene in scenes()]
    (destination / 'demo-inputs-and-outputs.json').write_text(json.dumps(outputs, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    check('expected_transition_unverified_to_supported', outputs[0]['guided']['label'] == 'insufficient_information' and outputs[2]['guided']['label'] == 'near_miss')
    # Check documentation references after creating the fallback transcript.
    for path in destination.glob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if '://' not in target and not target.startswith('#'):
                resolved = path.parent / target.split('#')[0]
                if resolved.name != 'demo-verification.json':
                    check(f'link:{path.name}:{target}', resolved.exists())
    sources = [ROOT / 'scripts/demo_near_miss_upgrade.py', ROOT / 'DEMO_CUOI_KY.cmd',
               ROOT / 'experiments/near_miss_upgrade/decision.py',
               ROOT / 'experiments/paper_alignment/scenarios.py']
    artifacts = [destination / 'DEMO_DA_CHAY.txt', destination / 'demo-inputs-and-outputs.json']
    report = {'passed': all(c['passed'] for c in checks), 'checks': checks,
              'files': [{'path': p.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources + artifacts],
              'scope': 'Executed CLI, Windows launcher and technical demo. No human study.'}
    (destination / 'demo-verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'passed': report['passed'], 'checks': len(checks)}))
    if not report['passed']:
        print(json.dumps([c for c in checks if not c['passed']]))
        raise SystemExit(1)


if __name__ == '__main__':
    main()

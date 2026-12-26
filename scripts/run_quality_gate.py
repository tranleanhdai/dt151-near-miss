"""Repeat all local QA stages with evidence logs; no writes to the demo DB."""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')
label='qa_'+stamp.lower()
logdir=ROOT/'docs/qa/runs'/stamp
logdir.mkdir(parents=True)
commands=[
    ['manage.py','check'],
    ['manage.py','makemigrations','--check','--dry-run'],
    ['-m','pytest','-q','--junitxml=docs/test-results.xml'],
    ['scripts/check_production_settings.py'],
    ['scripts/verify_runtime.py'],
    ['scripts/verify_browser.py'],
    ['scripts/run_load_test.py','--label',label],
    ['scripts/run_all_experiments.py'],
    ['scripts/run_all_experiments.py','--output','experiments/reproduction'],
    ['scripts/verify_reproduction.py'],
    ['scripts/verify_environment.py'],
    ['scripts/summarize_qa.py','--load-label',label],
    ['scripts/build_report.py'],
]
records=[]
for index,command in enumerate(commands,1):
    print(f'[{index}/{len(commands)}] '+ ' '.join(command),flush=True)
    started=datetime.now(timezone.utc).isoformat()
    result=subprocess.run([sys.executable,*command],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    path=logdir/f'{index:02}.txt'
    path.write_bytes(result.stdout)
    print(result.stdout.decode('utf-8',errors='replace'),flush=True)
    records.append({'command':command,'started_at':started,'finished_at':datetime.now(timezone.utc).isoformat(),'exit_code':result.returncode,'log':str(path.relative_to(ROOT)).replace('\\','/')})
    (logdir/'stages.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
    if result.returncode:
        raise SystemExit(f'Quality gate failed at stage {index}; evidence retained in {path}')
print('All local quality gates passed. Real-user research remains outside this gate.')

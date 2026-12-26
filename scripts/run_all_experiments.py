import argparse
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
parser = argparse.ArgumentParser()
parser.add_argument('--output', default='experiments')
args = parser.parse_args()
out = (ROOT/args.output).resolve()
if not out.is_relative_to(ROOT):
    raise SystemExit('Output must be inside the project')
# Fresh DB each invocation; never reset a user's database.
scratch = ROOT/'experiments/scratch'
scratch.mkdir(parents=True,exist_ok=True)
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')
os.environ['DT151_DB'] = str(scratch/f'run_{stamp}.sqlite3')
os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings')
import django
django.setup()
from django.core.management import call_command
from django.test import override_settings
from experiments.generate_events import generate_all
from experiments.run_experiments import run_suite
from experiments.statistical_analysis import paired_seed_analysis
from experiments.generate_charts import generate
if not (ROOT/'data/manifests/dataset_manifest.json').exists():
    generate_all()
# Preserve previous exported results before rerunning in the same output folder.
if (out/'processed_results/summary.json').exists():
    archive = out/'archive'/stamp
    archive.mkdir(parents=True)
    for name in ['raw_results','processed_results','figures']:
        if (out/name).exists():
            shutil.copytree(out/name,archive/name)
call_command('migrate',verbosity=0,interactive=False)
with override_settings(ALLOWED_HOSTS=['testserver'], SECURE_SSL_REDIRECT=False):
    summaries = run_suite(ROOT,out)
analysis = paired_seed_analysis(summaries)
(out/'processed_results/statistics.json').write_text(json.dumps(analysis,indent=2),encoding='utf-8')
import pandas as pd
pd.DataFrame([{k:v for k,v in r.items() if not isinstance(v,dict)} for r in summaries]).to_csv(out/'processed_results/summary.csv',index=False)
generate(out)
checksums = {str(p.relative_to(out)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['raw_results','processed_results','figures'] for p in sorted((out/folder).glob('*')) if p.is_file()}
(out/'results_manifest.json').write_text(json.dumps({'created_at':datetime.now(timezone.utc).isoformat(),'files':checksums},indent=2),encoding='utf-8')
print('Exported raw results, summary, seed-level statistics, six figures and checksums.')
if any(r['system_errors'] for r in summaries):
    raise SystemExit('System errors detected; see raw results.')

import argparse
import csv
import hashlib
import http.cookiejar
import json
import os
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from qa_support import ROOT, prepare, server, source_hashes

parser = argparse.ArgumentParser()
parser.add_argument('--label', required=True)
args = parser.parse_args()
if not re.fullmatch(r'[a-z0-9_-]+', args.label):
    parser.error('Label must use lowercase letters, digits, underscore or hyphen')
out = ROOT/'experiments/load_results'/args.label
out.mkdir(parents=True, exist_ok=False)
prepare('load', capacity=True)
os.environ['DT151_QA_ERRORS'] = str(out/'server-errors.jsonl')
snapshot = source_hashes()
from django.db import connections
from reports.models import NearMissReport, TaxonomyCategory
from experiments.generate_events import events
from experiments.calculate_metrics import describe
protocol_path = ROOT/'experiments/configs/load_protocol.json'
protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
categories = dict(TaxonomyCategory.objects.values_list('slug', 'pk'))
all_rows, cases = [], []
started = datetime.now(timezone.utc).isoformat()

def task(base, seed, variant, concurrency, event):
    row = {'seed':seed, 'variant':variant, 'concurrency':concurrency, 'event_id':event['event_id'], 'accepted':False, 'lookup_ok':None, 'http_status':None, 'error_type':'', 'task_ms':None}
    jar = http.cookiejar.CookieJar()
    client = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    start = time.perf_counter()
    try:
        url = base+f'/reports/{variant.lower()}/'
        with client.open(url, timeout=40) as response:
            response.read()
        csrf = next(c.value for c in jar if c.name=='csrftoken')
        data = {key:event[key] for key in ['title','description','occurred_at','severity']}
        data.update(category=categories[event['event_type']], csrfmiddlewaretoken=csrf)
        request = urllib.request.Request(url, urllib.parse.urlencode(data).encode(), headers={'Referer':url})
        with client.open(request, timeout=40) as response:
            page = response.read().decode()
            row['http_status'] = response.status
        row['accepted'] = 'Báo cáo đã được lưu' in page
        if not row['accepted']:
            raise ValueError('Valid submission was not accepted')
        if variant=='B':
            token = re.search(r'<code id="lookup-code">([^<]+)</code>', page).group(1)
            request = urllib.request.Request(base+'/lookup/', urllib.parse.urlencode({'token':token,'csrfmiddlewaretoken':csrf}).encode(), headers={'Referer':base+'/lookup/'})
            with client.open(request, timeout=40) as response:
                page = response.read().decode()
            row['lookup_ok'] = event['title'] in page
            if not row['lookup_ok']:
                raise ValueError('B lookup mismatch')
    except urllib.error.HTTPError as exc:
        row['http_status'] = exc.code
        row['error_type'] = f'HTTP_{exc.code}'
        exc.close()
    except Exception as exc:
        row['error_type'] = type(exc).__name__
    row['task_ms'] = (time.perf_counter()-start)*1000
    return row

with server() as base:
    for seed in protocol['seeds']:
        workload = [(v,c) for v in protocol['variants'] for c in protocol['concurrency']]
        random.Random(seed).shuffle(workload)
        sample = events(seed)[:protocol['attempts_per_case']]
        for variant, concurrency in workload:
            before = NearMissReport.objects.count()
            connections.close_all()
            start = time.perf_counter()
            with ThreadPoolExecutor(max_workers=concurrency) as pool:
                rows = list(pool.map(lambda e:task(base,seed,variant,concurrency,e), sample))
            elapsed = time.perf_counter()-start
            created = NearMissReport.objects.count()-before
            accepted = sum(r['accepted'] for r in rows)
            errors = sum(bool(r['error_type']) for r in rows)
            case = {'seed':seed,'variant':variant,'concurrency':concurrency,'attempts':len(rows),'accepted':accepted,'created_in_db':created,'database_consistent':accepted==created,'errors':errors,'error_rate':errors/len(rows),'runtime_seconds':elapsed,'attempts_per_second':len(rows)/elapsed,'successful_tasks_per_second':sum(not r['error_type'] for r in rows)/elapsed,'task_ms':describe([r['task_ms'] for r in rows])}
            all_rows.extend(rows); cases.append(case)
            print(f'{seed}/{variant}/c{concurrency}: accepted={accepted}, errors={errors}, DB={created}', flush=True)

with (out/'raw.csv').open('w',encoding='utf-8',newline='') as handle:
    writer = csv.DictWriter(handle,fieldnames=all_rows[0].keys()); writer.writeheader(); writer.writerows(all_rows)
result = {'started_at':started,'finished_at':datetime.now(timezone.utc).isoformat(),'protocol':protocol,'protocol_sha256':hashlib.sha256(protocol_path.read_bytes()).hexdigest(),'source_hashes':snapshot,'cases':cases,'attempts':len(all_rows),'errors':sum(c['errors'] for c in cases),'database_consistent':all(c['database_consistent'] for c in cases)}
(out/'summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Saved {len(all_rows)} attempts to {out.relative_to(ROOT)}; errors={result["errors"]}')
raise SystemExit(1 if result['errors'] or not result['database_consistent'] else 0)

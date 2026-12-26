"""A single process with an isolated DB; called by scripts/run_all_experiments.py."""
import csv
import hashlib
import json
import platform
import random
import sys
import time
import tracemalloc
from datetime import datetime, timezone as dt_timezone
from pathlib import Path
import django
from django.conf import settings
from django.test import Client, override_settings
from django.utils import timezone
from reports.models import NearMissReport, TaxonomyCategory, ExperimentRun, ExperimentResult
from reports.services import review_report
from .generate_events import read_events
from .calculate_metrics import input_completeness, describe

def run_suite(root, out):
    protocol_path = root / 'experiments/configs/protocol.json'
    protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
    raw = out / 'raw_results'
    raw.mkdir(parents=True, exist_ok=True)
    summaries = []
    categories = dict(TaxonomyCategory.objects.values_list('slug','pk'))
    # Stable random order per seed reduces a fixed A-before-B warmup bias.
    for seed in protocol['seeds']:
        variants = list(protocol['variants'])
        random.Random(seed).shuffle(variants)
        source = root / f'data/synthetic/events_seed{seed}.csv'
        dataset = read_events(source)
        for variant in variants:
            config = {**protocol, 'dataset_sha256': hashlib.sha256(source.read_bytes()).hexdigest(), 'protocol_sha256': hashlib.sha256(protocol_path.read_bytes()).hexdigest(), 'variant_order': variants, 'environment': {'python': sys.version, 'django': django.get_version(), 'platform': platform.platform(), 'processor': platform.processor(), 'transport': 'Django in-process test client, real templates/ORM/CSRF, no network or browser'}}
            run = ExperimentRun.objects.create(seed=seed, variant=variant, config=config)
            rows = []
            cpu_start, start = time.process_time(), time.perf_counter()
            tracemalloc.start()
            for index, event in enumerate(dataset):
                payload = {'title': event['title'], 'description': event['description'], 'category': categories[event['event_type']], 'occurred_at': event['occurred_at'], 'severity': event['severity']}
                # Exactly 60 paired invalid attempts, independent of variant.
                corruption = index % 10
                if corruption == 0:
                    payload['description'] = ''
                elif corruption == 1:
                    payload['occurred_at'] = 'invalid-timestamp'
                score, validity = input_completeness(payload, variant)
                row = {'event_id': event['event_id'], 'seed': seed, 'variant': variant, 'input_completeness': score, 'field_validity': json.dumps(validity, sort_keys=True), 'expected_valid': corruption not in [0,1], 'accepted': False, 'system_error': False, 'validation_rejected': False, 'error_type': '', 'submit_ms': None, 'accepted_completeness': None, 'feedback_seconds': None, 'feedback_state': 'not_applicable' if variant=='A' else 'not_submitted', 'lookup_success': None, 'category_match': None, 'category': event['event_type'], 'status': 'not_submitted', 'created_at': None, 'feedback_at': None, 'source_type': 'synthetic', 'actor': 'scripted'}
                try:
                    # Each simulated event gets its own documentation-range address; rate limiter remains on.
                    client = Client(enforce_csrf_checks=True, REMOTE_ADDR=f'198.18.{index//250}.{index%250+1}')
                    url = f'/reports/{variant.lower()}/'
                    client.get(url)
                    payload['csrfmiddlewaretoken'] = client.cookies['csrftoken'].value
                    before = NearMissReport.objects.count()
                    submit_start = time.perf_counter()
                    response = client.post(url, payload)
                    row['submit_ms'] = (time.perf_counter()-submit_start)*1000
                    if response.status_code != 200:
                        raise RuntimeError(f'HTTP_{response.status_code}')
                    row['accepted'] = NearMissReport.objects.count() == before + 1
                    row['validation_rejected'] = not row['accepted']
                    if row['accepted'] != row['expected_valid']:
                        raise RuntimeError('unexpected_validation_outcome')
                    if row['accepted']:
                        report = NearMissReport.objects.latest('pk')
                        row['accepted_completeness'] = report.completeness_score
                        row['created_at'] = report.created_at.isoformat()
                        row['category_match'] = report.category.slug == event['expected_category']
                        review_report(report.pk, {'status': 'under_review', 'category': report.category, 'severity': report.severity, 'feedback_text': 'Phản hồi mô phỏng: đã xem xét tình huống và đề nghị kiểm tra biện pháp ngăn chặn.', 'visibility': 'public' if variant=='B' else 'internal'})
                        feedback = report.feedback.filter(feedback_type='meaningful').first()
                        row['feedback_at'] = feedback.created_at.isoformat()
                        row['status'] = 'under_review'
                        if variant == 'B':
                            # Secret only in memory, never exported in raw results or logs.
                            import re
                            token = re.search(r'<code id="lookup-code">([^<]+)</code>', response.content.decode()).group(1)
                            lookup = client.post('/lookup/', {'token': token, 'csrfmiddlewaretoken': client.cookies['csrftoken'].value})
                            row['lookup_success'] = lookup.status_code == 200 and 'Phản hồi mô phỏng' in lookup.content.decode()
                            if not row['lookup_success']:
                                raise RuntimeError('lookup_failed')
                            row['feedback_seconds'] = (feedback.created_at-report.created_at).total_seconds()
                            row['feedback_state'] = 'observed_scripted'
                except Exception as exc:
                    row['system_error'] = True
                    row['error_type'] = type(exc).__name__  # Never include request/secret data.
                rows.append(row)
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            elapsed, cpu = time.perf_counter()-start, time.process_time()-cpu_start
            accepted = sum(r['accepted'] for r in rows)
            errors = sum(r['system_error'] for r in rows)
            feedback_values = [r['feedback_seconds'] for r in rows if r['feedback_seconds'] is not None]
            summary = {'seed': seed, 'variant': variant, 'attempts': len(rows), 'accepted': accepted, 'validation_rejected': sum(r['validation_rejected'] for r in rows), 'system_errors': errors, 'system_error_rate': errors/len(rows), 'technical_acceptance_rate': accepted/len(rows), 'input_completeness_mean': describe([r['input_completeness'] for r in rows])['mean'], 'input_completeness': describe([r['input_completeness'] for r in rows]), 'accepted_completeness': describe([r['accepted_completeness'] for r in rows]), 'submit_latency_ms': describe([r['submit_ms'] for r in rows]), 'feedback_seconds': describe(feedback_values), 'response_coverage': len(feedback_values)/accepted if variant=='B' and accepted else None, 'feedback_censored': accepted-len(feedback_values) if variant=='B' else None, 'runtime_seconds': elapsed, 'cpu_seconds': cpu, 'python_peak_allocated_bytes': peak, 'throughput_attempts_per_second': len(rows)/elapsed, 'trust_score': None, 'trust_status': 'Not Available', 'human_task_completion': None, 'classification_consistency': sum(r['category_match'] is True for r in rows)/accepted if accepted else None, 'started_at': run.started_at.isoformat(), 'finished_at': timezone.now().isoformat(), 'config': config}
            basename = f'seed{seed}_{variant}'
            with (raw/f'{basename}.csv').open('w', encoding='utf-8', newline='') as handle:
                writer = csv.DictWriter(handle,fieldnames=list(rows[0]))
                writer.writeheader(); writer.writerows(rows)
            (raw/f'{basename}.json').write_text(json.dumps({'summary': summary, 'events': rows}, ensure_ascii=False, indent=2), encoding='utf-8')
            (raw/f'{basename}.log').write_text(f"seed={seed} variant={variant} attempts={len(rows)} accepted={accepted} errors={errors}\n", encoding='utf-8')
            run.status = 'completed' if errors==0 else 'failed'
            run.finished_at = timezone.now()
            run.save()
            for name in ['input_completeness_mean','system_error_rate','runtime_seconds','response_coverage']:
                ExperimentResult.objects.create(run=run, metric_name=name, metric_value=summary[name], metadata={'source_type':'synthetic','actor':'scripted'})
            summaries.append(summary)
            print(f'{basename}: {accepted}/{len(rows)} accepted; {errors} system errors', flush=True)
    processed = out/'processed_results'
    processed.mkdir(parents=True,exist_ok=True)
    (processed/'summary.json').write_text(json.dumps({'kind':'synthetic technical measurement','runs': summaries},ensure_ascii=False,indent=2),encoding='utf-8')
    return summaries

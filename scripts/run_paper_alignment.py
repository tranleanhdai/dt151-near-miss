"""Execute authored paper-aligned scenarios; original study is a literature review."""
import argparse
import csv
import hashlib
import json
import os
import re
import secrets
import time
from collections import Counter
from datetime import datetime, timezone
from qa_support import ROOT, prepare, source_hashes

parser=argparse.ArgumentParser()
parser.add_argument('--label',default=datetime.now(timezone.utc).strftime('paper_%Y%m%dT%H%M%S'))
args=parser.parse_args()
if not re.fullmatch(r'[A-Za-z0-9_-]+',args.label):
    parser.error('Invalid label')
out=ROOT/'experiments/paper_results'/args.label
out.mkdir(parents=True,exist_ok=False)
prepare('paper_alignment')
from django.contrib.auth.models import User, Permission
from django.test import Client
from reports.models import NearMissReport, TaxonomyCategory
from reports.services import report_metrics
from experiments.paper_alignment.scenarios import generate_datasets, classify, SEEDS
manifest=generate_datasets()
protocol_path=ROOT/'experiments/configs/paper_alignment_protocol.json'
protocol=json.loads(protocol_path.read_text(encoding='utf-8'))
operator=User.objects.create_user('paper-research-operator',password=secrets.token_urlsafe(32),is_staff=True)
operator.user_permissions.add(*Permission.objects.filter(codename__in=['view_nearmissreport','change_nearmissreport']))
analyst=Client(enforce_csrf_checks=True)
analyst.force_login(operator)
categories=dict(TaxonomyCategory.objects.values_list('slug','pk'))
definition_rows,application_rows=[],[]
started=datetime.now(timezone.utc).isoformat()
code_snapshot=source_hashes()
for path in [Path for Path in (ROOT/'experiments/paper_alignment').glob('*.py')]:
    code_snapshot[path.relative_to(ROOT).as_posix()]=hashlib.sha256(path.read_bytes()).hexdigest()

for seed in SEEDS:
    data_path=ROOT/f'data/paper_aligned/scenarios_seed{seed}.json'
    scenarios=json.loads(data_path.read_text(encoding='utf-8'))
    for index,event in enumerate(scenarios):
        predicted=classify(event)
        route='near_miss_form' if predicted=='near_miss' else 'scope_review_required'
        definition_rows.append({'event_id':event['event_id'],'archetype_id':event['archetype_id'],'seed':seed,'expected_entity':event['expected_primary_entity'],'rule_entity':predicted,'definition_match':predicted==event['expected_primary_entity'],'route':route,'source_type':event['source_type']})
        if route!='near_miss_form':
            continue
        for variant in ['A','B']:
            condition=event['feedback_condition']
            row={'event_id':event['event_id'],'seed':seed,'variant':variant,'feedback_condition':condition,'source_type':'author_created_synthetic','actor':'automated_script','accepted':False,'token_available':False,'lookup_ok':None,'public_feedback_expected':variant=='B' and condition=='meaningful_public','public_feedback_seen':False,'internal_feedback_hidden':None,'observed_feedback_seconds':None,'simulated_feedback_seconds':None,'feedback_missing_kind':'not_applicable' if variant=='A' else 'censored','workflow_closed':False,'history_count':None,'checks_passed':False,'error_type':'','submit_ms':None}
            try:
                client=Client(enforce_csrf_checks=True,REMOTE_ADDR=f'198.19.{index//250}.{index%250+1}')
                url=f'/reports/{variant.lower()}/'
                client.get(url)
                csrf=client.cookies['csrftoken'].value
                payload={k:event[k] for k in ['title','description','occurred_at']}
                payload.update(category=categories[event['operational_category']],severity='high',csrfmiddlewaretoken=csrf)
                before=NearMissReport.objects.count()
                tick=time.perf_counter()
                response=client.post(url,payload,HTTP_ORIGIN='http://testserver')
                row['submit_ms']=(time.perf_counter()-tick)*1000
                row['accepted']=response.status_code==200 and NearMissReport.objects.count()==before+1
                assert row['accepted']
                report=NearMissReport.objects.latest('pk')
                match=re.search(r'<code id="lookup-code">([^<]+)</code>',response.content.decode())
                row['token_available']=match is not None
                assert row['token_available']==(variant=='B')
                review_url=f'/dashboard/reports/{report.pk}/'
                assert analyst.get(review_url).status_code==200
                admin_csrf=analyst.cookies['csrftoken'].value
                public_marker='PUBLIC RESEARCH RESPONSE: reviewed the scenario and recommended a change to the sharing review process.'
                internal_marker='INTERNAL RESEARCH NOTE: diagnostic details reserved for the review team and not for the reporter.'
                for step,status in enumerate(['under_review','classified','action_required','resolved','closed']):
                    feedback=''
                    if step==0 and condition!='acknowledgement_only':
                        feedback=public_marker if condition=='meaningful_public' else internal_marker
                    updated=analyst.post(review_url,{'status':status,'category':report.category_id,'severity':report.severity,'feedback_text':feedback,'visibility':'public' if condition=='meaningful_public' else 'internal','csrfmiddlewaretoken':admin_csrf},HTTP_ORIGIN='http://testserver')
                    assert updated.status_code==302
                report.refresh_from_db()
                row['workflow_closed']=report.status=='closed'
                row['history_count']=report.history.count()
                if variant=='B':
                    response=client.post('/lookup/',{'token':match.group(1),'csrfmiddlewaretoken':csrf},HTTP_ORIGIN='http://testserver')
                    page=response.content.decode()
                    row['lookup_ok']=response.status_code==200 and event['title'] in page
                    row['public_feedback_seen']=public_marker in page
                    row['internal_feedback_hidden']=internal_marker not in page
                    assert row['lookup_ok'] and row['internal_feedback_hidden']
                    assert row['public_feedback_seen']==row['public_feedback_expected']
                metrics=report_metrics([report])
                row['observed_feedback_seconds']=metrics['feedback_mean_seconds']
                if row['public_feedback_expected']:
                    assert row['observed_feedback_seconds'] is not None and row['observed_feedback_seconds']>=0
                    row['simulated_feedback_seconds']=event['planned_delay_seconds']
                    row['feedback_missing_kind']='observed_scripted'
                else:
                    assert row['observed_feedback_seconds'] is None
                assert row['workflow_closed'] and row['history_count']==6
                row['checks_passed']=True
            except Exception as exc:
                row['error_type']=type(exc).__name__
            application_rows.append(row)
    print(f'Seed {seed}: definition cases={len(scenarios)}, near-miss cases={sum(r["route"]=="near_miss_form" and r["seed"]==seed for r in definition_rows)}, app checks failed={sum(not r["checks_passed"] for r in application_rows if r["seed"]==seed)}',flush=True)

for name,rows in [('definition_checks',definition_rows),('application_checks',application_rows)]:
    with (out/f'{name}.csv').open('w',encoding='utf-8',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    (out/f'{name}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
groups=[]
for variant in ['A','B']:
    for condition in protocol['feedback_conditions']:
        rows=[r for r in application_rows if r['variant']==variant and r['feedback_condition']==condition]
        groups.append({'variant':variant,'condition':condition,'reports':len(rows),'checks_passed':sum(r['checks_passed'] for r in rows),'public_feedback_seen':sum(r['public_feedback_seen'] for r in rows),'response_coverage':sum(r['public_feedback_seen'] for r in rows)/len(rows) if variant=='B' else None,'time_metric_status':'not_applicable' if variant=='A' else 'observed_scripted' if condition=='meaningful_public' else 'censored'})
summary={'status':'passed' if all(r['definition_match'] for r in definition_rows) and all(r['checks_passed'] for r in application_rows) else 'failed','started_at':started,'finished_at':datetime.now(timezone.utc).isoformat(),'protocol':protocol,'protocol_sha256':hashlib.sha256(protocol_path.read_bytes()).hexdigest(),'dataset_manifest':manifest,'source_hashes':code_snapshot,'definition_cases':len(definition_rows),'distinct_archetypes':manifest['archetypes'],'definition_mismatches':sum(not r['definition_match'] for r in definition_rows),'entity_counts':dict(Counter(r['expected_entity'] for r in definition_rows)),'scope_review_cases':sum(r['route']=='scope_review_required' for r in definition_rows),'application_submissions':len(application_rows),'application_check_failures':sum(not r['checks_passed'] for r in application_rows),'groups':groups,'interpretation':'Definition consistency over authored structured facts, not classification accuracy of natural language; app feedback checks, not original paper experimental results.','trust_score':None}
(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'experiments/scratch/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.figure(figsize=(9,5));plt.barh(list(summary['entity_counts']),list(summary['entity_counts'].values()),color='#07818a');plt.xlabel('Authored scenario rows (including replicas)');plt.title('Table 1 alignment: coverage chosen by DT151');plt.figtext(.02,.01,'Synthetic; not observed paper frequencies; 27 archetypes x 10 replicas x 3 seeds',fontsize=8);plt.tight_layout(rect=(0,.04,1,1));plt.savefig(out/'taxonomy_coverage.png',dpi=150);plt.close()
b=[g for g in groups if g['variant']=='B']
plt.figure(figsize=(8,4));plt.bar([g['condition'] for g in b],[g['response_coverage'] for g in b],color='#07818a');plt.ylim(0,1.1);plt.ylabel('Public meaningful response coverage');plt.title('B: controlled feedback mechanism checks');plt.figtext(.02,.01,'Script-controlled conditions, not human efficacy. A: not applicable.',fontsize=8);plt.tight_layout(rect=(0,.04,1,1));plt.savefig(out/'feedback_controls.png',dpi=150);plt.close()
checksums={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.iterdir()) if p.is_file()}
(out/'manifest.json').write_text(json.dumps({'files':checksums},indent=2),encoding='utf-8')
(ROOT/'experiments/paper_results/latest.json').write_text(json.dumps({'path':out.relative_to(ROOT).as_posix(),'status':summary['status']},indent=2),encoding='utf-8')
print(f'Paper-aligned checks {summary["status"]}: {len(definition_rows)} definition cases, {len(application_rows)} app submissions. Original paper findings not reproduced.')
raise SystemExit(0 if summary['status']=='passed' else 1)

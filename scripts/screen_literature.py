"""Serialize the assistant's explicit record-level screening decisions, not a classifier.

Indices refer to the immutable 421-record snapshot. Re-run is refused on another source.
Decisions are single AI-reviewer judgments, pending human validation.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
RUN=ROOT/'literature/searches/20261012T035515864421Z'
OUT=ROOT/'literature/review'
RETAIN={
11:'Comparative review of international device reporting frameworks and stakeholder participation.',
30:'Cross-country regulatory comparison includes reporting design; check whether IRS is substantive in full text.',
71:'Scoping review of reporting and learning guidelines across specialized care units.',
95:'Review of individual and organizational barriers to device event reporting.',
99:'Broad medication safety review; assess depth of reporting-system synthesis in full text.',
108:'Systematic review of trust, blame and organizational influences on error reporting.',
132:'Review explicitly synthesizes reporting culture and system design recommendations.',
140:'Systematic review of interventions to improve professional adverse-event reporting.',
143:'Comparative national pharmacovigilance review; assess reporting design contribution.',
168:'Reviews multiple identification/classification systems and reporting accountability.',
176:'Systematic review of international definitions of reportable incidents.',
184:'Comparative literature search on reporting tools in India and other countries.',
214:'Review of reporting challenges and pharmacovigilance plans across countries.',
219:'Mixed review/consensus/development paper; check separability of general IRS review.',
224:'Predominantly NYPORTS history but includes cross-system comparison; retain conservatively.',
246:'Systematic review of incident recognition/reporting barriers and interventions.',
249:'Systematic review and qualitative synthesis of learning-system design and adoption.',
269:'Narrative overview of IRS design, incident definitions and learning across systems.',
272:'Review of general reporting, analysis, feedback and organizational learning.',
277:'Japan-centered policy review also describes reporting models; check scope in full text.',
291:'Review explicitly covers critical incident systems generally and emergency care.',
303:'Systematic review of interventions to increase incident reporting.',
305:'Broad safety overview with substantial general IRS recommendations; scope uncertain.',
319:'Transfusion error prevention overview; scope of IRS synthesis uncertain.',
322:'Literature review and cross-level model of reporting-system design.',
331:'Home infusion safety overview discusses reporting culture; scope uncertain.',
337:'Systematic thematic synthesis of barriers to reporting errors and near misses.',
362:'Policy research on state reporting regulation; review study design uncertain.',
365:'Overview of multiple surveillance methods; assess depth of IRS discussion.',
367:'Literature and institutional examples combined; determine whether general review is separable.',
368:'General systems approach to incident reporting and continuous improvement.',
370:'Review includes synthesized underreporting barriers, alongside error occurrence.',
381:'Comparative documentary review of reporting systems in multiple countries.',
391:'Broad medication error review; reporting design may be incidental, retain conservatively.',
416:'Review of athletic injury systems; outside healthcare/aviation population, confirm scope exclusion.',
418:'General human/system error review uses aviation reporting and medical learning.'}
ABSTRACT_READ={11,24,30,40,41,49,58,71,78,85,87,92,94,95,99,108,116,123,129,132,140,143,156,157,168,174,175,176,178,179,184,191,196,201,202,214,216,217,218,219,224,227,233,236,242,243,246,248,249,251,252,253,256,262,266,267,268,269,270,271,272,275,277,279,280,282,283,284,287,288,289,290,291,292,293,298,301,302,303,305,309,311,315,316,317,318,319,322,324,325,326,328,329,331,332,334,337,338,341,342,346,347,348,349,354,358,360,362,365,367,368,369,370,372,375,376,379,381,383,384,385,386,387,389,391,393,395,397,400,403,407,410,412,416,418}
# Exclusion groups were assigned after reading the corresponding titles/abstracts.
SINGLE={123,191,218,242,243,248,268,270,271,283,284,289,293,311,316,318,326,332,338,342,346,347,354,360,375,384,387,400}
PRIMARY={49,174,217,251,252,262,266,275,279,287,288,292,298,317,325,341,348,349,358,372,379,386,389,393,395,410,412}
ANALYTICAL={24,40,78,85,156,175,178,202,227,236,253,267,315}
OTHER={41,58,87,94,116,129,157,179,201,216,233,256,280,282,290,301,302,309,324,328,329,334,369,376,383,385,397,403,407}

def main():
    OUT.mkdir(exist_ok=True)
    raw=RUN/'page_001.json'
    manifest=json.loads((RUN/'manifest.json').read_text())
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==manifest['pages'][0]['sha256']
    records=json.loads(raw.read_text(encoding='utf-8'))['resultList']['result']
    assert len(records)==421
    retained=dict(RETAIN)
    retained[196]='Systematic review compares ICU reporting systems against WHO criteria and feedback loop.'
    rows=[]
    for i,r in enumerate(records):
        decision='retrieve_full_text' if i in retained else 'exclude'
        if i in retained: code,reason='POTENTIALLY_ELIGIBLE',retained[i]
        elif i in SINGLE: code,reason='SINGLE_SYSTEM','Focuses on one named reporting system/program rather than a general review of IRS.'
        elif i in PRIMARY: code,reason='PRIMARY_OR_REPORT_DATA','Primary evaluation, survey or incident-data analysis rather than a review of IRS.'
        elif i in ANALYTICAL: code,reason='SIGNAL_ANALYSIS','Focus is pharmacovigilance signal/data-analysis methods rather than reporting-system design and operation.'
        elif i in OTHER: code,reason='OTHER_FOCUS','Main subject is clinical care, regulation, other reporting, or safety generally; IRS is incidental or not the review objective.'
        elif i==92: code,reason='INCIDENT_DATA','Abstract analyzes reported X-ray exposure incidents, not reviews of IRS.'
        else: code,reason='CLINICAL_OR_INCIDENT_DATA','Title concerns a specific clinical exposure/outcome, case series, treatment safety, or analysis of adverse-event data; not a review of reporting-system design.'
        rows.append(dict(source_index=i,record_id=r['source']+':'+r['id'],title=r['title'],doi=r.get('doi',''),pmcid=r.get('pmcid',''),
            year=r.get('pubYear',''),decision=decision,reason_code=code,reason=reason,
            evidence_level='title_and_abstract' if i in ABSTRACT_READ and r.get('abstractText') else 'title_only',
            evidence_locator=f'page_001.json resultList.result[{i}]',reviewer='Codex single AI reviewer',human_validation='pending'))
    with (OUT/'screening_decisions.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=dict(source_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),records=len(rows),
        decisions=dict(Counter(r['decision'] for r in rows)),reason_counts=dict(Counter(r['reason_code'] for r in rows)),
        evidence_levels=dict(Counter(r['evidence_level'] for r in rows)),reviewer='single AI reviewer',human_validation='pending',
        title_duplicate_candidates=[{'indices':[93,109],'status':'same title; possible publication versions; not automatically merged'}])
    (OUT/'screening_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()

"""Persist source-read deductive evidence before comparing with Table A2.

The assignments below are manually reasoned by one AI, not keyword extraction.
This script intentionally does not load the published theme matrix.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
# Source ID, exact paragraph/block, theme, concise paraphrase (no copied excerpts).
CODES = [
('bib175','page_0007_block_007','Competence','Provide ongoing reporting training for all staff.'),
('bib175','page_0005_block_028','Confidentiality','Confidentiality concerns can discourage reports.'),
('bib175','page_0006_block_019','Ease of use','Simple accessible systems reduce reporting burden.'),
('bib175','page_0007_block_012..page_0007_block_013','Feedback','Feedback across units supports continued reporting.'),
('bib175','page_0006_block_013','Impunity','A blame-free environment encourages participation.'),
('bib175','page_0007_block_006','Integration','Poor integration across units restricts staff access.'),
('bib175','page_0007_block_010','Management support','Leadership commitment supports the reporting system.'),
('bib175','page_0006_block_015','Shared ownership and accountability','Leaders and staff jointly promote the reporting culture.'),
('bib175','page_0007_block_008','Standardization','Written guidance and flowcharts clarify reporting procedures.'),
('bib95','page_0009_block_020..page_0009_block_022','Case-focused','Narratives retain causal chains and prevention suggestions.'),
('bib95','page_0034_block_002..page_0034_block_003','Competence','Integrate reporting training with existing crew courses.'),
('bib95','page_0008_block_021..page_0008_block_024','Confidentiality','ASRS protects reporter confidentiality.'),
('bib95','page_0032_block_008..page_0032_block_020','Ease of use','Reduce workload with guided forms and automatic data entry.'),
('bib95','page_0009_block_007..page_0009_block_011','Feedback','Disseminate reporting lessons through multiple feedback products.'),
('bib95','page_0008_block_021..page_0008_block_024','Impunity','ASRS uses a nonpunitive reporting approach.'),
('bib95','page_0030_block_009..page_0030_block_015','Integration','Plan to combine reporting with other safety data.'),
('bib95','page_0029_block_014..page_0029_block_016','Shared ownership and accountability','Design requirements reflect pilots, administrators and regulators input.'),
('bib95','page_0029_block_012..page_0029_block_013','Speed and adaptivity','Allow carriers to adapt tools to local missions and culture.'),
('bib95','page_0013_block_006..page_0013_block_009','Standardization','A common glossary supports consistent coding across reviewers.'),
('bib95','page_0008_block_021..page_0008_block_024','Voluntariness','ASRS participation is voluntary.'),
('bib165','page_0005_block_009','Case-focused','Use previous cases to inform solutions and prevent recurrence.'),
('bib165','page_0005_block_005','Competence','Train staff in reporting and causal analysis.'),
('bib165','page_0005_block_011','Confidentiality','Consider confidentiality when designing reporting databases.'),
('bib165','page_0005_block_010','Ease of use','Provide brief and clear reporting forms.'),
('bib165','page_0005_block_010','Feedback','Return analysis findings and publish recommendations.'),
('bib165','page_0006_block_019','Impunity','Replace blame and shame with a learning approach.'),
('bib165','page_0005_block_008','Integration','Connect electronic reporting with medical records.'),
('bib165','page_0005_block_010','Management support','Secure managerial backing and financial resources.'),
('bib165','page_0005_block_006','Shared ownership and accountability','Use hospital staff input to shape reporting innovations.'),
('bib165','page_0007_block_007','Standardization','Communicate shared incident definitions and reporting procedures.'),
('bib165','page_0006_block_019','System orientation','Understand incidents as failures of systems rather than individuals alone.'),
('bib82','html_p_0007','Case-focused','Prefer detailed contextual incident analysis over superficial counts.'),
('bib82','html_p_0007','Competence','Use reviewers familiar with clinical work and human factors.'),
('bib82','html_p_0007','System orientation','Interpret organizational factors alongside the clinical narrative.'),
('bib82','html_p_0008','Integration','Reporting complements systematic safety data collection.'),
('bib83','html_p_0029','Case-focused','Systems retain narratives to explain reported events.'),
('bib83','html_p_0043','Competence','Peer experts analyze reports.'),
('bib83','html_p_0052','Confidentiality','Anonymity protects identities but limits follow-up and accountability.'),
('bib83','html_p_0043','Ease of use','Simplify reporting to support participation.'),
('bib83','html_p_0039','Feedback','Relevant continuous feedback sustains reporting.'),
('bib83','html_p_0043','Impunity','Provide practical immunity for reporters.'),
('bib83','html_p_0043','Independence','Independent organizations collect and analyze reports.'),
('bib83','html_p_0047','Integration','Confidential near-miss analysis complements accident investigation.'),
('bib83','html_p_0043','Management support','Maintain leadership support for reporting.'),
('bib83','html_p_0059','Shared ownership and accountability','Involve the community in oversight and support.'),
('bib83','html_p_0043','Speed and adaptivity','Return meaningful feedback rapidly.'),
('bib83','html_p_0013','Standardization','Agreed definitions support collection, priorities and evaluation.'),
('bib83','html_p_0045','System orientation','Move beyond individual performance to team and organizational causes.'),
('bib83','html_p_0050','Voluntariness','Voluntary and mandatory reporting have complementary roles and limitations.'),
('bib84','body_p_0006','Case-focused','Analyze local incidents to develop context-appropriate actions.'),
('bib84','body_p_0051','Competence','Use multidisciplinary investigating committees with clinical expertise.'),
('bib84','body_p_0041','Feedback','Share the investigation report with patients or relatives.'),
('bib84','body_p_0053','Impunity','Fear of punishment can persist despite a learning-oriented culture.'),
('bib84','body_p_0055','Integration','Incident analysis is one component of wider safety improvement.'),
('bib84','body_p_0051','Management support','Hospital boards support committees and reporting systems.'),
('bib84','body_p_0018','Shared ownership and accountability','Seek patients and relatives input into investigations.'),
('bib84','body_p_0012','Speed and adaptivity','Evaluate how promptly investigation begins after identification.'),
('bib84','body_p_0009','Standardization','Apply common criteria to score investigation quality.'),
('bib84','body_p_0031','System orientation','Consider contributing factors beyond the hospitals control.'),
('bib94','html_p_0050','Case-focused','Open narratives preserve chronology and contributing context.'),
('bib94','html_p_0053','Competence','Trained analysts interpret human and organizational factors.'),
('bib94','html_p_0045','Confidentiality','Anonymous reporting is an identified facilitator.'),
('bib94','html_p_0050','Ease of use','Use short accessible forms with low reporting effort.'),
('bib94','html_p_0055','Feedback','Return findings to reporters and those implementing recommendations.'),
('bib94','html_p_0048','Impunity','Protect reporters from disciplinary action.'),
('bib94','html_p_0048','Integration','Fit reporting into existing structures and clinical workflows.'),
('bib94','html_p_0045','Management support','Managers promote reporting through their own conduct.'),
('bib94','html_p_0055','Shared ownership and accountability','Local users help design feedback products.'),
('bib94','html_p_0054','Speed and adaptivity','Protect investigation time for prompt handling of serious events.'),
('bib94','html_p_0053','Standardization','Make report selection and analysis follow transparent common procedures.'),
('bib94','html_p_0054','System orientation','Connect front-line failures to other system components.'),
('bib94','html_p_0049','Voluntariness','Discuss competing participation incentives in mandatory and voluntary systems.'),
('bib173','html_p_0056','Competence','Combine clinical, cognitive and usability expertise in system development.'),
('bib173','html_p_0034','Confidentiality','Identity protection is a commonly observed design feature.'),
('bib173','html_p_0041','Ease of use','Hierarchical input reduces memory demands and reporting effort.'),
('bib173','html_p_0042','Feedback','Reviewer comments support correction and ongoing reporter learning.'),
('bib173','html_p_0046','Integration','Connect reporting with existing clinical information systems.'),
('bib173','html_p_0037','Speed and adaptivity','Notifications support timely reporter-reviewer communication.'),
('bib173','html_p_0040','Standardization','Validate required fields, consistent values and expected data formats.'),
('bib178','body_p_0051','Competence','Understanding the reporting purpose and process supports participation.'),
('bib178','body_p_0070','Confidentiality','Participants prefer confidential accessible reporting channels.'),
('bib178','body_p_0060','Ease of use','Reduce access costs and restrictions on reporting hours.'),
('bib178','body_p_0056','Feedback','Lack of response discourages subsequent reports.'),
('bib178','body_p_0073','Integration','Integrate reporting education into person-centred care.'),
('bib178','body_p_0074','Management support','Government and regulators support follow-up mechanisms.'),
('bib178','body_p_0053','Shared ownership and accountability','Clarify shared patient and professional responsibility for reporting.'),
('bib26','html_p_0080','Case-focused','Rich contextual descriptions reveal causes beyond aggregate statistics.'),
('bib26','html_p_0093','Confidentiality','Confidential and anonymous channels can support psychological safety.'),
('bib26','html_p_0100','Feedback','Missing feedback loops hinder organizational learning.'),
('bib26','html_p_0093','Impunity','Reduce blame and fear of reprisals.'),
('bib26','html_p_0095','Integration','Embed reporting within wider quality improvement interventions.'),
('bib26','html_p_0099','Shared ownership and accountability','Local clinical ownership supports commitment and learning.'),
('bib26','html_p_0100','Standardization','Agreed event definitions enable comparison and evaluation.'),
('bib26','html_p_0101','System orientation','Examine broader settings and processes behind reported errors.'),
('bib92','page_0003_block_002','Competence','Train reporters and use expert analysts.'),
('bib92','page_0003_block_002','Confidentiality','Anonymous reporting is identified as a supporting condition.'),
('bib92','page_0003_block_002','Ease of use','Keep forms concise and interfaces easy to use.'),
('bib92','page_0003_block_002','Feedback','Provide outcomes to both reporters and colleagues.'),
('bib92','page_0003_block_002','Impunity','Support a nonjudgmental culture and protect reporters.'),
('bib92','page_0004_block_002','Integration','Combine reporting with other event-monitoring approaches.'),
('bib92','page_0003_block_002','Management support','Institutions communicate safety goals and support reporting staff.'),
('bib92','page_0004_block_004','Shared ownership and accountability','Departmental ownership can strengthen frontline commitment.'),
('bib92','page_0003_block_002','Speed and adaptivity','Conduct comprehensive analysis promptly.'),
('bib92','page_0002_block_004','Standardization','Common formats support consistent reporting and analysis.'),
('bib92','page_0001_block_015','System orientation','Use causal analysis to address weaknesses in processes.'),
]

CAUTIONS = [
('bib175','page_0007_block_009','Training alone did not achieve optimal results in the examples discussed.'),
('bib95','page_0030_block_002..page_0030_block_007','The proposed ideal system still lacks evidence of achieving its intended outcomes.'),
('bib165','page_0001_block_014','Reported event numbers reflect reporting culture, not service quality directly.'),
('bib82','html_p_0005','Report counts are not a direct measure of harm or safety.'),
('bib83','html_p_0052','Anonymous reporting can prevent follow-up and weaken accountability.'),
('bib84','body_p_0055','Investigation quality does not measure overall hospital safety.'),
('bib94','html_p_0049','Mandatory reporting may motivate participation; voluntariness has tradeoffs.'),
('bib173','html_p_0057','Published system descriptions may omit features, biasing estimated prevalence.'),
('bib178','body_p_0071','Educational interventions have limited evidence of sustained reporting improvement.'),
('bib26','html_p_0104','Evidence for lasting safety outcomes and double-loop learning remains limited.'),
('bib92','page_0004_block_002','Different detection methods capture different incidents; reporting alone is insufficient.'),
]

def locate(paragraphs, locator):
    """Resolve one exact locator or a contiguous block span; never fuzzy match."""
    byid = {p['locator']: i for i,p in enumerate(paragraphs)}
    ends = locator.split('..')
    start, end = byid[ends[0]], byid[ends[-1]]
    assert start <= end
    selected = paragraphs[start:end+1]
    return dict(text=' '.join(p['text'] for p in selected),section=selected[0]['section'])

def main():
    access = {r['record_id']: r for r in json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']}
    audit_path=BASE/'coding_audit.csv'
    audit={}
    if audit_path.exists():
        with audit_path.open(encoding='utf-8-sig',newline='') as f:
            audit={(r['record_id'],r['theme']):r for r in csv.DictReader(f)}
    rows = []
    for rid, locator, theme, paraphrase in CODES:
        decision=audit.get((rid,theme))
        if decision:
            if decision['decision']!='retain_supported':continue
            locator=decision['locator']
            if rid=='bib84' and theme=='Speed and adaptivity':
                paraphrase='Definitions of incidents change as standards and expectations evolve.'
        source = access[rid]
        assert source['status'] == 'fulltext_retrieved'
        path = BASE/'fulltexts'/(rid+'.'+source['format'])
        assert hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256']
        paragraphs = json.loads((BASE/'fulltexts'/(rid+'.paragraphs.json')).read_text(encoding='utf-8'))
        p = locate(paragraphs, locator)
        rows.append(dict(record_id=rid, theme=theme, status='supported', locator=locator,
                         section=p['section'], paraphrase=paraphrase,
                         paragraph_sha256=hashlib.sha256(p['text'].encode()).hexdigest(),
                         source_sha256=source['sha256'], source_url=source['source_url'],
                         coding_method='targeted_deductive_single_AI_nonblind', human_validation='pending'))
    assert len(rows) == len({(r['record_id'], r['theme']) for r in rows})
    with (BASE/'evidence.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    cautions=[]
    for rid, locator, text in CAUTIONS:
        p=locate(json.loads((BASE/'fulltexts'/(rid+'.paragraphs.json')).read_text(encoding='utf-8')),locator)
        cautions.append(dict(record_id=rid,locator=locator,paraphrase=text,source_url=access[rid]['source_url'],
                             paragraph_sha256=hashlib.sha256(p['text'].encode()).hexdigest(),source_sha256=access[rid]['sha256']))
    (BASE/'cautions.json').write_text(json.dumps(cautions,ensure_ascii=False,indent=2),encoding='utf-8')
    scopes=[]
    for rid in sorted({r[0] for r in CODES}):
        source=access[rid]
        scopes.append(dict(record_id=rid,source_sha256=source['sha256'],
                           identity_check='AI checked PDF title/authors against published reference' if source['format']=='pdf' else 'DOI/title metadata match with PMC identifier',
                           version_note='Author-hosted manuscript; PDF pagination differs from journal pagination' if rid=='bib95' else 'Publisher or PMC full text',
                           reading_scope='Targeted reading of substantive passages; not exhaustive coding of every paragraph, table and supplement',
                           evidence_locators=sorted({r['locator'] for r in rows if r['record_id']==rid}),human_validation='pending'))
    (BASE/'reading_scope.json').write_text(json.dumps(scopes,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(rows)} evidence links; {len({r[0] for r in CODES})} source documents; {len(cautions)} cautions.')

if __name__ == '__main__':
    main()

"""Persist manually assigned, deductive AI coding with resolvable paragraph evidence.

This is a targeted extraction, not exhaustive coding or independent replication.
No theme is inferred from a keyword or from the published Table A2 assignments.
"""
import csv
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/review'
# (PMC identifier, paragraph, theme, paraphrase). Each was inspected in full-text XML.
CODES=[
('PMC8468915',12,'Impunity','Prioritize corrective action rather than assigning blame.'),
('PMC8468915',13,'Confidentiality','Allow reporters to withhold their identity.'),
('PMC8468915',14,'Speed and adaptivity','Analyze urgent reports promptly and direct them to people able to act.'),
('PMC8468915',14,'Feedback','Make responses visible, useful and constructive.'),
('PMC8468915',15,'Shared ownership and accountability','Involve stakeholders across the organization.'),
('PMC8468915',16,'Management support','Senior leaders provide authority to address unsafe practices.'),
('PMC8468915',17,'Ease of use','Reduce reporting screens and balance detail against effort.'),
('PMC8468915',18,'Case-based learning','Avoid aggregate counts displacing root-cause analysis and corrective action.'),
('PMC8468915',19,'System-orientation','Address systemic deficiencies rather than locating responsibility solely in individuals.'),
('PMC8468915',20,'Competence','Use experts capable of assessing cases and system conditions.'),
('PMC8468915',10,'Standardization','Use a common taxonomy to characterize and analyze errors.'),
('PMC8468915',7,'Voluntariness','Discusses both voluntary learning benefits and mandatory reporting tensions.'),
('PMC4828618',5,'Independence','Introduces independence as a WHO design principle; this is secondary attribution.'),
('PMC4828618',33,'Confidentiality','Recommends confidential reporting with an anonymous option.'),
('PMC4828618',36,'Integration','Fit reporting into routine work.'),
('PMC4828618',38,'Standardization','Apply a common classification system.'),
('PMC4828618',44,'Feedback','Acknowledge individual reports and explain processing.'),
('PMC4828618',45,'Feedback','Provide analysis and resulting solutions to the relevant professional group.'),
('PMC4828618',49,'Impunity','Proposes legal protection as a precondition, not something software alone supplies.'),
('PMC4828618',51,'Management support','Calls for leadership by managers and respected frontline staff.'),
('PMC11489802',21,'Feedback','The review describes feedback processes among multifaceted interventions.'),
('PMC11489802',25,'Integration','Combines unit reporting with other methods; reports heterogeneous outcomes.'),
('PMC4384231',26,'Impunity','Fear of punishment and legal repercussions appear among reporting barriers.'),
('PMC4384231',24,'Feedback','Some staff cannot tell whether reports produced actions or changes.'),
('PMC4384231',31,'Competence','Training on what and how to report is an identified facilitator.'),
('PMC4384231',31,'Ease of use','Participants indicate that easier reporting could support participation.'),
('PMC8612884',30,'Standardization','Reportable incidents need clear, recognizable definitions.'),
('PMC8612884',33,'Speed and adaptivity','Suggests keeping detailed event lists amendable as practice evolves.'),
('PMC8612884',38,'Confidentiality','Confidentiality and anonymity support a learning-oriented reporting environment.'),
('PMC12355492',31,'Standardization','Recommends harmonized reporting protocols across jurisdictions.'),
('PMC12355492',31,'Competence','Recommends structured training and integration into professional education.'),
('PMC12690297',44,'Integration','Describes fragmentation from separate reporting channels and a need for coordination.'),
('PMC12030464',72,'Ease of use','Complex forms and limited patient-oriented platforms contribute to reporting barriers.'),
('PMC12030464',75,'Impunity','Recommends a reporting culture that avoids blame.'),
('PMC8265409',40,'Ease of use','Compares reporting channels and their accessibility for patients and professionals.'),
('PMC8265409',44,'Competence','Describes training and capacity-building for reporting participants.'),
('PMC9844306',43,'Integration','Describes national reporting databases alongside a shared international repository.'),
('PMC3985240',76,'Impunity','Synthesizes fear of reprimand and the need for nonpunitive reporting.'),
('PMC3985240',76,'Confidentiality','Connects reporting fears with the need for anonymous reporting.'),
('PMC11520514',273,'Ease of use','Evidence for process simplification is low or very low certainty; more reports are not assured.'),
('PMC11520514',272,'Voluntariness','Discusses coercion/incentives and possible false reporting; included studies did not measure false reports.')]

def main():
    access=json.loads((BASE/'fulltext_access.json').read_text(encoding='utf-8'))
    bypmc={r['pmcid']:r for r in access if r['status']=='retrieved'}
    rows=[]
    for pmc,number,theme,interpretation in CODES:
        source=bypmc[pmc]
        data=(BASE/'fulltexts'/(pmc+'.xml')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==source['sha256']
        paragraphs=json.loads((BASE/'fulltexts'/(pmc+'.paragraphs.json')).read_text(encoding='utf-8'))
        p=paragraphs[number-1]
        assert p['locator']==f'body_p_{number:04}'
        rows.append(dict(record_id=source['record_id'],pmcid=pmc,theme=theme,evidence_locator=p['locator'],
            section=p['section'],xpath=p['xpath'],paraphrase=interpretation,
            paragraph_sha256=hashlib.sha256(p['text'].encode()).hexdigest(),source_sha256=source['sha256'],
            source_url='https://europepmc.org/articles/'+pmc,
            coding_method='targeted_deductive_single_AI_reviewer',human_validation='pending'))
    with (BASE/'deductive_evidence.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    decisions=[]
    for a in access:
        acquired=a['status']=='retrieved'
        decisions.append(dict(record_id=a['record_id'],pmcid=a['pmcid'],
            decision='include_provisional' if acquired else 'awaiting_access_or_assessment',
            assessment='Targeted inspection of relevant body sections; general/multi-system reporting synthesis identified.' if acquired else 'Not assessed as ineligible; no verified full-text assessment yet.',
            scope_note='Mixed review and development/consensus; only general review/recommendations used.' if a['source_index']=='219' else '',
            exhaustive_reading=False,independent_human_validation='pending'))
    (BASE/'fulltext_decisions.json').write_text(json.dumps(decisions,indent=2),encoding='utf-8')
    print(json.dumps(dict(provisionally_included=sum(d['decision']=='include_provisional' for d in decisions),
        awaiting=sum(d['decision']!='include_provisional' for d in decisions),evidence_rows=len(rows),
        observed_themes=len({r['theme'] for r in rows}),coding='targeted, not exhaustive')))
if __name__=='__main__':main()

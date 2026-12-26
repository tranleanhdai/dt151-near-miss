"""Validate provenance, flow conservation and each coded paragraph against source XML."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from lxml import etree
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/review'
def main():
    decisions=list(csv.DictReader((BASE/'screening_decisions.csv').open(encoding='utf-8-sig')))
    screening=json.loads((BASE/'screening_summary.json').read_text())
    source=ROOT/'literature/searches/20261012T035515864421Z/page_001.json'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==screening['source_sha256']
    original=json.loads(source.read_text(encoding='utf-8'))['resultList']['result']
    assert len(decisions)==len(original)==len({r['record_id'] for r in decisions})
    for row in decisions:
        actual=original[int(row['source_index'])]
        assert row['record_id']==actual['source']+':'+actual['id'] and row['title']==actual['title']
        assert row['reason'] and row['evidence_locator'] and row['human_validation']=='pending'
    flow=Counter(r['decision'] for r in decisions)
    assert dict(flow)==screening['decisions']
    full=json.loads((BASE/'fulltext_decisions.json').read_text())
    assert {r['record_id'] for r in full}=={r['record_id'] for r in decisions if r['decision']=='retrieve_full_text'}
    evidence=list(csv.DictReader((BASE/'deductive_evidence.csv').open(encoding='utf-8-sig')))
    themes={'Case-based learning','Competence','Confidentiality','Ease of use','Feedback','Impunity','Independence','Integration','Management support','Shared ownership and accountability','Speed and adaptivity','Standardization','System-orientation','Voluntariness'}
    for row in evidence:
        data=(BASE/'fulltexts'/(row['pmcid']+'.xml')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==row['source_sha256']
        root=etree.fromstring(data,etree.XMLParser(resolve_entities=False,no_network=True))
        p=root.xpath(row['xpath'])
        assert len(p)==1
        normalized=' '.join(' '.join(p[0].itertext()).split())
        assert hashlib.sha256(normalized.encode()).hexdigest()==row['paragraph_sha256']
        assert row['theme'] in themes
        assert any(f['record_id']==row['record_id'] and f['pmcid']==row['pmcid'] and f['decision']=='include_provisional' for f in full)
    assert len({(e['record_id'],e['theme'],e['evidence_locator']) for e in evidence})==len(evidence)
    result=dict(status='passed',screened=len(decisions),excluded=flow['exclude'],fulltext_candidates=flow['retrieve_full_text'],
        provisionally_included=sum(r['decision']=='include_provisional' for r in full),
        unresolved=sum(r['decision']!='include_provisional' for r in full),verified_evidence_rows=len(evidence),
        validation_scope='Artifact consistency and provenance, not scientific correctness or human agreement')
    assert result['screened']==result['excluded']+result['fulltext_candidates']
    assert result['fulltext_candidates']==result['provisionally_included']+result['unresolved']
    (BASE/'verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()

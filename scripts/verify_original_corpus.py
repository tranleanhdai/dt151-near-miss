"""Check provenance against raw XML/HTML/PDF and all comparison arithmetic.

Passing validates traceability and arithmetic, not the scientific correctness of
the single-reviewer interpretations. Requires local raw-source caches.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path
from lxml import etree, html
from code_original_corpus import locate

ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/original_corpus'

def csvrows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def digest(data):return hashlib.sha256(data).hexdigest()

def main():
    records=json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']
    evidence=csvrows(BASE/'evidence.csv')
    cautions=json.loads((BASE/'cautions.json').read_text(encoding='utf-8'))
    audit=csvrows(BASE/'coding_audit.csv') if (BASE/'coding_audit.csv').exists() else []
    ambiguous={(r['record_id'],r['theme']) for r in audit if r['decision']=='needs_more_evidence'}
    assert len(records)==37 and len({r['record_id'] for r in records})==37
    assert {r['record_id'] for r in records}=={r['record_id'] for r in csvrows(ROOT/'literature/published_corpus.csv')}
    byid={r['record_id']:r for r in records}
    pars={}
    checked=0
    for r in records:
        if r['status']!='fulltext_retrieved':continue
        rid=r['record_id'];fmt=r['format'];raw=(BASE/'fulltexts'/(rid+'.'+fmt)).read_bytes()
        assert digest(raw)==r['sha256'],rid
        paragraphs=json.loads((BASE/'fulltexts'/(rid+'.paragraphs.json')).read_text(encoding='utf-8'))
        assert len(paragraphs)==r['paragraphs'] and len({p['locator'] for p in paragraphs})==len(paragraphs)
        pars[rid]=paragraphs
        used={e['locator'] for e in evidence+cautions+audit if e['record_id']==rid}
        if not used:continue
        if fmt=='xml':tree=etree.fromstring(raw,etree.XMLParser(resolve_entities=False,no_network=True))
        elif fmt=='html':tree=html.fromstring(raw)
        else:
            try:import pymupdf
            except ImportError:
                sys.path.insert(0,str(ROOT/'experiments/scratch/pdf_tools'));import pymupdf
            doc=pymupdf.open(stream=raw,filetype='pdf')
        indices={p['locator']:i for i,p in enumerate(paragraphs)}
        for locator in used:
            ends=locator.split('..');start,end=indices[ends[0]],indices[ends[-1]]
            assert start<=end
            for p in paragraphs[start:end+1]:
                if fmt in ('xml','html'):
                    nodes=tree.xpath(p['xpath']);assert len(nodes)==1
                    text=' '.join(' '.join(nodes[0].itertext()).split())
                else:
                    text=' '.join(doc[p['page']-1].get_text('blocks')[p['block']-1][4].split())
                assert text==p['text'],(rid,p['locator'])
                checked+=1
        if fmt=='pdf':doc.close()
    for e in evidence+cautions+audit:
        source=byid[e['record_id']]
        assert e['source_sha256']==source['sha256'] and e['source_url']==source['source_url']
        text=locate(pars[e['record_id']],e['locator'])['text']
        assert digest(text.encode())==e['paragraph_sha256']
    pub=csvrows(ROOT/'literature/published_theme_matrix.csv');themes=list(pub[0])[1:]
    original={(r['record_id'],t) for r in pub for t in themes if r[t]=='1'}
    observed={(r['record_id'],r['theme']) for r in evidence}
    assert len(observed)==len(evidence) and all(t in themes for _,t in observed)
    coded={r for r,t in observed};subset={(r,t) for r,t in original if r in coded}
    scopes=json.loads((BASE/'reading_scope.json').read_text(encoding='utf-8'))
    assert {r['record_id'] for r in scopes}==coded
    for r in scopes:assert r['source_sha256']==byid[r['record_id']]['sha256']
    s=json.loads((BASE/'comparison_summary.json').read_text(encoding='utf-8'))
    assert s['published_links']==len(original)==209
    assert s['shared_links']==len(original&observed)
    assert s['additional_links']==len(observed-original)
    assert s['published_links_not_yet_recovered']==len(subset-observed)
    assert s['evidence_links']==len(observed)==s['shared_links']+s['additional_links']
    assert s['published_links_on_coded_subset']==s['shared_links']+s['published_links_not_yet_recovered']
    assert s['fulltexts_retrieved']==len(pars) and s['documents_with_targeted_evidence']==len(coded)
    assert s['themes_with_support']==len({t for _,t in observed})
    assert s['accuracy'] is None and s['kappa'] is None
    cells=csvrows(BASE/'cell_comparison.csv')
    assert len(cells)==37*14 and len({(r['record_id'],r['theme']) for r in cells})==37*14
    for c in cells:
        key=(c['record_id'],c['theme'])
        assert int(c['published'])==int(key in original)
        assert c['evidence_status']==('supported' if key in observed else 'needs_more_evidence' if key in ambiguous else 'unassessed')
    matrix=csvrows(BASE/'recoded_matrix.csv')
    for r in matrix:
        for t in themes:assert r[t]==('1' if (r['record_id'],t) in observed else '')
    assert sum(c['evidence_status']!='supported' for c in cells)==s['unknown_cells']
    assert sum(c['evidence_status']=='needs_more_evidence' for c in cells)==s['ambiguous_cells']
    if audit:
        assert len(audit)==len({(r['record_id'],r['theme']) for r in audit})==107
        assert observed=={(r['record_id'],r['theme']) for r in audit if r['decision']=='retain_supported'}
        audit_summary=json.loads((BASE/'coding_audit_summary.json').read_text(encoding='utf-8'))
        for name,sha in audit_summary['baseline_hashes'].items():
            assert digest((BASE/'versions/v1'/name).read_bytes())==sha
    result=dict(status='passed',fulltext_hashes=len(pars),evidence_links=len(evidence),cautions=len(cautions),
                raw_source_blocks_checked=checked,matrix_cells=len(cells),unknown_cells=s['unknown_cells'],
                coding_audit_rows=len(audit),ambiguous_cells=len(ambiguous),scientific_interpretations_validated=False,human_review='pending')
    (BASE/'verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    paths=[p for p in BASE.iterdir() if p.is_file() and p.name!='artifact_manifest.json']
    paths += [ROOT/'scripts'/n for n in ('fetch_original_corpus.py','fetch_original_fallbacks.py','probe_original_access.py','code_original_corpus.py','summarize_original_corpus.py','verify_original_corpus.py')]
    paths += [DOC for DOC in (ROOT/'docs/original_corpus_results.md',ROOT/'docs/original_corpus_results.docx',ROOT/'docs/literature/original_corpus_comparison.png',ROOT/'docs/literature/original_corpus_browser.html')]
    if audit:paths += [ROOT/'scripts/audit_original_coding.py',ROOT/'docs/original_coding_audit.md']+list((BASE/'versions/v1').iterdir())
    manifest={p.relative_to(ROOT).as_posix():digest(p.read_bytes()) for p in paths}
    (BASE/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()

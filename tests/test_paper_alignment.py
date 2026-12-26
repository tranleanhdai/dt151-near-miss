import hashlib
import json
import pytest
from experiments.paper_alignment.scenarios import ARCHETYPES, SEEDS, classify, generate, generate_datasets

@pytest.mark.parametrize('seed',SEEDS)
def test_paper_scenarios_reproducible(seed):
    rows=generate(seed)
    assert rows==generate(seed)
    assert len(rows)==270 and len({r['event_id'] for r in rows})==270
    assert len({r['archetype_id'] for r in rows})==27
    assert all(r['source_type']=='author_created_synthetic' for r in rows)
    assert sum(r['expected_primary_entity']=='near_miss' for r in rows)==30

@pytest.mark.parametrize('impact,potential,expected',[(False,True,'near_miss'),(False,False,'marginal_incident'),(True,True,'critical_incident'),(None,True,'insufficient_information'),(False,None,'insufficient_information'),(True,None,'critical_incident')])
def test_boundary_definitions(impact,potential,expected):
    assert classify({'observation_focus':'event','significant_impact_occurred':impact,'significant_impact_possible':potential})==expected

def test_rule_does_not_use_expected_label():
    row={'observation_focus':'event','significant_impact_occurred':False,'significant_impact_possible':True,'expected_primary_entity':'critical_incident'}
    assert classify(row)=='near_miss'

def test_non_event_is_not_automatically_near_miss():
    row={'observation_focus':'weakness','significant_impact_occurred':False,'significant_impact_possible':True}
    assert classify(row)=='vulnerability'

def test_paper_manifest(tmp_path):
    manifest=generate_datasets(tmp_path)
    assert not manifest['original_paper_dataset']
    for entry in manifest['files']:
        assert hashlib.sha256((tmp_path/entry['path']).read_bytes()).hexdigest()==entry['sha256']

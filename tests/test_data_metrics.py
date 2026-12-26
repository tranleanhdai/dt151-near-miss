import csv
import json
import pytest
from experiments.generate_events import events, validate_rows, read_events, generate_all, COUNTS
from experiments.calculate_metrics import describe, input_completeness
from experiments.statistical_analysis import paired_seed_analysis
from reports.models import TaxonomyCategory, UsabilityResponse
from dashboard.views import trust_summary

@pytest.mark.parametrize('seed',[42,123,2026])
def test_generator(seed):
    rows = events(seed)
    assert rows == events(seed)
    assert len(rows) == 300
    assert validate_rows(rows)['category_counts'] == COUNTS
    assert all(r['source_type']=='synthetic' for r in rows)

def test_duplicates_rejected():
    rows = events(42)
    with pytest.raises(ValueError,match='Duplicate'):
        validate_rows(rows+[rows[0]])

def test_corrupt_csv(tmp_path):
    path = tmp_path/'broken.csv'
    path.write_text('event_id,title\nx,bad\n',encoding='utf-8')
    with pytest.raises(ValueError,match='schema'):
        read_events(path)

def test_manifest_checksums(tmp_path):
    import hashlib
    manifest = generate_all(tmp_path)
    for item in manifest['files']:
        assert hashlib.sha256((tmp_path/item['path']).read_bytes()).hexdigest()==item['sha256']
        assert len(read_events(tmp_path/item['path'])) == 300

def test_descriptive_missing():
    assert describe([None,None])['mean'] is None
    result = describe([1,2,3,None])
    assert result['mean']==2 and result['sd']==1 and result['median']==2

@pytest.mark.django_db
def test_completeness_validity():
    payload = {'title':'Valid report', 'description':'This is a sufficiently detailed synthetic description.', 'category':TaxonomyCategory.objects.first().pk, 'occurred_at':'2025-01-01T00:00', 'severity':'high'}
    assert input_completeness(payload,'A')[0]==1
    payload['occurred_at']='not a date'
    assert input_completeness(payload,'B')[0]==.8
    payload['category']=9999
    assert input_completeness(payload,'B')[0]==.6

def test_paired_seed_unit():
    rows = [{'seed':seed,'variant':v,'input_completeness_mean':.96,'system_error_rate':0,'runtime_seconds':10+(v=='B')} for seed in [42,123,2026] for v in ['A','B']]
    stats = paired_seed_analysis(rows)['metrics']['input_completeness_mean']
    assert stats['n_seed_pairs']==3 and stats['difference_B_minus_A']==0
    assert stats['cohen_dz'] is None and stats['exact_sign_flip_p']==1

@pytest.mark.django_db
def test_unverified_survey_excluded(client):
    payload = {'participant_code':'P-TEST0001','variant':'B','task_completion':True,'consent':True,**{f'trust_q{i}':4 for i in range(1,6)}}
    assert client.post('/survey/',payload).context['done']
    response = UsabilityResponse.objects.get()
    assert not response.verified_real
    assert trust_summary()['B']['mean'] is None
    assert not client.post('/survey/',payload).context['done']
    # Test-only synthetic survey; database rolled back after test.
    response.verified_real=True
    response.save()
    assert trust_summary()['B']['mean']==4

@pytest.mark.django_db
def test_survey_range_and_identity(client):
    payload = {'participant_code':'real@example.com','variant':'B','consent':True,**{f'trust_q{i}':6 for i in range(1,6)}}
    assert not client.post('/survey/',payload).context['done']
    assert UsabilityResponse.objects.count()==0

@pytest.mark.django_db
def test_sql_injection_is_not_lookup(client):
    response = client.post('/lookup/',{'token':"' OR 1=1 --"})
    assert response.status_code==200
    assert response.context.get('report') is None

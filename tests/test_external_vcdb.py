import json

import pytest

from experiments.external_vcdb import run as vcdb


def rec(disclosure, varieties=('Personal',), label='Confirmed'):
    conf = {'data': [{'variety': v} for v in varieties]}
    if disclosure is not None:
        conf['data_disclosure'] = disclosure
    return {'security_incident': label, 'attribute': {'confidentiality': conf}}


def test_label_is_never_used_as_input():
    a = vcdb.to_case(rec('No', label='Near miss'))
    b = vcdb.to_case(rec('No', label='Confirmed'))
    assert a == b


@pytest.mark.parametrize('disclosure,m0,m1', [
    ('Yes', 'critical_incident', 'critical_incident'),
    ('No', 'near_miss', 'near_miss'),
    ('Potentially', 'near_miss', 'insufficient_information'),
    ('Unknown', 'insufficient_information', 'insufficient_information'),
    (None, 'insufficient_information', 'insufficient_information'),
])
def test_mapping_m0_vs_m1(disclosure, m0, m1):
    got0, got1, _ = vcdb.predict(rec(disclosure))
    assert (got0, got1) == (m0, m1)


def test_non_sensitive_data_leaves_potential_unknown():
    assert vcdb.predict(rec('No', ('Unknown',)))[:2] == ('insufficient_information', 'insufficient_information')


def test_sensitivity_variant_makes_models_agree():
    assert vcdb.predict(rec('Potentially'), 'none')[:2] == ('insufficient_information', 'insufficient_information')


def test_tampered_dataset_is_rejected(tmp_path):
    bad = tmp_path / 'vcdb.json.zip'
    bad.write_bytes(b'not the dataset')
    with pytest.raises(ValueError, match='checksum'):
        vcdb.load(bad)


def test_saved_result_reproduces(tmp_path):
    saved = json.loads((vcdb.OUT / 'summary.json').read_text(encoding='utf-8'))
    fresh = vcdb.run(out=tmp_path)
    assert fresh['main'] == saved['main']
    assert fresh['sensitivity_potentially_as_unknown'] == saved['sensitivity_potentially_as_unknown']
    assert saved['records'] == 11158
    assert saved['main']['M1']['near_miss_on_potentially'] == 0

"""Kiểm thử trang demo trực tiếp /demo/ (V1 và V2 trên giao diện web)."""
import pytest

pytestmark = pytest.mark.django_db


def post(client, **data):
    return client.post('/demo/', data)


def v1_rows(value0, status0, value1, status1):
    return dict(action='compare', value0=value0, status0=status0, basis0='Đã kiểm tra nhật ký thư.',
                value1=value1, status1=status1, basis1='Thư chứa bảng lương nhạy cảm.')


def add(client, field, value, reviewed=True, other=False, source='Nhật ký thư'):
    data = dict(action='add', field=field, value=value, source=source, basis='Căn cứ thử nghiệm.')
    if reviewed:
        data['reviewed'] = 'on'
    if other:
        data['other'] = 'on'
    return post(client, **data)


def test_initial_page_shows_old_rule_overconfident_and_v1_waiting(client):
    r = client.get('/demo/')
    assert r.status_code == 200
    # Dữ kiện mặc định: "chưa có tác động" chỉ là lời khai chưa xác minh.
    assert r.context['old'] == 'Near-miss'
    assert r.context['v1'] == 'Chưa đủ thông tin'
    assert r.context['v2'] == 'Chưa đủ thông tin'


def test_v1_concludes_once_evidence_is_supported(client):
    assert post(client, **v1_rows('no', 'supported', 'yes', 'supported')).status_code == 302
    r = client.get('/demo/')
    assert r.context['v1'] == 'Near-miss'


def test_v1_blocks_conflicting_evidence(client):
    post(client, **v1_rows('no', 'conflicting', 'yes', 'supported'))
    assert client.get('/demo/').context['v1'] == 'Chưa đủ thông tin'


def test_v2_conflict_then_withdraw_restores_near_miss(client):
    add(client, 'actual', 'no')
    add(client, 'potential', 'yes')
    assert client.get('/demo/').context['v2'] == 'Near-miss'
    add(client, 'actual', 'yes', source='Nguồn thứ hai')
    assert client.get('/demo/').context['v2'] == 'Chưa đủ thông tin'
    ids = [h['event']['record']['id'] for h in client.get('/demo/').context['history']
           if h['event'].get('record')]
    post(client, action='withdraw', id=max(ids, key=lambda x: int(x[1:])), reason='Gắn nhầm hồ sơ.')
    assert client.get('/demo/').context['v2'] == 'Near-miss'


def test_v2_ignores_evidence_from_other_scope(client):
    add(client, 'actual', 'no')
    add(client, 'potential', 'yes')
    add(client, 'actual', 'yes', other=True)
    assert client.get('/demo/').context['v2'] == 'Near-miss'


@pytest.mark.parametrize('data', [
    dict(action='add', field='actual', value='no', source='', basis='x'),
    dict(action='withdraw', id='E1', reason='Không được rút sự kiện gốc.'),
    dict(action='compare', value0='maybe', status0='supported', basis0='', value1='yes',
         status1='supported', basis1=''),
    dict(action='unknown'),
])
def test_invalid_input_is_rejected_without_changing_state(client, data):
    r = post(client, **data)
    assert r.status_code == 200 and r.context['error']
    assert client.get('/demo/').context['v2'] == 'Chưa đủ thông tin'


def test_reset_clears_session(client):
    add(client, 'actual', 'no')
    post(client, action='reset')
    r = client.get('/demo/')
    assert len(r.context['history']) == 1

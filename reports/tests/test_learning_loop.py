"""Vòng xuyên suốt: gửi báo cáo -> phân loại -> nguyên nhân -> biện pháp -> bài học -> phản hồi."""
import pytest
from django.contrib.auth.models import Permission, User

from reports.models import CorrectiveAction, NearMissReport, TaxonomyCategory

pytestmark = pytest.mark.django_db

ACTION = dict(form_kind='action', factor='process', root_cause='Ô người nhận tự gợi ý địa chỉ gần giống.',
              action='Bật cảnh báo khi gửi tệp ra ngoài tổ chức.', owner_role='Bộ phận IT',
              due_date='2026-12-31', lesson='Kiểm tra người nhận trước khi gửi tệp nhạy cảm.', share_lesson='on')


@pytest.fixture
def analyst():
    user = User.objects.create_user('analyst', password='Testing-only-strong-pass', is_staff=True)
    user.user_permissions.add(*Permission.objects.filter(codename__in=['view_nearmissreport', 'change_nearmissreport']))
    return user


@pytest.fixture
def viewer():
    user = User.objects.create_user('viewer', password='Testing-only-strong-pass', is_staff=True)
    user.user_permissions.add(Permission.objects.get(codename='view_nearmissreport'))
    return user


@pytest.fixture
def submitted(client):
    payload = {'title': 'Gửi nhầm bảng lương', 'description': 'Gửi nhầm tệp bảng lương nhưng đã thu hồi kịp, chưa rõ ai đã mở.',
               'category': TaxonomyCategory.objects.get(slug='data_exposure').pk, 'severity': 'high',
               'occurred_at': '2026-12-01T09:00'}
    token = client.post('/reports/b/', payload).context['token']
    return NearMissReport.objects.get(), token


def advance(client, report, status, feedback=''):
    data = dict(status=status, category=report.category.pk, severity='high', visibility='public', feedback_text=feedback)
    assert client.post(f'/dashboard/reports/{report.pk}/', data).status_code == 302


def step_action(client, report, item, status):
    return client.post(f'/dashboard/reports/{report.pk}/', dict(form_kind='action_status', action_id=item.pk, status=status))


def test_full_loop_from_report_to_shared_lesson(client, submitted, analyst):
    report, token = submitted
    client.force_login(analyst)
    for status in ['under_review', 'classified', 'action_required']:
        advance(client, report, status)
    assert client.post(f'/dashboard/reports/{report.pk}/', ACTION).status_code == 302
    item = CorrectiveAction.objects.get()
    assert item.report == report and item.status == 'planned'
    # Chưa thực hiện thì chưa vào kho bài học.
    assert list(client.get('/dashboard/lessons/').context['lessons']) == []
    for status in ['in_progress', 'done', 'verified']:
        step_action(client, report, item, status)
    item.refresh_from_db()
    assert item.status == 'verified'
    page = client.get('/dashboard/lessons/')
    assert [x.pk for x in page.context['lessons']] == [item.pk]
    row = next(r for r in page.context['rows'] if r['category'] == report.category.name)
    assert row['actions'] == 1 and row['done'] == 1 and row['after'] == 0
    advance(client, report, 'resolved', feedback='Đã bật cảnh báo khi gửi tệp ra ngoài, cảm ơn bạn đã báo cáo.')
    client.logout()
    lookup = client.post('/lookup/', {'token': token})
    assert 'Đã bật cảnh báo' in lookup.content.decode()
    # Nguyên nhân và biện pháp là nội bộ, không lộ qua mã tra cứu.
    assert 'Bộ phận IT' not in lookup.content.decode()


def test_action_status_must_follow_order(client, submitted, analyst):
    report, _ = submitted
    client.force_login(analyst)
    client.post(f'/dashboard/reports/{report.pk}/', ACTION)
    item = CorrectiveAction.objects.get()
    step_action(client, report, item, 'verified')
    item.refresh_from_db()
    assert item.status == 'planned'


def test_sensitive_text_is_rejected(client, submitted, analyst):
    report, _ = submitted
    client.force_login(analyst)
    bad = dict(ACTION, lesson='Liên hệ an@example.com để biết thêm.')
    response = client.post(f'/dashboard/reports/{report.pk}/', bad)
    assert response.status_code == 200 and response.context['action_form'].errors
    assert not CorrectiveAction.objects.exists()


def test_sharing_requires_lesson(client, submitted, analyst):
    report, _ = submitted
    client.force_login(analyst)
    response = client.post(f'/dashboard/reports/{report.pk}/', dict(ACTION, lesson=''))
    assert 'lesson' in response.context['action_form'].errors


def test_view_only_user_cannot_add_action(client, submitted, viewer):
    report, _ = submitted
    client.force_login(viewer)
    assert client.post(f'/dashboard/reports/{report.pk}/', ACTION).status_code == 403
    assert not CorrectiveAction.objects.exists()


def test_action_of_other_report_cannot_be_changed(client, submitted, analyst):
    report, _ = submitted
    client.force_login(analyst)
    client.post(f'/dashboard/reports/{report.pk}/', ACTION)
    item = CorrectiveAction.objects.get()
    other = NearMissReport.objects.create(variant='A', title='Khác nữa', description='Một báo cáo khác hoàn toàn.',
                                          category=report.category, severity='low', occurred_at=report.occurred_at,
                                          lookup_token_hash='x' * 64)
    assert step_action(client, other, item, 'in_progress').status_code == 404


def test_recurrence_counts_reports_after_first_done_action(client, submitted, analyst):
    report, _ = submitted
    client.force_login(analyst)
    client.post(f'/dashboard/reports/{report.pk}/', ACTION)
    item = CorrectiveAction.objects.get()
    step_action(client, report, item, 'in_progress')
    step_action(client, report, item, 'done')
    client.logout()
    client.post('/reports/b/', {'title': 'Lại gửi nhầm tệp', 'description': 'Một lần gửi nhầm tệp khác, phát hiện trước khi mở.',
                                'category': report.category.pk, 'severity': 'medium', 'occurred_at': '2026-12-02T09:00'})
    client.force_login(analyst)
    row = next(r for r in client.get('/dashboard/lessons/').context['rows'] if r['category'] == report.category.name)
    assert row['reports'] == 2 and row['after'] == 1

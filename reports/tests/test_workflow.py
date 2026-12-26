import re
import pytest
from datetime import timedelta
from django.test import Client
from django.contrib.auth.models import User, Permission
from django.core.exceptions import ValidationError
from django.utils import timezone
from reports.forms import ReportForm
from reports.models import NearMissReport, TaxonomyCategory, ReportFeedback
from reports.services import create_report, find_report, token_hash, review_report, report_metrics

pytestmark = pytest.mark.django_db

@pytest.fixture
def payload():
    return {'title': 'Phát hiện thư giả mạo', 'description': 'Thư giả mạo đã được phát hiện trước khi nhập thông tin quan trọng.', 'category': TaxonomyCategory.objects.get(slug='phishing').pk, 'severity': 'high', 'occurred_at': '2025-01-01T12:00'}

@pytest.fixture
def analyst():
    user = User.objects.create_user('analyst', password='Testing-only-strong-pass', is_staff=True)
    user.user_permissions.add(*Permission.objects.filter(codename__in=['view_nearmissreport', 'change_nearmissreport']))
    return user

def test_end_to_end(client, payload, analyst):
    response = client.post('/reports/b/', payload)
    assert response.status_code == 200
    token = response.context['token']
    report = NearMissReport.objects.get()
    assert len(token) == 43 and report.lookup_token_hash == token_hash(token)
    assert token not in str(report.__dict__)
    assert report_metrics([report])['feedback_mean_seconds'] is None
    assert client.post('/lookup/', {'token': token}).context['report'] == report
    client.force_login(analyst)
    data = {'status': 'under_review', 'category': report.category_id, 'severity': 'high', 'feedback_text': 'Đã kiểm tra đường dẫn và hướng dẫn chặn nguồn gửi giả mạo.', 'visibility': 'public'}
    assert client.post(f'/dashboard/reports/{report.pk}/', data).status_code == 302
    client.logout()
    feedback = client.post('/lookup/', {'token': token})
    assert 'Đã kiểm tra đường dẫn' in feedback.content.decode()
    assert report.history.count() == 2
    assert report_metrics([report])['response_coverage'] == 1

@pytest.mark.parametrize('field,value', [('title',''), ('title','x'*161), ('description',' '), ('description','x'*4001), ('category',999999), ('severity','bogus'), ('occurred_at','2099-01-01T00:00'), ('occurred_at','bad'), ('description','Tài khoản secret@example.com đã bị nghi ngờ'), ('description','Mật khẩu: abcdef123 đã được sử dụng trái phép')])
def test_invalid_payload(payload, field, value):
    payload[field] = value
    form = ReportForm(payload, variant='B')
    assert not form.is_valid()
    assert NearMissReport.objects.count() == 0

def test_inactive_category(payload):
    TaxonomyCategory.objects.filter(pk=payload['category']).update(active=False)
    assert not ReportForm(payload).is_valid()

def test_baseline_has_no_lookup(client, payload):
    response = client.post('/reports/a/', payload)
    assert response.context['token'] is None
    report = NearMissReport.objects.get()
    assert report.variant == 'A' and not report.feedback.exists()
    report, token = create_report(ReportForm(payload, variant='A'))
    assert find_report(token) is None

def test_token_unique_wrong_and_internal_hidden(client, payload):
    one, token = create_report(ReportForm(payload, variant='B'))
    two, second = create_report(ReportForm(payload, variant='B'))
    assert token != second
    assert find_report('z'*43) is None
    ReportFeedback.objects.create(report=one, feedback_text='Internal-only confidential diagnostic note.', feedback_type='meaningful', visibility='internal')
    response = client.post('/lookup/', {'token': token})
    assert b'Internal-only' not in response.content
    assert report_metrics([one])['feedback_mean_seconds'] is None
    assert client.get('/lookup/', {'token': token}).context.get('report') is None

def test_invalid_transition_atomic(payload):
    report, _ = create_report(ReportForm(payload, variant='B'))
    with pytest.raises(ValidationError):
        review_report(report.pk, {'status': 'closed', 'category': report.category, 'severity': 'high', 'feedback_text': 'Feedback that must not be saved.', 'visibility': 'public'})
    report.refresh_from_db()
    assert report.status == 'submitted'
    assert report.history.count() == 1
    assert report.feedback.count() == 1

def test_workflow_all_steps(payload):
    report, _ = create_report(ReportForm(payload, variant='B'))
    for status in ['under_review', 'classified', 'action_required', 'resolved', 'closed']:
        review_report(report.pk, {'status': status, 'category': report.category, 'severity': 'high'})
    report.refresh_from_db()
    assert report.status == 'closed' and report.history.count() == 6

def test_baseline_review_always_internal(payload):
    report, token = create_report(ReportForm(payload, variant='A'))
    review_report(report.pk, {'status':'under_review','category':report.category,'severity':'high','feedback_text':'Review of the synthetic baseline report.','visibility':'public'})
    assert report.feedback.get().visibility == 'internal'
    assert find_report(token) is None

def test_xss_escaped(client, payload):
    payload['description'] = '<script>alert("xss")</script> Nội dung mô tả sự việc hợp lệ.'
    _, token = create_report(ReportForm(payload, variant='B'))
    response = client.post('/lookup/', {'token': token})
    assert b'<script>alert' not in response.content
    assert b'&lt;script&gt;' in response.content
    assert response.headers['Cache-Control'] == 'no-store, private'
    assert response.headers['Referrer-Policy'] == 'same-origin'
    assert "frame-ancestors 'none'" in response.headers['Content-Security-Policy']

def test_csrf_required(payload):
    strict = Client(enforce_csrf_checks=True)
    assert strict.post('/reports/b/', payload).status_code == 403
    strict.get('/reports/b/')
    payload['csrfmiddlewaretoken'] = strict.cookies['csrftoken'].value
    assert strict.post('/reports/b/', payload).status_code == 200

@pytest.mark.parametrize('origin,status', [('http://testserver',200), ('https://attacker.example',403), ('null',403)])
def test_csrf_origin_boundary(payload, origin, status):
    strict = Client(enforce_csrf_checks=True)
    strict.get('/reports/b/')
    payload['csrfmiddlewaretoken'] = strict.cookies['csrftoken'].value
    assert strict.post('/reports/b/',payload,HTTP_ORIGIN=origin).status_code == status

@pytest.mark.parametrize('path', ['/dashboard/', '/dashboard/reports/', '/dashboard/experiments/', '/dashboard/figures/error_rate/', '/dashboard/paper/', '/dashboard/paper/figures/taxonomy_coverage/'])
def test_authorization(client, path):
    assert client.get(path).status_code == 302
    user = User.objects.create_user('outsider', is_staff=True)
    client.force_login(user)
    assert client.get(path).status_code == 403

def test_view_only_cannot_modify(client, payload):
    report, _ = create_report(ReportForm(payload, variant='B'))
    user = User.objects.create_user('reader', is_staff=True)
    user.user_permissions.add(Permission.objects.get(codename='view_nearmissreport'))
    client.force_login(user)
    assert client.get(f'/dashboard/reports/{report.pk}/').status_code == 200
    assert client.post(f'/dashboard/reports/{report.pk}/', {}).status_code == 403

def test_lookup_rate_limit(settings):
    settings.LOOKUP_LIMIT = 3
    for _ in range(3):
        assert Client().post('/lookup/', {'token': 'x'*43}).status_code == 200
    assert Client().post('/lookup/', {'token': 'y'*43}).status_code == 429

def test_submit_rate_limit(client, payload, settings):
    settings.SUBMIT_LIMIT = 1
    assert client.post('/reports/b/', payload).status_code == 200
    assert client.post('/reports/a/', payload).status_code == 429

def test_feedback_statistics(payload):
    report, _ = create_report(ReportForm(payload, variant='B'))
    report2, _ = create_report(ReportForm(payload, variant='B'))
    ReportFeedback.objects.create(report=report, feedback_text='Đã xem xét và đề nghị thay đổi cấu hình.', feedback_type='meaningful', created_at=report.created_at + timedelta(seconds=60))
    result = report_metrics([report, report2])
    assert result['feedback_mean_seconds'] == 60
    assert result['response_coverage'] == .5 and result['censored_count'] == 1

def test_all_pages(client, analyst):
    for path in ['/', '/about/', '/reports/a/', '/reports/b/', '/lookup/', '/survey/']:
        assert client.get(path).status_code == 200
    client.force_login(analyst)
    for path in ['/dashboard/', '/dashboard/reports/', '/dashboard/experiments/', '/dashboard/paper/']:
        assert client.get(path).status_code == 200

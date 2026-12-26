import hashlib
import hmac
import secrets
import time
from datetime import timedelta
from django.conf import settings
from django.db import transaction
from django.db.models import F
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import NearMissReport, ReportFeedback, ReportStatusHistory, RateLimitBucket
from .taxonomy import TRANSITIONS

def token_hash(token):
    return hashlib.sha256(token.encode('utf-8')).hexdigest()

@transaction.atomic
def create_report(form):
    if not form.is_valid():
        raise ValidationError('Dữ liệu báo cáo chưa hợp lệ.')
    token = secrets.token_urlsafe(32)
    report = form.save(commit=False)
    report.variant = form.variant
    report.lookup_token_hash = token_hash(token)
    report.completeness_score = 1.0  # Five fields passed the same server validators for A/B.
    report.full_clean()
    report.save()
    ReportStatusHistory.objects.create(report=report, old_status='', new_status='submitted')
    if report.variant == 'B':
        ReportFeedback.objects.create(report=report, feedback_text='Hệ thống đã tiếp nhận. Đây là xác nhận tự động, chưa phải kết quả xử lý.', feedback_type='acknowledgement')
    return report, token

def find_report(token):
    if len(token) != 43:
        return None
    return NearMissReport.objects.filter(lookup_token_hash=token_hash(token), variant='B').first()

@transaction.atomic
def review_report(report_id, data):
    report = NearMissReport.objects.select_for_update().get(pk=report_id)
    new = data['status']
    if new != report.status and new not in TRANSITIONS.get(report.status, []):
        raise ValidationError('Chuyển trạng thái theo đúng thứ tự của quy trình.')
    old = report.status
    report.status, report.category, report.severity = new, data['category'], data['severity']
    report.full_clean()
    report.save()
    if new != old:
        ReportStatusHistory.objects.create(report=report, old_status=old, new_status=new)
    if data.get('feedback_text'):
        feedback = ReportFeedback(report=report, feedback_text=data['feedback_text'], feedback_type='meaningful', visibility=data['visibility'] if report.variant == 'B' else 'internal')
        feedback.full_clean()
        feedback.save()
    return report

@transaction.atomic
def rate_allowed(request, purpose, limit):
    # A single DB backend works across local workers. Do not trust X-Forwarded-For.
    now = timezone.now()
    window = int(time.time()) // 60
    address = request.META.get('REMOTE_ADDR', 'local')
    key = hmac.new(settings.SECRET_KEY.encode(), f'{purpose}:{window}:{address}'.encode(), hashlib.sha256).hexdigest()
    RateLimitBucket.objects.filter(expires_at__lt=now).delete()
    bucket, _ = RateLimitBucket.objects.get_or_create(key=key, defaults={'expires_at': now + timedelta(seconds=120)})
    RateLimitBucket.objects.filter(pk=bucket.pk).update(count=F('count') + 1)
    bucket.refresh_from_db()
    return bucket.count <= limit

def report_metrics(reports):
    import numpy as np
    reports = list(reports)
    times = []
    eligible = [r for r in reports if r.variant == 'B']
    for report in eligible:
        feedback = report.feedback.filter(feedback_type='meaningful', visibility='public').order_by('created_at').first()
        if feedback and feedback.created_at >= report.created_at:
            times.append((feedback.created_at - report.created_at).total_seconds())
    return {'count': len(reports), 'completeness': float(np.mean([r.completeness_score for r in reports])) if reports else None, 'feedback_mean_seconds': float(np.mean(times)) if times else None, 'feedback_median_seconds': float(np.median(times)) if times else None, 'feedback_p90_seconds': float(np.percentile(times, 90)) if times else None, 'feedback_p95_seconds': float(np.percentile(times, 95)) if times else None, 'feedback_max_seconds': max(times) if times else None, 'response_coverage': len(times) / len(eligible) if eligible else None, 'censored_count': len(eligible) - len(times)}

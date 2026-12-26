import uuid
from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator, RegexValidator
from django.utils import timezone
from .taxonomy import SEVERITIES, STATUSES

class TaxonomyCategory(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=500)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.PROTECT)
    active = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class NearMissReport(models.Model):
    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    variant = models.CharField(max_length=1, choices=[('A', 'A'), ('B', 'B')])
    title = models.CharField(max_length=160, validators=[MinLengthValidator(5)])
    description = models.TextField(max_length=4000, validators=[MinLengthValidator(20)])
    category = models.ForeignKey(TaxonomyCategory, on_delete=models.PROTECT)
    severity = models.CharField(max_length=10, choices=SEVERITIES)
    occurred_at = models.DateTimeField()
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=STATUSES, default='submitted')
    completeness_score = models.FloatField(default=0, validators=[MinValueValidator(0), MaxValueValidator(1)])
    lookup_token_hash = models.CharField(max_length=64, unique=True, editable=False)
    class Meta:
        ordering = ['-created_at']

class ReportFeedback(models.Model):
    report = models.ForeignKey(NearMissReport, on_delete=models.CASCADE, related_name='feedback')
    feedback_text = models.TextField(max_length=2000, validators=[MinLengthValidator(20)])
    created_at = models.DateTimeField(default=timezone.now)
    feedback_type = models.CharField(max_length=20, choices=[('acknowledgement', 'Xác nhận tự động'), ('meaningful', 'Phản hồi xử lý')])
    visibility = models.CharField(max_length=10, choices=[('public', 'Người giữ mã'), ('internal', 'Nội bộ')], default='public')

class ReportStatusHistory(models.Model):
    report = models.ForeignKey(NearMissReport, on_delete=models.CASCADE, related_name='history')
    old_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(max_length=20)
    changed_at = models.DateTimeField(default=timezone.now)

class CorrectiveAction(models.Model):
    """Học hỏi sau phân loại: nguyên nhân hệ thống, biện pháp, vai trò phụ trách và bài học.

    Ghi vai trò thay vì tên người để giữ tinh thần không trừng phạt (Ebert: Impunity,
    System orientation, Shared ownership).
    """
    FACTORS = [('human', 'Con người / thao tác'), ('process', 'Quy trình'),
               ('technology', 'Công nghệ / cấu hình'), ('organization', 'Tổ chức / đào tạo')]
    STATES = [('planned', 'Đã lên kế hoạch'), ('in_progress', 'Đang thực hiện'),
              ('done', 'Đã thực hiện'), ('verified', 'Đã kiểm tra hiệu quả')]
    report = models.ForeignKey(NearMissReport, on_delete=models.CASCADE, related_name='actions')
    factor = models.CharField(max_length=20, choices=FACTORS)
    root_cause = models.TextField(max_length=1000, validators=[MinLengthValidator(10)])
    action = models.TextField(max_length=1000, validators=[MinLengthValidator(10)])
    owner_role = models.CharField(max_length=80, validators=[MinLengthValidator(2)])
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATES, default='planned')
    lesson = models.TextField(max_length=1000, blank=True)
    share_lesson = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['created_at']

class ExperimentRun(models.Model):
    seed = models.PositiveIntegerField()
    variant = models.CharField(max_length=1, choices=[('A', 'A'), ('B', 'B')])
    config = models.JSONField(default=dict)
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True)
    status = models.CharField(max_length=20, default='running')

class ExperimentResult(models.Model):
    run = models.ForeignKey(ExperimentRun, on_delete=models.CASCADE, related_name='results')
    metric_name = models.CharField(max_length=100)
    metric_value = models.FloatField(null=True)
    metadata = models.JSONField(default=dict)

class UsabilityResponse(models.Model):
    participant_code = models.CharField(max_length=32, validators=[RegexValidator(r'^P-[A-Z0-9]{8}$', 'Nhập mã nghiên cứu P-XXXXXXXX được cấp.')])
    variant = models.CharField(max_length=1, choices=[('A', 'A'), ('B', 'B')])
    task_completion = models.BooleanField(default=False)
    trust_q1 = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    trust_q2 = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    trust_q3 = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    trust_q4 = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    trust_q5 = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    submitted_at = models.DateTimeField(default=timezone.now)
    verified_real = models.BooleanField(default=False)
    class Meta:
        constraints = [models.UniqueConstraint(fields=['participant_code', 'variant'], name='unique_participant_variant')]

class RateLimitBucket(models.Model):
    """Short-lived HMAC of network address, never raw IP, separate from reports."""
    key = models.CharField(max_length=64, unique=True)
    count = models.PositiveIntegerField(default=0)
    expires_at = models.DateTimeField()

from django.contrib import admin
from .models import CorrectiveAction, NearMissReport, TaxonomyCategory, ReportFeedback, ReportStatusHistory, ExperimentRun, ExperimentResult, UsabilityResponse

@admin.register(NearMissReport)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['id', 'variant', 'title', 'category', 'severity', 'status', 'created_at']
    list_filter = ['variant', 'category', 'severity', 'status']
    exclude = ['lookup_token_hash']
    def get_readonly_fields(self, request, obj=None):
        return [f.name for f in self.model._meta.fields if f.name != 'lookup_token_hash']
    def has_add_permission(self, request):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

class ReadOnlyAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

admin.site.register(TaxonomyCategory)

@admin.register(CorrectiveAction)
class CorrectiveActionAdmin(admin.ModelAdmin):
    list_display = ['report', 'factor', 'owner_role', 'status', 'share_lesson', 'due_date']
    list_filter = ['factor', 'status', 'share_lesson']
for model in [ReportFeedback, ReportStatusHistory, ExperimentRun, ExperimentResult]:
    admin.site.register(model, ReadOnlyAdmin)

@admin.register(UsabilityResponse)
class SurveyAdmin(admin.ModelAdmin):
    list_display = ['participant_code', 'variant', 'verified_real', 'submitted_at']
    list_filter = ['verified_real', 'variant']
    readonly_fields = ['participant_code', 'variant', 'task_completion', 'trust_q1', 'trust_q2', 'trust_q3', 'trust_q4', 'trust_q5', 'submitted_at']
    def has_add_permission(self, request):
        return False

admin.site.site_header = 'DT151 · Quản trị nghiên cứu'
admin.site.site_title = 'DT151'

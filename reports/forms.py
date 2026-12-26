import re
from django import forms
from django.utils import timezone
from .models import CorrectiveAction, NearMissReport, TaxonomyCategory, UsabilityResponse
from .taxonomy import STATUSES, SEVERITIES

def check_sensitive(value):
    if re.search(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|(?:password|mật khẩu|token)\s*[:=]\s*\S+', value, re.I):
        raise forms.ValidationError('Hãy xóa email, mật khẩu hoặc token khỏi nội dung trước khi gửi.')
    return value

class ReportForm(forms.ModelForm):
    class Meta:
        model = NearMissReport
        fields = ['title', 'description', 'category', 'occurred_at', 'severity']
        labels = {'title': 'Tiêu đề', 'description': 'Điều gì đã xảy ra?', 'category': 'Nhóm quan sát', 'occurred_at': 'Thời điểm xảy ra', 'severity': 'Mức độ nguy cơ'}
        widgets = {'description': forms.Textarea(attrs={'rows': 6}), 'occurred_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M')}
    def __init__(self, *args, variant='A', **kwargs):
        super().__init__(*args, **kwargs)
        self.variant = variant
        self.fields['category'].queryset = TaxonomyCategory.objects.filter(active=True)
        self.fields['occurred_at'].input_formats = ['%Y-%m-%dT%H:%M', '%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%S']
        if variant == 'B':
            self.fields['description'].help_text = 'Gợi ý: quan sát gì, nguy cơ nào, đã ngăn chặn thế nào? Không ghi tên người, email, thông tin đăng nhập.'
            self.fields['category'].help_text = 'Chọn nhóm gần nhất; chọn Other nếu chưa chắc. Nhóm này do DT151 thiết kế.'
            self.fields['title'].help_text = 'Từ 5 đến 160 ký tự, mô tả ngắn sự việc.'
    def clean_title(self):
        return check_sensitive(self.cleaned_data['title'].strip())
    def clean_description(self):
        return check_sensitive(self.cleaned_data['description'].strip())
    def clean_occurred_at(self):
        value = self.cleaned_data['occurred_at']
        if value > timezone.now():
            raise forms.ValidationError('Thời điểm không được nằm trong tương lai.')
        if value.year < 2000:
            raise forms.ValidationError('Thời điểm phải từ năm 2000 trở đi.')
        return value

class LookupForm(forms.Form):
    token = forms.CharField(label='Mã tra cứu bảo mật', min_length=43, max_length=43, strip=True, widget=forms.PasswordInput(attrs={'autocomplete': 'off'}))

class ReviewForm(forms.Form):
    status = forms.ChoiceField(label='Trạng thái', choices=STATUSES)
    category = forms.ModelChoiceField(label='Phân loại', queryset=TaxonomyCategory.objects.filter(active=True))
    severity = forms.ChoiceField(label='Ưu tiên', choices=SEVERITIES)
    feedback_text = forms.CharField(label='Phản hồi xử lý', required=False, min_length=20, max_length=2000, widget=forms.Textarea(attrs={'rows': 4}))
    visibility = forms.ChoiceField(label='Phạm vi phản hồi', choices=[('public', 'Người giữ mã'), ('internal', 'Chỉ nội bộ')])
    def clean_feedback_text(self):
        return check_sensitive(self.cleaned_data['feedback_text'])

class ActionForm(forms.ModelForm):
    class Meta:
        model = CorrectiveAction
        fields = ['factor', 'root_cause', 'action', 'owner_role', 'due_date', 'lesson', 'share_lesson']
        labels = {'factor': 'Nhóm nguyên nhân', 'root_cause': 'Nguyên nhân gốc (vì sao xảy ra?)',
                  'action': 'Biện pháp khắc phục / phòng ngừa', 'owner_role': 'Vai trò phụ trách',
                  'due_date': 'Hạn hoàn thành', 'lesson': 'Bài học (đã ẩn tên người, email, mật khẩu)',
                  'share_lesson': 'Đưa bài học vào kho chia sẻ khi biện pháp đã thực hiện'}
        help_texts = {'owner_role': 'Ghi vai trò (ví dụ: Bộ phận IT), không ghi tên người báo cáo.'}
        widgets = {'root_cause': forms.Textarea(attrs={'rows': 3}), 'action': forms.Textarea(attrs={'rows': 3}),
                   'lesson': forms.Textarea(attrs={'rows': 3}), 'due_date': forms.DateInput(attrs={'type': 'date'})}
    def clean_root_cause(self):
        return check_sensitive(self.cleaned_data['root_cause'].strip())
    def clean_action(self):
        return check_sensitive(self.cleaned_data['action'].strip())
    def clean_owner_role(self):
        return check_sensitive(self.cleaned_data['owner_role'].strip())
    def clean_lesson(self):
        return check_sensitive(self.cleaned_data['lesson'].strip())
    def clean(self):
        data = super().clean()
        if data.get('share_lesson') and not data.get('lesson'):
            self.add_error('lesson', 'Cần viết bài học trước khi chia sẻ.')
        return data

class ActionStatusForm(forms.Form):
    action_id = forms.IntegerField()
    status = forms.ChoiceField(choices=CorrectiveAction.STATES)

class SurveyForm(forms.ModelForm):
    consent = forms.BooleanField(label='Tôi tự nguyện tham gia và không nhập thông tin định danh.')
    class Meta:
        model = UsabilityResponse
        fields = ['participant_code', 'variant', 'task_completion', 'trust_q1', 'trust_q2', 'trust_q3', 'trust_q4', 'trust_q5']
        labels = {'participant_code': 'Mã người tham gia do nghiên cứu cấp', 'variant': 'Phiên bản đã thử', 'task_completion': 'Tôi đã hoàn thành tác vụ được giao', 'trust_q1': 'Tôi tin danh tính được bảo vệ', 'trust_q2': 'Tôi cảm thấy an toàn khi báo cáo', 'trust_q3': 'Tôi tin báo cáo sẽ được xử lý', 'trust_q4': 'Tôi hiểu cách sử dụng dữ liệu', 'trust_q5': 'Tôi sẵn sàng sử dụng tiếp'}
        widgets = {f'trust_q{i}': forms.Select(choices=[('', 'Chọn mức'), (1, '1 · Rất không đồng ý'), (2, '2 · Không đồng ý'), (3, '3 · Trung lập'), (4, '4 · Đồng ý'), (5, '5 · Rất đồng ý')]) for i in range(1, 6)}

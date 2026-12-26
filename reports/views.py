from django.conf import settings
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from .forms import ReportForm, LookupForm, SurveyForm
from .services import create_report, find_report, rate_allowed
from .taxonomy import CATEGORIES

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

@require_http_methods(['GET', 'POST'])
def submit(request, variant):
    form = ReportForm(request.POST or None, variant=variant)
    if request.method == 'POST':
        if not rate_allowed(request, 'submit', settings.SUBMIT_LIMIT):
            return render(request, 'reports/limited.html', status=429)
        if form.is_valid():
            report, token = create_report(form)
            return render(request, 'reports/success.html', {'report': report, 'token': token if variant == 'B' else None})
    return render(request, 'reports/form.html', {'form': form, 'variant': variant, 'categories': CATEGORIES})

@require_http_methods(['GET', 'POST'])
def lookup(request):
    form = LookupForm(request.POST or None)
    if request.method == 'POST':
        if not rate_allowed(request, 'lookup', settings.LOOKUP_LIMIT):
            return render(request, 'reports/limited.html', status=429)
        report = find_report(form.cleaned_data['token']) if form.is_valid() else None
        if report:
            return render(request, 'reports/feedback.html', {'report': report, 'feedback': report.feedback.filter(visibility='public').order_by('created_at'), 'history': report.history.order_by('changed_at')})
        # Generic failure does not reveal existence, variant, or identifier.
        form = LookupForm({'token': ''})
        form.is_valid()
        form.errors.clear()
        form.add_error(None, 'Không thể tra cứu. Kiểm tra mã hoặc thử lại sau.')
    return render(request, 'reports/lookup.html', {'form': form})

@require_http_methods(['GET', 'POST'])
def survey(request):
    form = SurveyForm(request.POST or None)
    done = False
    if request.method == 'POST':
        if not rate_allowed(request, 'survey', 10):
            return render(request, 'reports/limited.html', status=429)
        if form.is_valid():
            form.save()
            done = True
    return render(request, 'reports/survey.html', {'form': form, 'done': done})

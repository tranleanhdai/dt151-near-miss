import json
from functools import wraps
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Count
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from reports.models import CorrectiveAction, NearMissReport, TaxonomyCategory, UsabilityResponse
from reports.forms import ActionForm, ActionStatusForm, ReviewForm
from reports.services import review_report, report_metrics
from reports.taxonomy import STATUSES

def analyst_required(view):
    @login_required(login_url='/admin/login/')
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_staff or not request.user.has_perm('reports.view_nearmissreport'):
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapped

def trust_summary():
    result = {}
    for variant in ['A', 'B']:
        rows = list(UsabilityResponse.objects.filter(verified_real=True, variant=variant).values_list('trust_q1', 'trust_q2', 'trust_q3', 'trust_q4', 'trust_q5'))
        result[variant] = {'n': len(rows), 'mean': sum(sum(row) / 5 for row in rows) / len(rows) if rows else None}
    return result

@analyst_required
def index(request):
    qs = NearMissReport.objects.all()
    return render(request, 'dashboard/index.html', {'metrics': report_metrics(qs), 'categories': qs.values('category__name').annotate(count=Count('id')), 'statuses': qs.values('status').annotate(count=Count('id')), 'ab': [(v, report_metrics(qs.filter(variant=v))) for v in ['A', 'B']], 'trust': trust_summary()})

@analyst_required
def report_list(request):
    qs = NearMissReport.objects.select_related('category')
    for field in ['status', 'variant', 'severity', 'category__slug']:
        value = request.GET.get(field, '')
        if value:
            qs = qs.filter(**{field: value})
    return render(request, 'dashboard/list.html', {'reports': qs[:200], 'statuses': STATUSES})

ACTION_ORDER = [s for s, _ in CorrectiveAction.STATES]


def handle_action_post(request, report):
    """Thêm biện pháp hoặc chuyển trạng thái biện pháp; trả về form lỗi nếu có."""
    if request.POST.get('form_kind') == 'action':
        action_form = ActionForm(request.POST)
        if action_form.is_valid():
            item = action_form.save(commit=False)
            item.report = report
            item.full_clean()
            item.save()
            messages.success(request, 'Đã lưu nguyên nhân và biện pháp.')
            return None, True
        return action_form, False
    status_form = ActionStatusForm(request.POST)
    if not status_form.is_valid():
        messages.error(request, 'Dữ liệu trạng thái không hợp lệ.')
        return None, True
    item = get_object_or_404(CorrectiveAction, pk=status_form.cleaned_data['action_id'], report=report)
    new = status_form.cleaned_data['status']
    if ACTION_ORDER.index(new) != ACTION_ORDER.index(item.status) + 1:
        messages.error(request, 'Biện pháp chuyển trạng thái lần lượt: kế hoạch → thực hiện → đã thực hiện → kiểm tra hiệu quả.')
    else:
        item.status = new
        item.save()
        messages.success(request, 'Đã cập nhật trạng thái biện pháp.')
    return None, True


@analyst_required
def detail(request, pk):
    report = get_object_or_404(NearMissReport, pk=pk)
    is_action = request.method == 'POST' and request.POST.get('form_kind') in {'action', 'action_status'}
    form = ReviewForm(request.POST if request.method == 'POST' and not is_action else None, initial={'status': report.status, 'category': report.category, 'severity': report.severity, 'visibility': 'public' if report.variant == 'B' else 'internal'})
    action_form = ActionForm()
    if request.method == 'POST':
        if not request.user.has_perm('reports.change_nearmissreport'):
            raise PermissionDenied
        if is_action:
            bad_form, done = handle_action_post(request, report)
            if done:
                return redirect('report_detail', pk=pk)
            action_form = bad_form
        elif form.is_valid():
            try:
                review_report(report.pk, form.cleaned_data)
            except ValidationError as exc:
                form.add_error(None, exc)
            else:
                messages.success(request, 'Đã lưu xử lý và lịch sử.')
                return redirect('report_detail', pk=pk)
    return render(request, 'dashboard/detail.html', {'report': report, 'form': form, 'action_form': action_form,
                                                     'action_states': CorrectiveAction.STATES, 'action_order': ACTION_ORDER})


def recurrence_rows():
    """Theo nhóm quan sát: số báo cáo, biện pháp, và số báo cáo mới SAU biện pháp đã thực hiện đầu tiên."""
    rows = []
    for cat in TaxonomyCategory.objects.filter(active=True).order_by('name'):
        reports = NearMissReport.objects.filter(category=cat)
        actions = CorrectiveAction.objects.filter(report__category=cat)
        first_done = actions.filter(status__in=['done', 'verified']).order_by('updated_at').first()
        after = reports.filter(created_at__gt=first_done.updated_at).count() if first_done else None
        rows.append(dict(category=cat.name, reports=reports.count(), actions=actions.count(),
                         open=actions.filter(status__in=['planned', 'in_progress']).count(),
                         done=actions.filter(status__in=['done', 'verified']).count(), after=after))
    return rows


@analyst_required
def lessons(request):
    shared = CorrectiveAction.objects.filter(share_lesson=True, status__in=['done', 'verified']).select_related('report__category')
    return render(request, 'dashboard/lessons.html', {'lessons': shared, 'rows': recurrence_rows(),
                                                      'factors': [dict(factor=dict(CorrectiveAction.FACTORS)[f['factor']], count=f['count'])
                                                                  for f in CorrectiveAction.objects.values('factor').annotate(count=Count('id')).order_by('-count')]})

@analyst_required
def experiments(request):
    path = settings.BASE_DIR / 'experiments/processed_results/summary.json'
    results = json.loads(path.read_text(encoding='utf-8')) if path.exists() else None
    return render(request, 'experiments/index.html', {'results': results, 'figures': ['completeness_ab', 'feedback_distribution', 'category_distribution', 'status_distribution', 'stability_across_seeds', 'error_rate']})

@analyst_required
def figure(request, name):
    allowed = {'completeness_ab', 'feedback_distribution', 'category_distribution', 'status_distribution', 'stability_across_seeds', 'error_rate'}
    if name not in allowed:
        raise Http404
    path = settings.BASE_DIR / 'experiments/figures' / f'{name}.png'
    if not path.exists():
        raise Http404
    return FileResponse(path.open('rb'), content_type='image/png')

def latest_paper_run():
    pointer = settings.BASE_DIR / 'experiments/paper_results/latest.json'
    if not pointer.exists():
        return None
    value = json.loads(pointer.read_text(encoding='utf-8'))
    folder = (settings.BASE_DIR / value['path']).resolve()
    if not folder.is_relative_to((settings.BASE_DIR / 'experiments/paper_results').resolve()):
        raise Http404
    return folder

@analyst_required
def paper_experiments(request):
    folder = latest_paper_run()
    results = json.loads((folder / 'summary.json').read_text(encoding='utf-8')) if folder else None
    return render(request, 'experiments/paper.html', {'results': results})

@analyst_required
def paper_figure(request, name):
    if name not in {'taxonomy_coverage', 'feedback_controls'}:
        raise Http404
    folder = latest_paper_run()
    if not folder or not (folder / f'{name}.png').is_file():
        raise Http404
    return FileResponse((folder / f'{name}.png').open('rb'), content_type='image/png')

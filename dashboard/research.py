"""Read-only research snapshot, separate from synthetic application reports."""
import csv
import json

from django.conf import settings
from django.core.paginator import Paginator
from django.shortcuts import render

from .views import analyst_required


@analyst_required
def research(request):
    root = settings.BASE_DIR / 'literature/original_corpus'
    try:
        summary = json.loads((root / 'comparison_summary.json').read_text(encoding='utf-8'))
        def rows(name):
            with (root / name).open(encoding='utf-8-sig', newline='') as stream:
                return list(csv.DictReader(stream))
        evidence = rows('evidence.csv')
        audit = rows('coding_audit.csv')
        sources = rows('source_inventory.csv')
        if len(evidence) != summary['evidence_links']:
            raise ValueError('Snapshot counts disagree')
    except (OSError, ValueError, KeyError):
        return render(request, 'dashboard/research.html', {'unavailable': True}, status=503)
    query = request.GET.get('q', '').strip()
    theme = request.GET.get('theme', '')
    themes = sorted({row['theme'] for row in evidence})
    selected = [row for row in evidence
                if (not theme or row['theme'] == theme)
                and (not query or query.casefold() in ' '.join(row.values()).casefold())]
    page = Paginator(selected, 20).get_page(request.GET.get('page'))
    params = request.GET.copy()
    params.pop('page', None)
    return render(request, 'dashboard/research.html', {
        'summary': summary, 'sources': sources, 'page': page,
        'q': query, 'theme': theme, 'themes': themes,
        'filter_query': params.urlencode(),
        'reconsidered': [row for row in audit if row['decision'] != 'retain_supported'],
    })

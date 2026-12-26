import numpy as np
from reports.forms import ReportForm

FIELDS = ['title', 'description', 'category', 'occurred_at', 'severity']

def input_completeness(payload, variant):
    form = ReportForm(payload, variant=variant)
    form.is_valid()
    validity = {name: name not in form.errors and name in form.cleaned_data for name in FIELDS}
    return sum(validity.values()) / len(FIELDS), validity

def describe(values):
    values = np.array([v for v in values if v is not None], dtype=float)
    if not len(values):
        return {k: None for k in ['mean','median','sd','min','max','p90','p95']} | {'n': 0}
    return {'n': len(values), 'mean': float(values.mean()), 'median': float(np.median(values)), 'sd': float(values.std(ddof=1)) if len(values)>1 else None, 'min': float(values.min()), 'max': float(values.max()), 'p90': float(np.percentile(values,90)), 'p95': float(np.percentile(values,95))}

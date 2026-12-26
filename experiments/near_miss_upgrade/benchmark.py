"""Paired stress conditions on existing archetypes; no independent gold labels."""
from copy import deepcopy
from experiments.paper_alignment.scenarios import ARCHETYPES
from .decision import FIELDS

CONDITIONS = ('supported', 'missing_impact', 'unverified_impact',
              'conflicting_impact', 'unverified_potential', 'unverified_focus', 'blank_basis')


def cases():
    rows = []
    for case_id, expected, focus, potential, impact, category, title, narrative in ARCHETYPES:
        base = {
            'archetype_id': case_id, 'title': title, 'narrative': narrative,
            'source': 'author_created_synthetic',
            'facts': dict(zip(FIELDS, (focus, impact, potential))),
            'evidence': {f: {'status': 'supported', 'basis': 'Giả định được nêu trong kịch bản tổng hợp; không phải log thật.'} for f in FIELDS},
        }
        for condition in CONDITIONS:
            row = deepcopy(base)
            row.update(id=f'{case_id}__{condition}', condition=condition)
            # Policy targets specify a declared safety contract, not empirical truth.
            target = expected
            if condition == 'missing_impact':
                row['facts']['significant_impact_occurred'] = None
                if focus == 'event':
                    target = 'insufficient_information'
            elif condition in {'unverified_impact', 'conflicting_impact'}:
                row['evidence']['significant_impact_occurred']['status'] = condition.split('_')[0]
                if focus == 'event':
                    target = 'insufficient_information'
            elif condition == 'unverified_potential':
                row['evidence']['significant_impact_possible']['status'] = 'unverified'
                if focus == 'event' and impact is not True:
                    target = 'insufficient_information'
            elif condition in {'unverified_focus', 'blank_basis'}:
                if condition == 'unverified_focus':
                    row['evidence']['observation_focus']['status'] = 'unverified'
                else:
                    row['evidence']['observation_focus']['basis'] = '  '
                target = 'insufficient_information'
            row['policy_target'] = target
            rows.append(row)
    return rows

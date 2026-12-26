"""Create empty study forms. Refuses to overwrite responses or reviewer work."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'docs/near_miss_upgrade'
LABELS = ['near_miss', 'marginal_incident', 'critical_incident', 'vulnerability',
          'predisposing_condition', 'threat_actor', 'threat_source', 'adverse_impact',
          'insufficient_information']


def main():
    reviewer = {
        'status': 'empty_template_not_observed_data', 'version': 'pilot_1',
        'reviewer_id': None, 'allowed_labels': LABELS,
        'instructions': 'Copy separately for R1/R2. Do not read the other reviewer or algorithm outputs before independent coding.',
        'cases': [{'case_id': f'C{i:02}', 'label': None, 'rationale': None,
                   'missing_questions': [], 'confidence_1_to_5': None} for i in range(1, 13)]}
    participant = {
        'status': 'empty_template_not_observed_data', 'version': 'pilot_1',
        'participant_id': None, 'consented': None, 'group_A_or_B': None,
        'experience_group': None, 'presented_order': [],
        'responses': [{'case_id': f'C{i:02}', 'label': None, 'rationale': None,
                       'followup_questions': [], 'elapsed_seconds': None,
                       'response_status': None} for i in range(1, 13)]}
    for filename, value in [('reviewer_form.json', reviewer), ('participant_response_template.json', participant)]:
        path = DEST / filename
        if path.exists():
            print(f'Preserved existing file: {filename}')
            continue
        with path.open('x', encoding='utf-8') as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write('\n')
        print(f'Created empty template: {filename}')


if __name__ == '__main__':
    main()

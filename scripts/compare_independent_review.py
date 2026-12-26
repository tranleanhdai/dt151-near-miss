"""Compare two submitted sheets; never convert missing judgments to negatives."""
import argparse
import csv
import json
from pathlib import Path


def read_sheet(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    result = {}
    reviewers = set()
    for row in rows:
        key = (row['record_id'], row['theme'])
        if key in result:
            raise ValueError(f'Duplicate cell: {key}')
        decision = row['decision']
        if decision not in {'', 'supported', 'not_found', 'uncertain', 'unassessed'}:
            raise ValueError(f'Invalid decision: {key}')
        if decision in {'supported', 'not_found', 'uncertain'}:
            if not all(row.get(k, '').strip() for k in ('reviewer_id', 'rationale', 'source_sha256', 'completed_at')):
                raise ValueError(f'Missing review provenance: {key}')
            if row.get('reviewer_kind') not in {'human', 'AI'} or row.get('prior_labels_seen') not in {'yes', 'no'}:
                raise ValueError(f'Missing reviewer disclosure: {key}')
            if row.get('scope') not in {'targeted', 'full_text'}:
                raise ValueError(f'Missing reading scope: {key}')
            if decision == 'supported' and not row.get('locator', '').strip():
                raise ValueError(f'Supported cell requires locator: {key}')
            if decision == 'not_found' and row.get('scope') != 'full_text':
                raise ValueError(f'Negative decision requires full-text reading: {key}')
            reviewers.add(row['reviewer_id'])
        result[key] = row
    if len(reviewers) > 1:
        raise ValueError('Each sheet must contain one reviewer')
    return result, reviewers


def compare(a, b):
    left, ids_a = read_sheet(a)
    right, ids_b = read_sheet(b)
    if left.keys() != right.keys():
        raise ValueError('Sheets must contain the same cells')
    if ids_a & ids_b:
        raise ValueError('Two distinct reviewers are required')
    pairs, disagreements = [], []
    for key in left:
        x, y = left[key], right[key]
        if x['source_sha256'] != y['source_sha256']:
            raise ValueError(f'Source versions differ: {key}')
        if x['decision'] in {'supported', 'not_found'} and y['decision'] in {'supported', 'not_found'}:
            pairs.append((x['decision'], y['decision']))
            if x['decision'] != y['decision']:
                disagreements.append(dict(record_id=key[0], theme=key[1], reviewer_a=x['decision'], reviewer_b=y['decision']))
    n = len(pairs)
    observed = sum(x == y for x, y in pairs) / n if n else None
    expected = sum(sum(x == label for x, _ in pairs)*sum(y == label for _, y in pairs)/n**2
                   for label in ('supported', 'not_found')) if n else None
    kappa = (observed - expected)/(1 - expected) if n and expected < 1 else None
    return dict(total_cells=len(left), paired_binary_cells=n, excluded_cells=len(left)-n,
                agreement=observed, kappa=kappa, disagreements=disagreements,
                status='awaiting_reviews' if not n else 'descriptive_comparison',
                independence_verified=False,
                limitation='Reviewer declarations do not prove independence; agreement is not accuracy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('reviewer_a')
    parser.add_argument('reviewer_b')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = compare(args.reviewer_a, args.reviewer_b)
    Path(args.output).write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result, indent=2))

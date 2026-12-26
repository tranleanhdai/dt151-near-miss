"""Deterministic synthetic contract checks; not a real-world accuracy study."""
import argparse
from copy import deepcopy
import hashlib
from itertools import permutations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.near_miss_upgrade.workflow import EvidenceWorkflow
from scripts.prepare_evidence_workflow import example


def cases():
    result = []
    for harm, potential, label in [(False, True, 'near_miss'),
                                    (False, False, 'marginal_incident'),
                                    (True, None, 'critical_incident')]:
        base = example()
        base['events'] = [base['events'][i] for i in (0, 2, 3)]
        base['events'][1]['record']['value'] = harm
        base['events'][2]['record']['value'] = potential
        for condition in ('supported', 'missing_harm', 'unknown_harm', 'unreviewed_harm',
                          'opposing_reviewed', 'opposing_unreviewed', 'other_scope',
                          'other_window', 'other_report', 'duplicate_source', 'withdraw_support'):
            doc = deepcopy(base)
            expected = label
            if condition == 'missing_harm':
                del doc['events'][1]
                expected = 'insufficient_information'
            elif condition in {'unknown_harm', 'unreviewed_harm'}:
                doc['events'][1]['record']['value' if condition == 'unknown_harm' else 'reviewed'] = (
                    None if condition == 'unknown_harm' else False)
                expected = 'insufficient_information'
            elif condition.startswith('opposing') or condition.startswith('other') or condition == 'duplicate_source':
                extra = deepcopy(doc['events'][1])
                extra['record']['id'] = 'EXTRA'
                if condition != 'duplicate_source':
                    extra['record']['value'] = not harm
                    extra['record']['source'] = 'Synthetic second source'
                if condition == 'opposing_unreviewed':
                    extra['record']['reviewed'] = False
                if condition.startswith('other'):
                    field = {'other_scope': 'scope', 'other_window': 'window', 'other_report': 'report_id'}[condition]
                    extra['record'][field] = 'different'
                elif condition.startswith('opposing'):
                    expected = 'insufficient_information'
                doc['events'].append(extra)
            elif condition == 'withdraw_support':
                doc['events'].append({'action': 'withdraw', 'evidence_id': 'E3',
                                      'reason': 'Synthetic source correction', 'actor': 'Synthetic analyst',
                                      'at': '2026-12-07T11:00:00+07:00'})
                expected = 'insufficient_information'
            result.append({'id': f'{label}/{condition}', 'condition': condition,
                           'expected': expected, 'ledger': doc})
    return result


def run(output):
    dataset = cases()
    predictions = []
    for case in dataset:
        flow = EvidenceWorkflow.replay(case['ledger'])
        current = flow.evaluate()
        predictions.append({'id': case['id'], 'expected': case['expected'],
                            'actual': current['decision']['label'],
                            'passed': current['decision']['label'] == case['expected'],
                            'current': current, 'history': flow.history()})
    doc = example()
    labels = [EvidenceWorkflow.replay({**doc, 'events': list(order)}).evaluate()['decision']['label']
              for order in permutations(doc['events'][:5])]
    summary = {'synthetic_cases': len(dataset), 'contract_passed': sum(r['passed'] for r in predictions),
               'arrival_orders_checked': len(labels),
               'arrival_orders_abstaining_on_conflict': labels.count('insufficient_information'),
               'human_participants': 0,
               'scope': 'Self-designed structured synthetic contract; no independent accuracy or user benefit claim'}
    output.mkdir(parents=True, exist_ok=False)
    for name, data in [('cases', dataset), ('predictions', predictions), ('summary', summary)]:
        (output / f'{name}.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    report = f'''# Đánh giá quy trình căn cứ V2

- {summary['contract_passed']}/{len(dataset)} ca đạt hợp đồng kỹ thuật tự thiết kế.
- {len(labels)} thứ tự của cùng 5 căn cứ: {summary['arrival_orders_abstaining_on_conflict']} lần giữ trạng thái chưa đủ thông tin khi nguồn trái nhau.
- 0 người tham gia. 120 hoán vị không phải 120 mẫu nghiên cứu độc lập.

Thiết kế: 3 nhánh (near-miss, sự kiện không có tác động đáng kể, sự cố có tác động đáng kể) × 11 điều kiện: đủ căn cứ, thiếu, chưa biết, chưa rà soát, đối lập đã/chưa rà soát, khác phạm vi/thời gian/báo cáo, lặp nguồn, rút căn cứ.

Đây là kiểm tính đúng của hiện thực theo chính sách đã chọn, không phải accuracy trên dữ liệu thực. Nhãn mục tiêu và tình huống do cùng dự án tự soạn. Chặn nguồn đối lập chưa rà soát là lựa chọn bảo thủ, có thể gây trì hoãn do khai báo sai. Chưa đo chi phí xác minh hoặc lợi ích người dùng.

Bản V1 vẫn được giữ nguyên; số liệu 189 ca cũ không được dùng như kết quả V2. V2 tự tổng hợp trạng thái từ nhiều căn cứ, còn V1 nhận trạng thái do người phân tích nhập. Không so sánh accuracy hai bản trên đầu vào khác nhau.
'''
    (output / 'report.md').write_text(report, encoding='utf-8')
    sources = [ROOT / p for p in ('experiments/near_miss_upgrade/workflow.py',
               'experiments/near_miss_upgrade/decision.py', 'scripts/evaluate_evidence_workflow.py',
               'scripts/prepare_evidence_workflow.py', 'scripts/evidence_workflow.py')]
    paths = sources + sorted(output.glob('*'))
    manifest = [{'path': str(p.relative_to(ROOT)).replace('\\', '/'),
                 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths]
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False))
    if summary['contract_passed'] != len(dataset) or summary['arrival_orders_abstaining_on_conflict'] != len(labels):
        raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='New directory under this project')
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to(ROOT):
        parser.error('Output must be under project root')
    run(output)

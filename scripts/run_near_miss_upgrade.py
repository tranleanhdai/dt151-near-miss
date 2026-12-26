"""Reproducible paired evaluation; refuses to overwrite a previous run."""
import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.near_miss_upgrade.benchmark import cases
from experiments.near_miss_upgrade.decision import assess
from experiments.paper_alignment.scenarios import classify


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def metrics(rows):
    decided = [r for r in rows if r['prediction'] != 'insufficient_information']
    return {
        'n': len(rows),
        'policy_agreement': sum(r['prediction'] == r['policy_target'] for r in rows) / len(rows),
        'decision_coverage': len(decided) / len(rows),
        'unsupported_decisions': sum(r['policy_target'] == 'insufficient_information' for r in decided),
        'near_miss_without_support': sum(r['prediction'] == 'near_miss' and r['policy_target'] == 'insufficient_information' for r in rows),
        'reference_decisions_deferred': sum(r['prediction'] == 'insufficient_information' and r['policy_target'] != 'insufficient_information' for r in rows),
        'agreement_on_decided_cases': (sum(r['prediction'] == r['policy_target'] for r in decided) / len(decided)) if decided else None,
    }


def run(label):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', label):
        raise ValueError('Label must be a simple run name, not a path')
    output = ROOT / 'experiments/near_miss_upgrade_results' / label
    output.mkdir(parents=True, exist_ok=False)
    protocol = ROOT / 'experiments/configs/near_miss_upgrade_protocol.json'
    dataset = cases()
    dump(output / 'cases.json', dataset)
    (output / 'protocol.json').write_bytes(protocol.read_bytes())
    predictions = []
    for case in dataset:
        variants = {
            'baseline': {'label': classify(case['facts']), 'reason': 'Existing structured-fact rule'},
            'guided': assess(case).to_dict(),
            'without_evidence_gate': assess(case, require_evidence=False).to_dict(),
            'without_all_evidence_checks': assess(case, require_evidence=False, check_conflicts=False).to_dict(),
        }
        for variant, decision in variants.items():
            predictions.append({'case_id': case['id'], 'archetype_id': case['archetype_id'],
                                'condition': case['condition'], 'variant': variant,
                                'policy_target': case['policy_target'], 'prediction': decision['label'],
                                'decision': decision})
    groups = defaultdict(list)
    conditions = defaultdict(list)
    for row in predictions:
        groups[row['variant']].append(row)
        conditions[(row['variant'], row['condition'])].append(row)
    summary = {'scope': 'Synthetic policy-contract checks; NOT independent classification accuracy',
               'archetypes': 27, 'cases': len(dataset), 'predictions': len(predictions),
               'variants': {key: metrics(value) for key, value in groups.items()},
               'by_condition': [{'variant': key[0], 'condition': key[1], **metrics(value)} for key, value in conditions.items()]}
    dump(output / 'predictions.json', predictions)
    dump(output / 'summary.json', summary)
    dump(output / 'example.json', next(c for c in dataset if c['id'] == 'near_01__unverified_impact'))
    lines = ['# Kết quả kiểm chứng cải tiến nhận diện near-miss', '',
             '27 kịch bản gốc × 7 điều kiện = 189 ca có liên hệ; không phải 189 quan sát độc lập.',
             'Nhãn tham chiếu là hợp đồng xử lý bằng chứng tự thiết kế, không phải gold labels độc lập.', '',
             '| Phiên bản | Khớp hợp đồng | Tỷ lệ đưa kết luận | Kết luận khi thiếu căn cứ | Near-miss thiếu căn cứ |',
             '|---|---:|---:|---:|---:|']
    for variant, values in summary['variants'].items():
        lines.append(f"| {variant} | {values['policy_agreement']:.1%} | {values['decision_coverage']:.1%} | {values['unsupported_decisions']} | {values['near_miss_without_support']} |")
    lines += ['', '## Chi tiết điều kiện', '', '| Điều kiện | Phiên bản | Khớp hợp đồng | Tỷ lệ đưa kết luận |', '|---|---|---:|---:|']
    for row in summary['by_condition']:
        lines.append(f"| {row['condition']} | {row['variant']} | {row['policy_agreement']:.1%} | {row['decision_coverage']:.1%} |")
    lines += ['', '## Diễn giải', '',
              'Baseline là code cũ thực sự, không phải phương pháp máy học do bài báo công bố. Baseline không được thiết kế để đọc metadata bằng chứng.',
              'Guided từ chối kết luận khi căn cứ cần thiết chưa đạt hợp đồng; đổi lại cần người phân tích bổ sung thông tin. Tỷ lệ đưa kết luận thấp hơn là chi phí, không được giấu đi.',
              'Ablation without_evidence_gate vẫn chặn trạng thái conflicting; without_all_evidence_checks bỏ cả hai lớp kiểm. Đây là kiểm vai trò thành phần, không phải đối chứng người dùng.',
              'Không báo p-value/CI trên các ca phụ thuộc. Không kết luận tăng accuracy thực tế, trust hoặc giảm sự cố.',
              'Giá trị thực tiễn và gánh nặng thu thập bằng chứng phải được đánh giá với người thật và người chấm độc lập.', '']
    (output / 'report.md').write_text('\n'.join(lines), encoding='utf-8')
    source_files = [ROOT / 'experiments/near_miss_upgrade/decision.py', ROOT / 'experiments/near_miss_upgrade/benchmark.py',
                    ROOT / 'experiments/paper_alignment/scenarios.py', Path(__file__), protocol]
    artifacts = sorted(output.iterdir())
    manifest = {'created_utc': datetime.now(timezone.utc).isoformat(),
                'python': sys.version, 'label': label,
                'files': [{'path': p.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in source_files + artifacts]}
    dump(output / 'manifest.json', manifest)
    return output, summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--label', required=True)
    args = parser.parse_args()
    output, summary = run(args.label)
    print(json.dumps({'output': str(output), 'summary': summary['variants']}, ensure_ascii=False, indent=2))

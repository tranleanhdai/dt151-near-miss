"""Offline ledger: inspect, append one event, or replay a presentation demo."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.near_miss_upgrade.workflow import EvidenceWorkflow


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger', nargs='?', type=Path,
                        default=ROOT / 'docs/near_miss_upgrade/workflow/example.json')
    parser.add_argument('--event', type=Path, help='Append a structured add/withdraw event')
    parser.add_argument('--output', type=Path, help='Save updated ledger to a NEW file')
    parser.add_argument('--demo', action='store_true')
    parser.add_argument('--auto', action='store_true')
    args = parser.parse_args()
    if bool(args.event) != bool(args.output):
        parser.error('--event and --output must be supplied together')
    try:
        flow = EvidenceWorkflow.replay(read(args.ledger))
        if args.event:
            flow.append(read(args.event))
            with args.output.open('x', encoding='utf-8') as stream:
                stream.write(json.dumps(flow.export(), ensure_ascii=False, indent=2) + '\n')
        if args.demo:
            print('DT151 — QUY TRÌNH CĂN CỨ V2 | TÌNH HUỐNG GIẢ LẬP')
            print('Đối chiếu dữ kiện có cấu trúc; không tự đọc hay xác thực log.\n')
            for row in flow.history():
                event, result = row['event'], row['result']
                print(f"BƯỚC {row['revision']} | {event['action']} | {event['actor']}")
                if event['action'] == 'add':
                    r = event['record']
                    print(f"  {r['id']} | {r['source']} | {r['field']} = {r['value']} | reviewed={r['reviewed']}")
                    print('  Căn cứ:', r['basis'])
                else:
                    print(f"  Rút {event['evidence_id']}: {event['reason']}")
                print(f"  Kết luận: {row['previous_label']} -> {result['decision']['label']}")
                print('  Giải thích:', result['decision']['reason'])
                for q in result['next_questions']:
                    print('  Hỏi tiếp:', q['question'])
                for exclusion in result['excluded']:
                    print('  Loại khỏi đánh giá:', exclusion['id'], exclusion['reason'])
                if not args.auto:
                    try:
                        input('\nNhấn Enter để tiếp tục...')
                    except EOFError:
                        args.auto = True
                print()
        else:
            print(json.dumps({'current': flow.evaluate(), 'history': flow.history()},
                             ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Không xử lý được hồ sơ: {exc}\n')


if __name__ == '__main__':
    main()

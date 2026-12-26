import csv
import hashlib
import json
import random
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = '1.0.0'
COUNTS = {'phishing': 80, 'unauthorized_access': 50, 'misconfiguration': 60, 'suspicious_link': 50, 'other': 60}
SCHEMA = ['event_id', 'event_type', 'title', 'description', 'occurred_at', 'severity', 'expected_category', 'expected_required_fields', 'is_near_miss', 'source_type', 'generator_version', 'seed']
SCENARIOS = {
    'phishing': ('Thư giả mạo bị phát hiện', 'Thư yêu cầu xác nhận đăng nhập trên trang giả. Người thử nghiệm nhận ra dấu hiệu và không nhập dữ liệu; nguy cơ chiếm quyền chưa xảy ra.'),
    'unauthorized_access': ('Ngăn truy cập ngoài quyền hạn', 'Một phiên truy cập tài nguyên quan trọng ngoài quyền được phát hiện và chặn trước khi đọc dữ liệu. Nếu thành công có thể gây lộ dữ liệu.'),
    'misconfiguration': ('Khắc phục cấu hình chia sẻ', 'Cấu hình thư mục có thể cho phép công khai dữ liệu quan trọng. Kiểm tra phát hiện sớm và sửa quyền trước khi tài nguyên được truy cập.'),
    'suspicious_link': ('Liên kết đáng ngờ được cách ly', 'Liên kết trong tin nhắn có dấu hiệu tải phần mềm lạ. Thao tác được dừng và tài nguyên được cách ly trước khi mã độc thực thi.'),
    'other': ('Phát hiện nguy cơ trong thao tác', 'Một thao tác có khả năng gửi dữ liệu quan trọng sai nơi nhận được kiểm tra và dừng trước khi thực thi. Chưa có hậu quả quan sát được.')}

def events(seed):
    rng = random.Random(seed)
    rows = []
    for category, count in COUNTS.items():
        title, description = SCENARIOS[category]
        for i in range(count):
            identifier = f'S{seed}-{category}-{i:03}'
            rows.append(dict(zip(SCHEMA, [identifier, category, f'{title} #{i+1}', f'[SYNTHETIC {identifier}] {description} Môi trường thử nghiệm số {rng.randrange(1, 21)}.', (datetime(2025,1,1,tzinfo=timezone.utc)+timedelta(minutes=rng.randrange(525600))).isoformat(), rng.choice(['low','medium','high','critical']), category, json.dumps(['title','description','category','occurred_at','severity']), 'true', 'synthetic', VERSION, str(seed)])))
    rng.shuffle(rows)
    return rows

def validate_rows(rows):
    if not rows:
        raise ValueError('Dataset is empty')
    ids = set()
    for row in rows:
        if set(row) != set(SCHEMA) or any(row[key] is None or row[key] == '' for key in SCHEMA):
            raise ValueError('Invalid CSV schema or missing values')
        if row['event_id'] in ids:
            raise ValueError('Duplicate event_id')
        ids.add(row['event_id'])
        if row['event_type'] not in COUNTS or row['expected_category'] != row['event_type']:
            raise ValueError('Invalid category')
        if row['severity'] not in ['low','medium','high','critical'] or row['source_type'] != 'synthetic' or row['is_near_miss'] != 'true':
            raise ValueError('Invalid event values')
        stamp = datetime.fromisoformat(row['occurred_at'])
        if stamp.tzinfo is None or not 2000 <= stamp.year <= 2025:
            raise ValueError('Invalid timestamp')
        if json.loads(row['expected_required_fields']) != ['title','description','category','occurred_at','severity']:
            raise ValueError('Invalid required field list')
        int(row['seed'])
    return {'rows': len(rows), 'duplicate_ids': 0, 'duplicate_rows': len(rows)-len({json.dumps(r,sort_keys=True) for r in rows}), 'missing_cells': 0, 'category_counts': dict(Counter(r['event_type'] for r in rows))}

def read_events(path):
    with Path(path).open(encoding='utf-8', newline='') as handle:
        rows = list(csv.DictReader(handle))
    validate_rows(rows)
    return rows

def generate_all(root=ROOT):
    folder = root / 'data/synthetic'
    folder.mkdir(parents=True, exist_ok=True)
    manifest = {'generator_version': VERSION, 'created_at': datetime.now(timezone.utc).isoformat(), 'schema': SCHEMA, 'source': 'DT151 authored synthetic scenarios; no external dataset', 'license': 'CC0-1.0 for generated data', 'files': []}
    for seed in [42,123,2026]:
        rows = events(seed)
        quality = validate_rows(rows)
        path = folder / f'events_seed{seed}.csv'
        with path.open('w',encoding='utf-8',newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=SCHEMA)
            writer.writeheader()
            writer.writerows(rows)
        manifest['files'].append({'path': str(path.relative_to(root)).replace('\\','/'), 'seed': seed, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'quality': quality})
    target = root / 'data/manifests/dataset_manifest.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    return manifest

if __name__ == '__main__':
    print(json.dumps(generate_all(), ensure_ascii=True, indent=2))

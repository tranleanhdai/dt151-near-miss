"""Kiểm chứng M0 (quy tắc Table 1) và M1 (V1 kiểm căn cứ) trên bộ dữ liệu công khai VCDB.

VCDB (VERIS Community Database, vz-risk) là bộ sự cố do người khác mã hóa theo VERIS,
không do DT151 tạo. Nhãn `security_incident` (Confirmed / Suspected / Near miss) chỉ dùng
để chấm điểm, không bao giờ được đưa vào đầu vào của mô hình.

Quy tắc chuyển trường (ghi rõ để người khác kiểm tra lại):
- observation_focus = 'event' cho mọi bản ghi (mỗi bản ghi VCDB là một sự kiện).
- significant_impact_occurred lấy từ attribute.confidentiality.data_disclosure:
    Yes -> True, có căn cứ | No -> False, có căn cứ
    Potentially -> False, CHƯA xác minh (nguồn chỉ nói chưa xác nhận lộ lọt)
    Unknown / không có -> None
- significant_impact_possible = True, có căn cứ, khi loại dữ liệu bị đe dọa thuộc nhóm nhạy cảm;
  ngược lại None.
Biến thể độ nhạy: ánh xạ Potentially -> None để xem kết luận phụ thuộc lựa chọn này đến đâu.

M2 (V2) không được chạy ở đây: mỗi sự cố VCDB chỉ có một bản ghi, nên không có nhiều nguồn
căn cứ để đối chiếu; khi chỉ có một nguồn, V2 cho cùng kết luận với V1.
"""
import argparse
import csv
import hashlib
import json
import sys
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from experiments.near_miss_upgrade.decision import assess  # noqa: E402
from experiments.paper_alignment.scenarios import classify  # noqa: E402

DATA = ROOT / 'data/external/vcdb/vcdb.json.zip'
DATA_SHA256 = 'e8a3c7d33adc8db4c0ddd7d36ab6d1045a3f6e49a99f1f475fb40160afbde5ef'
VCDB_COMMIT = '2c5d47e91c646725835bc9f7bec5b810627561ad'
OUT = ROOT / 'experiments/external_vcdb_results/vcdb_20261215'
SENSITIVE = {'Personal', 'Sensitive Personal', 'Medical', 'Payment', 'Bank', 'Credentials',
             'Internal', 'Secrets', 'System', 'Classified', 'Virtual currency', 'Source code'}
LABELS = ('near_miss', 'critical_incident', 'marginal_incident', 'insufficient_information')


def load(path=DATA):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != DATA_SHA256:
        raise ValueError(f'VCDB checksum mismatch: {digest}')
    with zipfile.ZipFile(path) as z:
        return json.loads(z.read(z.namelist()[0]))


def to_case(record, potentially='unverified_false'):
    """Chuyển một bản ghi VCDB thành facts + evidence. Không đọc nhãn security_incident."""
    conf = record.get('attribute', {}).get('confidentiality', {})
    disclosure = conf.get('data_disclosure')
    varieties = {d.get('variety') for d in conf.get('data', [])}
    ev = {'observation_focus': dict(status='supported', basis='Bản ghi VCDB mô tả một sự kiện cụ thể.')}
    if disclosure == 'Yes':
        impact, ev_i = True, dict(status='supported', basis='VCDB: data_disclosure = Yes.')
    elif disclosure == 'No':
        impact, ev_i = False, dict(status='supported', basis='VCDB: data_disclosure = No.')
    elif disclosure == 'Potentially' and potentially == 'unverified_false':
        impact, ev_i = False, dict(status='unverified', basis='VCDB: data_disclosure = Potentially (chưa xác nhận).')
    else:
        impact, ev_i = None, dict(status='unverified', basis=f'VCDB: data_disclosure = {disclosure}.')
    ev['significant_impact_occurred'] = ev_i
    if varieties & SENSITIVE:
        possible = True
        ev['significant_impact_possible'] = dict(status='supported', basis='Loại dữ liệu nhạy cảm: '
                                                 + ', '.join(sorted(varieties & SENSITIVE)))
    else:
        possible = None
        ev['significant_impact_possible'] = dict(status='unverified', basis='Không rõ loại dữ liệu nhạy cảm.')
    facts = dict(observation_focus='event', significant_impact_occurred=impact,
                 significant_impact_possible=possible)
    return dict(facts=facts, evidence=ev)


def predict(record, potentially='unverified_false'):
    case = to_case(record, potentially)
    return classify(case['facts']), assess(case).label, case


def score(rows, model):
    """Chấm khả năng nhận diện near-miss so với nhãn VCDB."""
    pred = [r[model] for r in rows]
    gold = [r['vcdb_label'] == 'Near miss' for r in rows]
    tp = sum(p == 'near_miss' and g for p, g in zip(pred, gold))
    fp = sum(p == 'near_miss' and not g for p, g in zip(pred, gold))
    fn = sum(p != 'near_miss' and g for p, g in zip(pred, gold))
    decided = sum(p != 'insufficient_information' for p in pred)
    # Kết luận near-miss trên bản ghi mà VCDB chỉ ghi "Potentially": thiếu căn cứ về tác động.
    unsupported_nm = sum(p == 'near_miss' and r['disclosure'] == 'Potentially' for p, r in zip(pred, rows))
    return dict(labels=dict(Counter(pred)), near_miss_tp=tp, near_miss_fp=fp, near_miss_fn=fn,
                near_miss_precision=round(tp / (tp + fp), 4) if tp + fp else None,
                decided=decided, coverage=round(decided / len(rows), 4),
                near_miss_on_potentially=unsupported_nm)


def run(out=OUT, data=DATA):
    records = load(data)
    result = {}
    for variant in ('unverified_false', 'none'):
        rows = []
        for r in records:
            m0, m1, case = predict(r, variant)
            rows.append(dict(incident_id=r.get('incident_id'), vcdb_label=r.get('security_incident'),
                             disclosure=r.get('attribute', {}).get('confidentiality', {}).get('data_disclosure'),
                             impact=case['facts']['significant_impact_occurred'],
                             impact_status=case['evidence']['significant_impact_occurred']['status'],
                             possible=case['facts']['significant_impact_possible'], M0=m0, M1=m1))
        result[variant] = dict(M0=score(rows, 'M0'), M1=score(rows, 'M1'),
                               changed=sum(x['M0'] != x['M1'] for x in rows))
        if variant == 'unverified_false':
            main_rows = rows
    summary = dict(dataset='VCDB joined (không gồm ~5.000 bản ghi web skimmer lặp, theo NOTE.txt của VCDB)',
                   vcdb_commit=VCDB_COMMIT, data_sha256=DATA_SHA256, records=len(records),
                   vcdb_labels=dict(Counter(r.get('security_incident') for r in records)),
                   disclosure=dict(Counter(str(r.get('attribute', {}).get('confidentiality', {})
                                               .get('data_disclosure')) for r in records)),
                   main=result['unverified_false'], sensitivity_potentially_as_unknown=result['none'],
                   near_miss_records=[{k: x[k] for k in ('incident_id', 'disclosure', 'M0', 'M1')}
                                      for x in main_rows if x['vcdb_label'] == 'Near miss'],
                   note='Nhãn VERIS "Confirmed" nghĩa là sự cố an ninh đã xác nhận, không đồng nhất với '
                        '"tác động đáng kể" của Ebert Table 1; chỉ số chỉ mang tính tham khảo ngoài.')
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'predictions.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=main_rows[0])
        w.writeheader()
        w.writerows(main_rows)
    (out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    (out / 'report.md').write_text(report(summary), encoding='utf-8')
    files = ['predictions.csv', 'summary.json', 'report.md']
    manifest = dict(created_at=datetime.now(timezone.utc).isoformat(), source='experiments/external_vcdb/run.py',
                    source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    files=[dict(path=p, sha256=hashlib.sha256((out / p).read_bytes()).hexdigest()) for p in files])
    (out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    return summary


def pct(x):
    return f'{x * 100:.1f}%'.replace('.', ',')


def report(s):
    m, n = s['main'], s['sensitivity_potentially_as_unknown']
    lines = [
        '# Kiểm chứng M0 và M1 trên VCDB', '',
        f"Bộ dữ liệu: VCDB commit `{s['vcdb_commit'][:7]}`, {s['records']:,} sự cố; SHA-256 `{s['data_sha256'][:12]}…`.".replace(',', '.'),
        f"Nhãn VCDB: {s['vcdb_labels']}. Nhãn chỉ dùng để chấm, không đưa vào mô hình.", '',
        '## Kết quả chính (Potentially = "chưa có tác động" nhưng chưa xác minh)', '',
        '| Mô hình | Near-miss dự đoán | Đúng nhãn Near miss | Near-miss trên bản ghi Confirmed/Suspected | Near-miss khi VCDB chỉ ghi Potentially | Tỷ lệ đưa kết luận |',
        '|---|---|---|---|---|---|']
    for k in ('M0', 'M1'):
        r = m[k]
        lines.append(f"| {k} | {r['labels'].get('near_miss', 0)} | {r['near_miss_tp']}/{r['near_miss_tp'] + r['near_miss_fn']} | "
                     f"{r['near_miss_fp']} | {r['near_miss_on_potentially']} | {pct(r['coverage'])} |")
    lines += ['', f"Số bản ghi M1 đổi kết luận so với M0: {m['changed']}.", '',
              '## Biến thể độ nhạy (Potentially = chưa biết)', '',
              f"M0 near-miss: {n['M0']['labels'].get('near_miss', 0)}; M1 near-miss: {n['M1']['labels'].get('near_miss', 0)}; "
              f"số bản ghi khác nhau: {n['changed']}.", '',
              '## Giới hạn', '',
              '- Chỉ 8 bản ghi có nhãn Near miss, nên không báo cáo recall dạng phần trăm.',
              '- VERIS "Confirmed" là sự cố đã xác nhận, không đồng nghĩa với "tác động đáng kể" theo Table 1 của Ebert.',
              '- Quy tắc chuyển trường do DT151 đặt sau khi xem phân bố trường, không tinh chỉnh theo điểm số.',
              '- M2 không áp dụng: mỗi sự cố chỉ có một bản ghi nguồn.', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    argparse.ArgumentParser(description=__doc__).parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    s = run()
    print(json.dumps(dict(main=s['main'], sensitivity=s['sensitivity_potentially_as_unknown'],
                          near_miss_records=s['near_miss_records']), ensure_ascii=False, indent=1))

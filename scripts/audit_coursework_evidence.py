"""Recompute coursework evidence from saved runs; never touches the demo DB."""
import hashlib
import json
import math
from pathlib import Path

import pandas as pd
from scipy.stats import t

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'experiments/coursework_audit'
SOURCES = set()


def read_json(path):
    p = ROOT / path
    SOURCES.add(p)
    return json.loads(p.read_text(encoding='utf-8'))


def read_csv(path):
    p = ROOT / path
    SOURCES.add(p)
    return pd.read_csv(p)


def main():
    OUT.mkdir(exist_ok=True)
    frames, runs = [], []
    for seed in (42, 123, 2026):
        for variant in ('A', 'B'):
            stem = f'experiments/raw_results/seed{seed}_{variant}'
            frame = read_csv(stem + '.csv')
            meta = read_json(stem + '.json')['summary']
            assert len(frame) == 300 and frame.seed.eq(seed).all() and frame.variant.eq(variant).all()
            assert not frame.event_id.duplicated().any()
            validity = frame.field_validity.map(json.loads)
            scores = validity.map(lambda x: sum(x.values()) / len(x))
            assert (scores - frame.input_completeness).abs().max() < 1e-10
            assert frame.accepted.eq(frame.expected_valid).all()
            assert frame.validation_rejected.eq(~frame.expected_valid).all()
            accepted = frame[frame.accepted]
            assert accepted.accepted_completeness.eq(1).all()
            if variant == 'B':
                elapsed = (pd.to_datetime(accepted.feedback_at) - pd.to_datetime(accepted.created_at)).dt.total_seconds()
                assert (elapsed - accepted.feedback_seconds).abs().max() < 1e-9
                assert accepted.lookup_success.eq(True).all()
            else:
                assert frame.feedback_seconds.isna().all()
            row = dict(seed=seed, variant=variant, attempts=len(frame), accepted=int(frame.accepted.sum()),
                       validation_rejected=int(frame.validation_rejected.sum()), system_errors=int(frame.system_error.sum()),
                       completeness=float(scores.mean()), accepted_completeness=float(accepted.accepted_completeness.mean()),
                       feedback_seconds=float(accepted.feedback_seconds.mean()) if variant == 'B' else None,
                       feedback_p95_seconds=float(accepted.feedback_seconds.quantile(.95)) if variant == 'B' else None)
            for key in ('attempts', 'accepted', 'validation_rejected', 'system_errors'):
                assert row[key] == meta[key]
            assert math.isclose(row['completeness'], meta['input_completeness_mean'])
            row.update({k: meta[k] for k in ('runtime_seconds', 'cpu_seconds', 'python_peak_allocated_bytes', 'started_at')})
            row['peak_python_mib'] = row['python_peak_allocated_bytes'] / 1024**2
            row['cpu_ms_per_attempt'] = row['cpu_seconds'] * 1000 / len(frame)
            runs.append(row)
            frames.append(frame)
    events = pd.concat(frames, ignore_index=True)
    paired = events.pivot(index=['seed', 'event_id'], columns='variant', values=['input_completeness', 'expected_valid', 'category'])
    for col in ('input_completeness', 'expected_valid', 'category'):
        assert paired[col]['A'].equals(paired[col]['B'])
    stable = ['seed', 'variant', 'event_id', 'input_completeness', 'field_validity', 'expected_valid', 'accepted',
              'system_error', 'validation_rejected', 'accepted_completeness', 'feedback_state', 'lookup_success',
              'category_match', 'category', 'status']
    repeat = pd.concat([read_csv(f'experiments/reproduction/raw_results/seed{s}_{v}.csv')
                        for s in (42, 123, 2026) for v in ('A', 'B')], ignore_index=True)
    def normalize(df):
        return df[stable].sort_values(['seed', 'variant', 'event_id']).reset_index(drop=True)
    pd.testing.assert_frame_equal(normalize(events), normalize(repeat))
    run_df = pd.DataFrame(runs)
    run_df.to_csv(OUT / 'runs.csv', index=False)
    errors = []
    for (seed, variant), group in events.groupby(['seed', 'variant']):
        for field in ('title', 'description', 'category', 'occurred_at', 'severity'):
            count = sum(not json.loads(x)[field] for x in group.field_validity)
            errors.append(dict(seed=int(seed), variant=variant, invalid_field=field, count=count))
    pd.DataFrame(errors).to_csv(OUT / 'validation_errors.csv', index=False)
    categories = events.groupby(['variant', 'category']).agg(attempts=('event_id', 'size'),
        accepted=('accepted', 'sum'), rejected=('validation_rejected', 'sum'), system_errors=('system_error', 'sum'))
    categories.to_csv(OUT / 'category_errors.csv')
    stats = []
    for metric in ('completeness', 'runtime_seconds', 'cpu_seconds', 'peak_python_mib'):
        wide = run_df.pivot(index='seed', columns='variant', values=metric)
        diff = wide.B - wide.A
        margin = float(t.ppf(.975, 2) * diff.std(ddof=1) / math.sqrt(3))
        stats.append(dict(metric=metric, mean_B_minus_A=float(diff.mean()), ci_low=float(diff.mean()-margin),
                          ci_high=float(diff.mean()+margin), unit='three paired technical seeds; descriptive only'))
    pd.DataFrame(stats).to_csv(OUT / 'paired_statistics.csv', index=False)
    load_rows = []
    for stage in ('before_fix', 'after_fix'):
        load = read_csv(f'experiments/load_results/{stage}/raw.csv')
        load_meta = read_json(f'experiments/load_results/{stage}/summary.json')
        assert len(load) == load_meta['attempts']
        assert int((~load.accepted).sum()) == load_meta['errors']
        for (variant, concurrency), group in load.groupby(['variant', 'concurrency']):
            load_rows.append(dict(stage=stage, variant=variant, concurrency=int(concurrency), attempts=len(group),
                errors=int((~group.accepted).sum()), p95_task_ms=float(group.task_ms.quantile(.95))))
    pd.DataFrame(load_rows).to_csv(OUT / 'load_comparison.csv', index=False)
    component = read_json('experiments/paper_results/selective_20261024/summary.json')
    pd.DataFrame(component['groups']).to_csv(OUT / 'feedback_conditions.csv', index=False)
    supplement = read_json('literature/original_corpus/supplement_20261026_v3/summary.json')
    result = {'status': 'passed', 'analysis_kind': 'reanalysis of saved runs, not a fresh app execution',
              'attempts': len(events), 'accepted': int(events.accepted.sum()),
              'expected_rejections': int(events.validation_rejected.sum()), 'system_errors': int(events.system_error.sum()),
              'functional_repeat_rows_matched': len(repeat), 'trust_score': None,
              'trust_status': 'No verified human sample in this evidence package',
              'supplement': supplement, 'timing_unit': 'seconds; scripted, in-process',
              'limitations': ['Three seeds only', 'All main runs B before A: order/cache confounding',
                              'Peak Python allocation is not process RSS', 'No human causal or usability inference']}
    (OUT / 'audit.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['# Kiểm tra chỉ số, lỗi, độ ổn định và chi phí — 26/10/2026', '',
        'Tính lại từ CSV/JSON đã lưu ngày 11/10; đối chiếu kịch bản thành phần ngày 24/10. Đây không phải lần chạy app mới.', '',
        '## Chỉ số bắt buộc', '',
        '| Chỉ số | Kết quả và cách hiểu |', '|---|---|',
        '| Report completeness | Số trường hợp lệ / 5 (title, description, category, occurred_at, severity). A/B đều 0,96 trên toàn bộ đầu vào; 1,00 trên báo cáo được nhận. Không đo chất lượng nội dung; mức 1,00 chịu ảnh hưởng validator. |',
        '| Time-to-feedback | Từ created_at đến phản hồi meaningful đầu tiên được tạo, với lookup B được kiểm tra. Thời gian của scripted analyst, không phải thời gian người dùng đọc hoặc người xử lý thật phản hồi. A không có kênh nhận: N/A, không phải 0 giây. |',
        '| Trust score | N/A: chưa có mẫu người thật trong gói bằng chứng. Chưa đạt phần đo trust/usability; không thay bằng AI hoặc synthetic. |', '',
        '## Sáu lần chạy được tính lại', '',
        '| Seed | Bản | Completeness | Feedback TB (giây) | Runtime (giây) | CPU (giây) | Peak Python (MiB) |',
        '|---|---|---|---|---|---|---|']
    for r in runs:
        feedback = f"{r['feedback_seconds']:.6f}" if r['feedback_seconds'] is not None else 'N/A'
        lines.append(f"| {r['seed']} | {r['variant']} | {r['completeness']:.2f} | {feedback} | {r['runtime_seconds']:.3f} | {r['cpu_seconds']:.3f} | {r['peak_python_mib']:.3f} |")
    lines += ['', '## Lỗi và ổn định', '',
        f"- {len(events):,} lượt: {int(events.accepted.sum()):,} nhận, {int(events.validation_rejected.sum())} từ chối có chủ đích, {int(events.system_error.sum())} lỗi hệ thống. Đã kiểm tra accepted bằng expected_valid từng dòng.",
        '- Mỗi seed/bản có 30 mô tả trống và 30 timestamp sai. Hai lỗi này được chủ động chèn; không phải tỷ lệ lỗi của người thật. Xem validation_errors.csv; category_errors.csv giữ cả các nhóm có ít mẫu.',
        '- 1.800 dòng chức năng khớp bản chạy lại trên DB riêng đã lưu; timestamps và thời gian không được yêu cầu giống từng byte.',
        '- Completeness giống nhau do cùng payload/validator, không chứng minh hướng dẫn B không có ích hoặc có ích cho người dùng.',
        '- Không dùng 1.800 dòng làm 1.800 quan sát độc lập: chỉ 3 seed ghép cặp. CI là mô tả với n=3; CI [0,0] không bảo đảm kết quả ngoài mẫu.', '',
        '| Chỉ số | B − A | CI t 95% mô tả |', '|---|---|---|']
    for r in stats:
        lines.append(f"| {r['metric']} | {r['mean_B_minus_A']:.4f} | [{r['ci_low']:.4f}; {r['ci_high']:.4f}] |")
    lines += ['', 'Tất cả run chính chạy B trước A; không loại trừ hiệu ứng thứ tự/cache. B thực hiện thêm lookup, nên runtime khác nhau không phải phép so sánh cùng một công việc.', '',
        '## Phản hồi: phân tích thành phần', '',
        '| Bản | Điều kiện | Số báo cáo | Thấy phản hồi meaningful công khai |', '|---|---|---|---|']
    for r in component['groups']:
        lines.append(f"| {r['variant']} | {r['condition']} | {r['reports']} | {r['public_feedback_seen']} |")
    lines += ['', 'B: acknowledgement/internal chưa có meaningful public là censored trong kịch bản, không gán thời gian 0. Các delay 1.800/7.200/86.400 giây trong paper-alignment là giả định, không phải thời gian đo thực. Đây là kiểm thành phần feedback, chưa cô lập tác động của hướng dẫn lên trust/completeness.', '',
        '## Kiểm tải HTTP đã lưu', '',
        '| Mốc | Bản | Worker | Lượt | Không nhận | p95 tác vụ (ms) |', '|---|---|---|---|---|---|']
    for r in load_rows:
        lines.append(f"| {r['stage']} | {r['variant']} | {r['concurrency']} | {r['attempts']} | {r['errors']} | {r['p95_task_ms']:.2f} |")
    lines += ['', 'Bằng chứng trước/sau sửa giữ cả run lỗi, không chỉ chọn kết quả tốt. Đây là loopback HTTP ngắn với SQLite/runserver; chế độ capacity tăng ngưỡng rate-limit. Không suy ra SLA/khả năng phục vụ Internet. Xem docs/qa_results.md và raw/log gốc để truy nguyên SQLite lock.', '',
        '## Chi phí triển khai và giới hạn', '',
        '- Runtime/CPU/peak allocation là số đo thực trong run cũ; CPU bao gồm runner và tác vụ kiểm thử. Peak allocation từ Python không phải tổng RAM, không cộng peak giữa các run.',
        '- Môi trường của run: Windows, Python 3.11.9, Django 5.2.18, SQLite; thông số máy trong config.environment của từng raw JSON. Không có training/GPU trong pipeline này.',
        '- Chi phí chưa đo: tiền cloud, công vận hành, công analyst, backup/retention, điện năng và tổng RSS. Không ghi bằng 0. Công analyst có thể là chi phí chính khi triển khai thật.',
        '- Chưa có người thật: không kết luận tăng trust, dễ dùng hơn, giảm sự cố hoặc học hỏi tổ chức.',
        '- Chỉ kiểm taxonomy có cấu trúc/nhãn tự soạn. App không tự phân loại nội dung tự do; chưa có gold labels độc lập.',
        '- Bảo mật token/phân quyền là cơ chế kỹ thuật, chưa bảo đảm ẩn danh tuyệt đối trước log hạ tầng hoặc nội dung người dùng tự tiết lộ.',
        '- Tài liệu: corpus truy cập có chọn lọc, thiếu nguồn/phụ lục; mã hóa bởi AI đã biết chủ đề/nhãn nên có thiên lệch xác nhận. Ô uncertain/NF không được coi là bằng chứng tác giả sai.', '',
        '## Tái tính và tệp bàn giao', '',
        'Chạy từ gốc dự án: `.venv\\Scripts\\python.exe scripts/audit_coursework_evidence.py`.',
        'CSV, audit.json và manifest SHA256 ở `experiments/coursework_audit/`. Script chỉ đọc bằng chứng và ghi kết quả phân tích, không truy cập DB demo.',
        'Phạm vi/claim hiện hành: [scope_and_claims.md](scope_and_claims.md). Người dùng tự biên soạn báo cáo, slide và demo từ các bằng chứng này.']
    report = ROOT / 'docs/coursework_evidence_audit.md'
    report.write_text('\n'.join(lines)+'\n', encoding='utf-8')
    files = SOURCES | {Path(__file__).resolve(), report, ROOT/'docs/scope_and_claims.md'} | set(OUT.glob('*.csv')) | {OUT/'audit.json'}
    manifest = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
    (OUT/'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(json.dumps({k: result[k] for k in ('status', 'attempts', 'accepted', 'expected_rejections', 'system_errors', 'functional_repeat_rows_matched')}, indent=2))


if __name__ == '__main__':
    main()

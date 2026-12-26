import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
latest=json.loads((ROOT/'experiments/paper_results/latest.json').read_text(encoding='utf-8'))
out=(ROOT/latest['path']).resolve()
assert out.is_relative_to((ROOT/'experiments/paper_results').resolve())
summary=json.loads((out/'summary.json').read_text(encoding='utf-8'))
for name,digest in json.loads((out/'manifest.json').read_text(encoding='utf-8'))['files'].items():
    assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest,name
for entry in summary['dataset_manifest']['files']:
    assert hashlib.sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
table='\n'.join(['| Variant | Điều kiện | Báo cáo | Kiểm tra đạt | Public feedback | Coverage | Trạng thái thời gian |','|---|---|---:|---:|---:|---:|---|']+[f"| {g['variant']} | {g['condition']} | {g['reports']} | {g['checks_passed']} | {g['public_feedback_seen']} | {g['response_coverage'] if g['response_coverage'] is not None else 'N/A'} | {g['time_metric_status']} |" for g in summary['groups']])
text=f'''# Kết quả mô phỏng bám taxonomy và cơ chế thiết kế trong paper

Run: `{latest['path']}`. Hoàn tất UTC: {summary['finished_at']}. Trạng thái: **{summary['status']}**.

Nguồn khái niệm: [Ebert et al. (2025), Tables 1–2](https://doi.org/10.1093/cybsec/tyaf019). Phương pháp và giới hạn ở [paper_simulation.md](paper_simulation.md). Đây là phép thử do DT151 tự thiết kế, không phải thí nghiệm A/B gốc của paper.

## Kết quả chạy thật

- **{summary['distinct_archetypes']} cốt truyện tự soạn**, mở rộng với 10 replica và 3 seed thành **{summary['definition_cases']} bản ghi**. Không phải {summary['definition_cases']} người hoặc quan sát độc lập.
- Kiểm quy tắc định nghĩa trên structured facts: **{summary['definition_mismatches']} trường hợp lệch nhãn đã soạn**. Không gọi là AI accuracy hoặc gold-label agreement.
- **{summary['scope_review_cases']} bản ghi ngoài near miss hoặc thiếu thông tin** được giữ ở scope review của runner. App chưa có semantic classifier tự động để chặn các nội dung này nếu người dùng tự gửi.
- Các ca near miss được gửi qua cả A/B: **{summary['application_submissions']} lượt**, **{summary['application_check_failures']} lượt không đạt kiểm tra**.
- Mỗi báo cáo được nhận đi đủ workflow tới Closed, có sáu history entries; CSRF bật, analyst cần quyền đọc/ghi.
- Token B chỉ dùng trong bộ nhớ; raw output không chứa token, mật khẩu hay PII thật.

{table}

Ở điều kiện acknowledgement_only, xác nhận tự động không được tính là meaningful feedback. Ghi chú internal không xuất hiện trong lookup B. Meaningful public được hiển thị cho người giữ mã B. A không có kênh tra cứu, coverage/time công khai là Not applicable, không phải 0 giây.

![Bao phủ taxonomy](../{latest['path']}/taxonomy_coverage.png)

![Kiểm cơ chế phản hồi](../{latest['path']}/feedback_controls.png)

## Những con số này chứng minh điều gì?

Chúng hỗ trợ tính nhất quán của quy tắc đã viết và luồng phần mềm trong những ca đã dựng. Tỷ lệ coverage 1 ở nhánh public được tạo bởi điều kiện thí nghiệm chủ động, không phải bằng chứng tác động hành vi. Chưa có người đánh nhãn độc lập hoặc người dùng thật. Không kiểm định significance trên bản lặp để giả lập cỡ mẫu lớn.

Delay giả định 1.800/7.200/86.400 giây nằm ở cột simulated_feedback_seconds, chỉ dành cho kịch bản. Thời gian script chạy thật nằm ở observed_feedback_seconds; không trộn hai cột. Cả hai không đại diện tốc độ chuyên gia xử lý sự cố thật.

## Bằng chứng và chạy lại

Dataset: data/paper_aligned/scenarios_seed42.json và các seed còn lại, CSV, manifest. Raw kiểm tra: `{latest['path']}/definition_checks.csv` và `application_checks.csv`; JSON tương ứng, summary và checksum nằm cùng thư mục. Protocol được ghi trước chạy; source hashes nằm trong summary.

```powershell
.venv\\Scripts\\python.exe scripts/run_paper_alignment.py --label paper_run_02
.venv\\Scripts\\python.exe scripts/summarize_paper_alignment.py
```

Giữ trạng thái tái lập paper là **Adapted**. Methodology tổng quan tài liệu, screening và thematic coding gốc vẫn **Not reproduced**. Trust Score = **Not Available**.
'''
(ROOT/'docs/paper_simulation_results.md').write_text(text,encoding='utf-8')
print(f'Paper simulation report written; manifests verified; status={summary["status"]}')

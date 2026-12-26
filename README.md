# DT151 — Báo cáo near-miss an ninh mạng

**Nâng cấp V2 — 07/12/2026:** đã có [quy trình nhiều căn cứ, phát hiện đối lập và lịch sử kết luận](docs/near_miss_upgrade/workflow/README.md). Nhấp đúp `DEMO_CAN_CU_V2.cmd` để xem demo 7 bước. Phạm vi đã chốt: đánh giá kỹ thuật bằng tình huống tổng hợp, không tổ chức thử nghiệm người thật. Kết quả mới lưu riêng tại `experiments/evidence_workflow_results/`.

**Demo cuối kỳ — 30/11/2026:** nhấp đúp `DEMO_CUOI_KY.cmd` để chạy từng bước; [hướng dẫn và lời trình bày](docs/near_miss_upgrade/demo/BAT_DAU_O_DAY.md). Không cần mở web hoặc kết nối mạng.

**Phần cải tiến cuối kỳ — 29/11/2026:** đã bổ sung [quy trình nhận diện near-miss có kiểm tra căn cứ](docs/near_miss_upgrade/README.md), CLI chạy độc lập, thí nghiệm đối sánh với code cũ và hai ablation, cùng bộ chuẩn bị đánh giá người thật. Kết quả 189 ca là kiểm hợp đồng kỹ thuật trên dữ liệu tổng hợp, không phải accuracy độc lập. Phần này là mở rộng mới, không thay đổi các kết quả tái lập lịch sử bên dưới.

**Chốt tái lập có chọn lọc 24/10/2026:** xem [ma trận nguyên tắc → code → bằng chứng](docs/selective_reproduction.md). Lần chạy `selective_20261024`: 810 ca định nghĩa, 180 lượt A/B và 64 tests đạt. Đây là kiểm tính nhất quán với nhãn tự soạn và kiểm chức năng ứng dụng, không phải benchmark gốc hay bằng chứng tăng trust. Lệnh chạy lại và giới hạn được ghi trong ma trận.

**Cập nhật mới nhất 18/10/2026:** có **13/37 toàn văn** sau khi tải và đọc bib81 (Macrae); còn 24 chưa lấy được. Tập mã hóa đã rà soát vẫn là 95 liên kết/11 tài liệu. Đã chuẩn bị [hai phiếu chấm riêng](literature/original_corpus/independent_review/README.md), mỗi phiếu 182 ô, chưa có người chấm. Xem [ghi chú bổ sung toàn văn](docs/fulltext_progress_20261018.md). Các số 12 toàn văn bên dưới mô tả mốc trước đó.

**Cập nhật 2026-10-18 — bản mã hóa 2:** đã tải 12/37 toàn văn thuộc corpus gốc. Rà lại 105 liên kết và hai cặp còn thiếu, giữ 95 liên kết trên 11 tài liệu; 10 liên kết cần thêm bằng chứng. Đối chiếu hiện có 60 cặp chung, 35 cặp bổ sung và 3 cặp công bố trên cùng tập chưa tìm lại. Đây là tự rà soát diễn dịch của một AI, chưa phải tái lập độc lập. Đọc [nhật ký sửa nhãn](docs/original_coding_audit.md), [báo cáo đối chiếu](docs/original_corpus_results.md), [bản Word riêng](docs/original_corpus_results.docx), [bảng tra bằng chứng](docs/literature/original_corpus_browser.html).

MVP Django tiếng Việt: biểu mẫu A/B, báo cáo không cần tài khoản, mã tra cứu B, phân loại, workflow, phản hồi, dashboard riêng tư, khảo sát và pipeline thực nghiệm synthetic có raw data. Cơ sở nghiên cứu: [Ebert et al. (2025), DOI 10.1093/cybsec/tyaf019](https://doi.org/10.1093/cybsec/tyaf019).

**Đây là bản vận dụng paper và đo kỹ thuật. Chưa có người tham gia thật; Trust Score = Not Available. Không kết luận B tăng lòng tin hay giảm sự cố.**

## Chạy nhanh trên Windows / VS Code

Mở thư mục `dt151-near-miss` trong VS Code và terminal PowerShell. Môi trường đã chạy: Python 3.11.9, Django 5.2.18, Windows; phiên bản chính xác trong `requirements-lock.txt` và `docs/environment.json`. Python 3.12 là lựa chọn đề bài ưu tiên nhưng chưa cài/kiểm trên máy này.

Nếu dùng ngay workspace đã bàn giao, venv, cấu hình local và migrations đã có:

```powershell
.venv\Scripts\python.exe manage.py createsuperuser
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Mở http://127.0.0.1:8000/ . Tự đặt tên/mật khẩu admin; dự án không có tài khoản mặc định. Dừng server bằng Ctrl+C. `createsuperuser` là bước tương tác dành cho chủ máy; luồng tạo user và đăng nhập đã được kiểm trong DB verification riêng, không tạo tài khoản trên DB demo.

Với bản sao mới, cài bằng script PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
```

Hoặc thực hiện các bước tương đương đã dùng để dựng dự án:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-lock.txt --index-url https://pypi.org/simple
.venv\Scripts\python.exe scripts\init_local.py
.venv\Scripts\python.exe manage.py migrate --noinput
.venv\Scripts\python.exe manage.py check
```

Không cần activate venv; gọi interpreter đầy đủ tránh vướng execution policy. `init_local.py` sinh secret ngẫu nhiên, không in ra và không ghi đè `.env` hiện có. `.env.example` không chứa secret dùng thật. Internet chỉ cần cho cài gói; UI và dữ liệu không phụ thuộc CDN. `setup.sh` là tiện ích POSIX chưa được chạy trên hệ điều hành khác.

## Các trang

| Đường dẫn | Chức năng |
|---|---|
| `/` | Giải thích near-miss và hành động chính |
| `/reports/a/` | Biểu mẫu cơ bản A |
| `/reports/b/` | Biểu mẫu B có hướng dẫn, mã tra cứu |
| `/lookup/` | Nhập mã bằng POST, xem trạng thái và feedback public B |
| `/survey/` | Khảo sát 5 mục, chưa xác minh không đưa vào trust metric |
| `/about/` | Nguồn, quyền riêng tư và giới hạn |
| `/dashboard/` | Chỉ số DB demo, yêu cầu staff + quyền view |
| `/dashboard/reports/` | Lọc và xử lý, yêu cầu quyền change khi ghi |
| `/dashboard/experiments/` | Kết quả synthetic và 6 biểu đồ |
| `/admin/` | Quản trị taxonomy, user và xác minh survey |

Tài khoản superuser có đầy đủ quyền. Nếu tạo analyst thường, cần `is_staff` cùng `reports.view_nearmissreport` và `reports.change_nearmissreport`. Report trong Django admin chỉ đọc, cập nhật qua dashboard để giữ kiểm soát workflow. Mã tra cứu chỉ hiện sau gửi B; không đưa mã vào URL hoặc log.

## Dữ liệu, thực nghiệm và kiểm chứng

```powershell
.venv\Scripts\python.exe scripts\prepare_data.py
.venv\Scripts\python.exe scripts\run_all_experiments.py
.venv\Scripts\python.exe scripts\verify_environment.py
.venv\Scripts\python.exe -m pytest -q --junitxml=docs/test-results.xml
.venv\Scripts\python.exe scripts\verify_runtime.py
```

Runner chạy đủ seed 42, 123, 2026 cho A/B, xuất raw CSV/JSON, summary, phân tích ghép cặp theo seed, 6 PNG và checksum. Mỗi lượt 300 đầu vào paired, 240 hợp lệ và 60 cố ý sai; tiêu chí định trước ở `experiments/configs/protocol.json`. Mỗi lần chạy tạo SQLite mới trong `experiments/scratch/`; không xóa DB demo. Khi ghi lại kết quả cùng thư mục, bản cũ được chép vào `experiments/archive/`.

Kiểm tra tái lập độc lập và xuất báo cáo:

```powershell
.venv\Scripts\python.exe scripts\run_all_experiments.py --output experiments/reproduction
.venv\Scripts\python.exe scripts\verify_reproduction.py
.venv\Scripts\python.exe scripts\build_report.py
```

Các đầu ra quan trọng:

- `data/synthetic/events_seed*.csv`: 3 × 300 sự kiện giả lập; checksum ở `data/manifests/`.
- `experiments/raw_results/`: 6 CSV + 6 JSON + log; không lưu token hoặc PII thật.
- `experiments/processed_results/summary.csv`: bảng kết quả thực tế từng lượt; `all_events.csv` giữ metric từng đầu vào.
- `experiments/processed_results/statistics.json`: chênh lệch B−A trên 3 seed, CI mô tả, effect size và exact sign-flip khi phù hợp.
- `experiments/figures/`: completeness, feedback, categories, statuses, seed stability và error rate.
- `docs/report.md`, `docs/report.docx`: báo cáo tiếng Việt, bảng số đo và hình từ các artifact.
- `docs/test-results.xml`, `runtime-verification.json`, `reproducibility-verification.json`: bằng chứng kiểm chứng.

`verify_runtime.py` khởi động server loopback tạm, kiểm HTTP/CSRF/admin/feedback trong DB riêng rồi dừng server. Không kiểm visual rendering hoặc clipboard bằng trình duyệt đồ họa.

## Đọc kết quả cho đúng

Completeness kiểm tính hợp lệ của năm trường, trọng số bằng nhau. A/B có cùng validator nên accepted completeness đều 1.0; đầu vào lỗi được lưu ở raw experiment chứ không ép vào DB ứng dụng. Time-to-feedback chỉ tính phản hồi meaningful public cho B, không tính acknowledgement. A là Not applicable; B không có phản hồi phải missing/censored, không gán 0. Feedback synthetic do script tạo ngay, không phải tốc độ analyst thật.

Trust chỉ tính survey `verified_real=True`; chưa có survey thật được tạo trong DB demo. Unit tests dùng survey giả trong DB test bị rollback. Tỷ lệ chấp nhận kỹ thuật không phải human task completion. Classification consistency kiểm nhãn generator đi qua form/DB đúng, không phải AI accuracy. Chỉ ba seed, không xem 300 dòng là 300 người độc lập.

## Kiến trúc và tài liệu

```text
config/                 settings, URL, WSGI, ASGI
reports/                models, forms, services, public views, migrations, tests
dashboard/              private dashboard and analyst workflow
templates/ static/      Vietnamese server-rendered UI; local CSS/JS
experiments/            generator, runner, metrics, statistics, raw/processed/figures
data/                   synthetic CSV, manifests, dictionary
scripts/                setup, verification, experiments, report export
docs/                   paper, protocol, security, report, demo, evidence
```

Đọc `docs/paper_analysis.md`, `reproduction_matrix.md`, `research_questions.md`, `architecture.md`, `threat_model.md`, `limitations.md`, `references.md`. Demo: `docs/demo_script.md` (6 phút); slide: `docs/presentation_outline.md` (12 slide). Trạng thái từng phase: `PROGRESS.md`; tiêu chí bàn giao: `docs/submission_checklist.md`.

## Phạm vi và license

Ứng dụng dành cho demo local; đã kiểm Edge và tải HTTP đồng thời 1/5/10 worker, chưa harden production hoặc chứng minh ẩn danh tuyệt đối hay tính hữu ích với người thật. CSS local thay Bootstrap nhằm chạy offline; Python 3.11 theo môi trường có sẵn. Không dùng React, Redis, Celery, Docker hoặc dataset ngoài. Không tái lập độc lập tổng quan tài liệu/coding của paper. P2 như VCDB importer/PDF export chưa triển khai.

## Bộ kiểm tra kỹ thuật mở rộng

Kết quả, lỗi đã sửa và screenshot: [docs/qa_results.md](docs/qa_results.md). Có browser thật (Edge headless), clipboard, viewport mobile, tải HTTP đồng thời và raw kết quả trước/sau sửa. Khảo sát QA chỉ là synthetic trong DB riêng, không được tính vào trust score.

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-qa.txt
.venv\Scripts\python.exe scripts/run_quality_gate.py
```

Máy cần cài Microsoft Edge. Script dùng database scratch, kiểm CSRF và phân quyền, chạy 3 seed A/B rồi chạy lại để đối chiếu, xuất bảng/biểu đồ và báo cáo. Từng stage có exit code/log trong `docs/qa/runs/`. Dừng ngay nếu một stage lỗi; không xóa database demo. Thời gian chạy vài phút tùy máy. Ngưỡng rate limit được nâng chỉ trong phép đo capacity có nhãn rõ ràng; ứng dụng thật giữ giới hạn cũ.

Source và tài liệu dự án: MIT (`LICENSE`); synthetic data: CC0-1.0; paper gốc giữ CC BY 4.0 của tác giả. Nguồn trích và phạm vi xác minh có trong `docs/references.md`.

## Tổng quan tài liệu thật

Đã sàng lọc sơ bộ 421 record Europe PMC bằng một AI, giữ 37 ứng viên; kiểm tra có mục tiêu 12 toàn văn công khai và lưu 41 dòng dẫn chứng. 25 ứng viên chưa có toàn văn đã xác minh để đánh giá. Đây là phiên bản điều chỉnh, chưa tái lập độc lập toàn bộ paper.

Mở [bảng tra cứu](docs/literature/review_browser.html) bằng trình duyệt, hoặc đọc [kết quả sàng lọc](docs/literature_screening_results.md). Bảng phân biệt lý do loại, bằng chứng từ tiêu đề/abstract, mã hóa và các trạng thái chưa hoàn tất. Dữ liệu nguồn và quy tắc đóng gói: [literature/README.md](literature/README.md).

Kiểm tra dữ liệu local: `.venv\Scripts\python.exe scripts/verify_literature_review.py`. Kiểm tra trình duyệt của bảng tra cứu: `.venv\Scripts\python.exe scripts/verify_review_browser.py`. Các kiểm tra này không thay thế đánh giá khoa học của con người.

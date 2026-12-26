# Kiểm tra chỉ số, lỗi, độ ổn định và chi phí — 26/10/2026

Tính lại từ CSV/JSON đã lưu ngày 11/10; đối chiếu kịch bản thành phần ngày 24/10. Đây không phải lần chạy app mới.

## Chỉ số bắt buộc

| Chỉ số | Kết quả và cách hiểu |
|---|---|
| Report completeness | Số trường hợp lệ / 5 (title, description, category, occurred_at, severity). A/B đều 0,96 trên toàn bộ đầu vào; 1,00 trên báo cáo được nhận. Không đo chất lượng nội dung; mức 1,00 chịu ảnh hưởng validator. |
| Time-to-feedback | Từ created_at đến phản hồi meaningful đầu tiên được tạo, với lookup B được kiểm tra. Thời gian của scripted analyst, không phải thời gian người dùng đọc hoặc người xử lý thật phản hồi. A không có kênh nhận: N/A, không phải 0 giây. |
| Trust score | N/A: chưa có mẫu người thật trong gói bằng chứng. Chưa đạt phần đo trust/usability; không thay bằng AI hoặc synthetic. |

## Sáu lần chạy được tính lại

| Seed | Bản | Completeness | Feedback TB (giây) | Runtime (giây) | CPU (giây) | Peak Python (MiB) |
|---|---|---|---|---|---|---|
| 42 | A | 0.96 | N/A | 19.790 | 18.812 | 2.455 |
| 42 | B | 0.96 | 0.037752 | 27.294 | 25.906 | 5.484 |
| 123 | A | 0.96 | N/A | 19.272 | 18.250 | 2.797 |
| 123 | B | 0.96 | 0.035727 | 26.188 | 24.531 | 3.754 |
| 2026 | A | 0.96 | N/A | 19.379 | 18.188 | 2.828 |
| 2026 | B | 0.96 | 0.036274 | 26.211 | 25.016 | 3.469 |

## Lỗi và ổn định

- 1,800 lượt: 1,440 nhận, 360 từ chối có chủ đích, 0 lỗi hệ thống. Đã kiểm tra accepted bằng expected_valid từng dòng.
- Mỗi seed/bản có 30 mô tả trống và 30 timestamp sai. Hai lỗi này được chủ động chèn; không phải tỷ lệ lỗi của người thật. Xem validation_errors.csv; category_errors.csv giữ cả các nhóm có ít mẫu.
- 1.800 dòng chức năng khớp bản chạy lại trên DB riêng đã lưu; timestamps và thời gian không được yêu cầu giống từng byte.
- Completeness giống nhau do cùng payload/validator, không chứng minh hướng dẫn B không có ích hoặc có ích cho người dùng.
- Không dùng 1.800 dòng làm 1.800 quan sát độc lập: chỉ 3 seed ghép cặp. CI là mô tả với n=3; CI [0,0] không bảo đảm kết quả ngoài mẫu.

| Chỉ số | B − A | CI t 95% mô tả |
|---|---|---|
| completeness | 0.0000 | [0.0000; 0.0000] |
| runtime_seconds | 7.0843 | [6.1734; 7.9952] |
| cpu_seconds | 6.7344 | [5.7052; 7.7635] |
| peak_python_mib | 1.5423 | [-1.6802; 4.7649] |

Tất cả run chính chạy B trước A; không loại trừ hiệu ứng thứ tự/cache. B thực hiện thêm lookup, nên runtime khác nhau không phải phép so sánh cùng một công việc.

## Phản hồi: phân tích thành phần

| Bản | Điều kiện | Số báo cáo | Thấy phản hồi meaningful công khai |
|---|---|---|---|
| A | acknowledgement_only | 36 | 0 |
| A | internal_only | 27 | 0 |
| A | meaningful_public | 27 | 0 |
| B | acknowledgement_only | 36 | 0 |
| B | internal_only | 27 | 0 |
| B | meaningful_public | 27 | 27 |

B: acknowledgement/internal chưa có meaningful public là censored trong kịch bản, không gán thời gian 0. Các delay 1.800/7.200/86.400 giây trong paper-alignment là giả định, không phải thời gian đo thực. Đây là kiểm thành phần feedback, chưa cô lập tác động của hướng dẫn lên trust/completeness.

## Kiểm tải HTTP đã lưu

| Mốc | Bản | Worker | Lượt | Không nhận | p95 tác vụ (ms) |
|---|---|---|---|---|---|
| before_fix | A | 1 | 90 | 0 | 64.08 |
| before_fix | A | 5 | 90 | 22 | 195.57 |
| before_fix | A | 10 | 90 | 14 | 365.88 |
| before_fix | B | 1 | 90 | 0 | 96.45 |
| before_fix | B | 5 | 90 | 36 | 318.28 |
| before_fix | B | 10 | 90 | 15 | 861.60 |
| after_fix | A | 1 | 90 | 0 | 63.31 |
| after_fix | A | 5 | 90 | 0 | 205.75 |
| after_fix | A | 10 | 90 | 0 | 552.20 |
| after_fix | B | 1 | 90 | 0 | 95.05 |
| after_fix | B | 5 | 90 | 0 | 304.15 |
| after_fix | B | 10 | 90 | 0 | 818.89 |

Bằng chứng trước/sau sửa giữ cả run lỗi, không chỉ chọn kết quả tốt. Đây là loopback HTTP ngắn với SQLite/runserver; chế độ capacity tăng ngưỡng rate-limit. Không suy ra SLA/khả năng phục vụ Internet. Xem docs/qa_results.md và raw/log gốc để truy nguyên SQLite lock.

## Chi phí triển khai và giới hạn

- Runtime/CPU/peak allocation là số đo thực trong run cũ; CPU bao gồm runner và tác vụ kiểm thử. Peak allocation từ Python không phải tổng RAM, không cộng peak giữa các run.
- Môi trường của run: Windows, Python 3.11.9, Django 5.2.18, SQLite; thông số máy trong config.environment của từng raw JSON. Không có training/GPU trong pipeline này.
- Chi phí chưa đo: tiền cloud, công vận hành, công analyst, backup/retention, điện năng và tổng RSS. Không ghi bằng 0. Công analyst có thể là chi phí chính khi triển khai thật.
- Chưa có người thật: không kết luận tăng trust, dễ dùng hơn, giảm sự cố hoặc học hỏi tổ chức.
- Chỉ kiểm taxonomy có cấu trúc/nhãn tự soạn. App không tự phân loại nội dung tự do; chưa có gold labels độc lập.
- Bảo mật token/phân quyền là cơ chế kỹ thuật, chưa bảo đảm ẩn danh tuyệt đối trước log hạ tầng hoặc nội dung người dùng tự tiết lộ.
- Tài liệu: corpus truy cập có chọn lọc, thiếu nguồn/phụ lục; mã hóa bởi AI đã biết chủ đề/nhãn nên có thiên lệch xác nhận. Ô uncertain/NF không được coi là bằng chứng tác giả sai.

## Tái tính và tệp bàn giao

Chạy từ gốc dự án: `.venv\Scripts\python.exe scripts/audit_coursework_evidence.py`.
CSV, audit.json và manifest SHA256 ở `experiments/coursework_audit/`. Script chỉ đọc bằng chứng và ghi kết quả phân tích, không truy cập DB demo.
Phạm vi/claim hiện hành: [scope_and_claims.md](scope_and_claims.md). Người dùng tự biên soạn báo cáo, slide và demo từ các bằng chứng này.

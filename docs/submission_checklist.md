# Checklist bàn giao DT151

## Chốt phạm vi môn học — 19/10/2026

- [x] Đối chiếu yêu cầu tái lập có chọn lọc; không đặt việc thu đủ 37 toàn văn thành điều kiện hoàn thành môn học.
- [x] Hiện có 13 toàn văn, còn 24 chưa tải; các con số 12/25 ở mốc lịch sử bên dưới đã cũ.
- [x] Có phiếu AI_01 v2: 24 supported/158 uncertain, là sửa sau phản hồi, không phải lượt mù mới.
- [x] Có phân tích thành phần feedback và giới hạn so sánh A/B trong submission_scope_20261019.md.
- [x] Chạy lại pytest ngày 19/10: 64 tests đạt; artifact docs/test-results.xml.
- [ ] Usability với người thật và trust score: chưa có người tham gia; không thay bằng dữ liệu AI hoặc QA.
- [ ] Xác nhận giảng viên chấp nhận giới hạn chưa có người tham gia; không tự coi tiêu chí này đã đạt.

Các mục dưới đây ghi lịch sử kiểm chứng trước mốc chốt, không phải kết quả mới chạy toàn bộ.

## Đối chiếu corpus gốc — 2026-10-18

- [x] Đọc PDF 17 trang, ghi lại số liệu PRISMA và phạm vi kết quả gốc.
- [x] Kiểm tra danh mục 37 tài liệu; tải được 12 toàn văn qua nguồn công khai, có URL và SHA256.
- [x] Bản 1 trích xuất 105 cặp trên 11 tài liệu; bản 2 đã rà cả 105 đoạn dẫn chứng và hai cặp còn thiếu. Giữ 95 cặp, chuyển 10 sang cần thêm bằng chứng; giữ snapshot bản 1.
- [x] Bản 2 đối chiếu Table A2: 60 cặp chung, 35 cặp bổ sung, 3 cặp công bố trên cùng tập chưa tìm lại. Không gọi các tỷ lệ này là accuracy.
- [x] Báo cáo riêng [Markdown](original_corpus_results.md)/[Word](original_corpus_results.docx), biểu đồ và [bảng tra bằng chứng](literature/original_corpus_browser.html).
- [x] Kiểm tra 12 hash toàn văn, 127 đoạn/khối nguồn, 95 liên kết, 107 quyết định rà soát và 518 ô. Đây là kiểm tra nguồn/số học, không xác nhận diễn giải khoa học.
- [ ] Hoàn tất truy cập 25 tài liệu còn thiếu, mã hóa sách đã tải và đọc/mã hóa đầy đủ các tài liệu đã trích xuất có mục tiêu.
- [x] Tự rà lại 44 cặp bổ sung và 2 cặp chưa tìm lại của bản 1; xem [nhật ký 107 quyết định](original_coding_audit.md).
- [ ] Đánh giá độc lập của con người đối với nhãn bản 2; hoàn tất đọc và mã hóa toàn bộ 11 tài liệu, gồm bảng/phụ lục.

Các con số ở mục này thuộc **corpus gốc**, tách biệt với lượt tìm kiếm 421 bản ghi Europe PMC bên dưới.

## Đã kiểm chứng

- [x] Đọc toàn bộ file Word, không sửa/xóa bản gốc.
- [x] Đọc paper HTML xuất bản, phân biệt review với AI, ghi DOI và phạm vi xác minh.
- [x] Django settings, URL, ASGI/WSGI; `check` không có lỗi.
- [x] Migrations schema + bảy nhóm taxonomy chạy thành công; không còn model change chưa migration.
- [x] Trang chủ, form A/B, lookup, about, survey, dashboard, list/detail, experiments trả response đúng.
- [x] Gửi không cần account; baseline không có feedback lookup; B có mã một lần, hash trong DB.
- [x] Admin authentication/authorization, lọc, phân loại, ưu tiên, feedback và lịch sử.
- [x] Workflow sáu bước; negative transition rollback.
- [x] Token 256 bit, CSRF, escape HTML, giới hạn input, lookup rate limit, public/internal isolation.
- [x] 3 CSV, mỗi CSV 300 synthetic events; generator, schema, manifest và checksum.
- [x] 3 run mỗi variant, 6 raw CSV/JSON, timestamps, config, logs, CPU và Python peak allocation.
- [x] Kết quả chính: 1.800 attempt, 1.440 nhận, 360 validation rejection đúng protocol, 0 system errors.
- [x] Input completeness A/B 0.96; accepted 1.0; không giả tạo hiệu ứng hướng dẫn.
- [x] Feedback meaningful tách acknowledgement; A N/A; missing/censored không thay bằng 0.
- [x] Statistics theo seed, không coi dòng synthetic là người dùng độc lập.
- [x] 6 PNG, summary CSV/JSON, event-level metrics, không có chart trust giả.
- [x] Pytest và HTTP E2E thực tế; bằng chứng ở XML/JSON.
- [x] Chạy lại đầy đủ DB mới và đối chiếu 1.800 dòng chức năng; kết quả khớp.
- [x] README tiếng Việt, threat model, architecture, paper analysis, reproduction matrix, references.
- [x] Báo cáo Markdown + DOCX có số liệu và hình thật, hiện 29 phần/12 hình sau bổ sung đối chiếu corpus gốc; chưa xác minh số trang render.
- [x] Dàn ý 12 slide, demo 6 phút, scripts setup và chạy lại.
- [x] Không tạo tài khoản admin mặc định trong DB demo; secret local ngẫu nhiên, .env được ignore.
- [x] Không dùng dữ liệu cá nhân thật trong synthetic hoặc survey; survey giả chỉ ở test DB.

## Chưa hoàn thành / cần nghiên cứu hoặc công cụ khác

- [x] Dựng lại Table A2: 37 dòng, 14 chủ đề, 209 liên kết; kiểm tổng cột với nguồn.
- [x] Tìm kiếm Europe PMC có raw JSON và checksum: 421 record; xem [kết quả tổng quan](literature_reproduction_results.md).
- [x] Tích hợp kết quả mô phỏng paper và tổng quan điều chỉnh vào báo cáo Word/Markdown.
- [x] Sàng lọc sơ bộ 421 record: một AI, 384 loại và 37 ứng viên, có lý do theo record.
- [x] Kiểm tra có mục tiêu 12 toàn văn công khai; 41 dòng mã hóa có XPath/checksum; [kết quả](literature_screening_results.md).
- [x] Sơ đồ luồng và [bảng tra cứu ngoại tuyến](literature/review_browser.html).
- [ ] 25 toàn văn chưa đánh giá được; hoàn tất đọc toàn văn, kiểm tra nhãn và mã hóa độc lập bởi con người.

- [ ] Khảo sát người dùng thật và kiểm H1/H2/H3/H4 về hành vi. Trust Score = Not Available.
- [ ] Tái lập độc lập literature search, screening và thematic coding của paper.
- [ ] Gold labels từ chuyên gia, chấm nội dung/feedback hữu ích và inter-rater agreement.
- [x] Edge browser QA, clipboard, end-to-end, screenshot desktop và mobile viewport; xem docs/qa_results.md.
- [ ] Responsive trên điện thoại vật lý và các browser khác ngoài Edge.
- [ ] Render Word/PDF để xác minh số trang thực tế; số phần không đồng nghĩa số trang đã đo.
- [x] Load HTTP 1/5/10 worker, A/B và 3 seed; đã sửa SQLite lock, giữ bằng chứng trước/sau.
- [ ] Stress test kéo dài, external pentest, backup/retention và production deployment.
- [ ] Chính sách tổ chức bảo đảm impunity/independence và nghiên cứu organizational learning.
- [ ] P2: Docker, VCDB importer, PDF export. Không cần cho demo P0/P1.

MVP có thể demo và tái chạy kỹ thuật. Không đánh dấu hoàn tất nghiên cứu người dùng hoặc tái lập toàn bộ paper.

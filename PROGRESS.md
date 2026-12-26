# DT151 — Tiến độ có kiểm chứng

## Kiểm chứng ngoài, học hỏi từ sự cố và slide cuối kỳ — 15/12/2026

Xác minh: 155/155 tests toàn project (`docs/test-results-20261215.xml`), gồm 27 test mới.

- Kiểm chứng ngoài trên VCDB (vz-risk, commit `2c5d47e`, 11.158 sự cố, CC BY-SA 4.0; `data/external/vcdb/`). Script `experiments/external_vcdb/run.py`, kết quả `experiments/external_vcdb_results/vcdb_20261215/`. Nhãn VCDB chỉ dùng để chấm. M0: 1.939 near-miss, 1.936 trên sự cố Confirmed/Suspected, 1.918 dựa trên `Potentially`, độ phủ 89,5%. M1: 21 near-miss, 0 dựa trên `Potentially`, độ phủ 72,3%. Cả hai đúng 3/8 nhãn Near miss. Biến thể coi `Potentially` là chưa biết làm M0 = M1, nên lợi ích chỉ đến từ xử lý căn cứ chưa xác minh. M2 không áp dụng vì mỗi sự cố chỉ có một nguồn.
- Vòng học hỏi: model `CorrectiveAction` (migration 0003): nhóm nguyên nhân, nguyên nhân gốc, biện pháp, vai trò phụ trách, hạn, trạng thái lần lượt, bài học đã kiểm tra thông tin nhạy cảm. Trang `/dashboard/lessons/` có kho bài học và bảng tái diễn theo nhóm. Nguyên nhân/biện pháp không lộ qua mã tra cứu (test xuyên suốt `reports/tests/test_learning_loop.py`).
- Test cho trang demo web `/demo/` (`tests/test_manual_demo_web.py`), trước đây chưa có.
- `docs/references.md`: thêm 4 nghiên cứu liên quan (đối chiếu Crossref) và VCDB.
- Slide cuối kỳ theo 8 mục của mẫu: `docs/presentation_final_20261215.pptx`; hình trong `docs/presentation_assets/`. Bìa còn để trống họ tên/MSSV.

## Quy trình căn cứ V2 — 07/12/2026

Xác minh cuối: 128/128 tests toàn project; 33/33 ca hợp đồng; 120/120 hoán vị giữ trạng thái chưa đủ thông tin khi có đối lập; 80/80 kiểm tra V2 gồm launcher Windows và Enter; 41/41 kiểm tra artifact V1. Không có kết quả người tham gia.

Theo yêu cầu người dùng, tiếp tục nâng cấp và chốt phạm vi không thử nghiệm người thật. Đã thêm `experiments/near_miss_upgrade/workflow.py`: nhiều căn cứ có nguồn/thời điểm/phạm vi, tự phát hiện giá trị đối lập cùng context, hỏi trường cần thiết tiếp theo, rút căn cứ có lý do và phát lại lịch sử. CLI `scripts/evidence_workflow.py` đọc hồ sơ, thêm sự kiện và chỉ lưu phiên bản mới. Demo 7 bước qua `DEMO_CAN_CU_V2.cmd`; hướng dẫn, lời nói và phản biện ở `docs/near_miss_upgrade/workflow/README.md`.

Đánh giá riêng 33 ca tổng hợp (3 nhánh × 11 điều kiện) và 120 thứ tự của cùng 5 căn cứ; không coi các hoán vị là mẫu nghiên cứu độc lập. Dữ liệu/kết quả/manifest nguồn ở `experiments/evidence_workflow_results/v2_20261207_final/`. Run `v2_20261207` là lần đầu trước khi bổ sung bảo vệ context và xử lý action sai kiểu, được giữ nguyên; manifest run đó không đại diện source hiện tại. Kết quả kiểm thử và xác minh launcher/replay nằm trong thư mục tài liệu V2. Chương trình chỉ so sánh dữ kiện có cấu trúc, không xác minh log, không chứng minh hiệu quả người dùng hoặc bảo đảm lịch sử chống sửa giả.

## Demo cuối kỳ — 30/11/2026

Đã thêm `scripts/demo_near_miss_upgrade.py` chạy trực tiếp baseline và guided trên sáu tình huống, hỗ trợ Enter để tiếp tục, `--auto` và `--case`. Launcher `DEMO_CUOI_KY.cmd` chạy tại thư mục project. Bảng số liệu đọc run đã lưu và kiểm checksum trước khi hiển thị. Tài liệu ở `docs/near_miss_upgrade/demo/`: hướng dẫn mở, lời trình bày 7–8 phút, bản tóm tắt 3 phút, 18 câu hỏi phản biện, transcript và input/output đã chạy. Tình huống minh họa không được thêm vào cỡ mẫu 189 ca. Test và xác minh launcher lưu cùng thư mục demo; chưa có thử nghiệm người thật.

## Cải tiến cuối kỳ — 29/11/2026

Đã bổ sung module `experiments/near_miss_upgrade/`, CLI độc lập, baseline giữ nguyên từ `paper_alignment.scenarios.classify`, protocol kỹ thuật và bốn phiên bản đối sánh. Hai lượt `upgrade_20261129_v1` và `upgrade_20261129_repeat` lưu dữ liệu, 756 dự đoán/lượt, summary, báo cáo và checksum. Mỗi lượt là 27 archetype × 7 điều kiện, không phải các quan sát độc lập. Guided giảm kết luận chưa đủ căn cứ theo hợp đồng tự soạn từ 72 xuống 0, đồng thời giảm decision coverage từ 84,1% xuống 46,0%. Không diễn giải thành accuracy độc lập hoặc hiệu quả với người thật.

Tài liệu và bộ pilot 12 tình huống: `docs/near_miss_upgrade/README.md`. Phiếu người tham gia và người chấm vẫn trống. Đã phát hiện/sửa lỗi Unicode khi CLI xuất tiếng Việt qua pipe Windows và thêm regression test. Kết quả test toàn project và riêng module nằm tại `docs/near_miss_upgrade/*test-results.xml`; kiểm tra hash/tái lập ở `verification.json`. Đây là phần mở rộng mới, không sửa các kết quả nghiên cứu lịch sử bên dưới.

## Bổ sung toàn văn và phiếu kiểm định — 18/10/2026, lượt tiếp theo

Đã tải bib81 từ BMJ, xác minh tiêu đề/tác giả/DOI và đọc 5 trang, gồm bảng 1. Tổng toàn văn tăng từ 12 lên 13; còn 24. Chưa nhập nhãn bài mới vào tập 95 liên kết đã rà soát. Có hai template chấm riêng, mỗi template 182 ô; công cụ đối chiếu báo 0 cặp đã chấm, agreement/kappa để trống. Bảy kiểm thử liên quan (dashboard và so sánh phiếu) đạt. Kiểm tra corpus đạt với 13 hash toàn văn, 127 block bằng chứng/audit và 518 ô ma trận. Xem `docs/fulltext_progress_20261018.md` và `literature/original_corpus/independent_review/README.md`. Các mốc bên dưới giữ để theo dõi lịch sử.

## Bản mã hóa 2 — 2026-10-18

Đọc lại đoạn dẫn chứng của 105 cặp bản 1 và kiểm tra hai cặp chưa tìm lại: 107 quyết định có hash nguồn. Giữ 95, chuyển 10 sang cần thêm bằng chứng; gồm một cặp từng khớp tác giả. Đổi dẫn chứng cho bib84/Speed and adaptivity từ câu hỏi thời gian sang đoạn về định nghĩa sự cố thay đổi. Đối chiếu: 60 cặp chung, 35 bổ sung, 3 cặp công bố trên cùng tập chưa tìm lại. Bản 1 giữ nguyên trong `literature/original_corpus/versions/v1/`. Đây vẫn là cùng AI tự rà soát, chưa phải đọc/mã hóa toàn diện hoặc thẩm định độc lập. Ba tuyến truy cập bổ sung cho bib81/bib147/bib117 không cung cấp thêm toàn văn; không tăng giả số lượng nguồn.

## Cập nhật 2026-10-18: quay về corpus của bài gốc

Theo yêu cầu tái hiện kết quả gần bài báo, bổ sung pipeline `scripts/*original*` và `literature/original_corpus/`. Tải 12/37 toàn văn, trích xuất có mục tiêu trên 11 tài liệu: 105 liên kết có vị trí và checksum nguồn, 14 chủ đề đã biết, 11 ghi chú giới hạn. So với Table A2 trên cùng tập: 61 cặp chung, 44 bổ sung, 2 chưa tìm lại. Không phải mã hóa quy nạp/mù; chưa có nhãn âm cho các ô còn lại. 25 toàn văn thiếu và sách 1.000 trang chưa mã hóa vẫn được ghi rõ.

Báo cáo: `docs/original_corpus_results.md` và `.docx`; bảng tra ngoại tuyến và biểu đồ trong `docs/literature/original_corpus_*`. Các kết quả kỹ thuật cũ bên dưới được giữ như lịch sử, không dùng thay kết quả nghiên cứu mới.

Nguồn yêu cầu: `../DT151_Master_Prompt_Codex.docx`. Bắt đầu 2026-10-11 (Asia/Ho_Chi_Minh).
Máy có Python 3.11.9; sử dụng Django 5.2 tương thích thay vì cài Python 3.12.

| Phase | Status | Files | Tests | Notes |
|---|---|---|---|---|
| 1 Inspect workspace/paper | Done | Word gốc; nguồn OUP | Đọc toàn bộ XML Word; đọc Methodology, Tables 1/2, limitations OUP | DOI redirect lỗi nhưng URL bài đọc được; CC BY 4.0 |
| 2 Initialize Django | Done | config/, requirements*.txt, .env.example | Django check: 0 issues | Python 3.11.9; Django 5.2.18, local-only |
| 3 Models/migrations | Done | models.py, migrations/ | migrate OK | 8 model yêu cầu + RateLimitBucket |
| 4 Baseline | Done | forms.py, views.py, templates/ | submit/validation/A-no-lookup tests pass | Chung validator và bảo mật |
| 5 Variant | Done | services.py, reports/ | token, lookup, CSRF, XSS tests pass | Token 256 bit, hash SHA-256 |
| 6 Taxonomy/feedback | Done | taxonomy.py, migrations/0002 | workflow/integration tests pass | Taxonomy vận hành riêng; feedback public/internal |
| 7 Admin dashboard | Done | dashboard/, admin.py | auth/view-only/page tests pass | Không có tài khoản mặc định |
| 8 Synthetic events/manifests | Done | data/synthetic/, manifests/ | 3 × 300 rows; checksum/duplicate/schema tests pass | Không PII, dữ liệu tự soạn |
| 9 Experiment pipeline | Done | experiments/, scripts/ | Sáu lượt chính + sáu lượt tái lập | DB riêng; CSRF bật; raw CSV/JSON |
| 10 Tests/fixes | Done | reports/tests/, tests/, docs/test-results.xml | 43 passed, 0 failed | Bổ sung Origin đúng/lạ/null; xem đợt QA mở rộng bên dưới |
| 11 Run experiments | Done | raw_results/, processed_results/ | 1.800 attempt; 1.440 nhận; 360 từ chối đúng; 0 lỗi hệ thống | Không chọn run đẹp; giữ cả sáu lượt |
| 12 Charts/docs | Done with stated limits | 6 PNG A/B + 2 PNG tải, docs/report.md, report.docx, docs/qa_results.md | DOCX sinh thành công, 25 phần, 8 ảnh; chưa render để đếm trang | Trust thật N/A; không chart trust giả |
| 13 Reproducibility verification | Done for local scope | runtime-verification.json, reproducibility-verification.json, docs/qa/ | HTTP E2E 13 response; browser 14 checks; 1.800 dòng chức năng khớp; checksum OK; 13 quality-gate stage đạt | Edge desktop/mobile viewport; 540 lượt tải không lỗi; chưa production |
| 14 Submission checklist | Done with research gaps | docs/submission_checklist.md, README.md | Đối chiếu chức năng và bằng chứng | Các mục chưa có người thật/tái lập literature/P2 được giữ mở |

Không có khảo sát người dùng thật. Trust score: Not Available. Không gán kết quả mô phỏng cho con người.

## Nhật ký sửa lỗi

- Lần kiểm thử đầu: 26 pass, 1 fail. Lookup sai mã dùng form unbound trước add_error gây AttributeError. Đã sửa form lỗi; chạy lại 27 pass.
- Matplotlib không ghi được cache ngoài workspace. Đã chuyển MPLCONFIGDIR vào experiments/scratch cho các lần chạy tiếp theo.
- Rà soát cuối: ép feedback A về internal trong service để nhãn dữ liệu nhất quán; thêm regression test. Bộ cuối: 40 pass.

## Kết quả và cách tiếp tục

- MVP local đã kiểm chứng, source/data/experiment/report sẵn sàng bàn giao. Không có server demo nào bị để chạy nền sau verification.
- Dataset checksum và mọi artifact chính được kiểm bằng scripts/verify_environment.py; môi trường lưu docs/environment.json.
- Completeness đầu vào A/B đều 0.96; accepted đều 1.0. Không dùng số này để khẳng định hoặc bác bỏ lợi ích hướng dẫn với người thật.
- B có phản hồi scripted public cho 100% báo cáo nhận; thời gian chỉ phản ánh phần mềm. A: Not applicable.
- Muốn demo: xem README, tự tạo admin và chạy runserver local. Không có mật khẩu mặc định.
- Muốn mở rộng nghiên cứu: bắt đầu docs/research_questions.md và checklist; không cần tạo lại MVP.

## Đợt QA mở rộng theo yêu cầu người dùng

- Đã thêm `scripts/verify_browser.py`, `run_load_test.py`, `run_quality_gate.py`, `summarize_qa.py` và `requirements-qa.txt`. Dùng DB scratch, giữ nguyên DB demo.
- Browser thật phát hiện form POST bị CSRF 403 vì Edge gửi Origin:null với no-referrer trên HTTP local. Đã chuyển referrer policy sang same-origin; không tắt CSRF hoặc tin cậy null. Ba regression test đảm bảo ranh giới origin.
- Tải ban đầu 540 lượt ở 1/5/10 worker, 3 seed, A/B: 87 lỗi; lượt chẩn đoán 92 lỗi. Exception log rút gọn xác nhận SQLite database is locked. Raw trước sửa được giữ.
- Đã đổi SQLite transaction_mode sang IMMEDIATE. Sau sửa 540 lượt: 0 lỗi; số report khớp số nhận. Bộ gate chạy lại tải: thêm 540 lượt, 0 lỗi.
- Edge browser QA: 14 checks đạt, 0 lỗi browser; đã kiểm clipboard, gửi A/B, admin/feedback, survey chưa xác minh và 6 biểu đồ. Có screenshot desktop/mobile viewport; đã xem bố cục home/form. Chưa kiểm thiết bị vật lý/các browser khác.
- Bộ gate 13 stage đã thực thi thành công toàn bộ A/B và tái lập: 1.800 dòng chức năng khớp, 0 lỗi hệ thống. Kết quả từng stage (exit code 0) lưu `docs/qa/runs/20261011T155753/`. Gate bắt đầu 22:57:53 giờ Việt Nam ngày 2026-10-11; artifact ghi timestamp UTC.
- Đã xuất `docs/qa_results.md`, hai PNG tải, `docs/qa/quality-gate.json`, manifest/checksum QA, cập nhật Word thành 25 phần và 8 hình. Bản Word chưa render để xác nhận số trang thực tế.
- Trust score vẫn Not Available. Survey QA không được đưa vào nghiên cứu người thật.

## Tổng quan tài liệu — cập nhật 12/10/2026

- Đã dựng Table A2: 37 dòng, 14 cột chủ đề, 209 liên kết; tổng cột và bốn bản hiển thị khớp. Hai dòng là sách, nên không tự coi đây là 37 review mô tả trong phương pháp.
- Tìm kiếm Europe PMC thay thế: 421 record, raw truy vấn và checksum được lưu. Bộ lọc review có nhiễu nghiên cứu sơ cấp. Chưa thực thi bốn database của bài gốc.
- Đã đọc 421 tiêu đề, đọc thêm 134 abstract; quyết định sơ bộ một AI: 384 loại, 37 ứng viên. Cặp title 93/109 còn cần kiểm tra phiên bản; cả hai đã loại theo phạm vi.
- Đã tải và kiểm tra có mục tiêu 12 XML; 41 dòng dẫn chứng cho đối chiếu deductive. Không tuyên bố đọc/mã hóa đầy đủ mọi đoạn hoặc agreement giữa hai người.
- Đã thử các đường dẫn metadata cho 25 ứng viên còn lại; ghi lỗi/challenge/abstract/redirect, không tính HTTP 200 là toàn văn.
- Kiểm tra bảo toàn số lượng và đối chiếu từng đoạn mã hóa với XML đạt. Bảng tra cứu offline có 462 dòng (421 record + 41 dẫn chứng), 5 kiểm tra Edge đạt và đã xem screenshot.
- Báo cáo Word/Markdown hiện có 28 phần, 11 hình; gói nộp loại cache toàn văn/abstract bên thứ ba, giữ metadata, URL, hash, diễn giải và script.
- Còn: truy cập/đánh giá toàn văn chưa có, kiểm tra nhãn bằng con người, systematic snowballing, thẩm định chất lượng và giải quyết thành phần corpus gốc. Không quy đổi thành phần trăm hoàn thành nghiên cứu.

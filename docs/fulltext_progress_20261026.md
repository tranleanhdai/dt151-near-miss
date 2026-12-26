# Tiến độ toàn văn ngày 26/10/2026

## Mới nhất: đã quyết định đủ 84 ô

Lượt v3 đã rà đủ 14 chủ đề trên sáu nguồn theo phạm vi PDF đang có: **67 có bằng chứng, 8 chưa chắc, 9 không tìm thấy trong phạm vi đọc; 0 chưa đánh giá**. Đối chiếu cho thấy 31 liên kết có bằng chứng trùng tác giả, 36 bổ sung. Không xem đây là accuracy hoặc tái lập độc lập. Đã kiểm tra 1.697 khối văn bản với PDF gốc, checksum nguồn và tính đủ/duy nhất của 84 quyết định. Bảng/hình quan trọng đã được kiểm tra trực quan. Phụ lục online bib113/bib118 và hình của bản thảo bib130 chưa có, nên kết luận giới hạn trong bản đã đọc.

Xem [kết quả mới nhất](incoming_review_results.md), `literature/original_corpus/supplement_20261026_v3/decisions.csv` và biểu đồ ma trận 84 ô. Bộ chính v2 (95 liên kết) không đổi. Các con số 52 ô chưa đánh giá bên dưới là lịch sử v2, không phải trạng thái mới nhất.

## Cập nhật mã hóa bổ sung

Đã mở rộng lượt đọc có mục tiêu sang bib130, bib118 và phần Billings của bib169, đồng thời kiểm tra lại dẫn chứng của bản bổ sung đầu. Bộ `supplement_20261026_v2` hiện có 32 liên kết trên sáu tài liệu: 18 trùng tác giả, 14 bổ sung; 52/84 ô vẫn chưa đánh giá. Từng đoạn/spans đã kiểm tra với PDF gốc. Đây là cùng AI tự rà soát, chưa phải mã hóa toàn văn hoàn chỉnh hoặc kiểm định độc lập. Bộ v2 chính vẫn giữ 95 liên kết. Xem [kết quả mới và biểu đồ](incoming_review_results.md). Các mục công việc phía dưới phản ánh nhật ký trước lượt mở rộng này.

## Cập nhật sau khi nhận bib130

Đã nhập bản thảo được chấp nhận của Hamed và Konstantinidis, *Barriers to Incident Reporting among Nurses: A Qualitative Systematic Review*, 43 trang PDF. Người dùng tải từ kho Nottingham sau khi công cụ tự động bị 403. Đã kiểm tra tiêu đề/tác giả, lưu nguồn, checksum và các khối văn bản theo trang; chưa mã hóa chủ đề. Tổng mới nhất: **19/37 toàn văn, còn thiếu 18**. Kiểm tra 19 checksum nguồn và bộ đối chiếu v2 đạt. Các con số 18/19 ở nhật ký bên dưới là thời điểm trước khi nhận file này.

Với bib108, người dùng xác nhận trang BMJ yêu cầu mua hoặc đăng nhập có quyền truy cập; chưa có toàn văn, không còn mô tả là chỉ bị chặn tải tự động.

## Kết quả

- Đã nhập ba PDF người dùng cung cấp: bib147 (20 trang), bib174 (7 trang), bib113 (12 trang). Đối chiếu tiêu đề/tác giả/DOI và lưu SHA256, văn bản theo trang/khối. Chưa biết URL tải và điều khoản cấp phép của ba bản này; không suy đoán nguồn.
- Đã tải thêm bib118 (13 trang), đúng tác giả Lopez-Gonzalez, Herdeiro và Figueiras, Drug Safety 2009;32(1):19–31. Nguồn: https://www.rima.org/web/medline_pdf/DeterminantsofUnderReporting.pdf
- Đã tải báo cáo chứa bib169: https://how.complexsystems.fail/citations/TaleOfTwoStories.pdf (87 trang). Đúng phần của Charles Billings bắt đầu ở trang PDF 64. Đơn vị mã hóa sau này là phần này, không phải toàn bộ báo cáo chủ.
- Hiện có **18/37 nguồn toàn văn**, còn **19** chưa lấy được. Có file không đồng nghĩa đã đọc/mã hóa xong.

## Mã hóa bổ sung có mục tiêu

`literature/original_corpus/supplement_20261026/evidence.csv` lưu 13 liên kết sơ bộ trên ba bài người dùng gửi, với trang, locator, diễn giải và hai checksum.

Đối chiếu sau mã hóa: 8 liên kết trùng Table A2, 5 liên kết bổ sung. 29/42 ô của ba tài liệu chưa được đánh giá trong lượt này; không coi chúng là nhãn âm. Chưa đánh giá đầy đủ toàn văn theo cả 14 chủ đề. Đây là cùng AI, đã biết codebook và paper, không phải đánh giá độc lập hoặc mù.

Phần bổ sung chưa nhập vào bộ v2 đã rà soát (95 liên kết trên 11 nguồn); biểu đồ chính tiếp tục biểu diễn bộ v2. Không cộng hai bộ rồi báo tỷ lệ tái lập hoàn chỉnh. Bib118 và bib169 chưa mã hóa.

## Truy cập còn vướng

Đã tìm theo tên/DOI các nguồn còn thiếu. Một số kết quả chỉ là abstract, tài liệu trích dẫn hoặc bản khác năm nên không nhập thay thế. Nhật ký tải thực tế nằm tại `literature/incoming/retrieval_attempts_20261026.json`.

- bib130: kho Nottingham có mục bản thảo được chấp nhận; tải PDF tự động trả 403.
- bib108: đường PDF BMJ trả 403.
- bib171: URL PDF Nature trả nội dung không phải PDF; không nhập.
- Các nguồn khác vẫn là chưa lấy được, không kết luận rằng không có toàn văn. Việc tìm web này là tìm bản toàn văn của corpus đã chọn, không phải tái lập tìm kiếm/sàng lọc độc lập.

## Tái chạy và kiểm tra

```powershell
.venv\Scripts\python.exe scripts/import_incoming_fulltexts.py
.venv\Scripts\python.exe scripts/code_incoming_supplement.py
.venv\Scripts\python.exe scripts/summarize_original_corpus.py
.venv\Scripts\python.exe scripts/verify_original_corpus.py
```

Kiểm tra bộ chính đã đạt: 18 checksum nguồn, 95 liên kết, 518 ô và 107 hàng nhật ký rà soát. Kiểm tra kỹ thuật không xác nhận diễn giải khoa học. Bộ báo cáo nộp PDF/PPTX và ZIP trước đây chưa được dựng lại trong lượt này; dùng tài liệu tiến độ này cho số liệu mới.

## Công việc còn lại

1. Đọc đầy đủ ba PDF mới, hoàn tất các ô theo codebook và rà lại 13 liên kết sơ bộ.
2. Mã hóa bib118 và đúng phần bib169, cùng các toàn văn cũ còn chưa mã hóa.
3. Tiếp tục thu hồi 19 nguồn; ghi rõ nguồn chưa truy cập được và sai lệch do khả năng truy cập.
4. Rà soát phần bổ sung trước khi hợp nhất bộ v2 và dựng lại biểu đồ, báo cáo nộp, slide.

# Kết quả tái lập tổng quan tài liệu — phiên bản điều chỉnh

Trạng thái: đã dựng lại bảng công bố và thực hiện tìm kiếm công khai; **chưa hoàn tất sàng lọc toàn văn và mã hóa độc lập**. Không dùng dữ liệu mô phỏng cho phần này.

## Bằng chứng đã thực hiện

- Trích Table A2 từ bản HTML của nhà xuất bản: 37 dòng, 14 chủ đề, 209 liên kết. Bốn bản hiển thị của bảng có dữ liệu giống nhau; tổng của cả 14 cột khớp hàng Total.
- Bảng có hai sách (bib23 và bib36). Vì vậy 37 dòng của Table A2 **không được tự động đồng nhất** với mô tả 33 review y tế + 4 hàng không trong phần phương pháp. Chưa giải quyết được sự khác biệt thành phần corpus này.
- Europe PMC trả về 421 record; tải đủ 421; sau khử trùng DOI, hoặc title/year khi thiếu DOI: 421 record, 0 trùng.
- 7/37 dòng Table A2 khớp DOI hoặc tiêu đề chuẩn hóa với lượt tìm kiếm. Đây là độ giao nhau của hai danh sách, không phải recall của systematic review.
- Đã sàng lọc sơ bộ 421 record bằng một AI: 384 loại, 37 ứng viên; kiểm tra có mục tiêu 12 toàn văn, 25 chưa đánh giá được. Xem docs/literature_screening_results.md.

## Sai khác phương pháp

Europe PMC thay thế bốn nguồn WoS/Scopus/IEEE/ACM; chỉ tìm title/abstract, không tái lập trường keywords. Filter English và review, không giới hạn năm. Phạm vi thiên về y sinh, không đại diện đầy đủ hàng không. Lượt tìm kiếm mới có thể thu bài sau 2023. Chưa chạy snowballing Google Scholar. Đã có trích dẫn chứng có mục tiêu từ các toàn văn truy cập được; chưa đánh giá đầy đủ corpus hoặc mã hóa độc lập bởi con người.

Ma trận dưới đây là **mã do tác giả bài gốc công bố**, không phải kết quả thematic analysis mới của dự án. Tên cột Case-focused được giữ nguyên Table A2, dù Table 2 dùng Case-based learning.

| Chủ đề Table A2 | Số dòng được gán |
|---|---:|
| Case-focused | 19 |
| Feedback | 18 |
| Impunity | 28 |
| Integration | 12 |
| Management support | 18 |
| Shared ownership and accountability | 9 |
| Standardization | 19 |
| Competence | 27 |
| Confidentiality | 13 |
| Ease of use | 15 |
| Independence | 6 |
| Speed and adaptivity | 8 |
| System orientation | 9 |
| Voluntariness | 8 |

## Kiểm tra và chạy lại

```powershell
.venv\Scripts\python.exe scripts/reconstruct_literature.py
.venv\Scripts\python.exe scripts/search_literature.py
.venv\Scripts\python.exe scripts/summarize_literature.py
```

Lệnh search tạo thư mục thời gian mới, không ghi đè dữ liệu thô. Lệnh summarize kiểm checksum nguồn và từng trang API. Dữ liệu nằm ở `literature/published_corpus.csv`, `published_theme_matrix.csv`, `published_theme_evidence.csv`, `search_overlap.csv`; lượt tìm kiếm hiện tại: `literature/searches/20261012T035515864421Z`. Abstract gốc được giữ trong raw JSON để sàng lọc, không đưa toàn bộ vào báo cáo.

Nguồn bài gốc: https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596 (CC BY 4.0; Table A2 và References). API: https://europepmc.org/RestfulWebService. Truy vấn, thời điểm UTC, URL, số lượng và SHA256 nằm trong manifest của từng lượt.

## Công việc nghiên cứu còn lại

1. Kiểm tra độc lập các quyết định sơ bộ đã lưu cho từng record, đặc biệt các bài loại chỉ từ tiêu đề.
2. Hoàn tất tiếp cận và đánh giá các toàn văn còn thiếu; không coi thiếu truy cập là không đạt tiêu chuẩn.
3. Đối chiếu corpus bài gốc, làm snowballing, giải quyết khác biệt giữa Table A2 và mô tả phương pháp.
4. Mở rộng và kiểm tra độc lập mã hóa có dẫn chứng đã có. Dùng 14 mã có sẵn là deductive adaptation; không phải tái lập inductive coding.

Chưa có căn cứ công bố tái lập toàn bộ paper hoặc phần trăm hoàn thành nghiên cứu.

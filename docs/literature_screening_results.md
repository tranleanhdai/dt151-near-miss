# Sàng lọc và trích dẫn chứng từ tài liệu thật

Ngày cập nhật: 12/10/2026. Đã thực hiện một lượt sàng lọc do **một AI đánh giá**, chưa có kiểm tra độc lập của con người. Không có nhãn do người dùng khảo sát hoặc chuyên gia cung cấp.

## Kết quả quan sát

| Bước | Số lượng |
|---|---:|
| Record đã đọc tiêu đề | 421 |
| Record có đọc thêm abstract | 134 |
| Loại ở bước tiêu đề/abstract | 384 |
| Giữ lại để kiểm tra toàn văn | 37 |
| Toàn văn XML tải được và kiểm tra các phần liên quan | 12 |
| Chưa có toàn văn đã xác minh để đánh giá | 25 |
| Dòng mã hóa có dẫn chứng đoạn và checksum | 41 |

![Luồng sàng lọc điều chỉnh](literature/review_flow.png)

37 bài ứng viên không phải 37 review của bài gốc. 12 bài được đưa vào **tạm thời** cho trích dẫn chứng có mục tiêu; không tuyên bố đã đọc hết mọi đoạn, bảng và phụ lục. 25 bài còn lại giữ trạng thái chờ truy cập/đánh giá, không bị loại vì không tải được.

## Lý do loại ở bước đầu

| Mã lý do | Record |
|---|---:|
| CLINICAL_OR_INCIDENT_DATA | 286 |
| SIGNAL_ANALYSIS | 13 |
| OTHER_FOCUS | 29 |
| PRIMARY_OR_REPORT_DATA | 27 |
| INCIDENT_DATA | 1 |
| SINGLE_SYSTEM | 28 |

Đây là quyết định theo từng tài liệu đã đọc, được lưu cố định theo snapshot; script không phân loại bằng keyword. Các quyết định chỉ dựa vào tiêu đề có rủi ro bỏ sót và cần con người kiểm tra lại. Filter review của database vẫn trả cả nghiên cứu sơ cấp và phân tích incident data. Có cặp tiêu đề giống nhau (index 93/109) cần kiểm tra phiên bản xuất bản; quy tắc khử trùng ban đầu chưa gộp cặp này. Cả hai đều bị loại theo phạm vi, nên không ảnh hưởng danh sách trích dẫn chứng hiện tại.

## Mã hóa có dẫn chứng

Dùng trước 14 mã từ Table 2 để đối chiếu (deductive adaptation), không phải tìm ra 14 chủ đề mới. Mỗi dòng có record ID, URL, mục, XPath, số đoạn, SHA256 của đoạn và toàn văn, diễn giải ngắn, cùng trạng thái chờ kiểm tra. Đây là lựa chọn dẫn chứng có mục tiêu, **không phải thống kê tần suất chủ đề trong toàn bộ corpus**. Không tính agreement/kappa khi chỉ có một người/AI đánh giá.

| Mã có dẫn chứng được chọn | Dòng dẫn chứng |
|---|---:|
| Case-based learning | 1 |
| Competence | 4 |
| Confidentiality | 4 |
| Ease of use | 5 |
| Feedback | 5 |
| Impunity | 5 |
| Independence | 1 |
| Integration | 4 |
| Management support | 2 |
| Shared ownership and accountability | 1 |
| Speed and adaptivity | 2 |
| Standardization | 4 |
| System-orientation | 1 |
| Voluntariness | 2 |

## Ý nghĩa với DT151

- Bảo vệ danh tính, biểu mẫu dễ dùng và phản hồi có nội dung có cơ sở để đưa vào thiết kế. Chúng chưa chứng minh người dùng DT151 tin tưởng hơn hoặc báo cáo nhiều hơn.
- Phản hồi cần nêu kết quả phân tích/hành động, không chỉ xác nhận đã nhận. Nguồn: PMC4828618, body_p_0044 và body_p_0045.
- Không lấy số báo cáo làm thước đo trực tiếp cho mức độ an toàn. Nguồn: PMC8468915, body_p_0018; PMC4828618, body_p_0029.
- Tổng quan Cochrane nêu độ chắc chắn thấp/rất thấp cho nhiều cải tiến quy trình báo cáo. Nguồn: PMC11520514, body_p_0273. Kết quả test phần mềm không thay thế nghiên cứu hiệu quả.
- Impunity và independence cần cơ chế quản trị thực tế; ứng dụng web không tự bảo đảm các điều kiện đó.

## Khả năng truy cập và giới hạn

Đã thử các đường dẫn do metadata cung cấp cho 25 record còn lại, lưu HTTP status/lỗi và URL tại `publisher_access_attempts.json`. Một số response HTTP 200 thực chất là trang challenge, chuyển hướng hoặc abstract; không tính là tải được toàn văn. Hai endpoint XML trả HTTP 500; nguồn PMC thông thường còn gặp challenge. Chưa thực hiện tìm kiếm đầy đủ trên WoS/Scopus/IEEE/ACM hoặc snowballing có hệ thống. Corpus có sai lệch về y sinh và khả năng truy cập.

Kiểm tra checksum chỉ chứng minh dẫn chứng trỏ đúng nguồn đã lưu, không xác nhận kết luận khoa học là đúng. Chưa đánh giá chất lượng bằng AMSTAR hoặc hội đồng chuyên gia; không gán điểm chất lượng tự tạo. Bài hỗn hợp review/consensus LINNEAUS được giữ với ghi chú riêng; không coi kết quả triển khai của bài đó là một thử nghiệm do DT151 thực hiện.

## Tệp và lệnh

- `literature/review/screening_decisions.csv`: 421 quyết định và lý do.
- `literature/review/fulltext_decisions.json`: quyết định tạm thời/trạng thái truy cập.
- `literature/review/deductive_evidence.csv`: 41 dòng dẫn chứng.
- `docs/literature/review_browser.html`: mở bằng trình duyệt để tìm/lọc danh sách và dẫn chứng.

```powershell
.venv\Scripts\python.exe scripts/screen_literature.py
.venv\Scripts\python.exe scripts/fetch_review_fulltexts.py
.venv\Scripts\python.exe scripts/probe_review_access.py
.venv\Scripts\python.exe scripts/code_literature.py
.venv\Scripts\python.exe scripts/verify_literature_review.py
.venv\Scripts\python.exe scripts/summarize_review.py
```

Các quyết định hiện tại gắn với snapshot ngày 12/10/2026; lượt search mới cần đánh giá mới. Không tự áp nhãn cũ lên kết quả khác. Bản lưu toàn văn và raw abstract chỉ phục vụ kiểm tra cục bộ; gói nộp giữ metadata, dẫn chứng diễn giải, manifest và script tải lại.

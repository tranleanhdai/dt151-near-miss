# Hướng dẫn chấm riêng

Đây là bộ phiếu trống, chưa có kết quả kiểm định độc lập. Hai người nhận hai bản `blank_reviewer_A.csv` và `blank_reviewer_B.csv`; đổi tên bản đã điền để lần tạo template sau không ghi đè. Chỉ gửi thư mục này và toàn văn tương ứng khi quyền chia sẻ cho phép. Không gửi bảng nhãn AI, ma trận Table A2, dashboard hoặc ghi chú đọc trước khi khóa phiếu.

`sources.csv` liệt kê nguồn, hash và đường dẫn toàn văn trên máy. `codebook.md` chứa định nghĩa dùng chung, không chứa nhãn từng tài liệu. Codebook được điều chỉnh sau đợt mã hóa trước; đây vẫn là đánh giá diễn dịch theo chủ đề đã biết, không phải tái phát hiện quy nạp độc lập. Người đã xem nhãn trước phải khai `prior_labels_seen=yes`.

Mỗi hàng là một cặp tài liệu–chủ đề. Người chấm điền:

- `reviewer_id`: mã người chấm; `reviewer_kind`: `human` hoặc `AI`.
- `decision`: `supported` (có bằng chứng), `not_found` (đã đọc toàn văn nhưng không tìm thấy), `uncertain` (chưa chắc), `unassessed` (chưa đánh giá).
- `scope`: `targeted` hoặc `full_text`. Chỉ dùng `not_found` sau khi đọc đầy đủ nội dung, bảng và phụ lục liên quan; đây không phải chứng minh chủ đề tuyệt đối vắng mặt.
- `locator`: trang/đoạn bằng chứng; `rationale`: diễn giải và lý do; không sao chép dài nguyên văn.
- `completed_at`: thời điểm ISO 8601; `prior_labels_seen`: `yes` hoặc `no`. Giữ nguyên `source_sha256`.

Không điền mặc định các ô còn trống. Mỗi người làm riêng, lưu và khóa phiếu trước khi trao đổi bất đồng. Cùng một AI kiểm tra lần nữa không trở thành hai người đánh giá độc lập.

Chạy từ thư mục dự án:

```powershell
.venv\Scripts\python.exe scripts/compare_independent_review.py path/to/completed_A.csv path/to/completed_B.csv --output path/to/comparison.json
```

Script chỉ so sánh các cặp có hai quyết định nhị phân; báo riêng số ô bị loại vì chưa đánh giá/không chắc. Kappa để trống nếu chưa có cặp hoặc phân bố suy biến. Mức đồng thuận không phải độ chính xác; script không xác nhận danh tính hay sự độc lập của người chấm. Chưa có dữ liệu thật thì không được đưa kết quả từ phiếu thử vào báo cáo nghiên cứu.

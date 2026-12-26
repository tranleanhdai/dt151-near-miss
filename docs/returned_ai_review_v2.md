# Tiếp nhận phiếu AI_01 phiên bản 2

Đã giữ nguyên file nộp tại `literature/original_corpus/independent_review/returned_AI_01_v2/submitted.csv`; bản đầu vẫn được giữ riêng.

## Kết quả kiểm tra

- Đủ 182 ô: 24 supported, 158 uncertain, không có not_found.
- 9 quyết định chuyển từ supported sang uncertain. Một quyết định bib95/Impunity giữ supported và bổ sung dẫn chứng, lý do.
- 23 nhãn supported khác giữ nguyên nội dung từ bản đầu; đổi timestamp không có nghĩa đã đọc và kiểm định lại.
- Kiểm tra 13 hash toàn văn và 45 locator có nội dung. Không có ô uncertain nào bị coi là nhãn âm.

Đã đọc lại toàn bộ đoạn CHIRP Mission Statement tại PDF bib95 trang 11, block 010–015. Đoạn mô tả CHIRP là hệ thống không trừng phạt, nên có cơ sở giữ Impunity trong phạm vi mô tả chương trình này. Đã lưu ánh xạ từ locator viết tự do của người chấm sang các block và hash đoạn; không sửa phiếu gốc.

## Giới hạn phương pháp cần ghi đúng

Đây là phiên bản sửa sau phản hồi của cùng AI_01, không phải một người chấm thứ hai hoặc một lượt chấm mù mới. Phiếu vẫn khai `prior_labels_seen=no`, nhưng đã nhận phản hồi có nhắc các nhãn supported trước đó. Vì vậy không được dùng trường này làm bằng chứng chưa tiếp xúc mọi nhãn trước. Việc chưa xem ma trận công bố của tác giả là một vấn đề riêng; hiện chỉ có lời khai, chưa xác minh.

Kết quả này có thể đưa vào phụ lục dưới tên **rà soát bằng chứng có mục tiêu bằng AI, có sửa sau phản hồi**. Chưa tính kappa, chưa kết luận kiểm định độc lập hoàn tất và chưa thay đổi tập 95 liên kết của dự án.

## Bước tiếp theo

Không cần yêu cầu sửa vòng nữa chỉ để giảm số uncertain. Ưu tiên đọc thêm và ghi bằng chứng đầy đủ cho từng tài liệu nếu muốn mở rộng phạm vi. Khi viết báo cáo, trình bày riêng bản đầu và bản sửa, số nhãn thay đổi và mức tiếp xúc phản hồi. Nhật ký chi tiết nằm trong `changes.csv`, `locator_checks.csv`, `summary.json` cùng thư mục lưu v2.

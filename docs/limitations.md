# Giới hạn và kết luận được phép

## Chưa hoàn thành về nghiên cứu

- Không tái lập lượt tìm kiếm, screening và thematic coding của paper; chỉ xác minh nội dung xuất bản và vận dụng thiết kế.
- Chưa có người tham gia thật, trust score = Not Available, không kiểm chứng H1/H2/H3/H4 như giả thuyết về hành vi con người.
- Chưa có đối sánh independent gold labels hoặc hai người chấm; classification consistency chỉ là lưu đúng nhãn do generator cấp, không phải độ chính xác mô hình.
- Chưa đánh giá quy trình học hỏi tổ chức, mức độ không trừng phạt, độc lập hay thay đổi số sự cố thật.

## Giới hạn phép đo

- 300 sự kiện mỗi seed dùng số ít mẫu ngôn ngữ; kết quả dễ tái lập nhưng độ đa dạng ngữ nghĩa thấp.
- Cùng payload và cùng validator khiến completeness đầu vào A/B bằng nhau, báo cáo đã nhận đạt 1.0. Không được suy ra hướng dẫn vô dụng.
- 20% từ chối validation là lỗi cố ý theo protocol, không phải tỷ lệ người dùng bỏ cuộc hoặc hệ thống hỏng.
- Phản hồi ngay bằng script chỉ đo vòng phần mềm. A không có kênh nhận phản hồi, nên không thực hiện so sánh delay A/B bất khả thi.
- Wall time và CPU phụ thuộc máy/cache/tracemalloc, không phải tải đồng thời hoặc benchmark production. Peak Python allocations không phải RSS.
- Chỉ 3 seed, cấu trúc kịch bản liên quan nhau; thống kê mang tính thăm dò kỹ thuật, không có suy luận quần thể người dùng.
- Timestamp UUID, token, runtime và figures chứa số đo thời gian không byte-identical khi chạy lại. Payload, checksum dataset và kết quả validation là phần cần khớp.

## Giới hạn sản phẩm

- SQLite local, không hàng đợi/tác vụ nền, không file upload, không gửi email. Form B và lookup hỗ trợ phản hồi một chiều từ analyst; không có chuỗi nhắn lại của người báo cáo.
- UI responsive bằng CSS local, không dùng Bootstrap CDN để tránh phụ thuộc mạng và metadata bên thứ ba. Python 3.11 thay 3.12 theo môi trường có sẵn.
- Không tự tạo tài khoản admin hoặc mật khẩu mặc định; người dùng cần đặt mật khẩu của mình để demo riêng tư.
- Đã có Edge browser QA: desktop và mobile viewport, clipboard, thao tác end-to-end, screenshot. Chưa kiểm trên điện thoại vật lý, Safari/Firefox hoặc mọi viewport.
- Ẩn danh không tuyệt đối; free text, thiết bị, vận hành và người nội bộ vẫn là nguồn rò rỉ. Regex PII chỉ là hỗ trợ.
- Đã load test SQLite qua HTTP ở mức 1/5/10 worker, 3 seed, A/B; raw kết quả trước/sau sửa được giữ trong experiments/load_results. Chưa stress test kéo dài, external pentest hoặc deployment thực tế. Audit lịch sử chưa chống sửa bởi DB operator.

Kết luận được phép: ứng dụng và pipeline đã được kiểm thử theo phạm vi ghi trong test-results và verification; kết quả synthetic hỗ trợ tính đúng luồng phần mềm. Kết luận không được phép: B tăng lòng tin, giảm sự cố, có ý nghĩa thống kê ở người dùng hoặc tái lập đầy đủ paper.

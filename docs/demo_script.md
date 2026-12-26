# Kịch bản demo 6 phút

## Chuẩn bị trước buổi demo

Chạy theo README, tạo tài khoản quản trị riêng và khởi động server local. Mở trang chủ và một cửa sổ quản trị đã đăng nhập. Kết quả thực nghiệm được xuất sẵn. Dùng nội dung synthetic bên dưới, không dùng thông tin của công ty/người thật. Không đưa mã tra cứu hoặc mật khẩu lên slide công khai.

## 0:00–0:45 — Giới thiệu

Mở trang chủ. Giải thích near-miss là nguy cơ có thể gây tác động đáng kể nhưng hậu quả chưa xảy ra. Nói rõ dự án vận dụng paper tổng quan; phần đánh giá hiện tại là kỹ thuật, chưa có khảo sát người dùng thật.

## 0:45–1:40 — Gửi báo cáo B

Nhấn “Báo cáo một near-miss”. Tiêu đề: “SYNTHETIC: phát hiện cấu hình chia sẻ”. Mô tả: “Trong môi trường thử nghiệm, thư mục chuẩn bị chia sẻ có quyền công khai ngoài dự kiến. Người kiểm tra dừng thao tác và giới hạn quyền trước khi dữ liệu được truy cập. Cần bổ sung bước kiểm quyền trước khi chia sẻ.” Chọn Misconfiguration, ngày trong quá khứ và mức nguy cơ Cao. Cho thấy gợi ý taxonomy và cảnh báo danh tính.

Gửi, sao chép và lưu mã riêng. Giải thích DB chỉ lưu hash; mất mã có thể không khôi phục. Không refresh trang POST để tránh tạo báo cáo mới.

## 1:40–2:15 — Tra cứu lần đầu

Đến Tra cứu, nhập mã. Xem “Đã tiếp nhận” và xác nhận tự động. Nhấn mạnh acknowledgement không được tính là phản hồi có ý nghĩa.

## 2:15–3:35 — Quản trị xử lý

Trong cửa sổ quản trị, vào `/dashboard/reports/`, mở báo cáo vừa tạo. Đổi sang “Đang xem xét”, ghi “Đã kiểm tra tình huống cấu hình chia sẻ. Đề nghị bổ sung kiểm quyền trước khi công bố và rà soát tài nguyên tương tự.” Chọn “Người giữ mã”, lưu. Cho thấy lịch sử. Nếu đủ thời gian, lần lượt chuyển Phân loại → Cần hành động → Đã xử lý → Đóng; không nhảy bước.

## 3:35–4:10 — Nhận feedback

Quay lại cửa sổ công khai, nhập mã lần nữa, đọc phản hồi và trạng thái mới. Giải thích ghi chú nội bộ không xuất hiện tại đây. Phiên bản A chỉ ghi nhận, không có lookup; cả A/B có cùng kiểm tra dữ liệu và bảo mật tối thiểu.

## 4:10–5:15 — Dashboard và A/B

Mở dashboard local, xem phân bố và coverage. Chuyển sang trang thực nghiệm để xem dữ liệu synthetic riêng. Chỉ vào bảng 6 lượt và biểu đồ completeness. Nêu 60/300 payload cố ý sai mỗi lượt, đây không phải tỷ lệ người dùng làm sai. B phản hồi bằng script nên không thể dùng delay đo được để nói chuyên gia nhanh hơn.

## 5:15–6:00 — Đối chiếu paper và tái lập

Mở reproduction_matrix.md và test-results.xml hoặc report.docx. Chỉ ra các mục Adapted/Not reproduced. Trust Score = Not Available. Nêu lệnh chạy lại trong README và artifact checksum. Kết luận rằng MVP đã kiểm chứng luồng kỹ thuật; nghiên cứu người dùng là bước tiếp theo.

## Tình huống dự phòng

Mất mã: tạo báo cáo demo mới, không truy vấn DB để giả vờ khôi phục. Bị 429: đợi sang cửa sổ phút mới. Không có admin: chạy createsuperuser trước buổi demo. Lỗi chuyển trạng thái: chọn bước kế tiếp. Không có chart: chạy runner và kiểm exit code. Không cần Internet để demo sau khi đã cài dependencies.

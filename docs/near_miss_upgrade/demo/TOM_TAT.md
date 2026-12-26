# Bản cầm tay: nói gì trong 3 phút?

**Tên phần cải tiến:** Hỗ trợ nhận diện near-miss có kiểm tra căn cứ.

**Một câu về bài gốc:** Bài Ebert et al. (2025) tổng hợp khái niệm và nguyên tắc thiết kế hệ thống báo cáo sự cố; không cung cấp benchmark phân loại AI.

**Vấn đề:** “Chưa thấy thiệt hại” không đồng nghĩa với “đã xác minh chưa có thiệt hại”. Code cũ xử lý thiếu giá trị nhưng chưa xét căn cứ của giá trị được nhập.

**Phần sửa:** Giữ định nghĩa; thêm trạng thái căn cứ, chặn kết luận trên dữ kiện cần thiết chưa xác minh/mâu thuẫn, trả lý do và câu hỏi bổ sung. Người phân tích cung cấp dữ kiện và căn cứ; chương trình không tự đọc hiểu báo cáo.

**Demo ngắn:**

1. Chạy `--case 1 --auto`: cùng dữ kiện nhưng chưa xác minh → cũ near-miss, mới chưa đủ thông tin.
2. Chạy `--case 3 --auto`: bổ sung căn cứ giả định → cả hai near-miss.
3. Nói: “Bản mới không luôn từ chối, mà yêu cầu căn cứ trước khi dùng dữ kiện.”

**Kết quả trên 189 ca tổng hợp:**

| Nội dung | Bản cũ | Bản mới |
|---|---:|---:|
| Kết luận khi chưa đạt yêu cầu căn cứ tự thiết kế | 72 | 0 |
| Tỷ lệ đưa được kết luận | 84,1% | 46,0% |

**Đánh đổi:** Ít kết luận thiếu căn cứ hơn theo hợp đồng kỹ thuật, nhưng phải xác minh thêm nhiều trường hợp. Không suy ra tỷ lệ này cho môi trường thật.

**Giới hạn bắt buộc nói:** Các ca và nhãn mục tiêu do project soạn; chưa có gold labels độc lập hoặc người tham gia thật. Chương trình không xác minh log. Không tuyên bố accuracy 100% hoặc vượt bài báo.

**Câu chốt:** “Em đã bổ sung quy trình ra quyết định có kiểm tra căn cứ, hiện thực thành công cụ chạy độc lập và kiểm chứng bằng đối sánh với bản cũ. Đây là phần mở rộng có thể thực nghiệm của project, còn giá trị với người dùng thật cần đánh giá tiếp.”

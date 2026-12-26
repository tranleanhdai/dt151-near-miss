# Đánh giá quy trình căn cứ V2

- 33/33 ca đạt hợp đồng kỹ thuật tự thiết kế.
- 120 thứ tự của cùng 5 căn cứ: 120 lần giữ trạng thái chưa đủ thông tin khi nguồn trái nhau.
- 0 người tham gia. 120 hoán vị không phải 120 mẫu nghiên cứu độc lập.

Thiết kế: 3 nhánh (near-miss, sự kiện không có tác động đáng kể, sự cố có tác động đáng kể) × 11 điều kiện: đủ căn cứ, thiếu, chưa biết, chưa rà soát, đối lập đã/chưa rà soát, khác phạm vi/thời gian/báo cáo, lặp nguồn, rút căn cứ.

Đây là kiểm tính đúng của hiện thực theo chính sách đã chọn, không phải accuracy trên dữ liệu thực. Nhãn mục tiêu và tình huống do cùng dự án tự soạn. Chặn nguồn đối lập chưa rà soát là lựa chọn bảo thủ, có thể gây trì hoãn do khai báo sai. Chưa đo chi phí xác minh hoặc lợi ích người dùng.

Bản V1 vẫn được giữ nguyên; số liệu 189 ca cũ không được dùng như kết quả V2. V2 tự tổng hợp trạng thái từ nhiều căn cứ, còn V1 nhận trạng thái do người phân tích nhập. Không so sánh accuracy hai bản trên đầu vào khác nhau.

# Câu hỏi nghiên cứu, giả thuyết và tiêu chí định trước

Protocol máy đọc: `experiments/configs/protocol.json`, được tạo trước sáu lượt chính thức. SHA-256 protocol nằm trong từng raw JSON. Các mục dưới đây là đề xuất DT151, không phải giả thuyết được đo trong paper.

| RQ | Giả thuyết | Cách kiểm tra phù hợp | Trạng thái |
|---|---|---|---|
| RQ1: Hướng dẫn và taxonomy có tăng completeness? | H1: B cao hơn A | Người tham gia phân nhóm/crossover, chấm đầu vào độc lập | Chưa có người thật; phép đo kỹ thuật không kiểm H1 |
| RQ2: Feedback loop có cải thiện khả năng nhận và thời gian phản hồi? | H2: B có phản hồi hữu ích sớm hơn với lịch xử lý tương đương | Lịch analyst ngang nhau, đo nội dung hữu ích và coverage | Đã kiểm delivery B bằng script; A không có kênh nên thời gian A là N/A |
| RQ3: Ẩn danh ảnh hưởng trust thế nào? | H3: Trust B cao hơn A | 5 câu Likert với người thật, sau tác vụ | Not Available |
| RQ4: Ứng dụng ổn định với synthetic events? | H4: B có task completion cao hơn | Tách kỹ thuật khỏi hành vi người dùng | Kiểm ổn định kỹ thuật; H4 người dùng chưa kiểm |

## Thử nghiệm kỹ thuật hiện tại

Mỗi seed có 300 đầu vào; A và B dùng cùng tập và cùng lỗi cố ý. 30 thiếu mô tả, 30 sai ngày, 240 hợp lệ. Mọi trọng số completeness bằng 1. Tỷ lệ lỗi validation định trước là 20%; tiêu chí đạt là nhận 100% đầu vào hợp lệ và từ chối 100% đầu vào không hợp lệ, không có lỗi hệ thống, mọi báo cáo B đã nhận phải tra cứu được phản hồi public. Không đặt mục tiêu B phải thắng A.

Đo bằng Django test client với CSRF bật, middleware, templates, ORM SQLite và service workflow thật; mỗi lượt sử dụng cùng máy và database thí nghiệm riêng với schema tương đương. Thứ tự A/B được hoán đổi xác định theo seed. Không tắt rate limiter; mỗi sự kiện dùng một địa chỉ thử nghiệm khác trong dải benchmark, chỉ lưu HMAC tạm trong DB. Không coi đây là tải nhiều người dùng đồng thời. Ghi wall time, process CPU, peak Python allocation; không đồng nhất peak tracemalloc với RSS toàn tiến trình.

Script phản hồi ngay sau ghi nhận trên cả hai biến thể, B public và A internal. Delay đo được là thời gian phần mềm trong điều kiện script, không phải thời gian chuyên gia con người xử lý. A không có delivery cho người báo cáo nên time-to-feedback phía người báo cáo là Not applicable, không gán 0.

## Protocol người dùng đề xuất, chưa thực hiện

Tuyển người tự nguyện và xin đồng ý; dùng mã ngẫu nhiên P-XXXXXXXX không suy ra tên. Chọn thiết kế giữa nhóm hoặc crossover cân bằng, xác định trước cỡ mẫu bằng phân tích power sau pilot; không tự đặt con số đủ sức thống kê khi chưa có effect/variance. Nếu crossover, dùng hai tình huống tương đương khác nhau để giảm học lại, đảo thứ tự A/B và giữ cùng hướng dẫn nhiệm vụ, máy, thời lượng. Có thể ghi thời điểm bắt đầu/kết thúc bằng quan sát viên; ứng dụng hiện không tự theo dõi thời gian người dùng điền form.

Hai người chấm độc lập đánh giá mức hữu ích của nội dung/feedback theo rubric định trước và hòa giải bất đồng. Năm mục trust dùng thang 1–5; tính trung bình trong từng người rồi tổng hợp theo phiên bản; chỉ đưa vào phân tích sau xác minh phiên thật. Không dùng unit-test survey làm số liệu. Báo cáo missing, dropout, task failure và độ tin cậy thang đo nếu cỡ mẫu cho phép. Không thu quan hệ giữa mã nghiên cứu với danh tính trong ứng dụng.

## Thống kê

Hiện tại đơn vị so sánh là 3 seed ghép cặp. Tính chênh B−A trên mean mỗi seed, SD chênh, khoảng t 95% có nhãn mô tả, Cohen dz khi SD khác 0, sign-flip exact có tối đa 8 cấu hình. Ba seed có cùng mẫu sinh và không đại diện ba quần thể. Không coi 300 dòng là 300 người độc lập. Không diễn giải p-value kỹ thuật thành tác động trust/usability. CI suy biến khi ba chênh đều 0 không nói rằng tác động ở người dùng chắc chắn bằng 0.

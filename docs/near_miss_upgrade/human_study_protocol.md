# Protocol pilot với người thật — chưa triển khai

Mục đích: kiểm tra quy trình hỏi–đáp có giúp người đọc phân loại phù hợp với nhãn được chấm độc lập không và có làm tác vụ lâu hơn không. Không đo tác động giảm sự cố, không suy ra trust từ độ chính xác. Protocol này là bản dự thảo trước khi có dữ liệu, chưa phải đăng ký trước công khai.

## Chuẩn bị và kiểm định nhãn

Hai người có kiến thức an ninh mạng đọc độc lập `participant_cases.md`, dùng hai bản sao `reviewer_form.json`. Không xem nhãn của nhau, không xem kết quả code và không dùng output thuật toán làm đáp án. Có thể tham khảo định nghĩa gốc; ghi rõ tiêu chí “đáng kể” theo từng ca. Với ca mơ hồ hợp lý, chọn insufficient_information hoặc ghi nhãn thay thế cùng lý do thay vì ép đồng thuận.

Phiếu chấm chứa label, rationale, missing_questions và confidence. confidence chỉ là tự đánh giá, không phải xác suất đúng. Chỉ người điều phối giữ các phiếu; không phát cho người tham gia. Báo cáo tỷ lệ đồng thuận trước hòa giải và Cohen kappa nếu có đủ biến thiên; nếu mẫu hoặc nhãn quá lệch phải nêu giới hạn. Không bỏ các ca bất đồng để làm đẹp kết quả. Hòa giải và khóa nhãn trước khi thu phản hồi; sửa tình huống thì tăng phiên bản và chấm lại các ca sửa.

## Thiết kế

Pilot khả thi dự kiến 12–20 người tự nguyện, không coi số này đủ lực thống kê cho kết luận xác nhận. Chốt mục tiêu số lượng và lịch dừng trước khi tuyển, không dừng sớm theo kết quả. Ghi kinh nghiệm nền ở mức nhóm (chưa học / đã học môn / có kinh nghiệm thực hành), không thu tên, email hoặc sự cố thật.

Thiết kế giữa nhóm để tránh nhớ đáp án: phân ngẫu nhiên cân bằng A/B trong từng mức kinh nghiệm nếu đủ người. Mỗi người xem cùng 12 tình huống theo thứ tự ngẫu nhiên được lưu. A chỉ nhận tờ định nghĩa bên dưới; B nhận tờ định nghĩa cộng decision_guide.md. Cả hai có thời lượng hướng dẫn bằng nhau, làm một ví dụ tập không thuộc 12 ca, dùng cùng định dạng trả lời và cùng giới hạn thời gian được chốt sau thử khô. Không cho đáp án hoặc phản hồi trong lúc làm. Không cho nhóm B xem raw structured facts hoặc policy_target của benchmark.

Có thể làm hoàn toàn trên giấy, không cần web. CLI là minh họa phụ sau tác vụ; nếu dùng CLI trong thí nghiệm phải đổi protocol vì lúc đó đang so sánh cả công cụ và hướng dẫn. Không thay đổi nội dung giữa chừng sau khi đã thu dữ liệu mà không tách phiên bản.

## Tờ định nghĩa chung cho A/B

Một sự kiện có tác động bất lợi đáng kể đã xảy ra được xếp critical incident trong vận dụng này. Near-miss có khả năng gây tác động bất lợi đáng kể nhưng tác động đó chưa xảy ra. Marginal incident không có tác động đáng kể thực tế hoặc tiềm tàng trong phạm vi xét. Nếu thiếu dữ kiện để phân biệt, chọn insufficient_information. Điểm yếu (vulnerability), điều kiện nền (predisposing_condition), tác nhân (threat_actor), nguồn nguy cơ (threat_source) và hậu quả (adverse_impact) có thể là đối tượng báo cáo riêng. Chọn đối tượng chính được hỏi; các thực thể có thể đồng thời xuất hiện.

Đây là diễn giải cho thí nghiệm, không phải trích nguyên văn. Cả A/B đều có lựa chọn chưa đủ thông tin để tránh tạo đối chứng yếu giả tạo.

## Thu phản hồi

Người tham gia được biết đây là đánh giá hướng dẫn, không chấm năng lực cá nhân; có thể bỏ câu hoặc dừng. Chỉ dùng tình huống tổng hợp. Tuân thủ quy trình môn học/trường cho nghiên cứu người tham gia nếu áp dụng. Không dùng dữ liệu thật chứa thông tin tổ chức.

Mỗi người có mã ngẫu nhiên; lưu group, phiên bản tình huống/hướng dẫn, thứ tự câu, mã ca, nhãn, lý do ngắn, câu hỏi bổ sung, thời gian giây và trạng thái answered/skipped/timeout. Ghi thời gian bằng cùng cách cho hai nhóm. `participant_response_template.json` là khung trống, không phải dữ liệu đã thu. Không điền dữ liệu demo vào tệp người thật.

## Chỉ số và phân tích định trước

- Chính: tỷ lệ nhãn phù hợp nhãn đã hòa giải, tính cho từng người rồi so sánh nhóm. Báo cáo cả phân tích trên mọi ca và các ca có đồng thuận ban đầu. Bỏ câu/timeout tính không đúng trong chỉ số chính; báo riêng tỷ lệ bỏ câu và phân tích trên câu đã trả lời.
- Phụ: tỷ lệ chọn near-miss ở ca thiếu căn cứ; tỷ lệ chọn insufficient_information; trung vị thời gian từng người; chất lượng câu hỏi bổ sung.
- Rubric câu hỏi: 0 = không hỏi hoặc không liên quan; 1 = hỏi đúng nhóm thông tin nhưng chung chung; 2 = hỏi cụ thể căn cứ cần thiết, có phạm vi/tài sản/thời gian khi phù hợp. Hai người chấm ẩn nhóm A/B; giữ điểm trước hòa giải.
- Đơn vị suy luận là người, không phải từng câu. Pilot báo phân bố, chênh lệch mô tả và bất định; không chạy hàng loạt kiểm định rồi chọn p nhỏ. Nếu mở rộng nghiên cứu xác nhận, dùng biến thiên pilot để lập kế hoạch cỡ mẫu và protocol riêng.
- Loại phản hồi chỉ theo quy tắc định trước: không đồng ý tham gia hoặc bản ghi hỏng không phục hồi được. Người bỏ dở được báo là dropout; không âm thầm xóa người làm kém. Không điền thiếu bằng kết quả AI.

## Tiêu chí quyết định tiếp tục

Nếu hướng dẫn làm giảm kết luận thiếu căn cứ nhưng tăng thời gian nhiều, cân nhắc rút ngắn câu hỏi và thử vòng mới với người khác. Nếu hai người chấm không thống nhất, sửa định nghĩa/tình huống trước khi khẳng định người dùng sai. Nếu không có cải thiện, báo kết quả âm; không đổi endpoint sau khi xem dữ liệu.

Chỉ sau khi có dữ liệu thật mới được viết kết luận về tác động với người dùng. Bộ kiểm kỹ thuật hiện tại không thay thế bước này.

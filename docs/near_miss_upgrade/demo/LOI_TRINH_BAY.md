# Lời trình bày 7–8 phút

Các câu trong dấu ngoặc vuông là thao tác, không đọc thành tiếng. Thời lượng là ước tính để tập, không phải số đo đã kiểm với người nói. Bạn có thể đổi “em” thành “nhóm em” nếu thực sự làm theo nhóm. Đọc hiểu ý, không cần học thuộc từng chữ.

## 0:00–1:15 — Nêu bài toán và phần đã làm

“Thưa thầy, đề tài của em phát triển từ bài *Learning from safety science: designing incident reporting systems in cybersecurity* của Ebert và cộng sự, năm 2025.

Bài báo nghiên cứu cách thiết kế hệ thống báo cáo sự cố an ninh mạng dựa trên kinh nghiệm từ các lĩnh vực an toàn. Kết quả có một hệ thống khái niệm và các nguyên tắc thiết kế. Đây không phải bài công bố một mô hình AI để so sánh độ chính xác.

Ở giai đoạn trước, em đã tái hiện có chọn lọc một phần nội dung và vận dụng các nguyên tắc thành nguyên mẫu. Trong phần cuối kỳ này, em chọn mở rộng cách nhận diện near-miss, tức trường hợp có khả năng gây tác động bất lợi đáng kể nhưng tác động đó chưa xảy ra.

Vấn đề em tập trung là: người báo cáo nói ‘chưa có thiệt hại’ có thể vì đã kiểm tra, nhưng cũng có thể chỉ vì họ chưa biết có thiệt hại. Hai trường hợp này không nên được xử lý giống nhau.”

## 1:15–2:00 — Nói chính xác mình sửa gì

“Bản cũ đã biết xử lý khi thông tin để trống. Tuy nhiên, nếu người dùng nhập rõ là chưa có tác động, chương trình sẽ dùng ngay giá trị đó.

Em bổ sung một lớp kiểm tra căn cứ. Mỗi dữ kiện cần thiết có trạng thái đã có căn cứ, chưa xác minh hoặc đang có nguồn mâu thuẫn, kèm nội dung giải thích. Khi chưa đủ điều kiện, chương trình tạm thời chưa kết luận và đưa ra câu hỏi cần làm rõ.

Em vẫn giữ các định nghĩa phân loại. Phần thay đổi là điều kiện sử dụng dữ kiện để đi đến kết luận.”

[Mở DEMO_CUOI_KY.cmd. Cửa sổ dừng ở bước 1.]

## 2:00–4:30 — Demo chạy thật

**Bước 1 — chưa xác minh:**

“Đây là tình huống diễn tập: một người gửi nhầm bảng lương và nghĩ mình đã hủy trước khi gửi. Dữ kiện nhập là chưa có tác động, nhưng log chưa được kiểm tra.

Bản cũ kết luận near-miss vì nhận giá trị chưa có tác động và có khả năng gây hậu quả đáng kể. Bản mới trả chưa đủ thông tin, rồi hỏi căn cứ về tình trạng tác động thực tế. Hai hàm đang chạy trên cùng dữ kiện; bản mới đọc thêm phần căn cứ.”

[Nhấn Enter để sang bước 2.]

**Bước 2 — mâu thuẫn:**

“Ở bước này, ứng dụng báo đã hủy nhưng cổng ra có một dòng truyền chưa được đối chiếu. Người phân tích đánh dấu có mâu thuẫn. Bản mới tiếp tục yêu cầu làm rõ. Chương trình không tự đọc log để phát hiện mâu thuẫn; nó xử lý trạng thái do người phân tích nhập.”

[Nhấn Enter để sang bước 3.]

**Bước 3 — đủ căn cứ:**

“Giả sử đã kiểm tra đầy đủ trong tình huống diễn tập và xác nhận tài liệu chưa rời hệ thống. Lúc này phần căn cứ thay đổi, còn các giá trị về tác động vẫn giữ nguyên. Bản mới kết luận near-miss.

Điểm này cho thấy phương pháp không phải cứ từ chối kết luận để tránh sai. Khi đủ căn cứ thì vẫn đưa ra kết luận.”

[Nhấn Enter để sang bước 4.]

**Bước 4 — đã xảy ra tác động:**

“Đây là một nhánh giả định khác: kiểm tra xác nhận tài liệu đã ra ngoài và việc tiết lộ được coi là tác động đáng kể. Cả hai bản đều xếp thành sự cố có tác động đáng kể, không còn là near-miss. Bản mới không yêu cầu chờ đánh giá hậu quả tiềm tàng vì đã xác nhận tác động thực tế.”

[Nhấn Enter để sang bước 5, rồi bước 6 khi nói xong.]

**Bước 5–6 — ranh giới khái niệm:**

“Hai ví dụ cuối kiểm tra ranh giới: một yêu cầu bị chặn trong môi trường không có khả năng gây tác động đáng kể không tự động là near-miss. Còn phát hiện lỗi kiểm tra quyền trong mã là báo cáo về điểm yếu; không tự biến nó thành một sự kiện đã xảy ra.”

[Nhấn Enter để hiện bảng kết quả.]

## 4:30–6:00 — Giải thích phép thử và kết quả

“Để kiểm chứng phần hiện thực, em dùng 27 kịch bản gốc của project, mỗi kịch bản có 7 điều kiện về thông tin và căn cứ, tổng cộng 189 ca. Đây là các ca tổng hợp có liên hệ với nhau, không phải 189 người tham gia.

Em chạy cùng tập ca qua bản cũ, bản cải tiến và hai phiên bản bỏ bớt lớp kiểm tra để xem từng thành phần đóng góp thế nào. Baseline là code cũ thật của project, không phải mô hình do bài báo công bố.

Theo bộ yêu cầu về căn cứ đã thiết kế, bản cũ có 72 kết luận khi căn cứ chưa đạt yêu cầu, còn bản mới là 0. Nhưng đổi lại, tỷ lệ đưa được kết luận giảm từ 84,1% xuống 46,0%. Điều này nghĩa là bản mới yêu cầu xác minh thêm nhiều hơn; em trình bày cả chi phí đó.

Khi bỏ cổng kiểm căn cứ nhưng vẫn giữ kiểm mâu thuẫn, số kết luận chưa đủ căn cứ là 63. Khi bỏ cả hai lớp, kết quả trở lại 72 như baseline. Các ca đủ căn cứ vẫn giữ kết quả như bản cũ.”

## 6:00–7:30 — Đóng góp, giới hạn, kết thúc

“Phần đóng góp của em gồm ba điểm: cụ thể hóa định nghĩa thành quy trình có kiểm tra căn cứ; trả lời được cần bổ sung thông tin gì khi chưa thể kết luận; và có bộ thực nghiệm so sánh tái chạy được, lưu đầu vào và từng kết quả.

Em không diễn giải kết quả này thành độ chính xác 100% ngoài thực tế. Bộ yêu cầu và tình huống do project xây dựng nên mới kiểm chứng tính đúng của chương trình theo thiết kế. Chương trình cũng không tự xác minh chất lượng của log hoặc nội dung căn cứ; người nhập vẫn có thể khai báo sai.

Trong phạm vi hiện tại, em đã hoàn thành phần đề xuất, hiện thực và kiểm chứng kỹ thuật. Phần đánh giá lợi ích với người thật chưa thực hiện; em đã chuẩn bị tình huống và quy trình để làm tiếp, nhưng chưa dùng chúng làm bằng chứng kết quả.

Qua phần mở rộng này, em chuyển từ chỉ vận dụng định nghĩa của bài báo sang một quy trình hỗ trợ quyết định rõ hơn khi thông tin chưa chắc chắn, đồng thời đo được đánh đổi là cần thêm công sức xác minh. Em xin kết thúc phần trình bày.”

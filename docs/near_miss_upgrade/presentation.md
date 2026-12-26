# Dàn ý bảo vệ phần cải tiến

## 1. Từ bài báo đến vấn đề

Bài báo tổng hợp cách thiết kế hệ thống báo cáo sự cố, gồm taxonomy và 14 chủ đề. Lần trước em tái hiện có chọn lọc và vận dụng thành nguyên mẫu. Lần này em tập trung vào khó khăn nhận diện near-miss khi căn cứ chưa rõ.

## 2. Khoảng trống trong project cũ

Code cũ có xử lý null nhưng tin giá trị True/False được nhập. Ví dụ “chưa có thiệt hại” có thể chỉ là suy đoán. Cùng bộ giá trị này, code cũ kết luận near-miss dù người nhập chưa xác minh log. Đây là giới hạn của hiện thực cũ, không tuyên bố bài báo sai.

## 3. Phần em sửa

Thêm trạng thái căn cứ supported/unverified/conflicting và nội dung lý giải. Chỉ dùng dữ kiện đủ căn cứ trên nhánh quyết định cần thiết. Nếu thiếu, trả câu hỏi cụ thể. Không yêu cầu đánh giá tiềm năng khi đã xác nhận tác động đáng kể thực tế.

## 4. Demo hai lượt

Chạy CLI với example.json của run v1: kết quả insufficient_information vì căn cứ chưa xác minh. Tạo bản sao trong thư mục làm việc, bổ sung căn cứ tổng hợp được ghi nhãn rõ và đổi trạng thái thành supported: kết quả near_miss. Không sửa dữ liệu đã được đóng manifest. Giải thích đây là minh họa hợp đồng chứ không phải chứng minh một log có thật.

## 5. Thiết kế đánh giá

Giữ baseline cũ, đưa cùng 189 ca qua 4 phiên bản. Bộ ca gồm 27 archetype và 7 điều kiện; có thiếu giá trị, thiếu căn cứ, mâu thuẫn và trường hợp đủ căn cứ. Hai ablation cho thấy đóng góp của cổng kiểm căn cứ và cổng mâu thuẫn.

## 6. Kết quả cùng đánh đổi

Baseline có 72 kết luận khi chưa đạt yêu cầu căn cứ, guided có 0. Nhưng tỷ lệ đưa kết luận giảm 84,1% → 46,0%. Tất cả số này là kết quả tập tổng hợp theo hợp đồng tự thiết kế, không gọi là tăng accuracy từ 61,9% lên 100%.

## 7. Giới hạn

Code không đọc hiểu tường thuật, không xác minh nguồn và không tự phát hiện mâu thuẫn. Người nhập có thể khai báo căn cứ sai. Tình huống và hợp đồng cùng dự án xây dựng nên cần kiểm định độc lập. Bài báo không có benchmark thuật toán tương ứng để tuyên bố vượt paper.

## 8. Bước kiểm chứng nghiên cứu

Đã chuẩn bị 12 tình huống mới và hai phiếu chấm độc lập. Thử người thật giữa hai nhóm: chỉ định nghĩa so với định nghĩa cộng hướng dẫn. Đo nhãn, câu hỏi bổ sung và thời gian. Chưa có dữ liệu thì chỉ kết luận phần kỹ thuật, không bịa số người tham gia.

## Các câu dễ được hỏi

**Có gì mới ngoài if/else?** Phần đóng góp là đặc tả cách xử lý căn cứ chưa xác minh/mâu thuẫn, phản hồi có thể hành động và thiết kế kiểm chứng có đối chứng. Độ phức tạp code không đồng nghĩa giá trị nghiên cứu; giá trị thực tế còn cần thử người thật.

**Vì sao không luôn trả chưa đủ thông tin để đạt an toàn?** Làm vậy mất khả năng hỗ trợ quyết định. Em công khai decision coverage và kiểm rằng các ca đủ căn cứ giữ nhãn như baseline. Cần đánh giá đánh đổi an toàn–công sức trong thực tế.

**Có phải cải tiến bài báo không?** Đây là phần mở rộng vận dụng một nguyên tắc của bài báo thành quy trình có thể thực nghiệm, không sửa kết quả tổng quan hay khẳng định lý thuyết mới.

**100% có đáng tin không?** Chỉ là tính đúng theo bộ hợp đồng kỹ thuật do dự án soạn. Không phải đánh giá độc lập hoặc độ chính xác ngoài thực tế.

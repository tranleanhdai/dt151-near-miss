# Đọc đối chiếu bản PDF tyaf019

Ngày đọc: 2026-10-18. Nguồn: [PDF người dùng bổ sung](../tyaf019.pdf), 17 trang. Số trang dưới đây là số trang trong PDF. Đây là ghi chú diễn giải và đối chiếu, không phải kết quả thực nghiệm mới.

## Bài nghiên cứu điều gì?

Ebert và cộng sự (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, là bài tổng quan. Câu hỏi ở trang 2 là cách thiết kế hệ thống báo cáo sự cố (IRS) hiệu quả cho cybersecurity. Tác giả chuyển kinh nghiệm từ safety science, đặc biệt y tế và hàng không, sang thiết kế một hệ thống kỹ thuật và tổ chức.

Phạm vi rộng hơn một ứng dụng nhận báo cáo near-miss ẩn danh. Hệ thống có thể tiếp nhận sự kiện, lỗ hổng, điều kiện tiềm ẩn và thông tin từ người trong hoặc ngoài tổ chức; tiếp nhận phải dẫn đến phân tích, phản hồi và học hỏi.

## Phương pháp và kết quả thực sự của bài

- Trang 3–4, Figure 1 và Table 1: taxonomy gồm tác nhân, nguồn và sự kiện đe dọa, yếu tố tiềm ẩn, tác động bất lợi. Sự kiện được phân biệt thành marginal incident, near miss và critical incident. Đây không nhất thiết là những nhãn loại trừ nhau cho toàn bộ nội dung một báo cáo.
- Trang 4–5, Figure 2: các kênh báo cáo trong tổ chức và ở cấp liên tổ chức.
- Trang 5–6: tổng quan các nghiên cứu tổng quan; tìm trên Web of Science, Scopus, IEEE Xplore và ACM Digital Library, bổ sung snowballing. Một người mã hóa chủ đề ban đầu, các thành viên khác tham gia xem xét; sử dụng MaxQDA.
- Trang 7, Table 2: 14 chủ đề thiết kế, bao gồm học từ trường hợp, năng lực, bảo mật, dễ sử dụng, phản hồi, không trừng phạt, độc lập, tích hợp, hỗ trợ quản lý, trách nhiệm chung, tốc độ/thích nghi, chuẩn hóa, định hướng hệ thống và tự nguyện.
- Trang 10, Figure 4: minh họa khái niệm IRS cho ngành ngân hàng; không phải một hệ thống đã triển khai và đánh giá thực nghiệm trong bài.
- Trang 13, Table A2: ma trận tài liệu–chủ đề. Ma trận công bố có 37 hàng tài liệu và 14 chủ đề; không phải bảng accuracy/F1 của mô hình.

### Số liệu PRISMA đọc trực tiếp từ Figure 3, trang 6

| Bước | Số lượng công bố |
|---|---:|
| Web of Science | 289 |
| Scopus | 1.367 |
| IEEE Xplore | 370 |
| ACM Digital Library | 27 |
| Tổng bản ghi tìm được | 2.053 |
| Bản ghi trùng bị loại | 142 |
| Bản ghi được sàng lọc | 1.911 |
| Loại ở vòng sàng lọc | 1.862 |
| Toàn văn được đánh giá | 49 |
| Loại ở vòng toàn văn | 24 |
| Bổ sung qua snowballing | 12 |
| Tài liệu được đưa vào | 37 |

Đối chiếu số học: 2.053 − 142 = 1.911; 1.911 − 1.862 = 49; 49 − 24 + 12 = 37. Đây là số do tác giả công bố, không phải số do DT151 chạy lại.

Phần mô tả phương pháp nói đến 33 toàn văn y tế, 4 hàng không và hai sách, rồi nói phân tích 37 toàn văn. Table A2 có 37 hàng, bao gồm hai sách ở tài liệu tham khảo 23 và 36. Giữ nguyên sự chưa rõ này; không tự diễn giải thành 39 tài liệu độc lập.

## Những điểm ảnh hưởng trực tiếp đến project

1. Near miss phải có khả năng gây tác động bất lợi đáng kể nhưng tác động đó chưa xảy ra. Không thể mặc định mọi cuộc tấn công bị chặn hay mọi dòng dữ liệu benign đều là near miss. Table 1 đưa ví dụ theo ngữ cảnh, không cung cấp quy tắc đổi nhãn cho một dataset mạng bất kỳ.
2. Trang 6 nhấn mạnh học từ từng trường hợp. Tăng số báo cáo không tự chứng minh tổ chức an toàn hơn.
3. Trang 7 phân biệt bảo mật và ẩn danh; ẩn danh có thể làm mất ngữ cảnh phục vụ điều tra. Token ẩn danh cũng không chứng minh chính sách không trừng phạt hoặc tính độc lập của đơn vị tiếp nhận.
4. Trang 9 nêu cơ hội dùng ML/LLM để hỗ trợ chọn báo cáo liên quan và trích xuất thông tin từ tường thuật. Đây là hướng phát triển được gợi ý, chưa có mô hình, bộ dữ liệu benchmark hay kết quả huấn luyện/kiểm thử tương ứng trong bài.
5. Trang 11–12 thừa nhận chuyển giao lý thuyết từ safety không thay thế bằng chứng thực nghiệm trong cybersecurity. Tác giả cũng yêu cầu nghiên cứu thêm quan hệ giữa sự kiện không nghiêm trọng và sự cố nghiêm trọng.

## Đối chiếu dữ liệu và công việc DT151

| Thành phần hiện có | Vai trò đúng | Giới hạn |
|---|---|---|
| Ma trận 37 tài liệu × 14 chủ đề tái dựng từ Table A2 | Tái dựng kết quả đã công bố | Không phải tự sàng lọc và mã hóa độc lập |
| 421 bản ghi Europe PMC | Đầu vào cho lượt tìm kiếm tổng quan thích nghi | Khác cơ sở dữ liệu và corpus của bài; không phải dữ liệu sự cố để test app |
| Sàng lọc và mã hóa tài liệu của DT151 | Bước triển khai tổng quan thích nghi | Còn cần xác nhận của người đánh giá; phần toàn văn và mã hóa chưa hoàn tất toàn bộ |
| Ứng dụng báo cáo near-miss, phản hồi và dashboard | Prototype vận dụng một phần nguyên tắc IRS | Phạm vi hẹp hơn hệ thống trong bài |
| Dữ liệu mô phỏng và kiểm thử A/B | Kiểm tra hành vi kỹ thuật theo kịch bản tự thiết kế | Không thay thế hành vi người dùng thật hoặc chứng minh hiệu quả an toàn |

## Có thể dùng Kaggle để phát triển từ bài này không?

Có thể, nếu dữ liệu phù hợp với một câu hỏi thực nghiệm cụ thể. Ví dụ, hướng ở trang 9 có thể được phát triển thành thí nghiệm phân loại hoặc trích xuất thông tin từ báo cáo sự cố. Cần kiểm tra dữ liệu có nội dung và nhãn phù hợp, nguồn gốc, quyền sử dụng, trùng lặp và nguy cơ rò rỉ giữa train/test trước khi chọn.

Một dataset chỉ có lưu lượng mạng và nhãn attack/benign không tự cung cấp mức tác động, khả năng gây hậu quả hoặc bối cảnh tổ chức để gán đúng taxonomy của bài. Không tự đổi nhãn benign thành near miss.

Phân biệt ba việc khi trình bày với giảng viên: (1) tái dựng kết quả công bố; (2) tái lập hoặc thích nghi phương pháp tổng quan; (3) xây dựng và đánh giá một ứng dụng mới dựa trên bài. Dữ liệu Kaggle có thể phục vụ việc thứ ba; không tự tái lập phương pháp và kết quả của hai việc đầu. Chưa có đủ thông tin để khẳng định giảng viên đang yêu cầu việc nào.

Không cần mặc định đổi bài báo. Cũng chưa có cơ sở hứa sẽ tái lập một benchmark ML của bài này, vì bài không công bố benchmark đó.

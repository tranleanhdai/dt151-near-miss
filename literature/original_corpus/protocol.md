# Protocol: đối chiếu bằng chứng trên corpus gốc

Ngày: 2026-10-18. Câu hỏi: với các tài liệu thuộc Table A2 có thể tiếp cận, có tìm lại được bằng chứng cho các chủ đề thiết kế IRS của Ebert và cộng sự hay không?

## Bổ sung bản 2 sau rà soát

Đây là làm rõ tiêu chí sau khi biết kết quả, không phải protocol đăng ký trước. Bản 1 được giữ trong `versions/v1/`. Đọc lại đoạn dẫn chứng của toàn bộ 105 liên kết và rà hai cặp chưa tìm lại; không chỉ xem các cặp khác tác giả. Nhật ký `coding_audit.csv` ghi 107 quyết định và hash nguồn. Một nhãn từng khớp tác giả cũng được rút vì cùng tiêu chí chưa đáp ứng.

- Case-focused cần thể hiện vai trò học từ từng trường hợp; chỉ có ô nhập/lưu tường thuật chưa đủ.
- Competence đề cập người báo cáo hoặc điều tra, không tự bao gồm đội phát triển phần mềm.
- Shared ownership and accountability cần bằng chứng vai trò/trách nhiệm chung; tham vấn hoặc thu thập ý kiến riêng lẻ chưa đủ.
- Speed and adaptivity cần xử lý/phản hồi nhanh hoặc thích nghi với hiểu biết sự cố thay đổi; tùy chỉnh theo đơn vị chưa tự đủ.
- Standardization cần chuẩn về sự cố, báo cáo hoặc điều tra; kiểm định dạng dữ liệu đơn thuần chưa tự đủ.
- Management support cần liên hệ lãnh đạo/nguồn lực của tổ chức; hỗ trợ chính sách nhà nước chưa tự đủ.
- Impunity cần đổ lỗi/trừng phạt hoặc bảo vệ khỏi chúng; xấu hổ hay bị xem nhẹ không tự tương đương.

Ô `needs_more_evidence` là nhãn đã rút khỏi tập được hỗ trợ, khác với ô chưa đánh giá; cả hai đều chưa phải nhãn âm. Chưa có người đánh giá độc lập và chưa đọc/mã hóa đầy đủ mọi bảng/phụ lục.

## Phạm vi và cách mã hóa

- Khóa danh sách vào 37 record của `../published_corpus.csv`; không thay tài liệu thiếu bằng tài liệu gần tên. Đây là kiểm chứng trên corpus đã công bố, không phải tìm kiếm và sàng lọc độc lập.
- Khớp DOI hoặc tiêu đề chuẩn hóa; lưu nguồn, trạng thái truy cập và SHA256. Với PDF bổ sung, kiểm tra trang tiêu đề trước khi dùng làm bằng chứng.
- Một AI đọc các đoạn toàn văn và gán chủ đề theo nghĩa trong ngữ cảnh. Không dùng đếm từ khóa làm kết quả mã hóa. Đã biết 14 chủ đề của bài, nên đây là mã hóa diễn dịch, không phải tái phát hiện quy nạp hoặc đánh giá mù.
- Phần trích xuất hiện tại có mục tiêu; bảng, phụ lục và sách chưa được đọc đầy đủ không được coi là đã đánh giá toàn bộ. Mỗi liên kết có vị trí và diễn giải ngắn; bằng chứng trong nguồn tổng quan thường là tổng hợp thứ cấp.
- Đơn vị đối chiếu là cặp tài liệu–chủ đề. Nhiều đoạn cùng hỗ trợ một cặp chỉ tính một lần. Một đoạn có thể hỗ trợ nhiều chủ đề nếu mỗi nhãn có lý do riêng.
- Chỉ ghi `supported` khi có bằng chứng; ô chưa ghi nhận là `unassessed`, không phải `absent`. Chưa có cơ sở tính accuracy, kappa, hoặc tỷ lệ trùng toàn bộ ma trận.
- Sau khi lưu mã hóa mới, script mới ghép với Table A2. Không sửa nhãn chỉ để tăng mức khớp. Những khác biệt cần được thẩm định, không tự gọi là lỗi của tác giả.
- Ghi riêng các giới hạn hoặc kết quả trái với diễn giải đơn giản rằng báo cáo nhiều hơn luôn an toàn hơn. Không dùng chủ đề thiết kế làm bằng chứng nhân quả cho cybersecurity.

## Codebook vận hành

| Nhãn của Table A2 | Khi nào ghi nhận |
|---|---|
| Case-focused | Phân tích sâu tình huống/tường thuật và bối cảnh, học từ từng sự kiện |
| Competence | Kiến thức, đào tạo hoặc chuyên môn của người báo cáo/người phân tích |
| Confidentiality | Bảo vệ danh tính/nội dung; có thể gồm ẩn danh, nhưng hai khái niệm không đồng nhất |
| Ease of use | Giảm công sức, thời gian nhập, chi phí hoặc rào cản tiếp cận |
| Feedback | Thông báo xử lý, kết quả, bài học hoặc hành động cho người báo cáo/cộng đồng |
| Impunity | Giảm trừng phạt, đổ lỗi hoặc bảo vệ người báo cáo |
| Independence | Bộ phận thu thập/phân tích độc lập; không gán chỉ vì có giao diện riêng |
| Integration | Kết nối workflow, hệ thống dữ liệu hoặc chương trình cải tiến khác |
| Management support | Lãnh đạo hỗ trợ, cung cấp nguồn lực hoặc làm gương |
| Shared ownership and accountability | Các bên cùng tham gia thiết kế, chịu trách nhiệm hoặc sở hữu quy trình |
| Speed and adaptivity | Xử lý/phản hồi kịp thời hoặc điều chỉnh hệ thống theo bối cảnh |
| Standardization | Định nghĩa, phân loại, định dạng hoặc quy trình phân tích chung |
| System orientation | Xem xét nguyên nhân và sửa đổi cấp hệ thống, không chỉ lỗi cá nhân |
| Voluntariness | Vai trò hoặc đánh đổi của tham gia tự nguyện so với bắt buộc |

## Chỉ số được phép báo cáo

1. Số tài liệu tìm được toàn văn / 37; số tài liệu đã trích xuất bằng chứng / 37, tách riêng.
2. Số chủ đề có ít nhất một bằng chứng / 14. Đây là độ bao phủ theo codebook đã biết.
3. Số cặp được ghi nhận mới và số cặp cùng xuất hiện trong Table A2.
4. Số cặp của Table A2 trên tập tài liệu đã đọc có bằng chứng tìm lại; phần chưa tìm lại vẫn chưa kết luận.

Không đặt ngưỡng “thành công” sau khi xem số liệu. Không gọi việc chép đúng 209 liên kết công bố là kiểm chứng độc lập. Không loại tài liệu vì không truy cập được. Bản đánh giá của con người và một lượt mã hóa độc lập vẫn chưa có.

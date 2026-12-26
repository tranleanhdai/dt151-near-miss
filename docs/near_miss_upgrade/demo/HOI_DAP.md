# Câu hỏi phản biện và cách trả lời

## 1. Em modify cái gì?

“Em sửa điều kiện dùng dữ kiện để phân loại. Bản cũ nhận True/False rồi áp dụng định nghĩa. Bản mới xét thêm căn cứ của dữ kiện cần thiết, có thể hoãn kết luận và trả câu hỏi cần xác minh. Em giữ nguyên taxonomy đang vận dụng từ bài báo.”

## 2. Đây có phải chỉ thêm if/else không?

“Phần code dùng quy tắc đơn giản. Đóng góp em trình bày là quy trình xử lý thông tin chưa chắc chắn, tiêu chí kiểm căn cứ, giải thích quyết định và phép thử đối sánh có thể tái lập. Em chưa khẳng định đây là thuật toán mới trong toàn bộ nghiên cứu.”

## 3. Sao không dùng AI?

“Câu hỏi của em hiện là xử lý căn cứ khi dữ kiện được cung cấp, chưa phải trích dữ kiện từ văn bản. Dùng quy tắc giúp nhìn rõ vì sao kết luận thay đổi. Nếu thêm AI đọc tường thuật thì cần một bài toán và dữ liệu đánh giá riêng, nhất là lỗi trích xuất.”

## 4. Bản cũ đã có chưa đủ thông tin rồi mà?

“Đúng. Bản cũ trả chưa đủ thông tin khi trường cần thiết là null. Phần thêm là không coi một giá trị đã nhập chắc chắn là đã được xác minh. Trong demo bước 1 và 3, True/False giữ nguyên, chỉ căn cứ thay đổi.”

## 5. 72 xuống 0 có chứng minh bản mới tốt hơn không?

“Nó chứng minh bản mới tuân thủ bộ yêu cầu về căn cứ trên tập kiểm kỹ thuật này. Vì yêu cầu do project xây dựng, nó không phải chứng minh vượt trội ngoài thực tế. Em công khai cả tỷ lệ kết luận giảm, và chưa có thử người thật.”

## 6. So vậy có công bằng với bản cũ không?

“Đây là kiểm tra một yêu cầu mới mà baseline chưa được thiết kế để đáp ứng, nên không dùng để tuyên bố baseline kém về khoa học. Em giữ bản cũ để đo thay đổi hành vi, dùng cùng input và kiểm rằng nhãn trên các ca đủ căn cứ vẫn được giữ.”

## 7. Sao không luôn trả chưa đủ thông tin?

“Cách đó có thể tránh kết luận thiếu căn cứ nhưng không hỗ trợ quyết định. Em đo thêm tỷ lệ đưa kết luận và kiểm trường hợp đủ căn cứ. Demo bước 3–6 cho thấy hệ thống vẫn phân loại khi điều kiện cần thiết được đáp ứng.”

## 8. Ai xác minh căn cứ? Nếu người nhập bịa thì sao?

“Người phân tích xác minh theo quy trình tổ chức. Code chỉ kiểm metadata và nội dung căn cứ không rỗng, chưa kiểm tính đúng hoặc đủ của nó. Nếu người nhập bịa, công cụ vẫn có thể kết luận sai; đây là giới hạn quan trọng.”

## 9. Thế nào là tác động đáng kể?

“Phải gắn với tiêu chí tổ chức hoặc tình huống diễn tập, như dữ liệu nhạy cảm hay gián đoạn công việc quan trọng. Em không tự đặt một ngưỡng phổ quát. Nếu chưa biết tiêu chí hoặc bối cảnh, để thông tin chưa xác định và hỏi bổ sung.”

## 10. Làm sao biết chưa có tác động?

“Cần xác minh trong phạm vi tài sản và thời gian cụ thể. Không có log hoặc không thấy cảnh báo không tự chứng minh không có tác động. Các căn cứ đủ trong demo là giả định đã nêu rõ của tình huống, không phải kết quả điều tra thật.”

## 11. Vì sao có 189 ca? Có phải nhiều mẫu độc lập không?

“Đó là 27 archetype của project nhân 7 điều kiện. Các ca có liên hệ; em không coi chúng là quan sát độc lập, không dùng phép nhân này làm bằng chứng đủ cỡ mẫu cho thống kê người dùng.”

## 12. Ablation là gì? Kết quả nói lên điều gì?

“Em lần lượt bỏ bớt lớp kiểm tra để xem hành vi thay đổi. Bỏ yêu cầu căn cứ nhưng còn chặn mâu thuẫn thì có 63 kết luận chưa đạt hợp đồng. Bỏ cả hai thì là 72. Điều này giúp kiểm tra vai trò từng phần trong code, không phải kết quả thử người thật.”

## 13. Bài gốc có thuật toán này không?

“Không. Bài gốc cung cấp khái niệm và nguyên tắc thiết kế. Đây là phần vận dụng mở rộng của project; baseline cũng là hiện thực của project, không phải code của tác giả.”

## 14. Nếu thông tin chưa rõ thì bỏ qua sự cố à?

“Không. Chưa đủ thông tin là trạng thái phân loại, không phải kết luận an toàn. Vẫn phải tiếp nhận và xử lý theo quy trình ứng phó, nhất là khi nghi có tác động nghiêm trọng.”

## 15. Có làm thay đổi web cũ không?

“Phần cải tiến chạy độc lập bằng CLI. Nó không sửa database hay thay luồng web. Mục tiêu hiện tại là làm rõ phương pháp và đánh giá; có thể tích hợp sau nếu cần.”

## 16. Kết quả người thật đâu?

“Hiện chưa có. Em đã chuẩn bị bộ tình huống và protocol nhưng không đưa dữ liệu giả làm kết quả người dùng. Kết luận hiện tại dừng ở hiện thực và kiểm chứng kỹ thuật.”

## 17. Cho xem code hoặc chạy lại một tình huống khác?

Mở `experiments/near_miss_upgrade/decision.py`, giải thích thứ tự focus → tác động thực tế → tiềm năng. Dùng `--case 4 --auto` để cho thấy khi đã xác nhận tác động thì không cần thông tin tiềm năng. Nếu muốn nhập JSON mới, dùng `scripts/assess_near_miss.py <đường-dẫn-file.json>`; không sửa các artifact của run đã lưu.

## 18. Kết luận được phép mạnh nhất là gì?

“Bản cải tiến thực hiện đúng hợp đồng kiểm căn cứ trên bộ tình huống tổng hợp đã xây dựng, giữ nhãn trên các ca đủ căn cứ và chỉ rõ yêu cầu thông tin ở các ca chưa đủ. Chưa thể kết luận lợi ích thực tế hoặc độ chính xác khái quát.”

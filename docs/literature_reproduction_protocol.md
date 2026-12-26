# Protocol chuẩn bị tái lập phương pháp tổng quan của paper

**Cập nhật 12/10/2026:** đã dựng lại Table A2 và chạy tìm kiếm điều chỉnh trên Europe PMC. Xem [kết quả thực thi](literature_reproduction_results.md). Chưa hoàn tất screening/coding độc lập. Phần dưới là protocol ban đầu, không phải nhật ký thực thi.

Nguồn: [Ebert et al., Methodology](https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596). Bài mô tả review-of-reviews, tìm ở Web of Science, Scopus, IEEE Xplore, ACM Digital Library; xét tiếng Anh, không đặt giới hạn năm tìm kiếm; thêm snowballing qua Google Scholar. Corpus xuất bản mô tả 33 review y tế, 4 hàng không và hai sách tham khảo. Dự án chưa thu lại corpus đó.

## Các bước có thể làm tiếp khi có quyền truy cập nguồn

1. Lưu chính xác chuỗi truy vấn, tên database, trường tìm title/abstract/keywords, filter review, ngày chạy và số record trả về. Với IEEE/ACM cần ghi việc thêm từ review theo bài. Không suy luận số lượng từ search engine tổng quát thành số WoS/Scopus.
2. Export metadata thực tế (DOI, title, abstract, publication type, language, source database), giữ file gốc/checksum. Loại trùng theo DOI đã chuẩn hóa rồi kiểm title/year.
3. Hai người sàng lọc độc lập nếu có nguồn lực; ghi include/exclude/uncertain cùng lý do và giải quyết bất đồng. Thêm reviewer là thay đổi protocol của dự án, không tuyên bố đó là chính xác cách tác giả gốc đã làm.
4. Xét công trình về IRS nói chung; ghi lý do loại nghiên cứu một IRS cụ thể hoặc chỉ phân tích dữ liệu incident, theo tiêu chí trong paper. Không gộp thiếu toàn văn thành không đạt chất lượng.
5. Ghi full-text access và snowballing forward/backward theo từng record. File flow counts phải tính từ record thật; các ô chưa có dữ liệu để null, không 0.
6. Mã hóa chủ đề có evidence locator và trích đoạn được phép, so với 14 chủ đề đã xuất bản. Phân biệt mã nảy sinh từ dữ liệu mới với mã lấy sẵn từ Table 2; dùng sẵn codebook là deductive adaptation, không phải lặp nguyên bước inductive coding.
7. Báo cáo khác biệt corpus theo thời điểm, khả năng truy cập, ngôn ngữ và database. Không ép số tài liệu của lượt mới bằng 37 bằng cách loại thêm để khớp bài.

## Biểu mẫu record đề xuất

| Trường | Nội dung cần thu thực tế |
|---|---|
| record_id, DOI, title, year | Định danh bài thật |
| source_database, query_id, search_date | Nguồn và lần truy vấn |
| abstract_decision, reason, reviewer | Kết quả sàng lọc metadata |
| full_text_available, full_text_decision | Truy cập và sàng lọc toàn văn |
| theme_code, evidence_locator, interpretation | Mã hóa có dẫn trang/đoạn |
| disagreement, resolution | Bất đồng và cách giải quyết |

Đã thu record thật bằng nguồn thay thế, xem báo cáo kết quả và manifest. Không tính trust, accuracy hoặc p-value từ các ô mẫu. Chưa tái lập toàn bộ quy trình nguồn gốc; kết quả dựng bảng và tìm kiếm điều chỉnh được báo cáo riêng.

# Ma trận đối chiếu

> Cập nhật 24/10/2026: ma trận hiện hành và lệnh chạy ở [selective_reproduction.md](selective_reproduction.md). Bảng bên dưới giữ như mốc ban đầu: mô tả “chưa chạy tìm kiếm/chưa có mã hóa” đã cũ. Hiện đã có tìm kiếm điều chỉnh 421 record, 13 toàn văn và trích có mục tiêu trên 11 tài liệu; chưa tái lập độc lập toàn bộ phương pháp gốc.

Nguồn gốc: [Ebert et al. (2025), tyaf019](https://doi.org/10.1093/cybsec/tyaf019). Không có hạng mục nào được tự nhận là tái lập đầy đủ chỉ vì triển khai được code.

| Paper Component | Original Method | Original Result | Our Implementation | Evaluation Method | Reproduction Status |
|---|---|---|---|---|---|
| Literature search | Review-of-reviews, 4 databases, snowballing | Corpus được mô tả trong Methodology | Đọc và phân tích bài; chưa chạy lại tìm kiếm | Đối chiếu toàn văn | Not reproduced |
| Thematic analysis | Initial coding, team revision, MaxQDA | 14 chủ đề Table 2 | Liên kết thiết kế với các chủ đề | Review code và tài liệu | Adapted |
| Original coding artifacts | Không có artifact được tải/kiểm chứng trong phiên | Chưa kiểm chứng khả năng chạy lại mã hóa | Không tạo mã hóa giả | Cần truy cập corpus và codebook | Not verifiable |
| Reporting taxonomy | Swiss Cheese Model + thuật ngữ cybersecurity | Table 1, threat/latent factors/impact | Định nghĩa near miss, taxonomy vận hành 7 nhóm | Test taxonomy và review chuyên gia còn thiếu | Adapted |
| Confidentiality | Tổng hợp và thảo luận định tính | Khuyến nghị bảo mật, đánh đổi ẩn danh | Không tên/email; token hash; quyền truy cập | Negative tests, threat model | Adapted |
| Feedback | Tổng hợp và thảo luận | Phản hồi giúp học từ báo cáo | B tra cứu và nhận phản hồi public | Integration test và scripted runner | Adapted |
| Ease of use | Chủ đề từ tài liệu | Giảm rào cản báo cáo | Form tiếng Việt có hướng dẫn | Kiểm tra HTTP; chưa usability study | Adapted |
| Case-based learning | Học từ từng trường hợp | Khuyến nghị học ở cấp hệ thống | Mô tả sự việc, ghi chú xử lý, lịch sử | Demo một trường hợp; chưa đo thay đổi tổ chức | Adapted |
| Independence / impunity | Cơ chế tổ chức và quản trị | Khuyến nghị độc lập và không trừng phạt | Nêu rõ giới hạn của demo | Cần nghiên cứu thực địa/chính sách | Not reproduced |
| A/B completeness | Không có phép đo tương ứng được xác định trong paper | Không có giá trị gốc để so sánh | Metric mới; cùng validator A/B | 3 seed kỹ thuật ghép cặp | Adapted |
| Trust score | Không có khảo sát Likert tương ứng được xác định | Không có giá trị gốc để tái lập | Khảo sát 5 mục, chờ phiên thật | Chỉ dữ liệu verified_real | Not reproduced |
| Reduction of real incidents | Không phải thử nghiệm can thiệp trong bài | Không chứng minh quan hệ nhân quả này | Không khẳng định giảm sự cố thật | Cần nghiên cứu dọc | Not reproduced |

Các trạng thái cho phép: Reproduced, Partially reproduced, Adapted, Not reproduced, Not verifiable. Dự án hiện chủ yếu ở mức Adapted; việc không dùng hai trạng thái đầu phản ánh phạm vi bằng chứng, không phải thiếu code.

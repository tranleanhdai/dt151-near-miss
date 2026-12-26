# Trang đối chiếu nghiên cứu — 18/10/2026

Ứng dụng có thêm `/dashboard/research/`, truy cập bằng mục **Đối chiếu bài báo** sau khi đăng nhập tài khoản nhân viên có quyền xem báo cáo.

Trang đọc trực tiếp snapshot tại `literature/original_corpus/`: 37 tài liệu gốc, 12 toàn văn, 11 tài liệu được trích bằng chứng có mục tiêu, 95 liên kết được giữ sau rà soát. Có bộ lọc văn bản/chủ đề, phân trang, liên kết nguồn, vị trí bằng chứng, 12 quyết định cần bổ sung bằng chứng hoặc chưa giải quyết và tình trạng truy cập từng tài liệu.

Số liệu nghiên cứu tách khỏi dữ liệu mô phỏng của ứng dụng. 423 ô chưa kết luận không trở thành nhãn âm. Trang không công bố độ chính xác hay phần trăm hoàn thành. Nếu thiếu dữ liệu hoặc tổng số bằng chứng không khớp bản tổng hợp, trang trả trạng thái 503 thay vì hiển thị số liệu không đồng bộ.

Kiểm tra ngày 18/10/2026: `python -m pytest -q` đạt **60 tests**, gồm kiểm tra mới về quyền truy cập, lọc, phân trang, escape đầu vào và thiếu dữ liệu; `python manage.py check` không báo lỗi. Chưa kiểm thử giao diện trang mới bằng trình duyệt thực trong lượt này.

Phần nghiên cứu còn tiếp tục: đọc/mã hóa đầy đủ tài liệu đã có, tìm 25 toàn văn còn thiếu, kiểm định bởi người độc lập. Trang mới giúp kiểm tra và trình bày kết quả hiện có; không thay thế những bước nghiên cứu đó.

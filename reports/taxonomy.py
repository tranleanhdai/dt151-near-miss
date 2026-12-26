"""Operational categories authored for DT151, not the taxonomy verbatim in the paper."""
CATEGORIES = [
    ('phishing', 'Phishing', 'Thư giả mạo yêu cầu thao tác; chưa nhập thông tin hoặc đã ngăn hậu quả.'),
    ('suspicious_link', 'Suspicious Link', 'Liên kết đáng ngờ được phát hiện trước khi gây hại.'),
    ('unauthorized_access', 'Unauthorized Access Attempt', 'Nỗ lực truy cập ngoài quyền hạn được ngăn chặn.'),
    ('misconfiguration', 'Misconfiguration', 'Cấu hình sai có nguy cơ lớn, phát hiện trước khi hậu quả xảy ra.'),
    ('data_exposure', 'Data Exposure Risk', 'Nguy cơ lộ dữ liệu; chưa xác nhận thiệt hại.'),
    ('suspicious_auth', 'Suspicious Authentication', 'Đăng nhập bất thường cần xem xét.'),
    ('other', 'Other', 'Quan sát khác; mô tả hoàn cảnh để người xử lý phân loại.')]
SEVERITIES = [('low', 'Thấp'), ('medium', 'Trung bình'), ('high', 'Cao'), ('critical', 'Rất cao')]
STATUSES = [('submitted', 'Đã tiếp nhận'), ('under_review', 'Đang xem xét'), ('classified', 'Đã phân loại'), ('action_required', 'Cần hành động'), ('resolved', 'Đã xử lý'), ('closed', 'Đã đóng')]
TRANSITIONS = {a[0]: [b[0]] for a, b in zip(STATUSES, STATUSES[1:])}
TRANSITIONS['closed'] = []

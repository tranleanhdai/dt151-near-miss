# Từ điển dữ liệu synthetic v1.0.0

CSV UTF-8, header, dấu phẩy, newline theo csv writer; thời gian ISO 8601 có timezone UTC. Một dòng là tình huống giả lập, không phải người tham gia hay sự cố có thật.

| Trường | Kiểu / miền | Ý nghĩa |
|---|---|---|
| event_id | chuỗi duy nhất | S{seed}-{category}-{index}; không chứa danh tính |
| event_type | enum 5 nhóm | Nhóm vận hành dùng để sinh kịch bản |
| title | 5–160 ký tự | Tên ngắn, có chỉ số tình huống |
| description | 20–4000 ký tự | Tình huống tự soạn, nhãn SYNTHETIC, hoàn cảnh ngăn hậu quả |
| occurred_at | ISO 8601 UTC | Thời điểm giả lập trong năm 2025 |
| severity | low/medium/high/critical | Độ lớn nguy cơ tiềm tàng; không phải mức thiệt hại đã xảy ra |
| expected_category | enum | Nhãn do generator đặt; không phải gold standard do chuyên gia độc lập |
| expected_required_fields | JSON array trong CSV | title, description, category, occurred_at, severity |
| is_near_miss | true | Giả định của kịch bản; chưa được hội đồng chuyên gia thẩm định |
| source_type | synthetic | Không nhập sự cố thật |
| generator_version | 1.0.0 | Phiên bản quy tắc generator |
| seed | 42/123/2026 | Seed của random.Random |

Mỗi seed gồm Phishing 80, Unauthorized Access 50, Misconfiguration 60, Suspicious Link 50, Other 60. Hai nhóm giao diện bổ sung không có mẫu synthetic trong cấu hình này. Manifest ghi SHA-256 trên bytes CSV, thời điểm tạo UTC, số dòng, trùng id, trùng toàn dòng, ô thiếu và phân bố.

Tình huống cùng nhóm dùng mẫu ngôn ngữ chung. Không trùng toàn dòng không đồng nghĩa 300 tình huống độc lập về ý nghĩa. Seed thay đổi thứ tự, mức nguy cơ, thời gian và môi trường; không tạo 900 người dùng độc lập. Không có nguồn ngoài hoặc PII thật.

Runner cố ý làm sai 60/300 payload (30 thiếu mô tả, 30 sai ngày) sau khi đọc dataset nguyên vẹn. Các biến thể nhận cùng payload theo chỉ số. CSV nguyên gốc vẫn đầy đủ, có thể kiểm checksum trước khi chạy.

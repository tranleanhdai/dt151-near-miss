# Threat model và giới hạn triển khai

## Tài sản và ranh giới

Tài sản: nội dung báo cáo, phản hồi nội bộ, mã tra cứu dạng bearer secret, tài khoản analyst, integrity của workflow và số liệu nghiên cứu. Tác nhân: khách ngoài, người giữ mã, nhân viên có quyền, người vận hành máy/proxy, người đánh cắp DB hoặc máy người báo cáo. Ranh giới: trình duyệt → Django → SQLite; khu dashboard có auth; các artifact synthetic tách DB ứng dụng. MVP chỉ thử nghiệm cục bộ.

| Đe dọa | Kiểm soát đã triển khai | Kiểm chứng / phần còn lại |
|---|---|---|
| XSS nội dung tự do | Django autoescape, CSP self, không safe HTML | Test script bị escape; chưa browser audit đầy đủ |
| CSRF | Middleware + token mọi form POST | Negative 403 và E2E CSRF bật |
| SQL injection | ORM, form validation, không raw SQL đầu vào | Test token SQLi không tra cứu được |
| Đoán mã | secrets.token_urlsafe(32), SHA-256 unique, giới hạn 30/phút/địa chỉ | Test nhiều client cùng địa chỉ vẫn bị giới hạn |
| Mã lọt URL/log | Lookup POST, không query token, password input, no-store, referrer same-origin | Không gửi referrer sang site ngoài; test GET token không trả báo cáo; không export token |
| Spam | Giới hạn 20 submit/phút/địa chỉ; giới hạn độ dài và body | Test 429, input quá dài; không chống bot phân tán |
| Xem dashboard trái phép | Đăng nhập + is_staff + view permission; change permission khi ghi | Test anonymous, staff thiếu quyền, read-only |
| Phản hồi nội bộ bị lộ | Lookup chỉ B, chỉ visibility=public | Test internal không xuất hiện; metrics không tính internal |
| Bỏ qua workflow | Transition whitelist, transaction; Django admin report chỉ đọc | Test nhảy trạng thái bị từ chối, rollback |
| Nội dung tiết lộ PII | Không yêu cầu PII; nhắc trước gửi; từ chối regex email/password/token | Regex không nhận diện mọi tên/địa chỉ/điện thoại; cần review thủ công |
| Metadata và analytics | Không CDN/analytics/remote font, không IP trên report | Hạ tầng ngoài app vẫn có thể ghi IP; không cam kết ẩn danh tuyệt đối |
| Insider misuse | Quyền view/change, audit trạng thái, tách phản hồi | Admin/DB operator vẫn có khả năng truy cập; audit chưa chống sửa và chưa ghi actor |
| Survey spam / số liệu giả | Khảo sát chưa xác minh không vào trust metric | Người phụ trách phải xác minh phiên thực tế; chưa có người tham gia thật |
| Mất secret cấu hình | .env ignored, secret ngẫu nhiên local, không in/log | Bảo vệ filesystem, backup và rotation do người triển khai phụ trách |

## Rate limit và quyền riêng tư

App dùng HMAC-SHA256(secret, purpose + cửa sổ phút + REMOTE_ADDR), không tin X-Forwarded-For, không lưu địa chỉ thô. Bucket tách rời report, hết hạn sau 120 giây và được xóa ở lần request giới hạn tiếp theo; không phải cơ chế tự xóa theo lịch khi server rảnh. DB transaction và increment tránh mất cập nhật trong luồng thường; SQLite đã có kiểm tra local nhiều writer đồng thời, số đo và giới hạn ở docs/qa_results.md. Khi sau reverse proxy, không lấy IP client đúng cách sẽ gom người dùng thành một bucket. Cần cấu hình proxy đáng tin và kiểm thử riêng trước triển khai.

Rate limiting không làm token dễ đoán hơn hoặc chứng minh chống DDoS. Có thể bị bypass bằng phân tán địa chỉ; NAT có thể gây từ chối nhầm. Cửa sổ cố định cho phép burst sát ranh giới. Trong MVP local đây là kiểm soát giảm lạm dụng, không phải bảo vệ perimeter hoàn chỉnh.

Kiểm tra mở rộng đã phát hiện SQLite lock khi có nhiều writer. Cấu hình hiện dùng transaction_mode=IMMEDIATE, đã kiểm 1/5/10 worker trong local HTTP; xem `docs/qa_results.md` để đọc số đo trước/sau và giới hạn. Chính sách referrer đổi từ no-referrer sang same-origin để Edge không gửi Origin:null khi POST trên HTTP local. CSRF vẫn bật và vẫn từ chối origin lạ/null. Không nới trusted origins để né lỗi.

## Mã tra cứu

32 byte ngẫu nhiên tương đương entropy thiết kế 256 bit; biểu diễn URL-safe thường dài 43 ký tự. Không phải UUID public_id: UUID không dùng để lấy báo cáo công khai. SHA-256 phù hợp băm bí mật entropy cao; không áp dụng kết luận này cho mật khẩu do người dùng chọn. Người có mã có quyền đọc nên phải coi mã như thông tin bí mật. Mã A được sinh để giữ cấu trúc lưu trữ đồng nhất nhưng không được trả ra và không có lookup A.

Không có account recovery; không lưu token plaintext trong session, DB, raw experiment hay log. Nội dung success chứa token một lần và không cache; refresh POST có thể gửi một báo cáo mới. Tính idempotency khi gửi form là hướng cải tiến, chưa triển khai.

## Điều kiện trước production

Local `.env` bật DEBUG để demo. Production phải đặt DEBUG=0, secret riêng, allowed hosts cụ thể, TLS và secure cookies; mặc định production bật SSL redirect, HSTS và cookie secure. `check --deploy` chỉ kiểm cấu hình, không xác minh TLS thực tế. Cần thêm bảo vệ admin login trước brute force (reverse proxy hoặc cơ chế chuyên biệt), backup mã hóa, retention/xóa dữ liệu theo chính sách, audit actor, giám sát an toàn không ghi body/token và đánh giá độc lập. Không triển khai demo lên Internet như một dịch vụ báo cáo thật.

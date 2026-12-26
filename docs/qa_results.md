# Báo cáo kiểm tra kỹ thuật mở rộng DT151

Thời điểm tổng hợp: 2026-10-12T10:57:07.621371+07:00. Trạng thái các kiểm tra tự động: **passed**.

## Kết quả chính

- Pytest: **57 test đạt**, không thất bại/lỗi.
- Edge 155.0.4283.45: **15 kiểm tra đạt**, 0 lỗi browser ghi nhận.
- A/B chuẩn sau sửa: **1800 lượt**, **0 lỗi hệ thống**. Từ chối validation chủ đích được giữ tách biệt.
- Tái lập A/B trên DB mới: **passed**, 1800 bản ghi được đối chiếu.
- Load HTTP sau sửa: **540 lượt / 18 ca**, **0 lỗi**, số bản ghi khớp số nhận: **True**.
- Survey trong browser QA là giả lập, chưa xác minh, chỉ tồn tại trong DB scratch. **Trust Score = Not Available**.

## Hai lỗi thật đã phát hiện và sửa

### 1. Browser form bị CSRF 403 trên HTTP local

Edge gửi `Origin: null` khi form chịu `Referrer-Policy: no-referrer`. Server từ chối đúng theo kiểm tra Origin, khiến người dùng không gửi được form dù Django test client trước đó đạt. Bằng chứng được giữ tại `docs/qa/browser-csrf-diagnosis.json`.

Đổi chính sách sang `same-origin` ở settings và middleware. Browser giữ ngữ cảnh cùng origin; không gửi referrer đến site ngoài. Không tắt CSRF, không thêm `null` vào trusted origins. Regression test kiểm origin đúng được nhận, origin lạ và null vẫn 403. Kiểm browser thật đã xác nhận gửi A/B, clipboard, đăng nhập và feedback.

### 2. SQLite bị khóa khi nhiều yêu cầu cùng ghi

Lượt đầu: **87/540** lỗi task. Lượt chẩn đoán độc lập: **92/540** lỗi; log exception được rút gọn xác nhận `OperationalError: database is locked`, không ghi nội dung request hay mã tra cứu.

Đổi SQLite transaction mode sang `IMMEDIATE` để transaction xin quyền ghi ngay khi bắt đầu, tránh nâng read lock sang write lock ở giữa transaction. Giữ timeout 30 giây; không retry giấu lỗi hoặc bỏ qua request thất bại. Sau sửa, cùng protocol đạt **0/540** lỗi. Điều này không chứng minh SQLite chịu được mọi tải; write vẫn được tuần tự hóa.

![Lỗi trước/sau](qa/load_errors.png)

## Kết quả tải đồng thời sau sửa

| Variant | Worker đồng thời | Lượt | Lỗi | P50 (ms) | P95 (ms) | Max (ms) |
|---|---:|---:|---:|---:|---:|---:|
| A | 1 | 90 | 0 | 57.8 | 63.2 | 67.7 |
| A | 5 | 90 | 0 | 90.4 | 249.1 | 423.7 |
| A | 10 | 90 | 0 | 126.7 | 523.1 | 727.8 |
| B | 1 | 90 | 0 | 62.2 | 94.2 | 98.2 |
| B | 5 | 90 | 0 | 124.6 | 340.7 | 937.6 |
| B | 10 | 90 | 0 | 227.0 | 878.4 | 1024.6 |

Mỗi hàng tổng hợp ba seed, 30 lượt/seed. P50/P95 tính trên thời gian task thực tế của 90 lượt, dùng mô tả kỹ thuật, không suy luận người dùng. A gồm GET form và POST; B thêm lookup. Không so thời gian này như hai tác vụ có chi phí ngang nhau.

![Latency tải](qa/load_latency.png)

Protocol định trước: `experiments/configs/load_protocol.json`. Raw và summary trước sửa/chẩn đoán/sau sửa nằm trong `experiments/load_results/`. Mỗi summary có checksum source và protocol. Toàn bộ dữ liệu synthetic, không thay đổi DB demo. Chạy trên threaded runserver loopback, không phải máy chủ production.

Để đo tranh chấp ghi thay vì bị giới hạn ngay ở địa chỉ loopback chung, QA capacity nâng threshold submit/lookup trong settings riêng. **Không tắt công việc DB của rate limiter** và không thay giới hạn của ứng dụng thật. Giới hạn thật được kiểm riêng trong pytest. Vì vậy 540 lượt tải không chứng minh server production sẽ chấp nhận 540 lượt từ một IP trong một phút.

## Browser và giao diện

Đã kiểm gửi B → lấy/copy mã → lookup → admin login → phản hồi → lookup lại; gửi A không có mã; survey giữ chưa xác minh; sáu chart load được. Desktop viewport 1440×1000 và mobile viewport 390×844. Không tràn ngang ở home, form B, lookup, survey trong viewport mobile. Screenshot home/form desktop và mobile đã được xem để kiểm bố cục. Đây là giả lập viewport Edge, chưa phải Safari/Firefox hoặc điện thoại vật lý.

Ảnh nằm trong `docs/qa/`: home-desktop.png, home-mobile.png, form-desktop.png, form-mobile.png, analyst-desktop.png, feedback-desktop.png, experiments-desktop.png và các trang mobile khác. Không chụp màn hình chứa token tra cứu hoặc mật khẩu. Server QA dừng sau mỗi script.

## Phạm vi kết luận

Có bằng chứng tốt hơn cho tính đúng của luồng demo và độ ổn định ở tải local đã thử. Không tuyên bố không còn lỗi, production-ready hoặc B cải thiện trust/usability. Chưa có khảo sát thật, expert labeling, đo tác động tổ chức, external pentest, kiểm tải kéo dài hay nhiều máy. Kết quả trước sửa được giữ đầy đủ, không thay bằng các lượt đẹp sau sửa.

## Chạy lại

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-qa.txt
.venv\Scripts\python.exe scripts/verify_browser.py
.venv\Scripts\python.exe scripts/run_load_test.py --label my_new_run
.venv\Scripts\python.exe scripts/run_quality_gate.py
```

Edge cần được cài trên máy; Playwright dùng channel msedge, không cần tải browser riêng. Load label phải mới để không ghi đè bằng chứng cũ. Quality gate chạy tuần tự kiểm tra, A/B, tái lập và xuất báo cáo; không sửa hoặc reset database demo.

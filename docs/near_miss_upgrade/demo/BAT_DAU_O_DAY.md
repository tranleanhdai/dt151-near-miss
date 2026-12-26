# Demo cuối kỳ DT151 — mở file này trước

Gói demo ngày 30/11/2026. Nội dung: từ tái hiện có chọn lọc bài báo sang mở rộng quy trình nhận diện near-miss có kiểm tra căn cứ. Không cần web, tài khoản hay Internet.

## Cách trình bày dễ nhất

1. Mở [lời trình bày 7–8 phút](LOI_TRINH_BAY.md) trên máy hoặc điện thoại để tập nói.
2. Trong thư mục gốc `dt151-near-miss`, nhấp đúp **DEMO_CUOI_KY.cmd**.
3. Cửa sổ hiện từng tình huống. Nói xong một bước thì nhấn Enter để qua bước sau. Gõ q rồi Enter nếu muốn dừng.
4. Sau sáu tình huống, chương trình hiện bảng kết quả. Kết thúc bằng đóng góp, đánh đổi và giới hạn.

Launcher dùng Python có sẵn trong project, hoặc `py -3` nếu không có venv. Demo chỉ cần thư viện chuẩn Python, không khởi động Django, không sửa database, không gửi dữ liệu ra ngoài. Khi mang sang máy khác vẫn cần có Python 3.10 trở lên và các file project liên quan; file CMD không phải chương trình độc lập đã đóng gói Python.

Phóng to terminal bằng Ctrl + lăn chuột nếu máy hỗ trợ. Chỉ cần chiếu cửa sổ demo; không mở toàn bộ source để giải thích từ đầu. Trước buổi trình bày, chạy một lần trên chính máy sẽ sử dụng.

## Các lệnh dự phòng

Nếu mở bằng terminal, đứng trong thư mục gốc project:

```powershell
.venv\Scripts\python.exe scripts\demo_near_miss_upgrade.py
```

Chạy liền toàn bộ, không chờ Enter:

```powershell
.venv\Scripts\python.exe scripts\demo_near_miss_upgrade.py --auto
```

Chỉ hiện bước 3 khi thầy yêu cầu quay lại:

```powershell
.venv\Scripts\python.exe scripts\demo_near_miss_upgrade.py --case 3 --auto
```

Nếu máy không chạy được Python, mở [bản kết quả demo đã chạy](DEMO_DA_CHAY.txt) và trình bày đúng là bản lưu từ lần chạy kiểm chứng, không gọi là demo trực tiếp. [Bản tóm tắt một trang nội dung](TOM_TAT.md) dùng khi thầy chỉ cho vài phút. [Câu hỏi phản biện](HOI_DAP.md) dùng để tập trước.

## Nhịp trình bày

| Thời gian dự kiến | Việc làm |
|---|---|
| 0:00–1:15 | Giới thiệu bài gốc, phần cũ và vấn đề cụ thể |
| 1:15–2:00 | Giải thích phần cải tiến |
| 2:00–4:30 | Demo bước 1–4; bước 5–6 nói ngắn |
| 4:30–6:00 | Bảng kết quả và đánh đổi |
| 6:00–7:30 | Đóng góp, giới hạn và kết luận |

Nếu chỉ có 3 phút: nói đoạn mở đầu rút gọn trong TOM_TAT.md, chạy bước 1 và 3, đọc hai dòng baseline/guided trong bảng kết quả, kết thúc bằng giới hạn. Không cần chờ xin ý kiến thầy trước khi thực hiện demo này.

## Trước khi vào phòng

- Tập phân biệt: “chưa xác minh tác động” khác “đã xác minh không có tác động”. Đây là trọng tâm.
- Nhớ ba con số: 189 ca tổng hợp; 72 → 0 kết luận chưa đạt yêu cầu căn cứ; 84,1% → 46,0% tỷ lệ đưa kết luận.
- Không nói “độ chính xác tăng lên 100%”, “AI đọc log”, “tự phát hiện mâu thuẫn” hoặc “đã thử người dùng”. Những việc đó chưa được chứng minh/triển khai.
- Các tình huống demo chỉ minh họa; số 189 đến từ tập thực nghiệm riêng đã lưu, không từ sáu bước demo.

## Nếu thầy yêu cầu xem bằng chứng

- Quy tắc mới: `experiments/near_miss_upgrade/decision.py`, hàm `assess`.
- Baseline giữ nguyên: `experiments/paper_alignment/scenarios.py`, hàm `classify`.
- Protocol kỹ thuật: `experiments/configs/near_miss_upgrade_protocol.json`.
- Đầu vào và dự đoán từng ca: `experiments/near_miss_upgrade_results/upgrade_20261129_v1/cases.json` và `predictions.json`.
- Báo cáo tổng hợp: [report.md](../../../experiments/near_miss_upgrade_results/upgrade_20261129_v1/report.md).
- Log kiểm thử demo: [demo-test-results.xml](demo-test-results.xml); [kiểm tra demo](demo-verification.json).

Demo xác minh checksum của run đã lưu trước khi trình bày bảng số. Nếu có cảnh báo checksum, giữ bản kết quả lịch sử, kiểm tra thay đổi rồi chạy lại thí nghiệm với label mới; không sửa checksum để bỏ qua lỗi.

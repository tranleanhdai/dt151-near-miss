# Kiểm chứng M0 và M1 trên VCDB

Bộ dữ liệu: VCDB commit `2c5d47e`. 11.158 sự cố; SHA-256 `e8a3c7d33adc…`.
Nhãn VCDB: {'Confirmed': 11049, 'Suspected': 101, 'Near miss': 8}. Nhãn chỉ dùng để chấm, không đưa vào mô hình.

## Kết quả chính (Potentially = "chưa có tác động" nhưng chưa xác minh)

| Mô hình | Near-miss dự đoán | Đúng nhãn Near miss | Near-miss trên bản ghi Confirmed/Suspected | Near-miss khi VCDB chỉ ghi Potentially | Tỷ lệ đưa kết luận |
|---|---|---|---|---|---|
| M0 | 1939 | 3/8 | 1936 | 1918 | 89,5% |
| M1 | 21 | 3/8 | 18 | 0 | 72,3% |

Số bản ghi M1 đổi kết luận so với M0: 1918.

## Biến thể độ nhạy (Potentially = chưa biết)

M0 near-miss: 21; M1 near-miss: 21; số bản ghi khác nhau: 0.

## Giới hạn

- Chỉ 8 bản ghi có nhãn Near miss, nên không báo cáo recall dạng phần trăm.
- VERIS "Confirmed" là sự cố đã xác nhận, không đồng nghĩa với "tác động đáng kể" theo Table 1 của Ebert.
- Quy tắc chuyển trường do DT151 đặt sau khi xem phân bố trường, không tinh chỉnh theo điểm số.
- M2 không áp dụng: mỗi sự cố chỉ có một bản ghi nguồn.

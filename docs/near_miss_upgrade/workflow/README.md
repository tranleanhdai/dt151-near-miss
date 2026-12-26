# Quy trình căn cứ V2 — 07/12/2026

Theo yêu cầu đã chốt: không tổ chức thử nghiệm người thật. Phạm vi bàn giao là phần mềm, thực nghiệm kỹ thuật trên tình huống tổng hợp và demo bảo vệ. Bộ phiếu cũ chỉ là tài liệu dự kiến lịch sử, không phải việc bắt buộc còn chờ hoàn thành.

## Mở demo

Nhấp đúp `DEMO_CAN_CU_V2.cmd` ở thư mục gốc project. Nhấn Enter để chuyển bước. Demo cũ `DEMO_CUOI_KY.cmd` vẫn dùng để giới thiệu so sánh V1 với baseline.

```powershell
.venv\Scripts\python.exe scripts\evidence_workflow.py --demo --auto
```

Demo V2 gồm 7 bước của cùng một hồ sơ giả lập:

| Bước | Diễn biến | Kết quả |
|---|---|---|
| 1 | Xác định đối tượng là sự kiện | Hỏi về tác động thực tế |
| 2 | Người gửi khai chưa có tác động, chưa rà soát | Tiếp tục yêu cầu căn cứ |
| 3 | Bổ sung căn cứ đã rà soát về chưa có tác động | Chuyển sang hỏi tác động tiềm tàng |
| 4 | Bổ sung căn cứ về khả năng gây hại đáng kể | Near-miss |
| 5 | Nguồn đến muộn khai đã có tác động trong cùng context | Tự phát hiện đối lập, tạm chưa kết luận |
| 6 | Người phân tích xác định nguồn gắn nhầm, rút có lý do | Near-miss; vẫn giữ nguồn bị rút trong lịch sử |
| 7 | Có tác động ở máy khác | Loại căn cứ khác phạm vi khỏi đánh giá hiện tại |

## Đóng góp và nguyên tắc

V1 đọc `supported/unverified/conflicting` do người nhập. V2 lưu nhiều căn cứ rồi tự tính trạng thái từng dữ kiện và gọi lại bộ phân loại V1. Các kết quả lịch sử V1 không bị sửa.

Mỗi căn cứ có ID, nguồn, thời điểm quan sát, nội dung căn cứ, trường dữ kiện, giá trị, trạng thái đã được người phân tích rà soát (`reviewed`), ID báo cáo, phạm vi và cửa sổ đánh giá. Nội dung căn cứ chỉ được lưu/hiển thị, không được AI đọc hiểu.

- Chỉ đối chiếu context trùng hoàn toàn: `report_id`, `scope`, `window`. Chuỗi window là mã khoảng thời gian do người phân tích chuẩn hóa; chương trình không suy luận khoảng giao nhau hoặc tên đồng nghĩa.
- Hai giá trị đã biết trái nhau tạo trạng thái mâu thuẫn, kể cả một nguồn chưa được rà soát. `null` là chưa biết, không phải False.
- Cần ít nhất một căn cứ đã rà soát và không có nguồn đối lập để một dữ kiện được dùng. Không cộng điểm hay bỏ phiếu theo số nguồn; bản sao nguồn không tạo độ tin cậy cao hơn.
- Chỉ hỏi trường đang chặn nhánh quyết định. Tác động đáng kể đã xảy ra thì không chờ đánh giá khả năng tiềm tàng. Mâu thuẫn ở trường chưa cần cho nhánh vẫn hiển thị trong bảng fields.
- Sửa sai bằng sự kiện `withdraw` có người thực hiện, thời điểm và lý do; ID cũ không tái sử dụng. Sau đó có thể thêm căn cứ mới. Mỗi sự kiện tạo một revision với kết luận trước/sau, câu hỏi và ID căn cứ.
- Thời điểm nhập sự kiện phải không giảm, có múi giờ; thời điểm quan sát không được nằm sau lúc nhập. Nguồn quan sát từ trước có thể được nhập muộn.

## Thử hồ sơ của bạn

[example.json](example.json) là mẫu đầy đủ. Đọc kết quả hiện tại và toàn bộ lịch sử:

```powershell
.venv\Scripts\python.exe scripts\evidence_workflow.py docs\near_miss_upgrade\workflow\example.json
```

Để bổ sung câu trả lời, tạo `event.json` theo một sự kiện `add` trong mẫu, dùng ID mới và thời điểm hợp lệ. Câu trả lời có cấu trúc phải kèm nguồn, căn cứ và trạng thái rà soát; không chỉ gõ một câu văn tự do. Để rút căn cứ, dùng cấu trúc `withdraw` trong mẫu.

```powershell
.venv\Scripts\python.exe scripts\evidence_workflow.py ho_so.json --event event.json --output ho_so_revision_moi.json
```

CLI chỉ ghi file đầu ra mới, từ chối ghi đè. File lưu context và chuỗi sự kiện; phát lại sẽ tái dựng các kết luận. Lịch sử này hỗ trợ truy vết, không phải sổ chống sửa giả: ai sửa được JSON vẫn có thể sửa lịch sử. Chưa có xác thực danh tính, chữ ký nguồn hay phân quyền đa người dùng. Công cụ chạy offline, độc lập với database/web Django.

## Đánh giá và giới hạn

Kết quả đã chạy ngày 07/12/2026: **128/128 kiểm thử toàn project đạt**, **33/33 ca hợp đồng đạt**, **120/120 thứ tự giữ trạng thái chưa đủ thông tin khi có mâu thuẫn**, và **80/80 kiểm tra hash/phát lại/CLI/launcher đạt**. Kiểm tra tính toàn vẹn V1 cũng đạt 41/41. Các nhóm kiểm tra này không cộng lại thành cỡ mẫu nghiên cứu.

- [Báo cáo thực nghiệm V2](../../../experiments/evidence_workflow_results/v2_20261207_final/report.md).
- [Kết quả kiểm thử](test-results.xml) và [xác minh demo/phát lại](verification.json).
- [Bản demo đã chạy để dự phòng](DEMO_DA_CHAY.txt).

Kiểm tra lại artifact và demo: `.venv\Scripts\python.exe scripts\verify_evidence_workflow.py`.

Chạy bộ hợp đồng kỹ thuật vào thư mục mới:

```powershell
.venv\Scripts\python.exe scripts\evaluate_evidence_workflow.py --output experiments\evidence_workflow_results\my_run
.venv\Scripts\python.exe -m pytest tests\test_evidence_workflow.py -q
```

33 ca = 3 nhánh × 11 điều kiện; thêm kiểm tra 120 thứ tự của cùng 5 căn cứ. Lưu đầu vào, dự đoán, lịch sử, báo cáo và SHA-256 nguồn/kết quả. Tình huống do dự án tự soạn, không phải benchmark độc lập hoặc dữ liệu người thật. Căn cứ khác phạm vi chỉ bị loại khỏi hồ sơ đang xét, không có nghĩa là thông tin đó sai hay sự cố khác được xử lý xong.

`reviewed=True` là lời khai của người phân tích. Chương trình không xác minh tài liệu gốc, chất lượng nguồn, tính đầy đủ của log hay phát hiện mâu thuẫn trong văn bản. Nguồn sai có thể chặn kết luận; cần con người giải quyết hoặc tách đúng phạm vi. Kết quả chưa đủ thông tin không có nghĩa là an toàn.

## Lời trình bày khoảng 4 phút

“Ở bản đầu, em phải nhập sẵn trạng thái căn cứ. Bản này em mở rộng thành quy trình quản lý từng căn cứ và cập nhật kết luận theo thời gian.”

Mở demo, đi bước 1–3: “Chương trình không coi lời khai chưa có thiệt hại là xác nhận. Sau khi có căn cứ về tác động thực tế, câu hỏi chuyển sang tác động tiềm tàng.”

Bước 4: “Khi đủ căn cứ theo quy tắc, hệ thống kết luận near-miss.”

Bước 5: “Nguồn đến muộn trái với nguồn trước trong cùng phạm vi. Em không nhập nhãn conflicting; chương trình tự phát hiện từ giá trị có cấu trúc và nêu ID nguồn cần làm rõ.”

Bước 6–7: “Nguồn gắn nhầm được rút với lý do, không xóa lịch sử. Thông tin máy khác được giữ lại nhưng không trộn vào kết luận hồ sơ này.”

“Em đánh giá tính đúng của quy trình trên dữ liệu tổng hợp, bao gồm thiếu thông tin, nguồn trái nhau, sai phạm vi và thay đổi thứ tự. Em chưa khẳng định cải thiện hành vi người dùng hay xác minh log tự động.”

## Câu hỏi phản biện bổ sung

- **Có phải AI không?** Đây là quy trình dựa trên quy tắc trên dữ kiện có cấu trúc; đóng góp nằm ở quản lý căn cứ, đối chiếu và truy vết quyết định.
- **Làm sao biết nguồn nào đúng?** Phần mềm chưa biết. Nó chỉ nêu bất đồng để người phân tích xác minh; thao tác rút nguồn lưu lý do.
- **Nhiều nguồn cùng nói một điều có thắng một nguồn trái chiều không?** Không; có thể chúng cùng sao chép một nguồn, nên chưa dùng bỏ phiếu.
- **Tại sao cho nguồn chưa rà soát chặn kết luận?** Đây là chính sách bảo thủ công khai. Có đánh đổi trì hoãn, chưa được chứng minh tối ưu trong thực tế.
- **Không có người thử thì kết luận gì?** Hiện thực đạt các hợp đồng kỹ thuật tự thiết kế; không kết luận về độ dễ dùng hay hiệu quả thực địa.

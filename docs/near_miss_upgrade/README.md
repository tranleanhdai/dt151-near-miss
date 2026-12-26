# Cải tiến DT151: hỗ trợ nhận diện near-miss có kiểm tra căn cứ

**Cập nhật 07/12/2026:** xem [quy trình căn cứ V2 và demo 7 bước](workflow/README.md). Đã chốt không tổ chức thử nghiệm người thật; phạm vi đánh giá là kỹ thuật trên dữ liệu tổng hợp. Các mục chuẩn bị thử nghiệm người dùng bên dưới mô tả kế hoạch lịch sử, không phải yêu cầu phải thực hiện trước khi bàn giao.

Ngày triển khai: 29/11/2026. Trạng thái: đã có thuật toán, CLI, thí nghiệm kỹ thuật và bộ chuẩn bị đánh giá người dùng; chưa có kết quả người thật.

**Demo đã hoàn thiện ngày 30/11/2026:** mở [hướng dẫn bắt đầu](demo/BAT_DAU_O_DAY.md), nhấp đúp `DEMO_CUOI_KY.cmd` ở thư mục gốc. Có sáu tình huống chạy trực tiếp, lời nói 7–8 phút, bản rút gọn 3 phút, 18 câu hỏi phản biện và bản kết quả dự phòng.

## Đề tài và đóng góp

**Tên đề xuất:** Mở rộng khung phân loại sự kiện an ninh mạng bằng quy trình kiểm tra căn cứ và yêu cầu bổ sung thông tin.

Bài nền: Ebert và cộng sự (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, DOI 10.1093/cybsec/tyaf019. Table 1 cung cấp các khái niệm; Table 2 cung cấp các chủ đề thiết kế. Đối chiếu nguồn đã đọc trong [phân tích bài báo](../paper_analysis.md) và [ghi chú PDF](../paper_pdf_review.md). Không tuyên bố đây là thuật toán được tác giả cung cấp hoặc một ý tưởng chưa từng có trong nghiên cứu khác.

Lần trước DT151 hiện thực hóa định nghĩa trên dữ kiện cấu trúc. Hàm cũ đã xử lý giá trị thiếu: không nên mô tả baseline là luôn ép nhãn hoặc tự mặc định mọi phishing là near-miss. Khoảng trống cụ thể là hàm cũ nhận `False/True` mà không xét người nhập có căn cứ hay đang phỏng đoán.

Phần mới bổ sung metadata căn cứ, kiểm trạng thái mâu thuẫn do người nhập xác định, giải thích từng bước và câu hỏi bổ sung. Đóng góp là một hiện thực hóa có thể kiểm thử và đánh giá, không chỉ thêm màn hình cho web.

| Thành phần | Bài nền / project cũ | Phần bổ sung |
|---|---|---|
| Khái niệm | Taxonomy trong Table 1 | Giữ nguyên các nhãn đang dùng |
| Quy tắc | Ba dữ kiện cấu trúc, xử lý null | Kiểm căn cứ cho dữ kiện cần thiết |
| Thiếu thông tin | Nhãn insufficient_information | Chỉ rõ trường cần xác minh và câu hỏi tiếp theo |
| Mâu thuẫn | Chưa đọc metadata này | Chặn kết luận khi trường cần thiết được đánh dấu conflicting |
| Kiểm chứng | Kịch bản đầy đủ hoặc thiếu giá trị | 7 điều kiện, đối sánh baseline thật và hai ablation |
| Nghiên cứu người | Chưa thực hiện | Bộ 12 tình huống mới và quy trình chấm độc lập đã chuẩn bị |

## Câu hỏi nghiên cứu

RQ-U1: Với cùng dữ kiện, lớp kiểm tra căn cứ có ngăn được kết luận chưa đủ cơ sở theo hợp đồng thiết kế không? Đã kiểm kỹ thuật.

RQ-U2: Chi phí của kiểm tra căn cứ là bao nhiêu trường hợp phải trì hoãn kết luận? Đã đo tỷ lệ đưa kết luận trên tập tổng hợp; chưa đo thời gian thu thập căn cứ trong thực tế.

RQ-U3: Người dùng có phân loại phù hợp hơn với đánh giá độc lập và đặt câu hỏi bổ sung tốt hơn khi có hướng dẫn không? Chưa kiểm; dùng protocol người thật bên dưới.

## Dùng ngay

Từ thư mục gốc project, chạy PowerShell:

```powershell
.venv\Scripts\python.exe scripts\assess_near_miss.py experiments\near_miss_upgrade_results\upgrade_20261129_v1\example.json
.venv\Scripts\python.exe scripts\run_near_miss_upgrade.py --label my_upgrade_run_01
.venv\Scripts\python.exe -m pytest tests\test_near_miss_upgrade.py -q
```

Mỗi lần thực nghiệm dùng label mới; runner từ chối ghi đè. Không cần Django server, tài khoản, API trả phí hoặc kết nối mạng. Input là JSON do người phân tích nhập, **không phải đoạn văn được AI tự hiểu**. Mọi trường `policy_target`/`narrative` trong ví dụ bị thuật toán bỏ qua. CLI in JSON gồm nhãn, lý do, trường cần bổ sung, câu hỏi và dấu vết quyết định.

Tài liệu chính:

- [Hướng dẫn quyết định](decision_guide.md): định nghĩa dữ kiện, cách khai báo căn cứ, ví dụ và giới hạn.
- [Báo cáo kết quả đã chạy](../../experiments/near_miss_upgrade_results/upgrade_20261129_v1/report.md).
- [Protocol người thật](human_study_protocol.md): thiết kế thử nghiệm, quy tắc chấm, xử lý thiếu dữ liệu.
- [Bộ tình huống người tham gia](participant_cases.md) và [phiếu chấm độc lập](reviewer_form.json).
- [Dàn ý trình bày với thầy](presentation.md).

## Kết quả kỹ thuật và cách phát biểu

27 archetype cũ × 7 điều kiện tạo 189 ca, không nhân bản bằng seed để tăng cỡ mẫu. Cùng mỗi ca đi qua baseline, guided và hai ablation. Hợp đồng mục tiêu được thiết kế theo quy tắc kiểm căn cứ nên có lợi cho guided; nó chỉ kiểm tính đúng hiện thực, không kiểm khả năng khái quát.

Ở lượt `upgrade_20261129_v1`, baseline có 72 kết luận khi chưa đạt yêu cầu căn cứ, trong đó 15 nhãn near-miss. Guided có 0 ở cả hai chỉ số. Tỷ lệ đưa kết luận giảm từ 84,1% xuống 46,0%; cần công khai đánh đổi này. Khi bỏ cổng căn cứ nhưng giữ chặn mâu thuẫn, số kết luận chưa đủ căn cứ là 63; bỏ cả hai lớp thì trở lại 72.

Trong điều kiện đủ căn cứ, nhãn được giữ như baseline. Mốc 100% khớp hợp đồng **không phải accuracy 100% trên dữ liệu thực**. Không dùng p-value, không coi 189 ca là 189 người, không tuyên bố vượt phương pháp gốc của paper. Không có thời gian tác vụ hoặc số liệu trust người dùng.

## Giới hạn và rủi ro nghiên cứu

1. Chương trình chỉ kiểm metadata. Một câu bất kỳ trong `basis` vẫn có thể vượt kiểm tra chuỗi không rỗng; chất lượng và tính đúng của căn cứ phải do người đánh giá kiểm. Không gọi đây là xác minh chứng cứ tự động.
2. `conflicting` do người nhập khai báo; code không tự phát hiện hai log trái nhau. Khi có xung đột, phải làm rõ phạm vi/thời gian/nguồn trước khi đổi trạng thái.
3. Tiêu chí “đáng kể” phụ thuộc tổ chức. Phải khai báo phạm vi thời gian, tài sản, dữ liệu và tiêu chí trước khi nhập True/False. Không có ngưỡng số phổ quát được xác nhận ở đây.
4. Nhãn là đối tượng chính của một quan sát. Một báo cáo có thể đồng thời chứa lỗ hổng, sự kiện và tác động; không ép toàn bộ taxonomy thành các lớp loại trừ nhau.
5. Không có log không đủ chứng minh chưa có hậu quả. Trạng thái unknown có thể che giấu sự cố nghiêm trọng; phân loại chưa đủ thông tin không có nghĩa là an toàn hoặc được bỏ báo cáo.
6. Bộ kỹ thuật dùng lại archetype do cùng dự án soạn; bộ người thật cũng do AI chuẩn bị, chưa được chuyên gia xác nhận. Đánh giá độc lập và phân tích dữ liệu thực còn mở.
7. Đây là đóng góp trong phạm vi môn học. Chưa khảo sát đầy đủ nghiên cứu liên quan để khẳng định tính mới học thuật; cần thầy xác nhận phạm vi kỳ vọng trước khi tuyển người.

## Phần đã hoàn thành và phần cần thực nghiệm

Đã hoàn thành phần có thể thực hiện bằng code: module, CLI, protocol kỹ thuật, dataset tái tạo, raw predictions, summary, báo cáo, manifest checksum, kiểm thử và tài liệu hướng dẫn. Chuẩn bị sẵn bộ thử người dùng nhưng không điền phản hồi hoặc nhãn chuyên gia thay con người.

Để có kết luận về cải thiện với người thật: hai người chấm đọc độc lập bộ tình huống, giải quyết bất đồng, sau đó tiến hành pilot với người tình nguyện theo protocol. Nếu không tổ chức được, nộp với phạm vi **đề xuất phương pháp + kiểm chứng kỹ thuật**, nói rõ chưa kiểm định lợi ích hành vi.

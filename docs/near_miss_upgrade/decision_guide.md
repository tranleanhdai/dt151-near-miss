# Hướng dẫn nhận diện có kiểm tra căn cứ

Phiên bản 1.0. Đây là quy trình DT151 đề xuất dựa trên Table 1 của Ebert et al. (2025), không phải hướng dẫn nguyên văn của tác giả.

## Chuẩn bị phạm vi

Ghi tài sản và khoảng thời gian đang xét. Mức “đáng kể” cần gắn với tiêu chí đã thống nhất của bài diễn tập hoặc tổ chức: tính nhạy cảm của dữ liệu, mức gián đoạn dịch vụ, tính toàn vẹn của tài sản. Không tự đặt ngưỡng chung như mọi sự cố trên 5 phút đều nghiêm trọng. Nếu chưa biết tiêu chí, để dữ kiện liên quan là null.

## Quy trình hỏi–đáp

1. **Đang báo cáo điều gì?** Một sự kiện cụ thể (`event`), điểm yếu (`weakness`), điều kiện nền (`condition`), tác nhân (`actor`), nguồn nguy cơ (`source`) hay hậu quả (`impact`)? Chưa rõ thì hỏi tiếp, không tự coi là một sự kiện. Nếu nhiều thực thể, tách các quan sát hoặc chọn rõ trọng tâm, giữ các phần khác trong tường thuật.
2. **Nếu là sự kiện: tác động đáng kể đã xảy ra chưa?** Có căn cứ xác nhận xảy ra → critical incident. Không cần chờ đánh giá hậu quả tiềm tàng. Chưa biết hoặc nguồn mâu thuẫn → chưa đủ thông tin, đề nghị điều tra. Không được suy từ “không thấy cảnh báo” thành False.
3. **Nếu có căn cứ tác động đáng kể chưa xảy ra: sự kiện có khả năng gây tác động đáng kể không?** Có → near-miss. Không → marginal incident. Chưa đủ căn cứ → chưa đủ thông tin.
4. **Trả kết luận kèm căn cứ và giới hạn.** Ghi câu hỏi còn thiếu. Tất cả trạng thái đều có thể cần được báo cáo hoặc xử lý; nhãn không quyết định việc có tiếp nhận báo cáo hay không.

## Dữ kiện và căn cứ

| Trường | Giá trị | Cần mô tả |
|---|---|---|
| observation_focus | event/weakness/condition/actor/source/impact/null | Đối tượng chính và vì sao chọn |
| significant_impact_occurred | true/false/null | Tác động thực tế, phạm vi quan sát, thời gian, nguồn |
| significant_impact_possible | true/false/null | Tài sản có nguy cơ, đường gây hại, điều kiện bảo vệ, tiêu chí đáng kể |

Mỗi trường có `evidence.status` và `evidence.basis`. `supported` nghĩa là người đánh giá đã thấy căn cứ hỗ trợ trong phạm vi khai báo; `unverified` là chưa xác minh; `conflicting` là có nguồn trái nhau chưa giải quyết. Bỏ trường bằng chứng hoặc để basis rỗng cũng chưa đủ. Không dùng số lượng nguồn như điểm tin cậy và không chuyển từ unverified sang supported chỉ vì muốn có kết quả.

Code hỏi từng bước để tránh yêu cầu thông tin không cần thiết: đã có tác động đáng kể thì không chờ potential; báo cáo về một điểm yếu thì không ép người nhập chứng minh hậu quả chưa xảy ra.

## Ví dụ input

```json
{
  "facts": {
    "observation_focus": "event",
    "significant_impact_occurred": false,
    "significant_impact_possible": true
  },
  "evidence": {
    "observation_focus": {"status": "supported", "basis": "Tình huống diễn tập: một lần gửi tài liệu cụ thể."},
    "significant_impact_occurred": {"status": "unverified", "basis": "Người gửi đoán chưa chuyển; chưa kiểm tra hàng đợi và log."},
    "significant_impact_possible": {"status": "supported", "basis": "Tài liệu diễn tập được xác định nhạy cảm, người nhận không được phép."}
  }
}
```

Baseline kết luận near_miss theo các giá trị True/False. Guided trả insufficient_information và hỏi về tác động thực tế. Nếu sau đó có căn cứ trong phạm vi diễn tập xác nhận hủy trước khi chuyển, người đánh giá có thể đổi trạng thái thành supported; guided mới trả near_miss. Nếu xác nhận đã tiết lộ dữ liệu đáng kể, sửa giá trị occurred thành True và ghi căn cứ; kết quả thành critical_incident.

Nếu hai nguồn trái nhau, giữ conflicting. Chương trình không quyết định nguồn nào đáng tin hơn. Trong vận hành thật, dùng quy trình xử lý sự cố của tổ chức khi nghi ngờ tác động nghiêm trọng; không trì hoãn ứng phó để hoàn tất biểu mẫu.

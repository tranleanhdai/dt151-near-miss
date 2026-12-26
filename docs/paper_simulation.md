# Mô phỏng bám paper: dữ liệu, phương pháp và ranh giới kết luận

Nguồn: Ebert et al. (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, Journal of Cybersecurity, 11(1), tyaf019. [DOI](https://doi.org/10.1093/cybsec/tyaf019), [bản xuất bản](https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596). Đối chiếu lại Methodology và Tables 1–2 ngày 2026-10-11 qua chỉ mục toàn văn OUP; direct open bị lỗi redirect trong lượt này. Việc đọc trước đó và license CC BY 4.0 được ghi trong paper_analysis.md. Nội dung dưới đây do DT151 diễn giải và vận dụng, không được tác giả bài gốc xác nhận.

## “Giống paper” ở những điểm nào?

Paper là tổng quan tài liệu và phân tích chủ đề. Không xác định được bộ báo cáo A/B, bộ 300 sự kiện, độ trễ feedback hoặc khảo sát Likert gốc tương ứng để tải về và chạy lại. Vì vậy phần bổ sung bám **khái niệm, taxonomy và cơ chế thiết kế**, không giả làm bản sao dataset thực nghiệm của tác giả.

| Thành phần | Bám sát nguồn | Phần DT151 tự thiết kế |
|---|---|---|
| Table 1 | Các loại đối tượng báo cáo và phân biệt marginal/near miss/critical | Câu chuyện synthetic, dữ kiện boolean, nhãn trọng tâm |
| Table 2 — confidentiality | Phân biệt nội dung công khai cho người giữ mã và nội bộ | Test không lộ ghi chú qua lookup |
| Table 2 — feedback | Cần phản hồi về kết quả xử lý | Ba điều kiện acknowledgement/internal/public và metric coverage |
| Table 2 — standardization | Thống nhất cách báo cáo và xử lý | Quy tắc cấu trúc, workflow sáu bước, lịch sử |
| Table 2 — case-based learning | Đọc hoàn cảnh và hành động ở từng trường hợp | Narrative tự soạn và ví dụ đề xuất sửa quy trình; chưa đo học hỏi thật |
| Methodology | Review-of-reviews và thematic analysis | Protocol chuẩn bị ở literature_reproduction_protocol.md; chưa thực hiện tái lập corpus |

## Dữ liệu mới

`experiments/paper_alignment/scenarios.py` chứa 27 archetype do dự án tự soạn: ba tình huống cho mỗi nhóm threat actor, threat source, marginal incident, near miss, critical incident, vulnerability, predisposing condition, adverse impact; thêm ba tình huống thiếu thông tin. Đây là cách bao phủ do DT151 chọn, không phải tần suất trong paper.

Mỗi archetype có 10 biến thể nhẹ cho mỗi seed 42/123/2026: tổng 270 dòng/seed, 810 dòng. Không gọi đây là 810 quan sát độc lập; chỉ có 27 cốt truyện. Các biến thể thay thứ tự, chỉ số và phòng lab; không tạo ra người tham gia thật. JSON là bản giữ đúng kiểu boolean/null; trong CSV, ô boolean trống có nghĩa unknown, không phải False.

Đối tượng paper có thể cùng tồn tại trong một sự việc. Trường `expected_primary_entity` mô tả **trọng tâm của bản ghi**, không tuyên bố các nhóm loại trừ nhau ở thực tế. Trường `operational_category` vẫn là nhãn vận hành của app; không đồng nhất Phishing với near miss.

Ví dụ phân biệt đã đưa vào bộ dữ liệu:

- Chia sẻ sai được dừng trước khi dữ liệu quan trọng rời hệ thống: near miss theo giả định đã xác minh trong kịch bản.
- Dữ liệu quan trọng đã bị sao chép ra ngoài: critical incident, không gọi near miss.
- Cấu hình mở nhưng thiếu log truy cập: insufficient_information, không suy diễn “không thấy thiệt hại” thành “không có thiệt hại”.
- Quyền cấu hình quá rộng nhưng chưa quan sát sự kiện: vulnerability.
- Thiếu thời gian review hoặc hướng dẫn rõ ràng: predisposing condition.

JSON/CSV và SHA-256: `data/paper_aligned/`. Metadata luôn ghi `author_created_synthetic`, DOI/locator, generator version, seed và nguồn giả định delay. Không chép incident thật, không có PII thật.

## Mô phỏng cách kiểm tra

Protocol được tạo trước khi chạy ở `experiments/configs/paper_alignment_protocol.json`.

1. **Kiểm định nghĩa:** quy tắc nhận observation_focus và hai dữ kiện significant_impact_possible/significant_impact_occurred. So đầu ra với nhãn đã soạn; không đọc trường expected label trong bộ phân loại. Không có mô hình đọc hiểu narrative.
2. **Kiểm trường hợp chưa rõ:** unknown vẫn unknown, không tự xếp near miss. Các đối tượng ngoài near miss được giữ ở danh sách scope_review_required.
3. **Kiểm ứng dụng:** chỉ các kịch bản near miss được runner gửi vào form A/B, với CSRF bật và quyền analyst thật. Mỗi báo cáo đi đủ sáu trạng thái; kiểm lưu trữ, token B, lookup và sáu bản ghi lịch sử.
4. **Kiểm phản hồi:** acknowledgement_only không tạo meaningful feedback; internal_only giữ ghi chú khỏi trang công khai; meaningful_public hiển thị cho người giữ mã B. A không có lookup và time-to-feedback công khai là N/A.
5. **Lưu bằng chứng:** CSV/JSON từng ca, summary, manifest, checksum source/protocol/dataset và hai PNG. Mỗi label kết quả là thư mục mới, không ghi đè run cũ.

Phân luồng chỉ nằm trong **runner nghiên cứu**, chưa phải chức năng phân loại ngữ nghĩa của form. App hiện vẫn nhận nội dung hợp lệ về cấu trúc nếu người dùng tự gửi; không tuyên bố app tự phát hiện mọi critical incident. Điểm này cần nêu rõ khi demo.

## Hai loại thời gian không được trộn

- `observed_feedback_seconds`: timestamp thực tế của feedback public do script tạo ngay, đo vòng phần mềm; không phải tốc độ chuyên gia.
- `simulated_feedback_seconds`: delay kịch bản 1.800/7.200/86.400 giây do DT151 chọn. Chỉ có giá trị khi B có meaningful public; không sleep và không chỉnh timestamp DB để giả vờ đây là thời gian đã quan sát.

Các giá trị mô phỏng không được ước lượng từ paper hoặc dữ liệu thật. B không có meaningful feedback được ghi censored; A ghi not_applicable. Không lấy trung bình bằng cách thay thiếu dữ liệu thành 0.

## Diễn giải kết quả

Definition consistency cao chỉ cho biết quy tắc đơn giản và nhãn cấu trúc của bộ kịch bản không mâu thuẫn trong phạm vi đã soạn. Vì người soạn biết cả quy tắc và nhãn, kết quả này không phải external validation, expert agreement, AI accuracy hoặc bằng chứng taxonomy phù hợp mọi ngành.

Coverage đạt 1 ở điều kiện có public feedback là một tiêu chí kiểm chức năng được định trước, không phải phát hiện thực nghiệm rằng B khiến người thật nhận phản hồi tốt hơn. Các điều kiện được script điều khiển; không dùng p-value để nâng chúng thành kết quả hành vi. Trust vẫn Not Available. Chưa chứng minh impunity, independence hoặc organizational learning.

Kết quả cập nhật ở `docs/paper_simulation_results.md`. Trạng thái đối chiếu paper vẫn **Adapted**. Nếu muốn tái lập đúng phương pháp của bài, bước tiếp theo là tìm kiếm/sàng lọc/mã hóa tài liệu theo protocol riêng, không sinh 37 “paper giả”.

## Chạy lại

```powershell
.venv\Scripts\python.exe scripts/run_paper_alignment.py --label paper_run_02
.venv\Scripts\python.exe scripts/summarize_paper_alignment.py
```

Label phải mới. Runner tự tạo DB scratch và dataset; không sửa DB demo. Báo cáo summary sẽ dẫn tới run mới nhất. Chạy pytest để kiểm boundary cases và tính tái lập generator.

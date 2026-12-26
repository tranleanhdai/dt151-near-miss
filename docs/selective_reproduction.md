# Đối chiếu tái lập có chọn lọc — 24/10/2026

> Cập nhật 26/10: phạm vi và kết luận hiện hành tại [scope_and_claims.md](scope_and_claims.md); kiểm tra chỉ số/lỗi/ổn định/chi phí tại [coursework_evidence_audit.md](coursework_evidence_audit.md). Hiện có 19 nguồn toàn văn; bộ bổ sung sáu nguồn có 84 quyết định (67 supported, 8 uncertain, 9 not_found_in_scope). Giữ riêng kết quả bộ chính 11 nguồn dưới đây.

Nguồn: Ebert et al. (2025), DOI 10.1093/cybsec/tyaf019; Tables 1–2, Figure 4 và Table A2. Hiện thực hóa nguyên tắc thiết kế, không chạy source gốc hoặc tái lập benchmark ML. Chưa tìm thấy repository gắn trực tiếp với bài qua tìm kiếm công khai; không khẳng định repository không tồn tại.

| Nội dung paper | Hiện thực | Phép kiểm/bằng chứng | Giới hạn kết luận |
|---|---|---|---|
| Table 1: marginal/near miss/critical theo khả năng và thực tế tác động | Quy tắc trên facts có cấu trúc trong scenarios.py | definition_checks.csv: expected_entity/rule_entity | Khớp nhãn tự soạn, không phải phân loại văn bản hoặc gold labels |
| Table 1: actor/source, yếu tố tiềm ẩn, impact | 27 archetypes, mỗi ca chọn một trọng tâm | 10 replica × 3 seed | Thực thể có thể cùng tồn tại; không phải các lớp loại trừ nhau |
| Confidentiality | Không tên/email, token hash, phân quyền | Test quyền truy cập và internal_feedback_hidden | Cơ chế kỹ thuật, chưa chứng minh ẩn danh tuyệt đối |
| Feedback | B có lookup, A xử lý nội bộ | acknowledgement_only/internal_only/meaningful_public | Kiểm khả năng chuyển phản hồi, chưa đo tác động hành vi |
| Case-based learning | Nội dung, workflow và lịch sử | workflow_closed/history_count | Có khả năng theo dõi, chưa đo học hỏi tổ chức |
| Ease of use | B bổ sung hướng dẫn | Browser QA và validation | Chưa có usability người thật |
| Table A2: 37 tài liệu, 14 chủ đề, 209 liên kết | Khôi phục bảng và trích bằng chứng | published_theme_matrix.csv; original_corpus/evidence.csv | Chép bảng không phải tái mã hóa; 95 liên kết/11 tài liệu là đối chiếu một phần |
| Tìm kiếm bốn database và snowballing | Tìm kiếm điều chỉnh Europe PMC: 421 record | literature/searches/20261012T035515864421Z | Không lặp cùng quy trình tìm kiếm gốc |
| Mã hóa chủ đề bởi người và thảo luận nhóm | AI đã biết codebook; thêm AI_01 sửa sau phản hồi | returned_AI_01_v2/summary.json | Không phải tái phát hiện chủ đề mù hoặc human agreement |
| Không có benchmark A/B ứng dụng trong paper | Phân tích bổ sung completeness, thời gian, tài nguyên | experiments/processed_results/summary.csv và statistics.json | Không có số gốc để tính sai số với paper |
| Trust, impunity, independence | Khảo sát chờ người thật, nêu giới hạn tổ chức | Trust Score = Not Available | Không thay bằng điểm AI/synthetic |

## Rà soát tính độc lập của phép thử

Expected labels và quy tắc do cùng dự án viết theo cùng cách hiểu paper. Đạt mọi ca chỉ chứng minh code nhất quán với ví dụ đã soạn, không xác nhận khoa học độc lập. Các replica không tạo thêm quan sát độc lập. Runner chỉ đưa near-miss đã tuyển chọn vào app; app chưa tự phát hiện hoặc chặn văn bản ngoài near-miss. Bảy nhóm vận hành như phishing/misconfiguration khác với các thực thể Table 1.

Kiểm lookup, nội bộ/công khai và workflow đi qua form/view/service thật với CSRF bật trên DB scratch riêng. Đây là bằng chứng chức năng, chưa xác nhận nội dung phản hồi hữu ích với con người. Thời gian giả định phải tách khỏi thời gian thực thi đo được.

## Chạy lại

Từ thư mục dự án, sau khi cài môi trường theo README:

```powershell
.venv\Scripts\python.exe scripts/run_paper_alignment.py --label selective_repeat_01
.venv\Scripts\python.exe scripts/summarize_paper_alignment.py
.venv\Scripts\python.exe -m pytest -q
```

Mỗi lần dùng label mới để giữ run cũ. Runner dùng DB thử riêng, không sửa báo cáo demo. latest.json trỏ tới lần chạy mới. Xem docs/paper_simulation_results.md và definition_checks.csv/application_checks.csv/manifest.json trong thư mục run. Seed/protocol ở experiments/configs/paper_alignment_protocol.json.

Kỳ vọng kỹ thuật: không lệch nhãn tự soạn; A không có lookup; B có lookup; acknowledgement không tính meaningful; nội bộ không lộ; public tới người giữ mã; workflow lưu lịch sử. Không đặt kỳ vọng B tăng trust hoặc completeness.

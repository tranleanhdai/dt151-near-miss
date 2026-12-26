# Kết quả kiểm chứng cải tiến nhận diện near-miss

27 kịch bản gốc × 7 điều kiện = 189 ca có liên hệ; không phải 189 quan sát độc lập.
Nhãn tham chiếu là hợp đồng xử lý bằng chứng tự thiết kế, không phải gold labels độc lập.

| Phiên bản | Khớp hợp đồng | Tỷ lệ đưa kết luận | Kết luận khi thiếu căn cứ | Near-miss thiếu căn cứ |
|---|---:|---:|---:|---:|
| baseline | 61.9% | 84.1% | 72 | 15 |
| guided | 100.0% | 46.0% | 0 | 0 |
| without_evidence_gate | 66.7% | 79.4% | 63 | 12 |
| without_all_evidence_checks | 61.9% | 84.1% | 72 | 15 |

## Chi tiết điều kiện

| Điều kiện | Phiên bản | Khớp hợp đồng | Tỷ lệ đưa kết luận |
|---|---|---:|---:|
| supported | baseline | 100.0% | 88.9% |
| supported | guided | 100.0% | 88.9% |
| supported | without_evidence_gate | 100.0% | 88.9% |
| supported | without_all_evidence_checks | 100.0% | 88.9% |
| missing_impact | baseline | 100.0% | 55.6% |
| missing_impact | guided | 100.0% | 55.6% |
| missing_impact | without_evidence_gate | 100.0% | 55.6% |
| missing_impact | without_all_evidence_checks | 100.0% | 55.6% |
| unverified_impact | baseline | 66.7% | 88.9% |
| unverified_impact | guided | 100.0% | 55.6% |
| unverified_impact | without_evidence_gate | 66.7% | 88.9% |
| unverified_impact | without_all_evidence_checks | 66.7% | 88.9% |
| conflicting_impact | baseline | 66.7% | 88.9% |
| conflicting_impact | guided | 100.0% | 55.6% |
| conflicting_impact | without_evidence_gate | 100.0% | 55.6% |
| conflicting_impact | without_all_evidence_checks | 66.7% | 88.9% |
| unverified_potential | baseline | 77.8% | 88.9% |
| unverified_potential | guided | 100.0% | 66.7% |
| unverified_potential | without_evidence_gate | 77.8% | 88.9% |
| unverified_potential | without_all_evidence_checks | 77.8% | 88.9% |
| unverified_focus | baseline | 11.1% | 88.9% |
| unverified_focus | guided | 100.0% | 0.0% |
| unverified_focus | without_evidence_gate | 11.1% | 88.9% |
| unverified_focus | without_all_evidence_checks | 11.1% | 88.9% |
| blank_basis | baseline | 11.1% | 88.9% |
| blank_basis | guided | 100.0% | 0.0% |
| blank_basis | without_evidence_gate | 11.1% | 88.9% |
| blank_basis | without_all_evidence_checks | 11.1% | 88.9% |

## Diễn giải

Baseline là code cũ thực sự, không phải phương pháp máy học do bài báo công bố. Baseline không được thiết kế để đọc metadata bằng chứng.
Guided từ chối kết luận khi căn cứ cần thiết chưa đạt hợp đồng; đổi lại cần người phân tích bổ sung thông tin. Tỷ lệ đưa kết luận thấp hơn là chi phí, không được giấu đi.
Ablation without_evidence_gate vẫn chặn trạng thái conflicting; without_all_evidence_checks bỏ cả hai lớp kiểm. Đây là kiểm vai trò thành phần, không phải đối chứng người dùng.
Không báo p-value/CI trên các ca phụ thuộc. Không kết luận tăng accuracy thực tế, trust hoặc giảm sự cố.
Giá trị thực tiễn và gánh nặng thu thập bằng chứng phải được đánh giá với người thật và người chấm độc lập.

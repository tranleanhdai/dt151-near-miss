# Chốt phạm vi và kết luận có bằng chứng — 26/10/2026

Tài liệu làm việc cho yêu cầu 1–3; không thay báo cáo/slide/demo do sinh viên tự biên soạn. Bài nền: Ebert et al. (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, DOI 10.1093/cybsec/tyaf019. Đối chiếu nguồn đã đọc trong paper_analysis.md và selective_reproduction.md.

## Phạm vi được chốt

Tái lập có chọn lọc liên kết tài liệu–chủ đề trên phần corpus truy cập được; hiện thực hóa anonymous reporting, taxonomy và feedback loop bằng nguyên mẫu A/B; đánh giá kỹ thuật trên sự kiện mô phỏng. Không tuyên bố dựng lại code gốc, tái lập toàn bộ tổng quan hoặc đánh giá hành vi người dùng.

| Câu hỏi | Đối tượng / phép kiểm | Kết luận hiện tại |
|---|---|---|
| RQ1: Tìm lại được những liên kết chủ đề nào trong tài liệu nguồn? | Cặp tài liệu–chủ đề, codebook 14 chủ đề; có trang/đoạn/hash, so Table A2 sau mã hóa | Đối chiếu một phần, same-AI/nonblind; chủ đề được cung cấp sẵn, không tái phát hiện độc lập |
| RQ2: B cung cấp được phản hồi cho người giữ mã, giữ kín nội bộ không? | Form/view/service/lookup, ba điều kiện acknowledgement/internal/public | Phép thử scripted hỗ trợ cơ chế; không chứng minh người dùng tin tưởng hoặc phản hồi hữu ích |
| RQ3: Độ đầy đủ, lỗi, ổn định và chi phí kỹ thuật A/B khác thế nào? | Ba seed ghép cặp, CSV từng sự kiện; bản chạy lại DB riêng, kiểm tải HTTP riêng | Có bằng chứng kỹ thuật; cùng input/validator làm completeness bằng nhau; chi phí bao gồm thêm thao tác B |

Kỳ vọng kỹ thuật từ protocol lưu trước các lần chạy: nhận dữ liệu hợp lệ, từ chối dữ liệu sai; không lỗi hệ thống; B lookup hoạt động; phản hồi nội bộ không lộ; acknowledgement không tính meaningful. Không đặt giả thuyết B phải thắng về completeness. Giả thuyết hành vi (tăng trust, dễ dùng hơn, tăng báo cáo) còn chưa kiểm định. Phân tích tổng hợp ngày 26/10 là hậu kiểm bằng chứng đã lưu, không gọi là đăng ký trước mới.

## Kết quả so với paper

| Thành phần | Kết quả / artifact hiện có | Trạng thái và giới hạn |
|---|---|---|
| Table A2 | 37 tài liệu × 14 chủ đề, 209 liên kết công bố; literature/published_theme_matrix.csv | Khôi phục bảng công bố, không phải kết quả mã hóa mới |
| Truy cập corpus gốc | 19/37 nguồn có toàn văn lưu; còn 18 chưa có | Có nguồn/hash không đồng nghĩa đã mã hóa đủ mọi nguồn/phụ lục |
| Tập 11 nguồn trước | 95 liên kết: 60 trùng, 35 bổ sung, 3 liên kết công bố trên tập chưa tìm lại | Trích có mục tiêu; original_corpus/comparison_summary.json. Không xem các ô chưa đọc là nhãn âm |
| Tập bổ sung 6 nguồn | 84 quyết định: 67 supported, 8 uncertain, 9 not_found_in_scope; 31 trùng và 36 bổ sung | supplement_20261026_v3; đủ lượt quyết định trong phạm vi bản đang có, thiếu một số phụ lục. Một liên kết công bố còn uncertain |
| Tìm kiếm | Europe PMC 421 record, raw JSON/checksum và sàng lọc sơ bộ có lưu | Quy trình điều chỉnh, không tương đương tìm kiếm bốn database + snowballing gốc |
| Taxonomy | Table 1 được hiện thực bằng facts/kịch bản; 27 archetypes có replica | Bảy nhóm vận hành của app không thay thế taxonomy khái niệm; không phải classifier văn bản |
| Feedback/anonymity | B có mã tra cứu, token hash, public/internal, lịch sử xử lý | Hiện thực hóa thiết kế; chưa xác nhận ẩn danh tuyệt đối hay tác động tổ chức |
| A/B metrics | Completeness/thời gian/lỗi/tài nguyên | Đóng góp thực nghiệm riêng; paper không có benchmark A/B tương ứng để tính sai số tái lập |

Giữ hai tập mã hóa thành hai kết quả riêng vì mức bao phủ đọc khác nhau; không cộng thành tỷ lệ tái lập toàn bộ. “Bổ sung” nghĩa là tìm thêm đoạn gắn chủ đề theo codebook hiện tại, không chứng minh paper thiếu/sai. Chênh lệch có thể do phạm vi đọc, định nghĩa chủ đề, phiên bản tài liệu hoặc thiên lệch của người chấm. Cần reviewer độc lập để đánh giá các diễn giải đó; AI_01 v2 trước đây chưa đánh giá bộ sáu nguồn mới.

## Điều được và chưa được kết luận

- Được: nguyên mẫu thực hiện quy trình đã thiết kế; kiểm thử có thể tái chạy, kết quả chức năng ổn định trong các run lưu; có đối chiếu bằng chứng với một phần corpus gốc.
- Chưa được: tái lập toàn bộ bài báo, đạt accuracy phân loại, B tăng trust/completeness ở người thật, giảm sự cố thật, hoặc vượt paper.
- Chưa hoàn thành thực nghiệm người: trust score/usability. Không thể hoàn thành hợp lệ chỉ bằng việc viết thêm code hoặc nhờ AI đóng người dùng.

## Chuyển kết quả thành minh chứng môn học

Xem [kiểm tra chỉ số và phân tích](coursework_evidence_audit.md), cùng CSV/JSON/manifest trong `experiments/coursework_audit/`. Phần 1 đã chốt phạm vi và claim; phần 2 có số đo kỹ thuật và ghi rõ trust chưa đo; phần 3 có phân tích lỗi, độ ổn định, thành phần feedback, tài nguyên và giới hạn. Không đánh dấu toàn bộ yêu cầu môn học hoàn thành khi còn thiếu dữ liệu người thật.

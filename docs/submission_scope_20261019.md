# Phạm vi báo cáo môn học — 19/10/2026

## Kết luận và đóng góp

DT151 tái lập có chọn lọc các khái niệm taxonomy, confidentiality và feedback của Ebert et al. (2025), triển khai nguyên mẫu anonymous reporting và đánh giá kỹ thuật có kiểm soát. Không tái lập toàn bộ tổng quan tài liệu và không khẳng định hiệu quả hành vi. Đề không bắt buộc dataset Kaggle hoặc thu đủ 37 toàn văn.

Đóng góp riêng: kênh phản hồi qua mã bí mật không cần tài khoản; workflow có lịch sử và phân tách phản hồi nội bộ/công khai; bộ sự kiện synthetic có seed; kiểm thử các điều kiện phản hồi và phân tích lỗi. B có hướng dẫn và lookup, A chỉ xác nhận tiếp nhận. Hai biến thể dùng cùng validation, tránh tạo lợi thế giả bằng cách làm baseline thiếu kiểm tra.

## So sánh và phân tích thành phần phản hồi

| Điều kiện | A: nhận phản hồi công khai | B: nhận phản hồi công khai | Diễn giải |
|---|---|---|---|
| Chỉ xác nhận tiếp nhận | Không có kênh lookup | 0/36 | Xác nhận không được coi là phản hồi có ý nghĩa |
| Chỉ ghi chú nội bộ | Không có kênh lookup | 0/27 | Nội dung nội bộ được giữ kín |
| Phản hồi có ý nghĩa, công khai | Không có kênh lookup | 27/27 | Kênh B chuyển được phản hồi đến người giữ mã |

Nguồn: `experiments/paper_results/paper_alignment_v1/summary.json`, `docs/paper_simulation_results.md`. Tổng 180 lượt A/B, 0 lượt không đạt kiểm tra. Đây là phân tích thành phần ở mức chức năng: thay điều kiện phản hồi trong kịch bản. Không phải ablation nhân quả của lòng tin; không tách được hiệu ứng hướng dẫn khỏi lookup trong so sánh A/B tổng thể. Coverage 27/27 được tạo bởi điều kiện có phản hồi chủ động, không chứng minh người xử lý thật luôn phản hồi.

Thực nghiệm chính: ba seed 42/123/2026, 1.800 attempts, 1.440 accepted, 360 từ chối validation có chủ đích, 0 lỗi hệ thống. Completeness đầu vào A/B cùng 0,96; sau validation cùng 1,0. Không có bằng chứng B cải thiện completeness trong phép thử synthetic. Thống kê ghép cặp và CI chỉ mô tả ba lần chạy kỹ thuật; CI suy biến không thể suy ra người dùng có hành vi giống nhau.

## Đánh giá thao tác khi chưa tuyển được người

Đánh giá hiện tại là kiểm thử tác vụ tự động trên Edge và rà soát thiết kế bởi AI, không phải usability study với người dùng. Kịch bản gồm gửi B, lưu/copy mã, tra cứu, đăng nhập analyst, thêm phản hồi, tra cứu lại; gửi A; kiểm phản hồi nội bộ và viewport mobile. Bằng chứng tại `docs/qa/browser-results.json` và ảnh trong `docs/qa/`.

| Bước sử dụng | Rủi ro usability cần trình bày | Giới hạn bằng chứng |
|---|---|---|
| Hiểu near miss và chọn taxonomy | Người dùng có thể nhầm nguy cơ bị chặn với near miss | Test định nghĩa không đo mức hiểu của người thật |
| Gửi báo cáo | Validation bắt buộc giúp đủ trường nhưng có thể tăng công sức | Chưa đo thời gian tác vụ, số lần sửa hoặc bỏ cuộc của người |
| Lưu mã tra cứu | Mất mã có thể mất khả năng nhận phản hồi | Clipboard hoạt động không chứng minh người dùng nhớ lưu mã |
| Chờ phản hồi | Xác nhận tiếp nhận có thể bị hiểu nhầm là đã xử lý | Tách acknowledgement trong metric, chưa đo kỳ vọng người dùng |
| Đọc phản hồi | Nội dung có thể rõ về kỹ thuật nhưng chưa hữu ích với người nhận | Chưa có đánh giá hữu ích hoặc trust từ người thật |

Trust Score = Not Available, số người tham gia = 0. Không sử dụng khảo sát giả trong QA, điểm do AI tạo hoặc bản lặp synthetic làm dữ liệu người. Chưa kiểm định H1/H3 và các giả thuyết hành vi. Thiếu usability/trust là giới hạn còn mở của tiêu chí môn học, không tự đánh dấu hoàn thành vì có test tự động.

## Tái hiện tài liệu và rà soát AI

Khôi phục Table A2: 37 tài liệu, 14 chủ đề, 209 liên kết công bố. Thu được 13 toàn văn, trích có mục tiêu trên 11 tài liệu; 95 liên kết gồm 60 trùng và 35 bổ sung; 3 liên kết công bố trên cùng tập chưa tìm lại. Đây là tái hiện có chọn lọc, không phải accuracy.

AI_01 trả 182 ô; bản đầu 33 supported/149 uncertain; bản sửa sau phản hồi 24 supported/158 uncertain. Chín nhãn được rút về uncertain, một nhãn bổ sung ngữ cảnh; 23 nhãn supported còn lại được giữ từ bản đầu. Phiếu v2 không phải người chấm thứ hai hoặc lượt mù mới. Xem `docs/returned_ai_review_v2.md`; không tính kappa hoặc chuyển uncertain thành nhãn âm.

## Dữ liệu, môi trường và chi phí

Dữ liệu synthetic tự soạn phiên bản 1.0.0, CC0-1.0, seed/schema/hash/ngày tạo và kiểm trùng ID/hàng trong `data/manifests/dataset_manifest.json`. Bản lặp theo seed/cốt truyện không phải quan sát độc lập. Không có huấn luyện ML nên không có split train/test; phân tích dùng đơn vị lần chạy theo seed. Không loại các ca invalid được thiết kế trước để làm kết quả đẹp hơn.

Nguồn tài liệu có URL và SHA256 trong source_inventory.csv; tải công khai không đồng nghĩa được tái phân phối. Gói nộp loại toàn văn bên thứ ba/cache, giữ metadata và diễn giải; người tái lập truy cập nguồn theo điều khoản từng nhà cung cấp. Paper chính có ghi CC BY 4.0 trong hồ sơ nguồn.

Khóa thư viện ứng dụng ở requirements-lock.txt, thông tin máy ở docs/environment.json; công cụ nghiên cứu phụ có requirements-research.txt, chưa là lock đầy đủ cho mọi công cụ hệ điều hành. Chạy local trên máy do nhóm kiểm soát, DB thử riêng, không quét mục tiêu ngoài. Đây là cách cô lập dữ liệu thử, không tự nhận đã triển khai VM/container.

Runtime/CPU/peak Python allocation được lưu trong raw results; peak allocation không phải tổng RAM hệ điều hành. SQLite và runserver đủ demo local, chưa đánh giá chi phí cloud, SLA, sao lưu hoặc vận hành lâu dài. Chi phí chưa đo phải ghi chưa đo, không suy ra bằng 0.

## Cách nói khi bảo vệ

“Nhóm tái lập có chọn lọc thiết kế từ một bài tổng quan, sau đó xây biến thể feedback qua mã tra cứu và đánh giá kỹ thuật. Nhóm có kết quả completeness, thời gian thực thi/phản hồi theo kịch bản, phân tích lỗi và độ ổn định. Do chưa tuyển được người tham gia, nhóm chưa có trust score và chưa kết luận hiệu quả usability hoặc hành vi. Phần này được ghi rõ là giới hạn và hướng đánh giá tiếp theo.”

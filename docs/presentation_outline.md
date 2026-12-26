# Dàn ý thuyết trình — 12 slide

1. **DT151: Học từ near-miss.** Vấn đề: nguy cơ đã được phát hiện nhưng chưa trở thành bài học chung. Nêu rõ đây là MVP và thử nghiệm kỹ thuật.
2. **Bài báo nền tảng.** Ebert et al., Journal of Cybersecurity 2025, DOI tyaf019. Review-of-reviews, taxonomy và chủ đề thiết kế; không phải paper huấn luyện AI.
3. **Near-miss là gì?** Phân biệt marginal, near miss, critical theo khả năng và thực tế hậu quả. Ví dụ cấu hình sai phát hiện trước truy cập.
4. **Từ safety science sang sản phẩm.** Confidentiality, ease of use, feedback, case-based learning. Chính sách không trừng phạt và độc lập còn cần tổ chức thật.
5. **Kiến trúc và dữ liệu.** Django Templates → validation/service → SQLite. Tách DB demo và DB experiments. Sơ đồ docs/architecture.md.
6. **Baseline A / Variant B.** Chung trường và validator, B có hướng dẫn, token và lookup. Không cố ý làm A kém bảo mật.
7. **Quyền riêng tư và workflow.** Token 256 bit, SHA-256, CSRF, rate limit; sáu trạng thái và phản hồi public/internal. Không cam kết ẩn danh tuyệt đối.
8. **Thiết kế thực nghiệm.** 3 seed × 2 variant × 300 lượt; dữ liệu paired, 20% lỗi cố ý; tiêu chí định trước. Không có người thật.
9. **Kết quả thực tế.** Chèn bảng từ experiments/processed_results/summary.csv và biểu đồ completeness_ab.png/error_rate.png. Phân biệt validation rejection với system error.
10. **Feedback và độ ổn định.** feedback_distribution.png và stability_across_seeds.png. A: N/A cho phản hồi người báo cáo. Delay B do script, không phải tốc độ chuyên gia.
11. **Kiểm chứng và giới hạn.** test-results.xml, runtime-verification.json, reproducibility-verification.json. Trust N/A; chưa kiểm H1–H4 ở người dùng.
12. **Đóng góp và hướng tiếp theo.** MVP có thể chạy lại, raw data, protocol, threat model. Tiếp theo: pilot người thật, chấm nội dung độc lập, đo thay đổi tổ chức. Kết thúc bằng demo 5–7 phút.

Không dùng biểu đồ trust giả. Không viết “B tốt hơn” chỉ vì B có tính năng mà A không có. Cập nhật mọi con số từ artifact khi chạy lại, không dùng số ghi nhớ từ slide cũ.

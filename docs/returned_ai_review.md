# Kiểm tra phiếu AI_01 trả về

Phiếu có 182 ô trên 13 tài liệu: 33 supported, 149 uncertain. Tất cả khai scope=targeted và prior_labels_seen=no; đây là khai báo của AI, chưa xác minh độc lập.

Đã kiểm tra đúng tập ô, hash 13 file nguồn và mọi locator được điền. Đã đọc các đoạn được dẫn cho 33 nhãn supported. Hash/vị trí hợp lệ không chứng minh nhãn diễn giải đúng.

Có 10 nhãn supported được gắn cờ cần thêm ngữ cảnh. Các nhãn còn lại không được tự coi là đã kiểm định độc lập.

Có 26 nhãn supported trùng tập dương của AI trước; 7 nhãn supported chưa có trong tập dương trước. Đây là giao tập nhãn, không phải accuracy hoặc độ đồng thuận nhị phân.

149 ô uncertain không được đổi thành nhãn âm. Không tính kappa trên giao tập chỉ gồm nhãn dương. Chưa nhập phiếu này vào evidence.csv hoặc thay đổi kết quả 95 liên kết.

## Các vị trí cần rà soát

- bib165 / System orientation / page_0007_block_008: Nhắc công cụ root cause analysis chưa tự chứng minh phân tích nguyên nhân cấp hệ thống; cần thêm ngữ cảnh.
- bib173 / System orientation / html_p_0010: Đoạn định nghĩa chất lượng dữ liệu nhắc root cause analysis; cần bằng chứng rõ về nguyên nhân/cải tiến cấp hệ thống.
- bib175 / Confidentiality / page_0005_block_028: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.
- bib175 / Feedback / page_0006_block_009: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.
- bib23 / Confidentiality / page_0111_block_028: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.
- bib23 / Impunity / page_0200_block_037: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.
- bib23 / System orientation / page_0924_block_043: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.
- bib23 / Voluntariness / page_0129_block_029: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.
- bib26 / System orientation / html_p_0031: Đoạn này liệt kê từ khóa tìm kiếm trong Methods; chưa phải lập luận hoặc kết quả hỗ trợ chủ đề.
- bib95 / Impunity / page_0011_block_011: Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.

## Yêu cầu gửi lại AI chấm

Đọc ngữ cảnh đầy đủ của các vị trí gắn cờ; bổ sung locator đủ câu/đoạn và lý do theo codebook. Không dùng từ khóa trong chiến lược tìm kiếm làm bằng chứng nội dung. Với 149 ô uncertain, đọc thêm tài liệu nếu có thể; giữ uncertain khi chưa đủ cơ sở. Không sửa nhãn để khớp AI trước. Lưu phiếu sửa thành phiên bản mới, giữ nguyên bản đã nộp.

Đây là hậu kiểm của AI đã làm dự án, không phải một lượt chấm mù mới.

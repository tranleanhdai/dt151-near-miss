# Phân tích paper gốc

> Cập nhật 2026-10-18: đã đọc bản PDF 17 trang người dùng bổ sung, gồm sơ đồ PRISMA. Xem [ghi chú đối chiếu PDF](paper_pdf_review.md). Ghi chú lỗi truy cập bên dưới mô tả phiên đọc HTML ngày 2026-10-11.

**Nguồn:** Ebert, N., Schaltegger, T., Ambuehl, B., Geppert, T., Trammell, A., Knieps, M., & Zimmermann, V. (2025). *Learning from safety science: designing incident reporting systems in cybersecurity*. Journal of Cybersecurity, 11(1), tyaf019. [DOI](https://doi.org/10.1093/cybsec/tyaf019), [toàn văn OUP](https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596). Đọc ngày 2026-10-11. Paper được phát hành CC BY 4.0; nội dung dưới đây là diễn giải tiếng Việt, không phải bản dịch nguyên văn. DOI redirect và PDF ETH có lỗi truy cập trong phiên này, nhưng HTML OUP đọc được.

## Nội dung xác minh trực tiếp từ bài

Bài toán là thiết kế hệ thống báo cáo sự cố (IRS) như một hệ thống kỹ thuật–xã hội: người dùng không chắc điều gì cần báo cáo, kênh tiếp nhận phân mảnh, báo cáo có thể thiếu hoặc không được chuyển thành hành động. Tác giả xem kinh nghiệm safety science là nguồn giả thuyết cho cybersecurity. Câu hỏi trung tâm hướng vào cách thiết kế IRS hiệu quả, không hướng vào huấn luyện hay benchmark AI.

Phần **Methodology** thực hiện tổng quan các nghiên cứu tổng quan theo cách tiếp cận concept-centric. Các cơ sở tìm kiếm gồm Web of Science, Scopus, IEEE Xplore và ACM Digital Library. Không giới hạn khoảng năm khi tìm; giới hạn tài liệu tiếng Anh. Nghiên cứu xét IRS nói chung, loại nghiên cứu chỉ về một IRS hoặc chỉ phân tích dữ liệu báo cáo. Có snowballing xuôi/ngược qua Google Scholar. Corpus được mô tả gồm 33 toàn văn về y tế và 4 về hàng không, giai đoạn 1996–2023, cùng hai sách về báo cáo tai nạn. Phân tích chủ đề thực hiện trên 37 toàn văn số, dùng MaxQDA; một người tạo mã ban đầu, sau đó nhóm thảo luận và chỉnh chủ đề. Không suy diễn hai sách là hai quan sát số bổ sung trong 37 toàn văn.

**Table 1** xây taxonomy theo Swiss Cheese Model: tác nhân đe dọa, nguồn đe dọa, sự kiện đe dọa, yếu tố tiềm ẩn và tác động bất lợi. Sự kiện đe dọa được phân biệt thành marginal incident, near miss và critical incident; yếu tố tiềm ẩn gồm vulnerability và predisposing condition. Near miss có khả năng gây tác động bất lợi đáng kể nhưng tác động đó chưa xảy ra. Không phải mọi thư phishing hay mọi lần đăng nhập bị chặn đều đương nhiên là near miss: cần đánh giá khả năng gây hậu quả trong ngữ cảnh.

**Table 2** tổng hợp 14 chủ đề thiết kế: học từ từng trường hợp, năng lực, bảo mật thông tin, dễ sử dụng, phản hồi, không trừng phạt, độc lập, tích hợp, hỗ trợ của quản lý, trách nhiệm và sở hữu chung, tốc độ và thích nghi, chuẩn hóa, định hướng hệ thống, tự nguyện. Đây là kết quả tổng hợp định tính, không phải bảng điểm đo từ ứng dụng DT151.

Phần **Confidentiality** phân biệt bảo mật với ẩn danh: ẩn danh có thể giúp người báo cáo dám chia sẻ nhưng cũng giảm ngữ cảnh điều tra. **Ease of use** nhấn mạnh ngưỡng tham gia thấp. **Feedback** xem phản hồi là cơ chế giúp người báo cáo thấy giá trị đóng góp. **Case-based learning** ưu tiên hiểu trường hợp cụ thể; không xem số lượng báo cáo là thước đo an toàn duy nhất.

## Dữ liệu, metric và kết quả gốc

Dữ liệu gốc là tài liệu được tổng quan, không phải dataset 300 sự kiện, báo cáo người dùng hoặc tập huấn luyện. Kết quả được xác minh là taxonomy, sơ đồ kênh báo cáo và các chủ đề thiết kế. Không tìm thấy benchmark A/B về completeness, trust Likert hay time-to-feedback tương ứng đề bài. Vì vậy các metric này là vận dụng mới của DT151, không gán cho paper. Chưa tải lại toàn bộ corpus, mã MaxQDA hay thực hiện độc lập screening; chưa tái lập con số trong PRISMA bằng một lượt tìm kiếm mới.

## Hạn chế và điều cần tái lập

1. Chính tác giả lưu ý chuyển giao lý thuyết từ safety không thay thế bằng chứng thực nghiệm cybersecurity.
2. Lựa chọn, giải thích và tổng hợp tài liệu có tính chủ quan; cần tái lập screening và coding độc lập.
3. Loại gray literature có thể làm thiếu kinh nghiệm hàng không, chẳng hạn báo cáo kỹ thuật NASA.
4. Corpus thiên về y tế (33 so với 4 toàn văn hàng không); khả năng khái quát cần kiểm tra theo ngành.
5. Giới hạn tiếng Anh và review-of-reviews có thể bỏ sót nghiên cứu trực tiếp; đây là đánh giá phương pháp của DT151.
6. Khái niệm near miss phụ thuộc bối cảnh; cần chuyên gia thống nhất ngưỡng ảnh hưởng đáng kể.
7. Không có bằng chứng trong bài rằng tăng số báo cáo không nghiêm trọng luôn dự báo hoặc giảm sự cố nghiêm trọng.
8. Ẩn danh, giàu ngữ cảnh và khả năng điều tra có đánh đổi; không giải quyết chỉ bằng băm token.

## Vận dụng trong DT151

Form B, mã tra cứu, trạng thái và phản hồi vận dụng các chủ đề bảo mật, usability, chuẩn hóa và feedback. Các nhóm Phishing/Misconfiguration/... là taxonomy vận hành do dự án tự soạn, không chép Table 1 hoặc tự nhận là VERIS đầy đủ. Workflow sáu trạng thái, trọng số completeness và protocol 3 seed là thiết kế mới. Impunity, độc lập tổ chức và hỗ trợ quản lý cần chính sách thực tế; code không chứng minh được các đặc tính này.

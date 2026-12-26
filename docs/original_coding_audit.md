# Rà soát mã hóa: bản 2

Ngày 2026-10-18. Đã đọc lại đoạn dẫn chứng của toàn bộ 105 cặp bản 1 và rà hai cặp công bố chưa tìm lại. Cùng tiêu chí áp dụng cho cả 61 cặp từng khớp và 44 cặp bổ sung. Đây là lần tự rà soát của cùng AI, không phải đánh giá độc lập.

Kết quả: giữ 95 cặp (60 cặp khớp và 35 cặp bổ sung); chuyển 10 cặp sang cần thêm bằng chứng (9 cặp bổ sung và 1 cặp từng khớp); 2 cặp thiếu ban đầu vẫn chưa giải quyết. Không đổi nhãn chưa chắc thành vắng mặt. Một cặp giữ nhãn nhưng thay dẫn chứng phù hợp hơn.

## Quy tắc làm rõ

- Case-focused: chỉ có ô nhập hoặc lưu tường thuật chưa đủ; cần bằng chứng vai trò học từ từng trường hợp.
- Competence: phân biệt năng lực người báo cáo/điều tra với năng lực đội phát triển phần mềm.
- Shared ownership: tham vấn hoặc góp ý thiết kế chưa đủ chứng minh quyền sở hữu và trách nhiệm chung.
- Speed/adaptivity: tùy chỉnh theo đơn vị chưa tự chứng minh xử lý nhanh hoặc thích nghi với hiểu biết sự cố thay đổi.
- Standardization: validator định dạng chưa tự chứng minh chuẩn về sự cố, báo cáo hoặc điều tra.
- Management support: hỗ trợ chính sách của nhà nước chưa tự chứng minh hỗ trợ lãnh đạo trong tổ chức.
- Impunity: xấu hổ, bị xem nhẹ hoặc thiếu phản hồi chưa tự chứng minh đổ lỗi/trừng phạt.

## Nhật ký quyết định

| Tài liệu | Chủ đề | Quyết định | Lý do | Vị trí |
|---|---|---|---|---|
| bib83 | System orientation | retain_supported | Phê bình tập trung lỗi cá nhân và yêu cầu xét yếu tố nhóm, tổ chức. | html_p_0045 |
| bib95 | Case-focused | needs_more_evidence | Có chỗ ghi tường thuật chưa chứng minh học từ từng trường hợp là mục tiêu chính. | page_0009_block_020..page_0009_block_022 |
| bib95 | Confidentiality | retain_supported | Mô tả rõ tính bảo mật của ASRS; bằng chứng mô tả, không phải thử nghiệm hiệu quả. | page_0008_block_021..page_0008_block_024 |
| bib95 | Ease of use | retain_supported | Đề xuất giảm tải thao tác và kiểm tra khả dụng; giữ như khuyến nghị thiết kế. | page_0032_block_008..page_0032_block_020 |
| bib95 | Integration | retain_supported | Đề xuất kết nối với dữ liệu an toàn khác; chưa chứng minh đã triển khai. | page_0030_block_009..page_0030_block_015 |
| bib95 | Shared ownership and accountability | needs_more_evidence | Tham vấn các bên khi thiết kế chưa đủ chứng minh phân chia quyền sở hữu/trách nhiệm. | page_0029_block_014..page_0029_block_016 |
| bib95 | Speed and adaptivity | needs_more_evidence | Tùy chỉnh theo văn hóa đơn vị khác thích nghi với diễn biến sự cố hoặc xử lý nhanh. | page_0029_block_012..page_0029_block_013 |
| bib165 | Case-focused | retain_supported | Nêu trực tiếp học từ các trường hợp trước để xử lý trường hợp mới. | page_0005_block_009 |
| bib165 | Confidentiality | retain_supported | Bảo mật được nêu như yêu cầu thiết kế dữ liệu, chưa phải kiểm chứng bảo mật. | page_0005_block_011 |
| bib165 | Ease of use | retain_supported | Khuyến nghị biểu mẫu ngắn, rõ ràng. | page_0005_block_010 |
| bib165 | Shared ownership and accountability | retain_supported | Ngoài góp ý thiết kế, các đơn vị còn có nhóm chịu trách nhiệm báo cáo. | page_0005_block_006 |
| bib165 | Standardization | retain_supported | Khuyến nghị thống nhất định nghĩa và quy trình báo cáo. | page_0007_block_007 |
| bib173 | Competence | needs_more_evidence | Đoạn nói về chuyên môn người phát triển hệ thống, không phải người báo cáo/điều tra. | html_p_0056 |
| bib173 | Feedback | retain_supported | Bàn rõ trao đổi hai chiều giữa người báo cáo và người xem xét. | html_p_0042 |
| bib173 | Integration | retain_supported | Kết nối dữ liệu báo cáo với ứng dụng lâm sàng phù hợp phạm vi chủ đề. | html_p_0046 |
| bib173 | Speed and adaptivity | retain_supported | Trao đổi tức thời giúp phản hồi kịp thời; giữ bằng chứng cho thành phần tốc độ. | html_p_0037 |
| bib173 | Standardization | needs_more_evidence | Validator định dạng dữ liệu chưa đủ chứng minh chuẩn chung về sự cố và điều tra. | html_p_0040 |
| bib94 | Case-focused | needs_more_evidence | Tường thuật giàu ngữ cảnh chưa đủ chứng minh ưu tiên học từ từng trường hợp; áp dụng như bib83/bib95. | html_p_0050 |
| bib94 | Integration | retain_supported | Nêu trực tiếp gắn báo cáo với cấu trúc hiện có và công việc thường ngày. | html_p_0048 |
| bib94 | Shared ownership and accountability | needs_more_evidence | Tham gia thiết kế sản phẩm phản hồi chưa đủ xác lập quyền sở hữu và trách nhiệm chung. | html_p_0055 |
| bib94 | Speed and adaptivity | retain_supported | Dành thời gian chuyên trách để điều tra sự kiện nghiêm trọng kịp thời. | html_p_0054 |
| bib94 | System orientation | retain_supported | Liên kết sai hỏng tuyến đầu với các thành phần khác của hệ thống. | html_p_0054 |
| bib94 | Voluntariness | retain_supported | Có so sánh tự nguyện/bắt buộc; giữ như bằng chứng đánh đổi, không phải ưu thế tuyệt đối. | html_p_0049 |
| bib92 | Case-focused | still_unresolved | Có học từ dữ liệu sự cố, nhưng chưa xác định rõ ưu tiên học từ từng trường hợp. | page_0002_block_005 |
| bib92 | Integration | retain_supported | Đề nghị nhiều phương thức theo dõi bổ sung cho báo cáo sự cố. | page_0004_block_002 |
| bib92 | System orientation | retain_supported | Phân tích nguyên nhân và sửa điểm yếu quy trình. | page_0001_block_015 |
| bib84 | Feedback | retain_supported | Chia sẻ kết quả với bệnh nhân/thân nhân thuộc phản hồi cho bên liên quan. | body_p_0041 |
| bib84 | Integration | retain_supported | Báo cáo được đặt trong chuỗi triển khai cải tiến an toàn rộng hơn. | body_p_0055 |
| bib84 | Management support | retain_supported | Hội đồng bệnh viện hỗ trợ ủy ban và hệ thống báo cáo. | body_p_0051 |
| bib84 | Shared ownership and accountability | needs_more_evidence | Lấy ý kiến bệnh nhân/thân nhân chưa đủ chứng minh cùng sở hữu hoặc chịu trách nhiệm. | body_p_0018 |
| bib84 | System orientation | retain_supported | Xét cả yếu tố góp phần nằm ngoài quyền kiểm soát bệnh viện; bằng chứng về phạm vi phân tích. | body_p_0031 |
| bib175 | Confidentiality | retain_supported | Bảng tổng hợp ghi bảo mật là rào cản; chỉ là bằng chứng thứ cấp. | page_0005_block_028 |
| bib175 | Ease of use | retain_supported | Đề nghị báo cáo đơn giản, dễ tiếp cận để giảm gánh nặng. | page_0006_block_019 |
| bib175 | Feedback | retain_supported | Nêu vai trò phản hồi giữa các đơn vị đối với báo cáo tiếp diễn. | page_0007_block_012..page_0007_block_013 |
| bib175 | Integration | retain_supported | Thiếu kết nối giữa các đơn vị làm hạn chế tiếp cận hệ thống. | page_0007_block_006 |
| bib175 | Shared ownership and accountability | retain_supported | Lãnh đạo và nhân viên đều được giao vai trò chủ động thúc đẩy báo cáo. | page_0006_block_015 |
| bib175 | Standardization | retain_supported | Hướng dẫn bằng văn bản và lưu đồ xác định thủ tục báo cáo. | page_0007_block_008 |
| bib178 | Confidentiality | retain_supported | Người tham gia muốn kênh bảo mật; giữ như sở thích được tổng hợp. | body_p_0070 |
| bib178 | Feedback | retain_supported | Thiếu phản hồi là trải nghiệm có thể cản trở báo cáo tiếp theo. | body_p_0056 |
| bib178 | Impunity | still_unresolved | Xấu hổ, bị xem nhẹ hoặc thiếu phản hồi chưa tương đương bị đổ lỗi/trừng phạt. | body_p_0035 |
| bib178 | Integration | retain_supported | Gắn giáo dục báo cáo vào chăm sóc lấy người bệnh làm trung tâm. | body_p_0073 |
| bib178 | Management support | needs_more_evidence | Hỗ trợ của chính phủ/cơ quan quản lý chưa đồng nghĩa hỗ trợ của lãnh đạo tổ chức. | body_p_0074 |
| bib178 | Shared ownership and accountability | retain_supported | Trách nhiệm của người bệnh và nhân viên được bàn trực tiếp, dù có quan điểm trái chiều. | body_p_0053 |
| bib26 | Confidentiality | retain_supported | Khuyến nghị bảo mật/ẩn danh để hỗ trợ an toàn tâm lý. | html_p_0093 |
| bib26 | Feedback | retain_supported | Thiếu vòng phản hồi được xác định là trở ngại học hỏi. | html_p_0100 |
| bib82 | System orientation | retain_supported | Cần diễn giải yếu tố con người và tổ chức, không chỉ sự kiện lâm sàng. | html_p_0007 |
| bib83 | Case-focused | needs_more_evidence | Áp dụng cùng tiêu chí như bib95: lưu tường thuật chưa chứng minh mục tiêu chính là học từng ca. | html_p_0029 |
| bib175 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Provide ongoing reporting training for all staff. | page_0007_block_007 |
| bib175 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: A blame-free environment encourages participation. | page_0006_block_013 |
| bib175 | Management support | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Leadership commitment supports the reporting system. | page_0007_block_010 |
| bib95 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Integrate reporting training with existing crew courses. | page_0034_block_002..page_0034_block_003 |
| bib95 | Feedback | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Disseminate reporting lessons through multiple feedback products. | page_0009_block_007..page_0009_block_011 |
| bib95 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: ASRS uses a nonpunitive reporting approach. | page_0008_block_021..page_0008_block_024 |
| bib95 | Standardization | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: A common glossary supports consistent coding across reviewers. | page_0013_block_006..page_0013_block_009 |
| bib95 | Voluntariness | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: ASRS participation is voluntary. | page_0008_block_021..page_0008_block_024 |
| bib165 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Train staff in reporting and causal analysis. | page_0005_block_005 |
| bib165 | Feedback | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Return analysis findings and publish recommendations. | page_0005_block_010 |
| bib165 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Replace blame and shame with a learning approach. | page_0006_block_019 |
| bib165 | Integration | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Connect electronic reporting with medical records. | page_0005_block_008 |
| bib165 | Management support | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Secure managerial backing and financial resources. | page_0005_block_010 |
| bib165 | System orientation | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Understand incidents as failures of systems rather than individuals alone. | page_0006_block_019 |
| bib82 | Case-focused | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Prefer detailed contextual incident analysis over superficial counts. | html_p_0007 |
| bib82 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Use reviewers familiar with clinical work and human factors. | html_p_0007 |
| bib82 | Integration | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Reporting complements systematic safety data collection. | html_p_0008 |
| bib83 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Peer experts analyze reports. | html_p_0043 |
| bib83 | Confidentiality | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Anonymity protects identities but limits follow-up and accountability. | html_p_0052 |
| bib83 | Ease of use | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Simplify reporting to support participation. | html_p_0043 |
| bib83 | Feedback | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Relevant continuous feedback sustains reporting. | html_p_0039 |
| bib83 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Provide practical immunity for reporters. | html_p_0043 |
| bib83 | Independence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Independent organizations collect and analyze reports. | html_p_0043 |
| bib83 | Integration | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Confidential near-miss analysis complements accident investigation. | html_p_0047 |
| bib83 | Management support | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Maintain leadership support for reporting. | html_p_0043 |
| bib83 | Shared ownership and accountability | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Involve the community in oversight and support. | html_p_0059 |
| bib83 | Speed and adaptivity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Return meaningful feedback rapidly. | html_p_0043 |
| bib83 | Standardization | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Agreed definitions support collection, priorities and evaluation. | html_p_0013 |
| bib83 | Voluntariness | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Voluntary and mandatory reporting have complementary roles and limitations. | html_p_0050 |
| bib84 | Case-focused | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Analyze local incidents to develop context-appropriate actions. | body_p_0006 |
| bib84 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Use multidisciplinary investigating committees with clinical expertise. | body_p_0051 |
| bib84 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Fear of punishment can persist despite a learning-oriented culture. | body_p_0053 |
| bib84 | Speed and adaptivity | retain_supported | Đổi dẫn chứng từ câu hỏi về thời gian sang đoạn giải thích định nghĩa sự cố thay đổi theo thời gian. | body_p_0003 |
| bib84 | Standardization | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Apply common criteria to score investigation quality. | body_p_0009 |
| bib94 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Trained analysts interpret human and organizational factors. | html_p_0053 |
| bib94 | Confidentiality | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Anonymous reporting is an identified facilitator. | html_p_0045 |
| bib94 | Ease of use | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Use short accessible forms with low reporting effort. | html_p_0050 |
| bib94 | Feedback | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Return findings to reporters and those implementing recommendations. | html_p_0055 |
| bib94 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Protect reporters from disciplinary action. | html_p_0048 |
| bib94 | Management support | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Managers promote reporting through their own conduct. | html_p_0045 |
| bib94 | Standardization | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Make report selection and analysis follow transparent common procedures. | html_p_0053 |
| bib173 | Confidentiality | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Identity protection is a commonly observed design feature. | html_p_0034 |
| bib173 | Ease of use | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Hierarchical input reduces memory demands and reporting effort. | html_p_0041 |
| bib178 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Understanding the reporting purpose and process supports participation. | body_p_0051 |
| bib178 | Ease of use | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Reduce access costs and restrictions on reporting hours. | body_p_0060 |
| bib26 | Case-focused | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Rich contextual descriptions reveal causes beyond aggregate statistics. | html_p_0080 |
| bib26 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Reduce blame and fear of reprisals. | html_p_0093 |
| bib26 | Integration | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Embed reporting within wider quality improvement interventions. | html_p_0095 |
| bib26 | Shared ownership and accountability | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Local clinical ownership supports commitment and learning. | html_p_0099 |
| bib26 | Standardization | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Agreed event definitions enable comparison and evaluation. | html_p_0100 |
| bib26 | System orientation | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Examine broader settings and processes behind reported errors. | html_p_0101 |
| bib92 | Competence | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Train reporters and use expert analysts. | page_0003_block_002 |
| bib92 | Confidentiality | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Anonymous reporting is identified as a supporting condition. | page_0003_block_002 |
| bib92 | Ease of use | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Keep forms concise and interfaces easy to use. | page_0003_block_002 |
| bib92 | Feedback | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Provide outcomes to both reporters and colleagues. | page_0003_block_002 |
| bib92 | Impunity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Support a nonjudgmental culture and protect reporters. | page_0003_block_002 |
| bib92 | Management support | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Institutions communicate safety goals and support reporting staff. | page_0003_block_002 |
| bib92 | Shared ownership and accountability | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Departmental ownership can strengthen frontline commitment. | page_0004_block_004 |
| bib92 | Speed and adaptivity | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Conduct comprehensive analysis promptly. | page_0003_block_002 |
| bib92 | Standardization | retain_supported | Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: Common formats support consistent reporting and analysis. | page_0002_block_004 |

## Phạm vi còn thiếu

Đã rà các đoạn dẫn chứng, nhưng chưa đọc/mã hóa toàn diện cả 11 tài liệu theo mọi chủ đề, bảng và phụ lục; không xem bản 2 là bộ nhãn cuối cùng. Không sửa nhãn chỉ để tăng tỷ lệ trùng; bản 1 vẫn giữ trong literature/original_corpus/versions/v1/.

Nguồn đối chiếu định nghĩa: Table 2, trang 7, cùng phần giải thích trang 6–10 của tyaf019.pdf. CSV kiểm toán có URL và hash đoạn nguồn cho từng quyết định.

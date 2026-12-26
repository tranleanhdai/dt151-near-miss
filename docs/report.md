# DT151 — Hệ thống báo cáo near-miss an ninh mạng

BÁO CÁO TRIỂN KHAI VÀ THỰC NGHIỆM CÓ THỂ TÁI LẬP

Vận dụng safety science vào báo cáo ẩn danh, phân loại và vòng phản hồi.

Nguồn yêu cầu: DT151_Master_Prompt_Codex.docx.

Nền tảng nghiên cứu: Ebert et al. (2025), Learning from safety science: designing incident reporting systems in cybersecurity. DOI: https://doi.org/10.1093/cybsec/tyaf019.

Xuất báo cáo: 2026-10-24 11:25 +07. Môi trường kiểm chứng: Python 3.11.9, Django 5.2.18, Windows.

Tóm tắt: Dự án xây dựng một ứng dụng Django chạy cục bộ, có hai biến thể biểu mẫu, cơ chế tra cứu bằng mã bí mật, phân loại, lịch sử trạng thái, phản hồi và dashboard riêng tư. Dữ liệu tổng hợp gồm ba bộ, mỗi bộ 300 sự kiện. Sáu lượt chính thức đã xử lý 1800 lượt gửi; có 1440 báo cáo được chấp nhận và 0 lỗi hệ thống được ghi nhận. Đầu vào không hợp lệ được chủ động tạo theo protocol, không phải quan sát hành vi con người.

Bằng chứng kiểm thử: 64 test, 0 thất bại/lỗi; HTTP E2E: passed; tái lập độc lập: passed. Các giá trị được đọc từ artifact thực thi lúc tạo tài liệu.

Giới hạn trung tâm: chưa có khảo sát người dùng thật. Trust Score = Not Available. Báo cáo này không khẳng định B tăng lòng tin, giảm sự cố hoặc tái lập đầy đủ tổng quan tài liệu của paper.

<!-- pagebreak -->

# Phạm vi nộp môn học và kết quả cập nhật — 19/10/2026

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


<!-- pagebreak -->

# 1. Bối cảnh, bài toán và đóng góp

Một nguy cơ được chặn trước khi gây thiệt hại thường không để lại một sự cố dễ nhận biết. Người quan sát có thể nghĩ rằng không cần báo cáo, không biết kênh nào phù hợp hoặc lo bị đánh giá vì thao tác của mình. Nếu thông tin chỉ dừng ở cá nhân, tổ chức khó biết các điều kiện nào đã khiến nguy cơ xuất hiện, biện pháp nào đã ngăn hậu quả và việc cải thiện nào nên áp dụng cho trường hợp tiếp theo.

DT151 giải quyết phần kỹ thuật của vấn đề này: tiếp nhận quan sát mà không bắt người gửi tạo tài khoản; hướng dẫn diễn đạt hoàn cảnh; cung cấp kênh phản hồi dựa trên mã; hỗ trợ người xử lý ghi nhận phân loại, hành động và trạng thái. Từ đầu, ứng dụng tránh coi số báo cáo lớn là dấu hiệu chắc chắn rằng tổ chức kém an toàn hoặc hệ thống hiệu quả. Một hệ thống tốt có thể làm số báo cáo tăng vì rào cản chia sẻ giảm, nhưng điều đó cần dữ liệu thực địa để xác định.

Đóng góp triển khai gồm source có phân lớp, database và migrations, giao diện tiếng Việt, kiểm soát truy cập, bộ dữ liệu synthetic có manifest, runner dùng cùng biểu mẫu ứng dụng, raw results và các tài liệu tái lập. Đóng góp phương pháp là phân biệt rõ phép đo kỹ thuật với giả thuyết hành vi và giữ lại cả lỗi validation có chủ đích. Không có mô hình học máy hay bộ dữ liệu sự cố thật được đưa vào dự án.

Phạm vi MVP là một máy local, một nhóm analyst nhỏ và thí nghiệm tuần tự. Những vấn đề về chính sách không trừng phạt, độc lập của bộ phận tiếp nhận, thẩm quyền và sự tin tưởng trong tổ chức được phân tích nhưng không thể hoàn thành bằng việc tạo giao diện. Người triển khai cần phân biệt tính sẵn sàng demo với tính sẵn sàng vận hành một kênh báo cáo thật.

<!-- pagebreak -->

# 2. Near-miss và cách dùng khái niệm

Theo taxonomy được trình bày trong paper, near miss là tình huống có khả năng gây tác động bất lợi đáng kể nhưng hậu quả đó chưa hiện thực hóa. Điều kiện “có khả năng đáng kể” giúp phân biệt với một quan sát ít rủi ro; điều kiện “chưa xảy ra hậu quả” giúp phân biệt với critical incident. Phân loại cần ngữ cảnh: tài nguyên nào bị đe dọa, biện pháp nào đã ngăn hành động và hậu quả nào có thể xảy ra.

Trong DT151, một thư giả mạo không tự động được coi là near miss chỉ vì thuộc nhóm Phishing. Kịch bản synthetic mô tả rõ nguy cơ chiếm quyền và việc dừng thao tác trước khi nhập dữ liệu. Tương tự, một cấu hình chia sẻ sai được xem là near miss trong giả định dữ liệu quan trọng chưa bị truy cập. Nếu không biết dữ liệu đã bị xem hay chưa, analyst cần điều tra và không dùng sự thiếu bằng chứng như khẳng định chắc chắn rằng không có thiệt hại.

Safety science gợi ý quan sát các lớp bảo vệ và điều kiện tiềm ẩn, thay vì chỉ tìm người mắc lỗi cuối cùng. Một phản hồi hữu ích có thể đề xuất bước kiểm quyền trước chia sẻ, thay đổi mẫu hướng dẫn hoặc bổ sung kiểm tra mặc định. Việc ghi “đã xử lý” mà không nêu học được gì không đủ để chứng minh organizational learning.

Các nhóm giao diện của dự án là nhãn vận hành cho việc chuyển báo cáo đến người phù hợp. Chúng không thay thế taxonomy lý thuyết của paper và không bao phủ mọi loại hiện tượng mà một IRS có thể tiếp nhận. Mô tả tự do được giữ lại để analyst đọc từng trường hợp; điểm completeness chỉ kiểm dữ liệu hợp lệ về cấu trúc, không đánh giá đầy đủ giá trị của câu chuyện.

Nguồn khái niệm: Ebert et al. (2025), Table 1 và thảo luận case-based learning. Đây là diễn giải tiếng Việt của DT151.

<!-- pagebreak -->

# 3. Paper gốc: câu hỏi, dữ liệu và phương pháp

Paper “Learning from safety science: designing incident reporting systems in cybersecurity” là review article xuất bản năm 2025 trên Journal of Cybersecurity. Bài đặt câu hỏi thiết kế IRS hiệu quả trong cybersecurity và khai thác kinh nghiệm lâu năm của safety science. Không có cơ sở để coi đây là công trình huấn luyện AI hoặc một ứng dụng A/B đã triển khai với 300 người dùng.

Trong phần Methodology, tác giả thực hiện review-of-reviews theo hướng concept-centric. Tìm kiếm được tiến hành ở Web of Science, Scopus, IEEE Xplore và ACM Digital Library; không giới hạn khoảng thời gian tìm, nhưng giới hạn tiếng Anh. Tiêu chí hướng vào công trình bàn về IRS nói chung; các nghiên cứu chỉ phân tích một hệ thống cụ thể hoặc dữ liệu sự cố không nằm trong cùng phạm vi. Snowballing qua Google Scholar bổ sung tài liệu nền tảng.

Corpus được mô tả gồm 33 toàn văn thuộc y tế và 4 thuộc hàng không, trong giai đoạn 1996–2023, cùng hai sách về báo cáo tai nạn. Phân tích chủ đề được thực hiện trên 37 toàn văn số với MaxQDA. Một người tạo mã ban đầu, sau đó nhóm nghiên cứu thảo luận và chỉnh các chủ đề. Hai sách không được tự cộng vào 37 văn bản số khi mô tả đơn vị phân tích.

Đầu ra chính là taxonomy, kênh báo cáo và chủ đề thiết kế, không phải benchmark completeness hay trust. Dự án đã đọc PDF, thực hiện tìm kiếm điều chỉnh trên Europe PMC và trích bằng chứng có mục tiêu trên một phần corpus gốc. Chưa tái lập độc lập toàn bộ tìm kiếm, sàng lọc và mã hóa của tác giả. Phiếu AI thứ hai và lượt sửa sau phản hồi được ghi riêng, không dùng thay kiểm định của người.

Nguồn: phần Methodology của bài, DOI 10.1093/cybsec/tyaf019. Tài liệu được phát hành CC BY 4.0; diễn giải đã được điều chỉnh sang ngữ cảnh dự án, không phải tuyên bố của tác giả về DT151.

<!-- pagebreak -->

# 4. Taxonomy và kết quả định tính của paper

Table 1 của paper dựa trên Swiss Cheese Model và thuật ngữ cybersecurity. Bảng sau diễn giải cấu trúc ở mức đủ phục vụ thiết kế; không sao chép ví dụ trong bài.

| Nhóm lý thuyết | Cách hiểu khi xem xét báo cáo |
| --- | --- |
| Threat actor | Tác nhân hoặc nhóm có liên quan đến nguồn đe dọa. |
| Threat source | Ý định, cách thức hoặc điều kiện có thể khởi phát nguy cơ. |
| Threat event | Phân biệt marginal incident, near miss và critical incident. |
| Latent factors | Vulnerability và predisposing condition trong hệ thống. |
| Adverse impact | Hậu quả bất lợi của sự kiện. |

DT151 dùng bảy nhóm vận hành: Phishing, Suspicious Link, Unauthorized Access Attempt, Misconfiguration, Data Exposure Risk, Suspicious Authentication và Other. Các nhóm giúp tổ chức giao diện và lọc hàng đợi. Một báo cáo Misconfiguration có thể đồng thời thể hiện một vulnerability, một predisposing condition và một near miss; quan hệ giữa hai taxonomy không phải ánh xạ một–một.

TaxonomyCategory có slug ổn định, mô tả, parent và active. Form chỉ cho chọn nhóm đang active; migration nạp nhóm ban đầu. Quan hệ parent cho phép mở rộng cấu trúc sau này nhưng MVP không tự động diễn giải nguyên nhân hoặc chuyển báo cáo sang taxonomy của paper. Tính nhất quán phân loại trong runner chỉ kiểm nhãn kỳ vọng do generator cấp có được lưu đúng; không phải độ chính xác chuyên gia hoặc classifier.

Nhóm Other giữ ngưỡng báo cáo thấp khi người gửi chưa chắc. Analyst có thể đổi nhóm và ưu tiên trong khu xử lý. Để dùng thật, cần pilot với người không chuyên và chuyên gia ngành nhằm phát hiện nhãn khó hiểu, trường hợp giao nhau và sự khác biệt giữa mức nguy cơ tiềm tàng với thiệt hại đã xảy ra.

<!-- pagebreak -->

# 5. Từ chủ đề thiết kế đến tính năng

| Chủ đề trong Table 2 | Vận dụng / giới hạn DT151 |
| --- | --- |
| Case-based learning | Giữ mô tả, phản hồi hành động; chưa đo học hỏi tổ chức. |
| Competence | Hướng dẫn ngắn; đào tạo analyst chưa được nghiên cứu. |
| Confidentiality | Mã tra cứu, quyền đọc, giảm dữ liệu định danh. |
| Ease of use | Không cần tài khoản, giao diện tiếng Việt. |
| Feedback | B có tra cứu phản hồi public. |
| Impunity | Cần chính sách tổ chức; code không bảo đảm. |
| Independence | Chưa triển khai cơ quan tiếp nhận độc lập. |
| Integration | MVP độc lập, chưa nối SIEM/risk management. |
| Management support | Cần nguồn lực và cam kết ngoài phạm vi phần mềm. |
| Shared ownership/accountability | Cho người gửi biết kết quả qua mã B. |
| Speed/adaptivity | Ghi timestamps; tốc độ analyst thật chưa đo. |
| Standardization | Form, taxonomy, workflow và protocol. |
| System-orientation | Khuyến khích đề xuất thay đổi quy trình. |
| Voluntariness | Gửi tự nguyện, không bắt đăng nhập. |

Bảo mật và ẩn danh có liên quan nhưng không đồng nhất. Người gửi không cung cấp tên không có nghĩa là nội dung hoặc hạ tầng không thể làm lộ danh tính. Vòng phản hồi bằng mã cho phép duy trì một mức liên hệ mà không thu email, nhưng bearer code có thể bị chia sẻ hoặc thất lạc.

Sự tồn tại của tính năng không phải phép kiểm chứng tác động của chủ đề. Ví dụ, có hướng dẫn chưa chứng minh form dễ dùng hơn; có phản hồi chưa chứng minh nội dung hữu ích. Những kết luận đó cần thiết kế nghiên cứu người dùng và quan sát hoạt động tổ chức.

<!-- pagebreak -->

# 6. Phạm vi tái lập và câu hỏi mở

Dự án sử dụng năm nhãn trạng thái: Reproduced, Partially reproduced, Adapted, Not reproduced và Not verifiable. Trong phạm vi hiện tại, phần lớn hạng mục là Adapted vì sản phẩm vận dụng một khuyến nghị vào cấu trúc cụ thể rồi kiểm phần mềm, thay vì lặp lại phương pháp và dữ liệu gốc. Không gán Reproduced chỉ vì một bảng trong bài đã được đọc.

| Thành phần | Trạng thái | Lý do |
| --- | --- | --- |
| Tìm kiếm và sàng lọc tài liệu | Not reproduced | Chưa tìm lại trên bốn cơ sở và snowballing. |
| Thematic analysis | Adapted | Dùng các chủ đề xuất bản để thiết kế tính năng. |
| Coding artifacts gốc | Not verifiable | Chưa tải và kiểm chứng codebook/corpus. |
| Taxonomy và feedback | Adapted | Có triển khai vận hành, không cùng phương pháp gốc. |
| Impunity/independence | Not reproduced | Cần cơ chế tổ chức thực tế. |
| A/B kỹ thuật | Adapted | Phép đo mới, không có bảng gốc tương ứng. |
| Trust thực tế | Not reproduced | Chưa thu dữ liệu người tham gia thật. |

Các hạn chế cần quan tâm gồm chuyển giao safety sang cyber chưa đủ bằng chứng thực nghiệm; thiên lệch lựa chọn và diễn giải tài liệu; thiếu gray literature; corpus y tế chiếm ưu thế; giới hạn ngôn ngữ và review-of-reviews; định nghĩa near miss phụ thuộc ngành; chưa xác lập liên hệ dự báo giữa báo cáo nhỏ và sự cố lớn. Bốn điểm đầu và sự phụ thuộc ngữ cảnh được bàn trong paper; đánh giá tác động của giới hạn tiếng Anh là phân tích phương pháp của dự án.

Ma trận đầy đủ với sáu cột Paper Component, Original Method, Original Result, Our Implementation, Evaluation Method và Reproduction Status nằm trong docs/reproduction_matrix.md. Người đọc có thể kiểm từng khẳng định với paper_analysis.md thay vì suy diễn từ tên dự án rằng đã tái lập toàn bộ công trình.

<!-- pagebreak -->

# 7. Câu hỏi nghiên cứu và tiêu chí thành công

RQ1 xem hướng dẫn và taxonomy có cải thiện completeness; H1 dự đoán B cao hơn A. RQ2 xem vòng feedback ảnh hưởng khả năng nhận và thời gian phản hồi; H2 dự đoán B nhận nội dung hữu ích sớm hơn trong điều kiện tương đương. RQ3 xem cơ chế ẩn danh ảnh hưởng trust; H3 dự đoán người thật chấm B cao hơn. RQ4 kiểm ổn định synthetic; H4 về task completion cao hơn vẫn cần phân biệt giữa tác vụ người và phép gửi tự động.

Protocol kỹ thuật được ghi trước khi chạy trong experiments/configs/protocol.json. Mỗi lượt có 300 payload, 240 hợp lệ và 60 bị làm sai theo quy tắc xác định. Tiêu chí đạt là không lỗi hệ thống, nhận mọi payload hợp lệ, từ chối mọi payload không hợp lệ và mọi báo cáo B được nhận có thể tra cứu phản hồi công khai. Không đặt tiêu chí B phải có mean cao hơn để tránh điều chỉnh generator phục vụ kết luận.

A và B dùng cùng dữ liệu và cùng validators. Đây là đối chứng âm hữu ích: nếu completeness khác nhau bất thường, cần tìm sai lệch ở code hoặc runner trước khi diễn giải đó là lợi ích của hướng dẫn. Synthetic không đọc gợi ý như con người, nên không có cơ sở tự tăng xác suất điền đủ của B.

Đối với nghiên cứu người dùng tương lai, cần phân nhóm ngẫu nhiên hoặc crossover cân bằng với tình huống tương đương, lịch analyst ngang nhau, rubric đánh giá hữu ích định trước và quản lý missing/dropout. Cỡ mẫu cần được biện minh sau pilot; dự án không đưa con số tùy ý. Phiếu Likert hiện chỉ là công cụ thu thập sẵn có, chưa là bằng chứng về độ tin cậy thang đo hoặc lòng tin trong tổ chức.

<!-- pagebreak -->

# 8. Yêu cầu chức năng và kiến trúc

Người báo cáo có thể mở trang chủ, chọn A hoặc B, nhập sự việc và gửi mà không đăng nhập. B bổ sung hướng dẫn và trả mã bảo mật một lần. Tra cứu dùng POST để xem trạng thái và phản hồi public. Người quản trị đăng nhập, có quyền đọc/ghi tương ứng, lọc báo cáo, đổi phân loại, mức ưu tiên và trạng thái, thêm phản hồi và xem lịch sử.

Luồng xử lý: trình duyệt → middleware CSRF/rate limit → ReportForm → service transaction → SQLite. Lookup đi qua validator mã, rate limit và SHA-256, sau đó chỉ truy vấn report B. Dashboard nằm sau kiểm quyền. Experiment runner dùng Django test client gọi cùng public views, tạo phản hồi qua cùng service và lưu artifact bên ngoài DB demo.

Ứng dụng tách reports và dashboard. Config chứa settings/URL/WSGI/ASGI. Các thư mục experiments, data, docs, scripts, templates và static có vai trò riêng. Không dùng SPA, Redis hoặc tác vụ nền vì chưa có yêu cầu khiến chúng cần thiết. Giao diện render server hoạt động khi JavaScript tắt; JS chỉ hỗ trợ clipboard và chỉ báo trường đã điền.

Quyết định sử dụng Python 3.11 thay 3.12 xuất phát từ interpreter có sẵn trên máy. Django 5.2 đáp ứng nhánh 5.x của yêu cầu. UI dùng CSS local thay CDN Bootstrap để demo không cần Internet và không tạo request analytics/font bên thứ ba. Quyết định này được ghi rõ trong README, không được trình bày như đã dùng Bootstrap.

Kiến trúc ưu tiên khả năng đọc, chạy lại và kiểm chứng. Nó chưa giải quyết high availability, tải đồng thời lớn hoặc triển khai đa máy. SQLite có thể gặp tranh chấp writer; điều đó cần thí nghiệm khác thay vì suy ra từ một runner tuần tự thành công.

<!-- pagebreak -->

# 9. Mô hình dữ liệu và tính toàn vẹn

| Model | Trách nhiệm và quan hệ |
| --- | --- |
| NearMissReport | UUID, variant, nội dung, category FK, severity, timestamps, status, completeness, token hash. |
| TaxonomyCategory | Slug duy nhất, tên/mô tả, parent tùy chọn, active. |
| ReportFeedback | FK report; acknowledgement/meaningful; public/internal; timestamp. |
| ReportStatusHistory | FK report; old/new status; changed_at. |
| ExperimentRun | Seed, variant, config JSON, started/finished, status. |
| ExperimentResult | FK run; metric name/value và metadata. |
| UsabilityResponse | Mã nghiên cứu, variant, task completion, 5 mục trust, verified_real. |
| RateLimitBucket | HMAC key, count, expires_at; tách khỏi report. |

Migration ban đầu tạo schema và constraints; migration tiếp theo nạp bảy nhóm taxonomy. Foreign key category sử dụng PROTECT để tránh xóa một nhãn còn được báo cáo tham chiếu. Token hash unique, UUID unique; survey có unique participant_code + variant nhằm tránh cùng mã nộp lặp cho cùng phiên bản.

Service tạo report và lịch sử đầu tiên trong transaction. Service xử lý khóa đối tượng theo khả năng backend, kiểm transition, ghi report và history, rồi thêm feedback cùng transaction. Nếu chuyển trạng thái không hợp lệ, toàn bộ thay đổi bị hủy. Django admin chỉ đọc report để không bỏ qua service; taxonomy và xác minh survey có chức năng quản trị riêng.

Không lưu tên/email/IP trong NearMissReport. Participant_code không liên kết token. Lịch sử chưa ghi actor và chưa chống sửa ở cấp DB operator; đây là giới hạn audit đã ghi nhận. Database demo được giữ trống ban đầu để người dùng tự tạo báo cáo; các test và experiments dùng DB tách biệt.

<!-- pagebreak -->

# 10. Workflow và vòng phản hồi

Quy trình gồm sáu bước: Submitted → Under Review → Classified → Action Required → Resolved → Closed. Chuyển bước theo thứ tự giúp tránh một báo cáo bị đánh dấu hoàn thành trước khi có xem xét. Có thể giữ nguyên trạng thái để thêm phản hồi hoặc chỉnh phân loại; không có chuyển lùi hoặc nhảy bước trong MVP.

Ví dụ demo bắt đầu bằng một cấu hình thư mục sắp công khai. Người gửi mô tả thao tác đã bị dừng trước khi có truy cập. Analyst chuyển báo cáo sang Under Review, xem bối cảnh, phân loại Misconfiguration và ghi đề nghị kiểm quyền trước khi chia sẻ. Sau bước phân loại, nhóm xác định hành động, xác nhận thực hiện và đóng. Hành động minh họa là dữ liệu demo, không phải kết quả xử lý một tổ chức thật.

B có hai loại phản hồi. Acknowledgement chỉ xác nhận hệ thống đã nhận và không tính vào time-to-feedback. Meaningful do analyst nhập, tối thiểu 20 ký tự, có lựa chọn phạm vi public hoặc internal. Giới hạn ký tự chỉ kiểm cấu trúc; app chưa có công cụ đánh giá ngữ nghĩa để bảo đảm nội dung thực sự hữu ích. Khi vận hành thật cần rubric và trách nhiệm của analyst.

Tra cứu chỉ trả phản hồi public của B. A không có kênh phản hồi nâng cao; ghi chú xử lý vẫn có thể lưu nội bộ. Người có mã B là người có quyền đọc nội dung, nên giữ mã chính là một phần bảo vệ báo cáo. Mất mã không được phục hồi bằng tìm tên hoặc email vì ứng dụng không thu các trường này.

MVP cung cấp phản hồi một chiều từ analyst đến người giữ mã, chưa có hội thoại để người gửi bổ sung sau khi nộp. Một vòng làm rõ hai chiều có thể cải thiện điều tra nhưng cũng tăng phạm vi dữ liệu, kiểm soát lạm dụng và thiết kế giao diện; được để lại cho giai đoạn tiếp theo.

<!-- pagebreak -->

# 11. Bảo vệ danh tính và threat model

Tài sản cần bảo vệ gồm nội dung nhạy cảm, phản hồi nội bộ, token, tài khoản analyst và tính đúng của dữ liệu nghiên cứu. Ranh giới chính đi từ trình duyệt đến Django rồi SQLite; người vận hành máy hoặc DB có đặc quyền khác với người sử dụng web. Không có tuyên bố ẩn danh tuyệt đối.

| Rủi ro | Kiểm soát MVP | Phần còn lại |
| --- | --- | --- |
| XSS / CSRF / SQLi | Autoescape, CSP, CSRF token, ORM | Chưa pentest bên ngoài. |
| Đoán mã / spam | 256-bit token; hash; rate limit | Không chống bot phân tán. |
| Rò token | POST; no-store; same-origin referrer; không log body | Người giữ mã có thể chia sẻ mã. |
| Đọc dashboard trái phép | Staff + view/change permission | Admin login cần bảo vệ thêm khi production. |
| PII trong free text | Nhắc nhở; regex email/password/token | Không nhận diện mọi PII. |
| Insider misuse | Phân quyền, history, internal/public | DB operator vẫn có quyền, audit chưa bất biến. |
| Metadata bên thứ ba | Không analytics/CDN/remote font | Proxy/thiết bị có thể ghi metadata. |

Rate limit dùng HMAC có secret, purpose, địa chỉ và cửa sổ phút; không lưu địa chỉ thô hoặc nối bucket với report. Bucket hết hạn sau 120 giây và được dọn khi có request giới hạn kế tiếp. Khi server rảnh, không có background job tự dọn. NAT có thể gom người dùng; reverse proxy cần cấu hình riêng, không tin tùy tiện X-Forwarded-For.

Production cần TLS, DEBUG=0, secret riêng, cấu hình hosts, backup/retention, bảo vệ đăng nhập và audit phù hợp. Các thiết lập production có trong settings nhưng chưa triển khai thực tế. Threat model chi tiết và test tương ứng nằm ở docs/threat_model.md.

<!-- pagebreak -->

# 12. Giao diện A/B và khảo sát

Giao diện dùng navy, trắng và cyan; trang chủ giải thích near-miss bằng tình huống ngắn, ưu tiên hành động gửi và tra cứu. Các form có label, thông báo lỗi và đường dẫn điều hướng. CSS chuyển cột thành một cột trên màn hình nhỏ. Đây là thiết kế dự kiến hỗ trợ responsive; kiểm HTTP không thay cho việc quan sát layout trên nhiều thiết bị.

A gồm năm trường bắt buộc: title, description, category, occurred_at và severity. B giữ cùng năm trường và validation, thêm mô tả taxonomy, gợi ý cách kể sự việc, giải thích ẩn danh, kiểm tra sơ bộ trường điền, mã tra cứu và phản hồi. Chỉ báo phía trình duyệt được ghi là kiểm tra sơ bộ; server quyết định dữ liệu hợp lệ và không tin giá trị điểm gửi từ client.

Khảo sát có năm câu Likert 1–5: tin danh tính được bảo vệ; cảm thấy an toàn khi báo cáo; tin báo cáo được xử lý; hiểu cách dùng dữ liệu; sẵn sàng dùng tiếp. Có câu task completion và đồng ý tham gia. Mã P-XXXXXXXX do nghiên cứu cấp, khác hoàn toàn mã tra cứu. Không dùng tên/email làm mã.

Survey mới mặc định verified_real=False. Chỉ nhân sự có quyền và có bằng chứng phiên tham gia mới xác nhận trong admin. Dashboard chỉ tính câu trả lời đã xác minh, tính trung bình trong mỗi người trước khi tổng hợp theo variant. Hiện không có phiên tham gia thật. Unit test tạo survey giả để kiểm tính toán trong DB test rồi rollback; không đưa dữ liệu đó vào báo cáo nghiên cứu.

Sẵn có phiếu hỏi không chứng minh độ tin cậy hoặc giá trị đo của thang. Pilot cần kiểm mức hiểu từng câu, ảnh hưởng mong muốn xã hội, cảm giác bị giám sát và khác biệt thứ tự A/B. Form time và human task completion hiện chưa được tự động đo trong phiên thật.

<!-- pagebreak -->

# 13. Synthetic data và manifest

Generator v1.0.0 dùng random.Random(seed). Ba seed 42, 123 và 2026 mỗi seed có 300 dòng, gồm Phishing 80, Unauthorized Access 50, Misconfiguration 60, Suspicious Link 50 và Other 60. Hai nhóm giao diện bổ sung không có kịch bản trong bộ mặc định. Tất cả thời điểm giả lập nằm trong năm 2025 và có timezone UTC.

Mỗi dòng có event_id, event_type, title, description, occurred_at, severity, expected_category, expected_required_fields, is_near_miss, source_type, generator_version và seed. Mô tả có nhãn SYNTHETIC và mã tình huống; không chứa tài khoản hoặc dữ liệu người thật. Nhãn near miss là giả định của kịch bản, chưa được chuyên gia độc lập phân loại.

Manifest ghi schema, generator version, timestamp tạo, SHA-256 bytes CSV, số dòng, trùng ID, trùng toàn dòng, ô thiếu và phân bố category. Trình đọc CSV từ chối schema sai, id trùng, category không hợp lệ, thời điểm không phù hợp và giá trị ngoài miền. Unit tests kiểm lỗi CSV và kiểm checksum sau sinh.

| Seed | Dòng | Trùng ID | Thiếu ô |
| --- | --- | --- | --- |
| 42 | 300 | 0 | 0 |
| 123 | 300 | 0 | 0 |
| 2026 | 300 | 0 | 0 |

Các câu chuyện dùng ít mẫu ngôn ngữ nên không độc lập về ý nghĩa. ID duy nhất và checksum tái lập chỉ chứng minh tính toàn vẹn bytes, không chứng minh tính đại diện của dữ liệu. Không dùng VCDB hoặc VERIS; không cần Internet khi sinh lại. Toàn bộ checksum dài và schema chi tiết có trong data/manifests/dataset_manifest.json và data/data_dictionary.md.

<!-- pagebreak -->

# 14. Thiết kế và thực thi thí nghiệm

Mỗi seed được dùng cho cả A và B. Runner hoán đổi thứ tự biến thể theo seed, chạy cùng máy và cùng schema. Database thí nghiệm là file mới trong experiments/scratch, tách khỏi db.sqlite3 của demo. Các lượt chính thức lưu tất cả raw CSV/JSON, không bỏ lượt chậm hoặc lỗi. Khi chạy lại cùng thư mục, artifact cũ được archive.

Từ dataset đầy đủ, cứ mười payload thì một payload bị xóa mô tả và một payload bị thay ngày bằng chuỗi sai. Cả A/B nhận cùng quy tắc và cùng thứ tự kịch bản trong seed. Đây là phép thử có chủ đích của validation, không mô phỏng xác suất người dùng đọc hướng dẫn. 240 đầu vào còn lại phải qua validation.

Mỗi tình huống dùng Django test client với CSRF bật, lấy cookie từ form trước POST. Middleware, render template, ORM và service thật đều tham gia. Địa chỉ benchmark tách cho từng sự kiện để rate limiter không biến thử nghiệm xác thực đầu vào thành một bài kiểm throttling; rate limiter được kiểm riêng bằng negative tests. Test client chạy trong tiến trình, không mô phỏng độ trễ mạng hay JavaScript trình duyệt.

Sau khi nhận, script thực hiện phản hồi theo cùng lịch ngay lập tức ở cả hai biến thể: B public, A internal. B tiếp tục tra cứu và kiểm nội dung phản hồi xuất hiện. Mã chỉ dùng trong bộ nhớ rồi bỏ, không export. Raw record giữ event_id, seed, variant, validity từng trường, accepted/rejected, error_type, latency, status, feedback timestamps và nhãn synthetic/scripted.

Runtime dùng perf_counter; CPU dùng process_time; peak allocations dùng tracemalloc. Việc bật tracemalloc tạo overhead như nhau theo thiết kế, nhưng kết quả không tương đương performance production. Mỗi raw JSON có environment, checksum dữ liệu và protocol để người khác kiểm nguồn gốc phép đo.

<!-- pagebreak -->

# 15. Định nghĩa metric và xử lý dữ liệu thiếu

Completeness đầu vào = tổng trọng số các trường hợp lệ chia tổng trọng số năm trường yêu cầu. Mỗi trọng số bằng 1. “Hợp lệ” là qua đúng field validator của ReportForm, bao gồm độ dài, enum, nhóm active, định dạng/ngưỡng ngày và kiểm mẫu nhạy cảm; không chỉ là khác rỗng. Runner lưu validity từng trường. Một payload sai một trường có điểm 0.8 và bị từ chối lưu.

Completeness đã nhận là điểm của report sau validation đầy đủ, do đó bằng 1.0 cho cả A/B. Đây là ceiling effect của form bắt buộc, không phải thước đo nội dung kể chuyện hoặc hiệu quả hướng dẫn. Để kiểm H1 ở người thật nên chấm nội dung/rubric bổ sung và quan sát bản nháp/lỗi sửa, với sự đồng ý phù hợp.

Time-to-feedback = timestamp phản hồi meaningful public đầu tiên trừ timestamp tạo report B. Acknowledgement và internal bị loại. B chưa có phản hồi là missing/censored tại thời điểm đo; A không có kênh public nên là Not applicable. Xuất mean, median, SD, P90, P95 và max cho giá trị quan sát; coverage dùng số B có phản hồi chia tổng B đã nhận, đồng thời ghi số censored.

Error rate hệ thống = số attempt có lỗi bất ngờ chia tổng attempt. Validation rejection rate được xuất riêng. Throughput là tổng attempt/runtime và bao gồm cả GET form, validation, write, review, lookup ở B; không phải benchmark một endpoint đồng nhất. Classification consistency là nhãn lưu khớp expected_category; không gọi là Accuracy của AI.

Trust score chỉ từ người thật đã xác minh; không có dữ liệu thì N/A, không thay bằng 0 hoặc các câu trả lời synthetic. Human task completion và form time hiện N/A. Các hàm describe lọc None và không biến missing feedback thành tốc độ phản hồi tức thì.

<!-- pagebreak -->

# 16. Kết quả sáu lượt chính thức

| Seed | Variant | Lượt | Nhận | Từ chối | Lỗi HT | C đầu vào |
| --- | --- | --- | --- | --- | --- | --- |
| 42 | A | 300 | 240 | 60 | 0 | 0.960 |
| 42 | B | 300 | 240 | 60 | 0 | 0.960 |
| 123 | A | 300 | 240 | 60 | 0 | 0.960 |
| 123 | B | 300 | 240 | 60 | 0 | 0.960 |
| 2026 | A | 300 | 240 | 60 | 0 | 0.960 |
| 2026 | B | 300 | 240 | 60 | 0 | 0.960 |

Nguồn: experiments/processed_results/summary.json và raw_results/seed*_*.json. Tổng 1800 lượt gửi được giữ trong bảng; không chọn một seed thuận lợi để thay thế toàn bộ. Mỗi lượt nhận 240/300 và từ chối 60/300 theo protocol; accepted completeness bằng 1.0. Với 80% payload điểm 1 và 20% điểm 0.8, mean completeness đầu vào 0.96 là hệ quả kiểm chứng được của quy tắc đã định trước.

Mean bằng nhau giữa A/B không kiểm bác H1. Script không có khả năng nhận thức hướng dẫn nên không tạo được bằng chứng hành vi. Kết quả cho thấy hai biến thể thực thi quy tắc dữ liệu ngang nhau và không làm sai kết quả vì khác giao diện. Lợi ích feedback của B được kiểm ở khả năng chuyển giao nội dung, không được diễn giải là thay đổi trust.

Lỗi hệ thống được đếm riêng với đầu vào không hợp lệ. Việc báo cáo 360 lần từ chối trên 1.800 attempt như “hệ thống lỗi 20%” sẽ làm sai kết luận. Ngược lại, 0 lỗi hệ thống trong kiểm thử tuần tự này không bảo đảm không còn lỗi trong tải đồng thời, backend khác hoặc dữ liệu ngoài phân bố đã sinh.

Các metric mới của dự án không được gán thành kết quả gốc của paper. Đây là báo cáo quan sát thực thi phần mềm; nguồn gốc, sự phụ thuộc dữ liệu và giới hạn suy luận đi cùng mọi biểu đồ ở các trang sau.

<!-- pagebreak -->

# 17. Completeness và thời gian phản hồi

![Completeness đầu vào A/B](../experiments/figures/completeness_ab.png)

![Phân bố thời gian feedback B](../experiments/figures/feedback_distribution.png)

Hai cột completeness bằng nhau vì payload ghép cặp và cùng validator. Phân bố feedback chỉ chứa B với phản hồi public do script tạo ngay; không có chuỗi A bằng 0. Các đuôi thời gian phản ánh chi phí phần mềm, filesystem và điều kiện chạy, không phải sự chậm trễ của chuyên gia.

<!-- pagebreak -->

# 18. Phân bố nhóm và trạng thái

![Phân bố nhóm quan sát](../experiments/figures/category_distribution.png)

![Trạng thái cuối của attempt](../experiments/figures/status_distribution.png)

Biểu đồ nhóm đếm một lần cho mỗi cặp A/B để tránh nhân đôi số tình huống. Trạng thái not_submitted là nhãn raw experiment cho payload bị từ chối, không phải một trạng thái của NearMissReport. Các report được nhận dừng ở Under Review theo kịch bản kỹ thuật; khả năng đi đủ sáu bước được kiểm riêng trong unit test.

<!-- pagebreak -->

# 19. Độ ổn định và phân tích lỗi

![Độ ổn định giữa các seed](../experiments/figures/stability_across_seeds.png)

![Từ chối validation và lỗi hệ thống](../experiments/figures/error_rate.png)

A/B trùng đường không phải lỗi xuất biểu đồ: quy tắc đầu vào và kiểm tra giống nhau. Sáu lượt chính thức không có system error. Trong phát triển, test lookup sai mã từng gây AttributeError do dùng unbound form; lỗi đã được sửa và được kiểm lại. Lịch sử này có trong PROGRESS.md, không bị lẫn với lỗi của sáu lượt chính thức.

<!-- pagebreak -->

# 20. Thống kê ghép cặp và chi phí tính toán

| Seed | B median (s) | B P90 (s) | B P95 (s) | B max (s) | Coverage |
| --- | --- | --- | --- | --- | --- |
| 42 | 0.0372 | 0.0397 | 0.0409 | 0.0604 | 1.000 |
| 123 | 0.0352 | 0.0375 | 0.0395 | 0.0510 | 1.000 |
| 2026 | 0.0360 | 0.0378 | 0.0384 | 0.0530 | 1.000 |

| Seed | Var | Wall (s) | CPU (s) | Peak Python MiB | Attempts/s |
| --- | --- | --- | --- | --- | --- |
| 42 | A | 19.79 | 18.81 | 2.45 | 15.16 |
| 42 | B | 27.29 | 25.91 | 5.48 | 10.99 |
| 123 | A | 19.27 | 18.25 | 2.80 | 15.57 |
| 123 | B | 26.19 | 24.53 | 3.75 | 11.46 |
| 2026 | A | 19.38 | 18.19 | 2.83 | 15.48 |
| 2026 | B | 26.21 | 25.02 | 3.47 | 11.45 |

| Metric | Mean Δ B−A | 95% CI mô tả | Cohen dz | Sign-flip p |
| --- | --- | --- | --- | --- |
| input_completeness_mean | 0.000 | [0.000, 0.000] | N/A | 1.000 |
| system_error_rate | 0.000 | [0.000, 0.000] | N/A | 1.000 |
| runtime_seconds | 7.084 | [6.173, 7.995] | 19.321 | 0.250 |

Đơn vị phân tích là ba cặp seed, không phải 300 người độc lập. CI dùng phân bố t có nhãn mô tả, Cohen dz chỉ xác định khi SD chênh khác 0; sign-flip exact chỉ có tám phép gán dấu. CI [0,0] ở metric không biến thiên là suy biến của dữ liệu kỹ thuật, không bảo đảm hiệu quả ở người bằng 0.

B thực hiện thêm acknowledgement và lookup nên runtime pipeline có nhiều công việc hơn A. Không dùng chênh runtime này để đánh giá cảm nhận nhanh/chậm của người điền form. Peak tracemalloc là Python allocation được theo dõi, không đo toàn RSS. Chi phí tính toán thay đổi khi chạy lại; kiểm tái lập chỉ yêu cầu cùng kết quả chức năng và cùng payload, không yêu cầu timestamp hoặc latency trùng từng byte.

<!-- pagebreak -->

# 21. Kiểm thử và kiểm chứng tái lập

Bộ pytest đã thực thi 64 test; thất bại/lỗi: 0. Bằng chứng là docs/test-results.xml. Django migrations đã áp dụng thành công; check không báo lỗi trong môi trường local. Các kiểm thử dùng database riêng, không tạo dữ liệu người thật trong DB demo.

Các nhóm kiểm tra bao gồm gửi đúng, thiếu/trống/quá dài, taxonomy inactive hoặc sai ID, ngày sai/tương lai, token hash và uniqueness, lookup sai, public/internal visibility, workflow đúng thứ tự và rollback, staff/view/change permission, CSRF, XSS escaping, SQLi token, rate limit qua nhiều client, các trang chính, CSV sai, dữ liệu trùng, manifest checksum, completeness thật sự kiểm validity, missing feedback và survey chưa xác minh.

Live HTTP E2E có trạng thái passed với 13 response ghi nhận. Script khởi động runserver loopback, kiểm trang chủ/static, gửi B, tra cứu, đăng nhập admin bằng cookie/CSRF, thêm phản hồi qua dashboard và tra cứu lại. Tài khoản chỉ có trong DB verification, mật khẩu ngẫu nhiên không được in. Server tạm được dừng sau kiểm tra. Điều này không thay thế browser visual QA.

Tái lập độc lập: passed. Đã đối chiếu 1800 dòng qua sáu seed/variant trên database mới. Các trường ổn định gồm event_id, completeness, field validity, accepted/rejected, lookup result, category và status. Các trường thời gian được loại có chủ đích. Chi tiết nằm trong docs/reproducibility-verification.json.

Checksum xác minh các CSV synthetic và artifact kết quả; không chứng minh tính đúng ngữ nghĩa hoặc tính đại diện nghiên cứu. Gói dependencies được khóa theo môi trường đã cài. Đã bổ sung Edge browser QA và thử tải local 1/5/10 worker, có screenshot và số đo trước/sau sửa trong phần kiểm tra mở rộng. Chưa chạy trên Linux, điện thoại vật lý hoặc máy chủ production.

<!-- pagebreak -->

# 22. Hạn chế, hướng phát triển và kết luận

Giới hạn lớn nhất là thiếu dữ liệu người thật. H1–H4 liên quan trust/usability và tính hữu ích của phản hồi chưa được xác minh. Synthetic giúp phát hiện lỗi luồng, validation và xử lý missing, nhưng không phản ánh do dự, sợ bị đánh giá, cách hiểu near-miss hoặc độ tin cậy của một tổ chức. Các mẫu mô tả ít đa dạng; severity và nhãn expected được generator cấp.

Hạn chế sản phẩm gồm SQLite local, chưa có hội thoại bổ sung hai chiều, audit chưa ghi actor và chưa chống sửa, rate limit cửa sổ cố định, chưa chống spam phân tán, không file upload và chưa có chính sách retention tự động. Đã kiểm Edge desktop/mobile viewport và xem screenshot; chưa bảo đảm layout trên mọi trình duyệt hoặc điện thoại vật lý. Không có tuyên bố production-ready.

Bước tiếp theo nên là pilot người thật trước khi thêm kiến trúc nặng hơn: chuẩn hóa rubric nội dung; xây tình huống tương đương; cân bằng thứ tự; xác minh thang đo trust; ghi thất bại và dropout. Song song, cần quan sát analyst có thực sự rút ra cải thiện hệ thống hay chỉ thay đổi trạng thái. Nếu triển khai, phải xây chính sách không trừng phạt, độc lập phù hợp, audit, retention và quyền truy cập.

Kết luận được dữ liệu hỗ trợ: MVP có luồng báo cáo và phản hồi hoạt động, các kiểm soát đã được kiểm trong phạm vi local, pipeline chạy đủ ba seed cho mỗi biến thể và tạo artifact có thể kiểm tra. Dự án minh bạch về mặt nào là nội dung paper, mặt nào là thiết kế mới và mặt nào chưa có bằng chứng. Việc không tuyên bố B vượt trội khi chưa có nghiên cứu người dùng là một phần tính đúng của kết quả.

Kịch bản demo sáu phút và dàn ý mười hai slide nằm trong docs/demo_script.md và docs/presentation_outline.md. README có lệnh chạy lại, vị trí các artifact và cách tạo tài khoản quản trị riêng.

<!-- pagebreak -->

# 23. Tài liệu tham khảo và hướng dẫn kiểm tra

1. Ebert, N., Schaltegger, T., Ambuehl, B., Geppert, T., Trammell, A., Knieps, M., & Zimmermann, V. (2025). Learning from safety science: designing incident reporting systems in cybersecurity. Journal of Cybersecurity, 11(1), tyaf019. https://doi.org/10.1093/cybsec/tyaf019. Đã đọc bản HTML xuất bản ngày 2026-10-11. Paper CC BY 4.0; nội dung diễn giải tiếng Việt được DT151 soạn lại và không ngụ ý được tác giả gốc xác nhận.

2. DT151_Master_Prompt_Codex.docx. Tài liệu yêu cầu do người dùng cung cấp. Đây là nguồn đặc tả, không phải nguồn bằng chứng khoa học.

3. DT151 synthetic generator v1.0.0, experiments/generate_events.py; data/manifests/dataset_manifest.json. Dữ liệu tự soạn, license CC0-1.0, không nhập dữ liệu VCDB/VERIS.

4. Kết quả thực thi DT151: experiments/raw_results, processed_results, figures và results_manifest.json. Thống kê được tính từ các artifact này bằng script đi kèm.

5. Bằng chứng kiểm thử: docs/test-results.xml; runtime-verification.json; reproducibility-verification.json; environment.json. Các tệp ghi trạng thái thực thi, không được trình bày như nguồn xuất bản ngoài.

Để kiểm báo cáo, bắt đầu từ bảng sáu lượt và mở raw JSON cùng seed/variant. So checksum dataset trong config với manifest, đọc field_validity của một payload bị từ chối và kiểm timestamp meaningful của B. Chạy scripts/verify_environment.py để kiểm bytes, rồi chạy đủ pipeline trên thư mục reproduction và đối chiếu fields ổn định. Không kỳ vọng latency và timestamp khớp hoàn toàn giữa máy hoặc lần chạy.

Báo cáo Word được dựng từ nội dung Markdown và các PNG bằng python-docx. Tài liệu đặt ngắt trang theo từng phần để hướng tới quy mô 20–30 trang; số trang hiển thị thực tế còn phụ thuộc Word/font và chưa được xác nhận bằng render PDF. Không gán số trang dự kiến thành số trang đã quan sát. Không có trích dẫn ngoài nào được thêm chỉ để làm dài danh mục.

<!-- pagebreak -->

# 24. Kiểm tra kỹ thuật mở rộng trên trình duyệt và tải đồng thời

Bộ kiểm tra mới gồm 57 pytest, 15 kiểm tra Edge và 540 lượt tải HTTP trong mỗi đợt. Trạng thái quality gate: passed.

Hai lỗi thật đã được phát hiện sau bản MVP ban đầu: Edge gửi Origin:null khi policy no-referrer áp dụng trên HTTP local, và SQLite bị khóa khi writer đồng thời. Đã đổi referrer sang same-origin, vẫn chặn origin ngoài/null; đồng thời dùng transaction_mode=IMMEDIATE để tránh nâng khóa giữa transaction. Không tắt CSRF và không retry để giấu lỗi.

Lượt tải ban đầu có 87 lỗi; lượt chẩn đoán có 92 lỗi; sau sửa có 0 lỗi, mỗi đợt 540 lượt. Tất cả raw kết quả được giữ lại trong experiments/load_results. Số bản ghi được đối chiếu với số báo cáo nhận; không bỏ các lượt thất bại.

![Tải HTTP trước và sau sửa](qa/load_errors.png)

![Thời gian task theo worker sau sửa](qa/load_latency.png)

Thử trên 3 seed, A/B, 1/5/10 worker bằng threaded runserver local, mọi input hợp lệ. Capacity mode chỉ nâng threshold trong QA settings, giữ công việc DB của limiter; giới hạn thật được kiểm riêng. A gồm GET+submit, B thêm lookup. Không diễn giải latency thành thời gian người điền form hoặc benchmark production.

Edge đã kiểm gửi A/B, copy mã, admin login, feedback, survey chưa xác minh, sáu ảnh thí nghiệm và viewport mobile không tràn ngang. Screenshot ở docs/qa. Chưa kiểm điện thoại vật lý hoặc các browser khác. Survey do script tạo chỉ phục vụ QA, Trust Score vẫn Not Available.

Báo cáo chi tiết: docs/qa_results.md. Lệnh tái chạy toàn bộ: python scripts/run_quality_gate.py, sau khi cài requirements-qa.txt và Microsoft Edge.

<!-- pagebreak -->

# Mô phỏng đối chiếu paper

# Kết quả mô phỏng bám taxonomy và cơ chế thiết kế trong paper

Run: `experiments/paper_results/selective_20261024`. Hoàn tất UTC: 2026-10-24T04:24:36.637108+00:00. Trạng thái: **passed**.

Nguồn khái niệm: [Ebert et al. (2025), Tables 1–2](https://doi.org/10.1093/cybsec/tyaf019). Phương pháp và giới hạn ở [paper_simulation.md](paper_simulation.md). Đây là phép thử do DT151 tự thiết kế, không phải thí nghiệm A/B gốc của paper.

## Kết quả chạy thật

- **27 cốt truyện tự soạn**, mở rộng với 10 replica và 3 seed thành **810 bản ghi**. Không phải 810 người hoặc quan sát độc lập.
- Kiểm quy tắc định nghĩa trên structured facts: **0 trường hợp lệch nhãn đã soạn**. Không gọi là AI accuracy hoặc gold-label agreement.
- **720 bản ghi ngoài near miss hoặc thiếu thông tin** được giữ ở scope review của runner. App chưa có semantic classifier tự động để chặn các nội dung này nếu người dùng tự gửi.
- Các ca near miss được gửi qua cả A/B: **180 lượt**, **0 lượt không đạt kiểm tra**.
- Mỗi báo cáo được nhận đi đủ workflow tới Closed, có sáu history entries; CSRF bật, analyst cần quyền đọc/ghi.
- Token B chỉ dùng trong bộ nhớ; raw output không chứa token, mật khẩu hay PII thật.

| Variant | Điều kiện | Báo cáo | Kiểm tra đạt | Public feedback | Coverage | Trạng thái thời gian |
|---|---|---:|---:|---:|---:|---|
| A | acknowledgement_only | 36 | 36 | 0 | N/A | not_applicable |
| A | internal_only | 27 | 27 | 0 | N/A | not_applicable |
| A | meaningful_public | 27 | 27 | 0 | N/A | not_applicable |
| B | acknowledgement_only | 36 | 36 | 0 | 0.0 | censored |
| B | internal_only | 27 | 27 | 0 | 0.0 | censored |
| B | meaningful_public | 27 | 27 | 27 | 1.0 | observed_scripted |

Ở điều kiện acknowledgement_only, xác nhận tự động không được tính là meaningful feedback. Ghi chú internal không xuất hiện trong lookup B. Meaningful public được hiển thị cho người giữ mã B. A không có kênh tra cứu, coverage/time công khai là Not applicable, không phải 0 giây.

![Bao phủ taxonomy](../experiments/paper_results/selective_20261024/taxonomy_coverage.png)

![Kiểm cơ chế phản hồi](../experiments/paper_results/selective_20261024/feedback_controls.png)

## Những con số này chứng minh điều gì?

Chúng hỗ trợ tính nhất quán của quy tắc đã viết và luồng phần mềm trong những ca đã dựng. Tỷ lệ coverage 1 ở nhánh public được tạo bởi điều kiện thí nghiệm chủ động, không phải bằng chứng tác động hành vi. Chưa có người đánh nhãn độc lập hoặc người dùng thật. Không kiểm định significance trên bản lặp để giả lập cỡ mẫu lớn.

Delay giả định 1.800/7.200/86.400 giây nằm ở cột simulated_feedback_seconds, chỉ dành cho kịch bản. Thời gian script chạy thật nằm ở observed_feedback_seconds; không trộn hai cột. Cả hai không đại diện tốc độ chuyên gia xử lý sự cố thật.

## Bằng chứng và chạy lại

Dataset: data/paper_aligned/scenarios_seed42.json và các seed còn lại, CSV, manifest. Raw kiểm tra: `experiments/paper_results/selective_20261024/definition_checks.csv` và `application_checks.csv`; JSON tương ứng, summary và checksum nằm cùng thư mục. Protocol được ghi trước chạy; source hashes nằm trong summary.

```powershell
.venv\Scripts\python.exe scripts/run_paper_alignment.py --label paper_run_02
.venv\Scripts\python.exe scripts/summarize_paper_alignment.py
```

Giữ trạng thái tái lập paper là **Adapted**. Methodology tổng quan tài liệu, screening và thematic coding gốc vẫn **Not reproduced**. Trust Score = **Not Available**.


<!-- pagebreak -->

# Tái lập tổng quan tài liệu: kết quả và giới hạn

# Kết quả tái lập tổng quan tài liệu — phiên bản điều chỉnh

Trạng thái: đã dựng lại bảng công bố và thực hiện tìm kiếm công khai; **chưa hoàn tất sàng lọc toàn văn và mã hóa độc lập**. Không dùng dữ liệu mô phỏng cho phần này.

## Bằng chứng đã thực hiện

- Trích Table A2 từ bản HTML của nhà xuất bản: 37 dòng, 14 chủ đề, 209 liên kết. Bốn bản hiển thị của bảng có dữ liệu giống nhau; tổng của cả 14 cột khớp hàng Total.
- Bảng có hai sách (bib23 và bib36). Vì vậy 37 dòng của Table A2 **không được tự động đồng nhất** với mô tả 33 review y tế + 4 hàng không trong phần phương pháp. Chưa giải quyết được sự khác biệt thành phần corpus này.
- Europe PMC trả về 421 record; tải đủ 421; sau khử trùng DOI, hoặc title/year khi thiếu DOI: 421 record, 0 trùng.
- 7/37 dòng Table A2 khớp DOI hoặc tiêu đề chuẩn hóa với lượt tìm kiếm. Đây là độ giao nhau của hai danh sách, không phải recall của systematic review.
- Đã sàng lọc sơ bộ 421 record bằng một AI: 384 loại, 37 ứng viên; kiểm tra có mục tiêu 12 toàn văn, 25 chưa đánh giá được. Xem docs/literature_screening_results.md.

## Sai khác phương pháp

Europe PMC thay thế bốn nguồn WoS/Scopus/IEEE/ACM; chỉ tìm title/abstract, không tái lập trường keywords. Filter English và review, không giới hạn năm. Phạm vi thiên về y sinh, không đại diện đầy đủ hàng không. Lượt tìm kiếm mới có thể thu bài sau 2023. Chưa chạy snowballing Google Scholar. Đã có trích dẫn chứng có mục tiêu từ các toàn văn truy cập được; chưa đánh giá đầy đủ corpus hoặc mã hóa độc lập bởi con người.

Ma trận dưới đây là **mã do tác giả bài gốc công bố**, không phải kết quả thematic analysis mới của dự án. Tên cột Case-focused được giữ nguyên Table A2, dù Table 2 dùng Case-based learning.

| Chủ đề Table A2 | Số dòng được gán |
|---|---:|
| Case-focused | 19 |
| Feedback | 18 |
| Impunity | 28 |
| Integration | 12 |
| Management support | 18 |
| Shared ownership and accountability | 9 |
| Standardization | 19 |
| Competence | 27 |
| Confidentiality | 13 |
| Ease of use | 15 |
| Independence | 6 |
| Speed and adaptivity | 8 |
| System orientation | 9 |
| Voluntariness | 8 |

## Kiểm tra và chạy lại

```powershell
.venv\Scripts\python.exe scripts/reconstruct_literature.py
.venv\Scripts\python.exe scripts/search_literature.py
.venv\Scripts\python.exe scripts/summarize_literature.py
```

Lệnh search tạo thư mục thời gian mới, không ghi đè dữ liệu thô. Lệnh summarize kiểm checksum nguồn và từng trang API. Dữ liệu nằm ở `literature/published_corpus.csv`, `published_theme_matrix.csv`, `published_theme_evidence.csv`, `search_overlap.csv`; lượt tìm kiếm hiện tại: `literature/searches/20261012T035515864421Z`. Abstract gốc được giữ trong raw JSON để sàng lọc, không đưa toàn bộ vào báo cáo.

Nguồn bài gốc: https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596 (CC BY 4.0; Table A2 và References). API: https://europepmc.org/RestfulWebService. Truy vấn, thời điểm UTC, URL, số lượng và SHA256 nằm trong manifest của từng lượt.

## Công việc nghiên cứu còn lại

1. Kiểm tra độc lập các quyết định sơ bộ đã lưu cho từng record, đặc biệt các bài loại chỉ từ tiêu đề.
2. Hoàn tất tiếp cận và đánh giá các toàn văn còn thiếu; không coi thiếu truy cập là không đạt tiêu chuẩn.
3. Đối chiếu corpus bài gốc, làm snowballing, giải quyết khác biệt giữa Table A2 và mô tả phương pháp.
4. Mở rộng và kiểm tra độc lập mã hóa có dẫn chứng đã có. Dùng 14 mã có sẵn là deductive adaptation; không phải tái lập inductive coding.

Chưa có căn cứ công bố tái lập toàn bộ paper hoặc phần trăm hoàn thành nghiên cứu.


<!-- pagebreak -->

# Sàng lọc và mã hóa tài liệu thật

# Sàng lọc và trích dẫn chứng từ tài liệu thật

Ngày cập nhật: 12/10/2026. Đã thực hiện một lượt sàng lọc do **một AI đánh giá**, chưa có kiểm tra độc lập của con người. Không có nhãn do người dùng khảo sát hoặc chuyên gia cung cấp.

## Kết quả quan sát

| Bước | Số lượng |
|---|---:|
| Record đã đọc tiêu đề | 421 |
| Record có đọc thêm abstract | 134 |
| Loại ở bước tiêu đề/abstract | 384 |
| Giữ lại để kiểm tra toàn văn | 37 |
| Toàn văn XML tải được và kiểm tra các phần liên quan | 12 |
| Chưa có toàn văn đã xác minh để đánh giá | 25 |
| Dòng mã hóa có dẫn chứng đoạn và checksum | 41 |

![Luồng sàng lọc điều chỉnh](literature/review_flow.png)

37 bài ứng viên không phải 37 review của bài gốc. 12 bài được đưa vào **tạm thời** cho trích dẫn chứng có mục tiêu; không tuyên bố đã đọc hết mọi đoạn, bảng và phụ lục. 25 bài còn lại giữ trạng thái chờ truy cập/đánh giá, không bị loại vì không tải được.

## Lý do loại ở bước đầu

| Mã lý do | Record |
|---|---:|
| CLINICAL_OR_INCIDENT_DATA | 286 |
| SIGNAL_ANALYSIS | 13 |
| OTHER_FOCUS | 29 |
| PRIMARY_OR_REPORT_DATA | 27 |
| INCIDENT_DATA | 1 |
| SINGLE_SYSTEM | 28 |

Đây là quyết định theo từng tài liệu đã đọc, được lưu cố định theo snapshot; script không phân loại bằng keyword. Các quyết định chỉ dựa vào tiêu đề có rủi ro bỏ sót và cần con người kiểm tra lại. Filter review của database vẫn trả cả nghiên cứu sơ cấp và phân tích incident data. Có cặp tiêu đề giống nhau (index 93/109) cần kiểm tra phiên bản xuất bản; quy tắc khử trùng ban đầu chưa gộp cặp này. Cả hai đều bị loại theo phạm vi, nên không ảnh hưởng danh sách trích dẫn chứng hiện tại.

## Mã hóa có dẫn chứng

Dùng trước 14 mã từ Table 2 để đối chiếu (deductive adaptation), không phải tìm ra 14 chủ đề mới. Mỗi dòng có record ID, URL, mục, XPath, số đoạn, SHA256 của đoạn và toàn văn, diễn giải ngắn, cùng trạng thái chờ kiểm tra. Đây là lựa chọn dẫn chứng có mục tiêu, **không phải thống kê tần suất chủ đề trong toàn bộ corpus**. Không tính agreement/kappa khi chỉ có một người/AI đánh giá.

| Mã có dẫn chứng được chọn | Dòng dẫn chứng |
|---|---:|
| Case-based learning | 1 |
| Competence | 4 |
| Confidentiality | 4 |
| Ease of use | 5 |
| Feedback | 5 |
| Impunity | 5 |
| Independence | 1 |
| Integration | 4 |
| Management support | 2 |
| Shared ownership and accountability | 1 |
| Speed and adaptivity | 2 |
| Standardization | 4 |
| System-orientation | 1 |
| Voluntariness | 2 |

## Ý nghĩa với DT151

- Bảo vệ danh tính, biểu mẫu dễ dùng và phản hồi có nội dung có cơ sở để đưa vào thiết kế. Chúng chưa chứng minh người dùng DT151 tin tưởng hơn hoặc báo cáo nhiều hơn.
- Phản hồi cần nêu kết quả phân tích/hành động, không chỉ xác nhận đã nhận. Nguồn: PMC4828618, body_p_0044 và body_p_0045.
- Không lấy số báo cáo làm thước đo trực tiếp cho mức độ an toàn. Nguồn: PMC8468915, body_p_0018; PMC4828618, body_p_0029.
- Tổng quan Cochrane nêu độ chắc chắn thấp/rất thấp cho nhiều cải tiến quy trình báo cáo. Nguồn: PMC11520514, body_p_0273. Kết quả test phần mềm không thay thế nghiên cứu hiệu quả.
- Impunity và independence cần cơ chế quản trị thực tế; ứng dụng web không tự bảo đảm các điều kiện đó.

## Khả năng truy cập và giới hạn

Đã thử các đường dẫn do metadata cung cấp cho 25 record còn lại, lưu HTTP status/lỗi và URL tại `publisher_access_attempts.json`. Một số response HTTP 200 thực chất là trang challenge, chuyển hướng hoặc abstract; không tính là tải được toàn văn. Hai endpoint XML trả HTTP 500; nguồn PMC thông thường còn gặp challenge. Chưa thực hiện tìm kiếm đầy đủ trên WoS/Scopus/IEEE/ACM hoặc snowballing có hệ thống. Corpus có sai lệch về y sinh và khả năng truy cập.

Kiểm tra checksum chỉ chứng minh dẫn chứng trỏ đúng nguồn đã lưu, không xác nhận kết luận khoa học là đúng. Chưa đánh giá chất lượng bằng AMSTAR hoặc hội đồng chuyên gia; không gán điểm chất lượng tự tạo. Bài hỗn hợp review/consensus LINNEAUS được giữ với ghi chú riêng; không coi kết quả triển khai của bài đó là một thử nghiệm do DT151 thực hiện.

## Tệp và lệnh

- `literature/review/screening_decisions.csv`: 421 quyết định và lý do.
- `literature/review/fulltext_decisions.json`: quyết định tạm thời/trạng thái truy cập.
- `literature/review/deductive_evidence.csv`: 41 dòng dẫn chứng.
- `docs/literature/review_browser.html`: mở bằng trình duyệt để tìm/lọc danh sách và dẫn chứng.

```powershell
.venv\Scripts\python.exe scripts/screen_literature.py
.venv\Scripts\python.exe scripts/fetch_review_fulltexts.py
.venv\Scripts\python.exe scripts/probe_review_access.py
.venv\Scripts\python.exe scripts/code_literature.py
.venv\Scripts\python.exe scripts/verify_literature_review.py
.venv\Scripts\python.exe scripts/summarize_review.py
```

Các quyết định hiện tại gắn với snapshot ngày 12/10/2026; lượt search mới cần đánh giá mới. Không tự áp nhãn cũ lên kết quả khác. Bản lưu toàn văn và raw abstract chỉ phục vụ kiểm tra cục bộ; gói nộp giữ metadata, dẫn chứng diễn giải, manifest và script tải lại.


<!-- pagebreak -->

# Đối chiếu bằng chứng trên corpus gốc — 2026-10-18

# Tái hiện bài báo: đối chiếu bằng chứng trên corpus gốc

Nguồn đích: Ebert và cộng sự (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, DOI 10.1093/cybsec/tyaf019. Ngày thực hiện: 2026-10-18.

## Kết luận hiện tại

Đã tải được 13/37 toàn văn và thực hiện trích xuất bằng chứng có mục tiêu trên 11/37 tài liệu gốc. Ghi nhận 95 cặp tài liệu–chủ đề, bao phủ 14/14 chủ đề đã biết. Trong đó 60 cặp cũng được tác giả đánh dấu; 35 cặp bổ sung cần thẩm định. Đây là kiểm chứng diễn dịch một phần, chưa phải tái lập độc lập toàn bộ phương pháp hay kết quả.

Trên đúng 11 tài liệu đã trích xuất, Table A2 có 63 cặp; đã tìm lại bằng chứng cho 60 cặp (95.2%), còn 3 cặp chưa tìm lại trong lượt đọc có mục tiêu. 60/95 (63.2%) cặp được ghi nhận mới cùng xuất hiện trong bảng gốc. Hai tỷ lệ mô tả các tập cặp khác nhau; không phải accuracy, độ tin cậy hay phần trăm hoàn thành dự án.

## Lần rà soát thứ hai

Đã kiểm tra lại các đoạn dẫn chứng của 105 liên kết bản 1 và hai liên kết công bố chưa tìm lại. Giữ 95 liên kết; chuyển 10 sang cần thêm bằng chứng, gồm một liên kết từng khớp tác giả. Không tự gán nhãn âm. Giữ snapshot bản 1 và lý do từng quyết định trong [nhật ký rà soát](original_coding_audit.md). Đây là tự rà soát của cùng AI sau khi biết kết quả, không phải đánh giá độc lập hay protocol đăng ký trước.

## Phương pháp và kiểm soát sai lệch

Khóa danh sách theo 37 hàng Table A2. Tra cứu DOI/tiêu đề trên Europe PMC, sau đó thử PMC, nhà xuất bản và kho tác giả. Không thay bài thiếu bằng bài gần tên. Lưu nguyên trạng file nguồn ở máy, URL, SHA256 và vị trí đoạn/trang cho từng diễn giải.

Một AI đã biết 14 chủ đề đọc và gán nhãn theo nội dung; script lưu nhãn không đọc ma trận Table A2. Script đối chiếu chạy sau đó. Tuy nhiên người mã hóa đã tiếp xúc bài gốc nên không phải đánh giá mù. Mã hóa là diễn dịch có mục tiêu, không phải quy nạp độc lập, không có người đánh giá thứ hai hoặc kappa.

Ô chưa có bằng chứng được giữ là chưa đánh giá; nhãn bị rút sau rà soát có trạng thái needs_more_evidence. Cả hai đều không đổi thành 0. Một đoạn có thể hỗ trợ nhiều chủ đề; mỗi cặp tài liệu–chủ đề chỉ tính một lần. Tài liệu tổng quan có thể cùng trích dẫn nghiên cứu nền, nên không xem số nguồn là số bằng chứng độc lập.

## So sánh trên cùng tập tài liệu

| Chủ đề | Bài gốc: toàn bộ 37 | Bài gốc: cùng tập đã đọc | Bằng chứng mới | Cặp khớp | Cặp bổ sung | Chưa tìm lại |
|---|---:|---:|---:|---:|---:|---:|
| Case-focused | 19 | 5 | 4 | 3 | 1 | 2 |
| Competence | 27 | 9 | 9 | 9 | 0 | 0 |
| Confidentiality | 13 | 4 | 9 | 4 | 5 | 0 |
| Ease of use | 15 | 5 | 8 | 5 | 3 | 0 |
| Feedback | 18 | 5 | 10 | 5 | 5 | 0 |
| Impunity | 28 | 9 | 8 | 8 | 0 | 1 |
| Independence | 6 | 1 | 1 | 1 | 0 | 0 |
| Integration | 12 | 4 | 11 | 4 | 7 | 0 |
| Management support | 18 | 5 | 6 | 5 | 1 | 0 |
| Shared ownership and accountability | 9 | 3 | 6 | 3 | 3 | 0 |
| Speed and adaptivity | 8 | 3 | 5 | 3 | 2 | 0 |
| Standardization | 19 | 6 | 8 | 6 | 2 | 0 |
| System orientation | 9 | 2 | 7 | 2 | 5 | 0 |
| Voluntariness | 8 | 2 | 3 | 2 | 1 | 0 |

![Đối chiếu trên cùng tập tài liệu](literature/original_corpus_comparison.png)

## Diễn giải khác biệt

Cặp bổ sung nghĩa là lượt đọc này tìm được nội dung phù hợp với định nghĩa chủ đề nhưng Table A2 không đánh dấu cặp đó. Có thể do phạm vi mã hóa rộng hơn hoặc tác giả dùng tiêu chuẩn khác. Không kết luận tác giả sai. Cặp chưa tìm lại có thể do chưa đọc hết bảng/phụ lục, khác cách diễn giải hoặc thiếu ngữ cảnh; không kết luận chủ đề vắng mặt.

Codebook bản 2 phân biệt năng lực người báo cáo/điều tra với người phát triển phần mềm; validator định dạng không tự chứng minh chuẩn về sự cố và điều tra. Tham vấn thiết kế không tự chứng minh quyền sở hữu/trách nhiệm chung. Xem nhật ký rà soát để biết các ranh giới đã làm rõ và nguồn áp dụng.

## Bằng chứng giới hạn và đánh đổi

- bib175, page_0007_block_009: Training alone did not achieve optimal results in the examples discussed. [Nguồn](https://e-journal.unair.ac.id/JAKI/article/download/26962/16334).
- bib95, page_0030_block_002..page_0030_block_007: The proposed ideal system still lacks evidence of achieving its intended outcomes. [Nguồn](https://www.air.org/sites/default/files/2021-06/review_of_sel_aviation_0.pdf).
- bib165, page_0001_block_014: Reported event numbers reflect reporting culture, not service quality directly. [Nguồn](https://www.ijrte.org/wp-content/uploads/papers/v8i1C2/A11380581C219.pdf).
- bib82, html_p_0005: Report counts are not a direct measure of harm or safety. [Nguồn](https://pmc.ncbi.nlm.nih.gov/articles/PMC1767279/).
- bib83, html_p_0052: Anonymous reporting can prevent follow-up and weaken accountability. [Nguồn](https://pmc.ncbi.nlm.nih.gov/articles/PMC1117768/).
- bib84, body_p_0055: Investigation quality does not measure overall hospital safety. [Nguồn](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5339566/fullTextXML).
- bib94, html_p_0049: Mandatory reporting may motivate participation; voluntariness has tradeoffs. [Nguồn](https://pmc.ncbi.nlm.nih.gov/articles/PMC5357133/).
- bib173, html_p_0057: Published system descriptions may omit features, biasing estimated prevalence. [Nguồn](https://pmc.ncbi.nlm.nih.gov/articles/PMC6220687/).
- bib178, body_p_0071: Educational interventions have limited evidence of sustained reporting improvement. [Nguồn](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10366238/fullTextXML).
- bib26, html_p_0104: Evidence for lasting safety outcomes and double-loop learning remains limited. [Nguồn](https://pmc.ncbi.nlm.nih.gov/articles/PMC4678941/).
- bib92, page_0004_block_002: Different detection methods capture different incidents; reporting alone is insufficient. [Nguồn](https://publish.kne-publishing.com/index.php/FEM/article/download/10441/9870/).

## Ví dụ cặp khác biệt cần thẩm định

| Tài liệu | Chủ đề | Trạng thái |
|---|---|---|
| bib83 | Case-focused | published_not_yet_recovered |
| bib83 | System orientation | additional_support |
| bib95 | Confidentiality | additional_support |
| bib95 | Ease of use | additional_support |
| bib95 | Integration | additional_support |
| bib165 | Case-focused | additional_support |
| bib165 | Confidentiality | additional_support |
| bib165 | Ease of use | additional_support |
| bib165 | Shared ownership and accountability | additional_support |
| bib165 | Standardization | additional_support |
| bib173 | Feedback | additional_support |
| bib173 | Integration | additional_support |
| bib173 | Speed and adaptivity | additional_support |
| bib94 | Integration | additional_support |
| bib94 | Speed and adaptivity | additional_support |
| bib94 | System orientation | additional_support |
| bib94 | Voluntariness | additional_support |
| bib92 | Case-focused | published_not_yet_recovered |
| bib92 | Integration | additional_support |
| bib92 | System orientation | additional_support |
| bib84 | Feedback | additional_support |
| bib84 | Integration | additional_support |
| bib84 | Management support | additional_support |
| bib84 | System orientation | additional_support |
| bib175 | Confidentiality | additional_support |
| bib175 | Ease of use | additional_support |
| bib175 | Feedback | additional_support |
| bib175 | Integration | additional_support |
| bib175 | Shared ownership and accountability | additional_support |
| bib175 | Standardization | additional_support |
| bib178 | Confidentiality | additional_support |
| bib178 | Feedback | additional_support |
| bib178 | Impunity | published_not_yet_recovered |
| bib178 | Integration | additional_support |
| bib178 | Shared ownership and accountability | additional_support |
| bib26 | Confidentiality | additional_support |
| bib26 | Feedback | additional_support |
| bib82 | System orientation | additional_support |

## Trạng thái 37 tài liệu

| Mã | Tài liệu | Truy cập | Mã hóa |
|---|---|---|
| bib22 | Critical incident reporting systems | metadata_only | not_coded |
| bib127 | Anaesthesia and perioperative incident reporting systems: opportunities and challenges | metadata_only | not_coded |
| bib129 | Barriers and facilities in reporting medical errors: a systematic review study | unresolved | not_coded |
| bib163 | Knowledge, attitude and practice of Malaysian healthcare professionals toward adverse drug reaction reporting: a systematic review | metadata_only | not_coded |
| bib83 | Reporting and preventing medical mishaps: lessons from non-medical near miss reporting systems | fulltext_retrieved | targeted_evidence_extracted |
| bib95 | A review of selected aviation human factors taxonomies, accident/incident reporting systems and data collection tools | fulltext_retrieved | targeted_evidence_extracted |
| bib33 | Some hopes and concerns regarding medical event-reporting systems: lessons from the NASA Aviation Safety Reporting System | metadata_only | not_coded |
| bib169 | Incident reporting systems in medicine and experience with the aviation safety reporting system | unresolved | not_coded |
| bib113 | Incident and error reporting systems in intensive care: a systematic review of the literature | metadata_only | not_coded |
| bib93 | Identifying risk: the limitations of incident reporting | metadata_only | not_coded |
| bib23 | Failure in Safety-Critical Systems: A Handbook of Accident and Incident Reporting | fulltext_retrieved | not_coded |
| bib165 | Information systems and patient safety incident reports: a systematic review of literature and observational incident reporting system in hospitals | fulltext_retrieved | targeted_evidence_extracted |
| bib170 | International comparative analyses of incidents reporting systems for healthcare risk management | metadata_only | not_coded |
| bib171 | Patient-reported outcomes in the evaluation of toxicity of anticancer treatments | metadata_only | not_coded |
| bib172 | Incident reports—correcting processes and reducing errors | metadata_only | not_coded |
| bib107 | Hospital adverse event reporting systems: a systematic scoping review of qualitative and quantitative evidence | metadata_only | not_coded |
| bib173 | Enhancing patient safety event reporting a systematic review of system design features | fulltext_retrieved | targeted_evidence_extracted |
| bib130 | Barriers to incident reporting among nurses: a qualitative systematic review | metadata_only | not_coded |
| bib94 | Patient safety learning systems: a systematic review and qualitative synthesis | fulltext_retrieved | targeted_evidence_extracted |
| bib146 | Adverse event reporting and quality improvement in the intensive care unit | metadata_only | not_coded |
| bib147 | A review of medical error reporting system design considerations and a proposed cross-level systems research framework | metadata_only | not_coded |
| bib92 | Incident reporting systems: how did we get here and where should we go? A narrative review | fulltext_retrieved | targeted_evidence_extracted |
| bib36 | Prevention of Accidents and Unwanted Occurrences: Theory, Methods, and Tools in Safety Management | unresolved | not_coded |
| bib84 | Learning from incidents in healthcare: the journey, not the arrival, matters | fulltext_retrieved | targeted_evidence_extracted |
| bib118 | Determinants of under-reporting of adverse drug reactions | metadata_only | not_coded |
| bib81 | The problem with incident reporting | fulltext_retrieved | not_coded |
| bib174 | Critical incident reporting and learning | metadata_only | not_coded |
| bib164 | Patient safety incident reporting: a qualitative study of thoughts and perceptions of experts 15 years after ‘To Err is Human’ | metadata_only | not_coded |
| bib175 | Barriers to reporting patient safety incident in health care workers: integrative literature review | fulltext_retrieved | targeted_evidence_extracted |
| bib102 | Confidential incident reporting systems create vital awareness of safety problems | metadata_only | not_coded |
| bib176 | How can clinicians measure safety and quality in acute care? | metadata_only | not_coded |
| bib177 | Clinical incident reporting: wrong time, wrong place | metadata_only | not_coded |
| bib178 | Factors that influence patient and public adverse drug reaction reporting: a systematic review using the theoretical domains framework | fulltext_retrieved | targeted_evidence_extracted |
| bib108 | The frustrating case of incident-reporting systems | metadata_only | not_coded |
| bib26 | How Effective are incident-reporting systems for improving patient safety? A systematic literature review: incident-reporting systems for improving patients’ safety | fulltext_retrieved | targeted_evidence_extracted |
| bib82 | Incident reporting and patient safety | fulltext_retrieved | targeted_evidence_extracted |
| bib117 | Barriers to reporting medication errors and near misses among nurses: a systematic review | metadata_only | not_coded |

## Phần chưa hoàn thành

- 24 tài liệu chưa lấy được toàn văn trong các tuyến truy cập đã thử. Không suy diễn rằng chúng không tồn tại hoặc không thể truy cập qua thư viện. Xem nhật ký truy cập và source_inventory.csv.
- 2 toàn văn đã tải nhưng chưa mã hóa. Sách Johnson có 1.000 trang PDF; tải được file không có nghĩa đã đọc và mã hóa hết sách.
- Các tài liệu có bằng chứng mới chỉ được trích xuất có mục tiêu; cần đọc đầy đủ và đánh giá cả 14 chủ đề, sau đó kiểm tra bởi người đánh giá độc lập.
- Chưa chạy lại tìm kiếm trên cả bốn cơ sở dữ liệu của bài gốc, chưa tái lập quy trình mã hóa quy nạp MaxQDA.
- Chưa kiểm chứng tác động thực tế của IRS đối với an toàn cybersecurity. Kết quả kiểm thử prototype và dữ liệu synthetic thuộc phần minh họa kỹ thuật riêng.

## Dữ liệu và cách chạy lại

Dữ liệu chính: [bằng chứng có vị trí nguồn](../literature/original_corpus/evidence.csv), [đối chiếu từng ô](../literature/original_corpus/cell_comparison.csv), [danh mục nguồn](../literature/original_corpus/source_inventory.csv), [protocol](../literature/original_corpus/protocol.md). Bảng tương tác ngoại tuyến: [tra cứu bằng chứng](literature/original_corpus_browser.html).

Chạy từ thư mục project bằng Python trong .venv: scripts/fetch_original_corpus.py → scripts/fetch_original_fallbacks.py → scripts/audit_original_coding.py → scripts/code_original_corpus.py → scripts/summarize_original_corpus.py → scripts/verify_original_corpus.py. Bản nộp có snapshot v1 và nhật ký quyết định để tái chạy bản 2. Bước tải cần mạng; các bước sau dùng cache cục bộ. PDF extraction cần PyMuPDF (requirements-research.txt). scripts/probe_original_access.py ghi nhật ký các tuyến truy cập bổ sung.

CSV mã hóa và codebook là dữ liệu phân tích do AI thực hiện, không phải nhãn do tác giả cung cấp. Không tự điều chỉnh chúng để tăng mức trùng. Bản ZIP không kèm toàn văn bên thứ ba; muốn kiểm tra lại các đoạn nguồn cần chạy bước tải hoặc dùng cache cục bộ.


<!-- pagebreak -->

# Đối chiếu tái lập có chọn lọc — 24/10/2026

# Đối chiếu tái lập có chọn lọc — 24/10/2026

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


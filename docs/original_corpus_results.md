# Tái hiện bài báo: đối chiếu bằng chứng trên corpus gốc

Nguồn đích: Ebert và cộng sự (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, DOI 10.1093/cybsec/tyaf019. Ngày thực hiện: 2026-10-18.

## Kết luận hiện tại

Đã tải được 19/37 toàn văn và thực hiện trích xuất bằng chứng có mục tiêu trên 11/37 tài liệu gốc. Ghi nhận 95 cặp tài liệu–chủ đề, bao phủ 14/14 chủ đề đã biết. Trong đó 60 cặp cũng được tác giả đánh dấu; 35 cặp bổ sung cần thẩm định. Đây là kiểm chứng diễn dịch một phần, chưa phải tái lập độc lập toàn bộ phương pháp hay kết quả.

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
| bib169 | Incident reporting systems in medicine and experience with the aviation safety reporting system | fulltext_retrieved | not_coded |
| bib113 | Incident and error reporting systems in intensive care: a systematic review of the literature | fulltext_retrieved | not_coded |
| bib93 | Identifying risk: the limitations of incident reporting | metadata_only | not_coded |
| bib23 | Failure in Safety-Critical Systems: A Handbook of Accident and Incident Reporting | fulltext_retrieved | not_coded |
| bib165 | Information systems and patient safety incident reports: a systematic review of literature and observational incident reporting system in hospitals | fulltext_retrieved | targeted_evidence_extracted |
| bib170 | International comparative analyses of incidents reporting systems for healthcare risk management | metadata_only | not_coded |
| bib171 | Patient-reported outcomes in the evaluation of toxicity of anticancer treatments | metadata_only | not_coded |
| bib172 | Incident reports—correcting processes and reducing errors | metadata_only | not_coded |
| bib107 | Hospital adverse event reporting systems: a systematic scoping review of qualitative and quantitative evidence | metadata_only | not_coded |
| bib173 | Enhancing patient safety event reporting a systematic review of system design features | fulltext_retrieved | targeted_evidence_extracted |
| bib130 | Barriers to incident reporting among nurses: a qualitative systematic review | fulltext_retrieved | not_coded |
| bib94 | Patient safety learning systems: a systematic review and qualitative synthesis | fulltext_retrieved | targeted_evidence_extracted |
| bib146 | Adverse event reporting and quality improvement in the intensive care unit | metadata_only | not_coded |
| bib147 | A review of medical error reporting system design considerations and a proposed cross-level systems research framework | fulltext_retrieved | not_coded |
| bib92 | Incident reporting systems: how did we get here and where should we go? A narrative review | fulltext_retrieved | targeted_evidence_extracted |
| bib36 | Prevention of Accidents and Unwanted Occurrences: Theory, Methods, and Tools in Safety Management | unresolved | not_coded |
| bib84 | Learning from incidents in healthcare: the journey, not the arrival, matters | fulltext_retrieved | targeted_evidence_extracted |
| bib118 | Determinants of under-reporting of adverse drug reactions | fulltext_retrieved | not_coded |
| bib81 | The problem with incident reporting | fulltext_retrieved | not_coded |
| bib174 | Critical incident reporting and learning | fulltext_retrieved | not_coded |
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

- 18 tài liệu chưa lấy được toàn văn trong các tuyến truy cập đã thử. Không suy diễn rằng chúng không tồn tại hoặc không thể truy cập qua thư viện. Xem nhật ký truy cập và source_inventory.csv.
- 8 toàn văn đã tải nhưng chưa mã hóa. Sách Johnson có 1.000 trang PDF; tải được file không có nghĩa đã đọc và mã hóa hết sách.
- Các tài liệu có bằng chứng mới chỉ được trích xuất có mục tiêu; cần đọc đầy đủ và đánh giá cả 14 chủ đề, sau đó kiểm tra bởi người đánh giá độc lập.
- Chưa chạy lại tìm kiếm trên cả bốn cơ sở dữ liệu của bài gốc, chưa tái lập quy trình mã hóa quy nạp MaxQDA.
- Chưa kiểm chứng tác động thực tế của IRS đối với an toàn cybersecurity. Kết quả kiểm thử prototype và dữ liệu synthetic thuộc phần minh họa kỹ thuật riêng.

## Dữ liệu và cách chạy lại

Dữ liệu chính: [bằng chứng có vị trí nguồn](../literature/original_corpus/evidence.csv), [đối chiếu từng ô](../literature/original_corpus/cell_comparison.csv), [danh mục nguồn](../literature/original_corpus/source_inventory.csv), [protocol](../literature/original_corpus/protocol.md). Bảng tương tác ngoại tuyến: [tra cứu bằng chứng](literature/original_corpus_browser.html).

Chạy từ thư mục project bằng Python trong .venv: scripts/fetch_original_corpus.py → scripts/fetch_original_fallbacks.py → scripts/audit_original_coding.py → scripts/code_original_corpus.py → scripts/summarize_original_corpus.py → scripts/verify_original_corpus.py. Bản nộp có snapshot v1 và nhật ký quyết định để tái chạy bản 2. Bước tải cần mạng; các bước sau dùng cache cục bộ. PDF extraction cần PyMuPDF (requirements-research.txt). scripts/probe_original_access.py ghi nhật ký các tuyến truy cập bổ sung.

CSV mã hóa và codebook là dữ liệu phân tích do AI thực hiện, không phải nhãn do tác giả cung cấp. Không tự điều chỉnh chúng để tăng mức trùng. Bản ZIP không kèm toàn văn bên thứ ba; muốn kiểm tra lại các đoạn nguồn cần chạy bước tải hoặc dùng cache cục bộ.

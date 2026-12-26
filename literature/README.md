# Dữ liệu nghiên cứu tài liệu

## Corpus gốc: phần đối chiếu mới ngày 2026-10-18

`original_corpus/` kiểm tra đúng 37 tài liệu Table A2, khác với lượt tìm kiếm Europe PMC bên dưới. Có 12 toàn văn tải được. Bản mã hóa 2 giữ 95 liên kết trên 11 tài liệu sau 107 quyết định tự rà soát; 10 nhãn cũ cần thêm bằng chứng. `evidence.csv` có vị trí, diễn giải, URL và checksum; `cell_comparison.csv` đối chiếu 518 ô, tách `needs_more_evidence` và `unassessed`; `recoded_matrix.csv` giữ các ô đó trống. Snapshot 105 liên kết bản 1 nằm ở `versions/v1/`. Xem [báo cáo](../docs/original_corpus_results.md), [nhật ký rà soát](../docs/original_coding_audit.md) và [protocol](original_corpus/protocol.md). Không gộp các tập này thành một corpus mới.

`original_corpus/fulltexts` và `original_corpus/cache` chỉ giữ cục bộ, không vào ZIP. Cài thêm `requirements-research.txt` để tải và trích xuất lại PDF. Bản Word riêng cùng bảng tra bằng chứng được đóng gói; mã hóa vẫn cần được người đánh giá kiểm tra.

Đây là dữ liệu từ nguồn công bố, không phải synthetic. Xem `docs/literature_reproduction_results.md` và `docs/literature_screening_results.md`.

- `published_*`: dựng lại Table A2, không phải mã hóa độc lập.
- `searches/20261012T035515864421Z`: snapshot Europe PMC và truy vấn đã chạy; `screening_queue.csv` là hàng đợi ban đầu, được giữ nguyên để audit.
- `review/screening_decisions.csv`: quyết định sơ bộ hiện tại, thay cho trạng thái pending của hàng đợi ban đầu.
- `review/fulltext_decisions.json`: 12 include_provisional và 25 chờ truy cập/đánh giá.
- `review/deductive_evidence.csv`: dẫn chứng được chọn để đối chiếu 14 mã; không dùng số dòng làm tần suất chủ đề trong corpus.
- `review/verification.json`: kiểm tra nhất quán và nguồn dẫn chứng, không phải kiểm định khoa học.

Quyết định của một AI cần kiểm tra độc lập. Không tính agreement hoặc gọi đây là corpus tái lập chính xác của paper. Snapshot có 421 record sau quy tắc DOI/title-year; cặp title trùng 93/109 vẫn cần phân biệt phiên bản.

## Nguồn và đóng gói

Bản nguồn Ebert et al. có DOI 10.1093/cybsec/tyaf019, CC BY 4.0. Metadata/abstract đến từ Europe PMC. License của từng XML nằm trong `review/fulltext_access.json`; không mặc định mọi nguồn đều có cùng giấy phép.

Thư mục `review/fulltexts`, `review/access_cache` và `searches/*/page_*.json` giữ cục bộ, không đưa vào ZIP nộp bài. Manifest vẫn ghi hash để đối chiếu bản local. ZIP có CSV metadata, diễn giải ngắn, URL, nhật ký truy cập và scripts. Muốn xác minh lại đoạn XML cần tải nguồn bằng `scripts/fetch_review_fulltexts.py`; nguồn có thể thay đổi theo thời gian. Script sàng lọc chỉ chấp nhận snapshot gốc, không tái sử dụng nhãn cho một lượt search mới.

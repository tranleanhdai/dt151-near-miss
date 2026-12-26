"""Audit retrieved artifacts and report observed counts without invented PRISMA stages."""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature'
def main():
    run=ROOT/json.loads((BASE/'latest_search.json').read_text())['run']
    search=json.loads((run/'manifest.json').read_text())
    summary=json.loads((BASE/'reconstruction_summary.json').read_text())
    review_path=BASE/'review/verification.json'
    review=json.loads(review_path.read_text()) if review_path.exists() else None
    if review:
        screening=json.loads((BASE/'review/screening_summary.json').read_text())
        assert screening['source_sha256']==search['pages'][0]['sha256'], 'Review labels belong to another search snapshot'
    screening_status=(f"Đã sàng lọc sơ bộ {review['screened']} record bằng một AI: {review['excluded']} loại, {review['fulltext_candidates']} ứng viên; kiểm tra có mục tiêu {review['provisionally_included']} toàn văn, {review['unresolved']} chưa đánh giá được. Xem docs/literature_screening_results.md." if review else f"{search['screening_pending']} record chờ sàng lọc.")
    assert hashlib.sha256((BASE/'sources/ebert_2025.html').read_bytes()).hexdigest()==summary['source_sha256']
    for page in search['pages']:
        assert hashlib.sha256((run/page['file']).read_bytes()).hexdigest()==page['sha256']
    corpus=list(csv.DictReader((BASE/'published_corpus.csv').open(encoding='utf-8-sig')))
    retrieved=list(csv.DictReader((run/'screening_queue.csv').open(encoding='utf-8-sig')))
    normalize=lambda title: re.sub(r'\W+','',title.casefold())
    overlap=[]
    for original in corpus:
        matches=[r for r in retrieved if (original['doi'] and original['doi']==r['doi']) or normalize(original['title'])==normalize(r['title'])]
        overlap.append(dict(record_id=original['record_id'],title=original['title'],matched_records=';'.join(r['record_id'] for r in matches),
            match_status='matched_doi_or_exact_normalized_title' if matches else 'not_matched_in_adapted_search'))
    with (BASE/'search_overlap.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(overlap[0]));w.writeheader();w.writerows(overlap)
    matched=sum(bool(r['matched_records']) for r in overlap)
    themes='\n'.join(f'| {k} | {v} |' for k,v in summary['theme_counts'].items())
    text=f'''# Kết quả tái lập tổng quan tài liệu — phiên bản điều chỉnh

Trạng thái: đã dựng lại bảng công bố và thực hiện tìm kiếm công khai; **chưa hoàn tất sàng lọc toàn văn và mã hóa độc lập**. Không dùng dữ liệu mô phỏng cho phần này.

## Bằng chứng đã thực hiện

- Trích Table A2 từ bản HTML của nhà xuất bản: {summary['records']} dòng, {summary['themes']} chủ đề, {summary['theme_assignments']} liên kết. Bốn bản hiển thị của bảng có dữ liệu giống nhau; tổng của cả 14 cột khớp hàng Total.
- Bảng có hai sách (bib23 và bib36). Vì vậy 37 dòng của Table A2 **không được tự động đồng nhất** với mô tả 33 review y tế + 4 hàng không trong phần phương pháp. Chưa giải quyết được sự khác biệt thành phần corpus này.
- Europe PMC trả về {search['api_hit_count']} record; tải đủ {search['retrieved']}; sau khử trùng DOI, hoặc title/year khi thiếu DOI: {search['unique']} record, {search['duplicates']} trùng.
- {matched}/37 dòng Table A2 khớp DOI hoặc tiêu đề chuẩn hóa với lượt tìm kiếm. Đây là độ giao nhau của hai danh sách, không phải recall của systematic review.
- {screening_status}

## Sai khác phương pháp

Europe PMC thay thế bốn nguồn WoS/Scopus/IEEE/ACM; chỉ tìm title/abstract, không tái lập trường keywords. Filter English và review, không giới hạn năm. Phạm vi thiên về y sinh, không đại diện đầy đủ hàng không. Lượt tìm kiếm mới có thể thu bài sau 2023. Chưa chạy snowballing Google Scholar. Đã có trích dẫn chứng có mục tiêu từ các toàn văn truy cập được; chưa đánh giá đầy đủ corpus hoặc mã hóa độc lập bởi con người.

Ma trận dưới đây là **mã do tác giả bài gốc công bố**, không phải kết quả thematic analysis mới của dự án. Tên cột Case-focused được giữ nguyên Table A2, dù Table 2 dùng Case-based learning.

| Chủ đề Table A2 | Số dòng được gán |
|---|---:|
{themes}

## Kiểm tra và chạy lại

```powershell
.venv\\Scripts\\python.exe scripts/reconstruct_literature.py
.venv\\Scripts\\python.exe scripts/search_literature.py
.venv\\Scripts\\python.exe scripts/summarize_literature.py
```

Lệnh search tạo thư mục thời gian mới, không ghi đè dữ liệu thô. Lệnh summarize kiểm checksum nguồn và từng trang API. Dữ liệu nằm ở `literature/published_corpus.csv`, `published_theme_matrix.csv`, `published_theme_evidence.csv`, `search_overlap.csv`; lượt tìm kiếm hiện tại: `{run.relative_to(ROOT).as_posix()}`. Abstract gốc được giữ trong raw JSON để sàng lọc, không đưa toàn bộ vào báo cáo.

Nguồn bài gốc: https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596 (CC BY 4.0; Table A2 và References). API: https://europepmc.org/RestfulWebService. Truy vấn, thời điểm UTC, URL, số lượng và SHA256 nằm trong manifest của từng lượt.

## Công việc nghiên cứu còn lại

1. Kiểm tra độc lập các quyết định sơ bộ đã lưu cho từng record, đặc biệt các bài loại chỉ từ tiêu đề.
2. Hoàn tất tiếp cận và đánh giá các toàn văn còn thiếu; không coi thiếu truy cập là không đạt tiêu chuẩn.
3. Đối chiếu corpus bài gốc, làm snowballing, giải quyết khác biệt giữa Table A2 và mô tả phương pháp.
4. Mở rộng và kiểm tra độc lập mã hóa có dẫn chứng đã có. Dùng 14 mã có sẵn là deductive adaptation; không phải tái lập inductive coding.

Chưa có căn cứ công bố tái lập toàn bộ paper hoặc phần trăm hoàn thành nghiên cứu.
'''
    (ROOT/'docs/literature_reproduction_results.md').write_text(text,encoding='utf-8')
    files=[p for p in BASE.rglob('*') if p.is_file() and p.name!='artifact_manifest.json']
    files += [ROOT/'scripts'/name for name in ['reconstruct_literature.py','search_literature.py','screen_literature.py','fetch_review_fulltexts.py','probe_review_access.py','code_literature.py','verify_literature_review.py','summarize_review.py','summarize_literature.py'] if (ROOT/'scripts'/name).exists()]
    (BASE/'artifact_manifest.json').write_text(json.dumps({'files':{p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}},indent=2),encoding='utf-8')
    print(json.dumps(dict(published_rows=len(corpus),retrieved=len(retrieved),overlap=matched,checks='passed')))

if __name__=='__main__': main()

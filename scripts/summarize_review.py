"""Generate measured review flow and a portable screening/evidence browser."""
import csv
import html
import json
import os
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/review'
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'experiments/scratch/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def main():
    v=json.loads((BASE/'verification.json').read_text())
    screening=json.loads((BASE/'screening_summary.json').read_text())
    rows=list(csv.DictReader((BASE/'screening_decisions.csv').open(encoding='utf-8-sig')))
    evidence=list(csv.DictReader((BASE/'deductive_evidence.csv').open(encoding='utf-8-sig')))
    counts=Counter(r['theme'] for r in evidence)
    table='\n'.join('| '+k+' | '+str(n)+' |' for k,n in sorted(counts.items()))
    reason_table='\n'.join('| '+k+' | '+str(n)+' |' for k,n in screening['reason_counts'].items() if k!='POTENTIALLY_ELIGIBLE')
    target=ROOT/'docs/literature'
    target.mkdir(exist_ok=True)
    fig,ax=plt.subplots(figsize=(10,5.2))
    ax.axis('off')
    boxes=[(.3,.86,'Europe PMC records: 421\nDOI/title-year dedup: 421'),(.3,.58,'AI title/abstract screening: 421'),(.78,.58,'Excluded at screening: 384'),(.3,.30,'Full-text candidates: 37'),(.3,.04,'Public XML assessed: 12\nProvisional; targeted extraction'),(.78,.30,'Access/assessment unresolved: 25')]
    for x,y,label in boxes:ax.text(x,y,label,ha='center',va='center',bbox=dict(boxstyle='round,pad=.6',fc='#e5f2f6',ec='#1f5267'),fontsize=10)
    for (x1,y1),(x2,y2) in [((.3,.78),(.3,.65)),((.46,.58),(.59,.58)),((.3,.50),(.3,.38)),((.3,.22),(.3,.12)),((.47,.30),(.58,.30))]:ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color='#1f5267'))
    ax.set_title('Adapted review flow — not the original paper PRISMA flow',fontsize=13,pad=20)
    fig.savefig(target/'review_flow.png',dpi=160,bbox_inches='tight');plt.close(fig)
    text=f'''# Sàng lọc và trích dẫn chứng từ tài liệu thật

Ngày cập nhật: 12/10/2026. Đã thực hiện một lượt sàng lọc do **một AI đánh giá**, chưa có kiểm tra độc lập của con người. Không có nhãn do người dùng khảo sát hoặc chuyên gia cung cấp.

## Kết quả quan sát

| Bước | Số lượng |
|---|---:|
| Record đã đọc tiêu đề | {v['screened']} |
| Record có đọc thêm abstract | {screening['evidence_levels']['title_and_abstract']} |
| Loại ở bước tiêu đề/abstract | {v['excluded']} |
| Giữ lại để kiểm tra toàn văn | {v['fulltext_candidates']} |
| Toàn văn XML tải được và kiểm tra các phần liên quan | {v['provisionally_included']} |
| Chưa có toàn văn đã xác minh để đánh giá | {v['unresolved']} |
| Dòng mã hóa có dẫn chứng đoạn và checksum | {v['verified_evidence_rows']} |

![Luồng sàng lọc điều chỉnh](literature/review_flow.png)

37 bài ứng viên không phải 37 review của bài gốc. 12 bài được đưa vào **tạm thời** cho trích dẫn chứng có mục tiêu; không tuyên bố đã đọc hết mọi đoạn, bảng và phụ lục. 25 bài còn lại giữ trạng thái chờ truy cập/đánh giá, không bị loại vì không tải được.

## Lý do loại ở bước đầu

| Mã lý do | Record |
|---|---:|
{reason_table}

Đây là quyết định theo từng tài liệu đã đọc, được lưu cố định theo snapshot; script không phân loại bằng keyword. Các quyết định chỉ dựa vào tiêu đề có rủi ro bỏ sót và cần con người kiểm tra lại. Filter review của database vẫn trả cả nghiên cứu sơ cấp và phân tích incident data. Có cặp tiêu đề giống nhau (index 93/109) cần kiểm tra phiên bản xuất bản; quy tắc khử trùng ban đầu chưa gộp cặp này. Cả hai đều bị loại theo phạm vi, nên không ảnh hưởng danh sách trích dẫn chứng hiện tại.

## Mã hóa có dẫn chứng

Dùng trước 14 mã từ Table 2 để đối chiếu (deductive adaptation), không phải tìm ra 14 chủ đề mới. Mỗi dòng có record ID, URL, mục, XPath, số đoạn, SHA256 của đoạn và toàn văn, diễn giải ngắn, cùng trạng thái chờ kiểm tra. Đây là lựa chọn dẫn chứng có mục tiêu, **không phải thống kê tần suất chủ đề trong toàn bộ corpus**. Không tính agreement/kappa khi chỉ có một người/AI đánh giá.

| Mã có dẫn chứng được chọn | Dòng dẫn chứng |
|---|---:|
{table}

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
.venv\\Scripts\\python.exe scripts/screen_literature.py
.venv\\Scripts\\python.exe scripts/fetch_review_fulltexts.py
.venv\\Scripts\\python.exe scripts/probe_review_access.py
.venv\\Scripts\\python.exe scripts/code_literature.py
.venv\\Scripts\\python.exe scripts/verify_literature_review.py
.venv\\Scripts\\python.exe scripts/summarize_review.py
```

Các quyết định hiện tại gắn với snapshot ngày 12/10/2026; lượt search mới cần đánh giá mới. Không tự áp nhãn cũ lên kết quả khác. Bản lưu toàn văn và raw abstract chỉ phục vụ kiểm tra cục bộ; gói nộp giữ metadata, dẫn chứng diễn giải, manifest và script tải lại.
'''
    (ROOT/'docs/literature_screening_results.md').write_text(text,encoding='utf-8')
    def htmltable(data,cols):
        return '<table><thead><tr>'+''.join('<th>'+html.escape(c)+'</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(r.get(c,'')))+'</td>' for c in cols)+'</tr>' for r in data)+'</tbody></table>'
    page='''<!doctype html><html lang="vi"><meta charset="utf-8"><title>DT151 — literature review audit</title><style>body{font:15px system-ui;max-width:1500px;margin:30px auto;padding:0 18px;color:#193845}table{border-collapse:collapse;width:100%;margin:20px 0}td,th{border:1px solid #ccc;padding:8px;text-align:left;vertical-align:top}th{background:#e5f2f6;position:sticky;top:0}input{padding:12px;width:75%}small{display:block;margin:15px 0}</style><h1>Tổng quan tài liệu: sàng lọc và dẫn chứng</h1><p>Một AI đánh giá; 421 record, 384 loại sơ bộ, 37 ứng viên, 12 toàn văn được kiểm tra có mục tiêu, 25 chưa đánh giá được. Nhãn cần con người xác nhận.</p><input id="q" aria-label="Tìm tài liệu hoặc chủ đề" placeholder="Nhập tiêu đề, record ID, chủ đề hoặc lý do…"><small id="count"></small><h2>Quyết định sàng lọc</h2>'''
    page+=htmltable(rows,['record_id','title','decision','reason','evidence_level'])+'<h2>Dẫn chứng được chọn — không phải tần suất toàn corpus</h2>'+htmltable(evidence,['record_id','theme','section','evidence_locator','paraphrase','source_url'])
    page+='''<script>const q=document.getElementById('q');function filter(){let n=0;document.querySelectorAll('tbody tr').forEach(r=>{r.hidden=!r.textContent.toLowerCase().includes(q.value.toLowerCase());if(!r.hidden)n++});document.getElementById('count').textContent=n+' dòng hiển thị (gồm tài liệu và dẫn chứng)'}q.addEventListener('input',filter);filter();</script></html>'''
    (target/'review_browser.html').write_text(page,encoding='utf-8')
    print('Built review report, flow figure, and offline screening browser.')
if __name__=='__main__':main()

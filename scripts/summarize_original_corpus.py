"""Compare positive evidence with published links, never filling unknowns as zero."""
import csv
import hashlib
import html
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Inches

ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/original_corpus'
DOCS=ROOT/'docs'

def readcsv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def writecsv(path, rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    records=json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']
    evidence=readcsv(BASE/'evidence.csv')
    published=readcsv(ROOT/'literature/published_theme_matrix.csv')
    themes=list(published[0])[1:]
    original={(r['record_id'],t) for r in published for t in themes if r[t]=='1'}
    observed={(r['record_id'],r['theme']) for r in evidence}
    audit=readcsv(BASE/'coding_audit.csv') if (BASE/'coding_audit.csv').exists() else []
    ambiguous={(r['record_id'],r['theme']) for r in audit if r['decision']=='needs_more_evidence'}
    assert len(original)==209 and len(observed)==len(evidence)
    assert all(t in themes for _,t in observed)
    coded={r for r,t in observed}
    subset={(r,t) for r,t in original if r in coded}
    shared=original&observed
    extra=observed-original
    not_recovered=subset-observed
    available=[r for r in records if r['status']=='fulltext_retrieved']
    counts=[dict(theme=t,published_all_37=sum(x==t for _,x in original),published_on_coded_subset=sum(x==t for _,x in subset),
                 newly_supported=sum(x==t for _,x in observed),shared_links=sum(x==t for _,x in shared),
                 additional_links=sum(x==t for _,x in extra),published_links_not_yet_recovered=sum(x==t for _,x in not_recovered)) for t in themes]
    cells=[dict(record_id=r['record_id'],theme=t,published=int((r['record_id'],t) in original),
                evidence_status='supported' if (r['record_id'],t) in observed else 'needs_more_evidence' if (r['record_id'],t) in ambiguous else 'unassessed',
                comparison='shared' if (r['record_id'],t) in shared else 'additional_support' if (r['record_id'],t) in extra else 'published_not_yet_recovered' if (r['record_id'],t) in not_recovered else 'unassessed') for r in records for t in themes]
    writecsv(BASE/'theme_comparison.csv',counts)
    writecsv(BASE/'cell_comparison.csv',cells)
    writecsv(BASE/'disagreements.csv',[r for r in cells if r['comparison'] in ('additional_support','published_not_yet_recovered')])
    writecsv(BASE/'recoded_matrix.csv',[dict(record_id=r['record_id'],**{t:'1' if (r['record_id'],t) in observed else '' for t in themes}) for r in records])
    inventory=[dict(record_id=r['record_id'],title=r['title'],year=r['year'],access_status=r['status'],
                    coding_status='targeted_evidence_extracted' if r['record_id'] in coded else 'not_coded',
                    format=r.get('format',''),pmcid=r['pmcid'],source_url=r['source_url'],sha256=r['sha256'],
                    access_error=r.get('fallback_error') or r.get('error','')) for r in records]
    writecsv(BASE/'source_inventory.csv',inventory)
    summary=dict(generated_at_utc=datetime.now(timezone.utc).isoformat(),published_documents=37,published_themes=14,published_links=209,
                 fulltexts_retrieved=len(available),documents_with_targeted_evidence=len(coded),evidence_links=len(observed),
                 themes_with_support=len({t for _,t in observed}),shared_links=len(shared),additional_links=len(extra),
                 published_links_on_coded_subset=len(subset),published_links_not_yet_recovered=len(not_recovered),
                 matching_fraction_of_observed_links=len(shared)/len(observed),recovered_fraction_of_published_subset=len(shared)/len(subset),
                 unknown_cells=37*14-len(observed),ambiguous_cells=len(ambiguous),unassessed_cells=37*14-len(observed)-len(ambiguous),coding_version=2 if audit else 1,accuracy=None,kappa=None,
                 limitation='Single AI, nonblind deductive targeted extraction; unknowns are not negative labels; access-biased subset.')
    (BASE/'comparison_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    fig,ax=plt.subplots(figsize=(11,7))
    y=list(range(len(themes)))
    ax.barh([v-.19 for v in y],[c['published_on_coded_subset'] for c in counts],height=.36,label=f'Published on the same {len(coded)} documents',color='#73849b')
    ax.barh([v+.19 for v in y],[c['newly_supported'] for c in counts],height=.36,label='New targeted evidence extraction',color='#087e8b')
    ax.set_yticks(y,themes);ax.invert_yaxis();ax.set_xlabel('Documents with a theme link (not independent observations)')
    ax.set_title('Published assignments vs new evidence on a matched subset\nUnknown cells remain unassessed; this is not model accuracy')
    ax.legend(loc='lower right');ax.set_xlim(0,len(coded)+1);fig.tight_layout()
    out=DOCS/'literature';out.mkdir(exist_ok=True)
    fig.savefig(out/'original_corpus_comparison.png',dpi=160);plt.close(fig)
    lines=['# Tái hiện bài báo: đối chiếu bằng chứng trên corpus gốc','',
      'Nguồn đích: Ebert và cộng sự (2025), *Learning from safety science: designing incident reporting systems in cybersecurity*, DOI 10.1093/cybsec/tyaf019. Ngày thực hiện: 2026-10-18.','',
      '## Kết luận hiện tại','',
      f'Đã tải được {len(available)}/37 toàn văn và thực hiện trích xuất bằng chứng có mục tiêu trên {len(coded)}/37 tài liệu gốc. Ghi nhận {len(observed)} cặp tài liệu–chủ đề, bao phủ {summary["themes_with_support"]}/14 chủ đề đã biết. Trong đó {len(shared)} cặp cũng được tác giả đánh dấu; {len(extra)} cặp bổ sung cần thẩm định. Đây là kiểm chứng diễn dịch một phần, chưa phải tái lập độc lập toàn bộ phương pháp hay kết quả.','',
      f'Trên đúng {len(coded)} tài liệu đã trích xuất, Table A2 có {len(subset)} cặp; đã tìm lại bằng chứng cho {len(shared)} cặp ({100*len(shared)/len(subset):.1f}%), còn {len(not_recovered)} cặp chưa tìm lại trong lượt đọc có mục tiêu. {len(shared)}/{len(observed)} ({100*len(shared)/len(observed):.1f}%) cặp được ghi nhận mới cùng xuất hiện trong bảng gốc. Hai tỷ lệ mô tả các tập cặp khác nhau; không phải accuracy, độ tin cậy hay phần trăm hoàn thành dự án.','',
      '## Lần rà soát thứ hai','',
      'Đã kiểm tra lại các đoạn dẫn chứng của 105 liên kết bản 1 và hai liên kết công bố chưa tìm lại. Giữ 95 liên kết; chuyển 10 sang cần thêm bằng chứng, gồm một liên kết từng khớp tác giả. Không tự gán nhãn âm. Giữ snapshot bản 1 và lý do từng quyết định trong [nhật ký rà soát](original_coding_audit.md). Đây là tự rà soát của cùng AI sau khi biết kết quả, không phải đánh giá độc lập hay protocol đăng ký trước.','',
      '## Phương pháp và kiểm soát sai lệch','',
      'Khóa danh sách theo 37 hàng Table A2. Tra cứu DOI/tiêu đề trên Europe PMC, sau đó thử PMC, nhà xuất bản và kho tác giả. Không thay bài thiếu bằng bài gần tên. Lưu nguyên trạng file nguồn ở máy, URL, SHA256 và vị trí đoạn/trang cho từng diễn giải.','',
      'Một AI đã biết 14 chủ đề đọc và gán nhãn theo nội dung; script lưu nhãn không đọc ma trận Table A2. Script đối chiếu chạy sau đó. Tuy nhiên người mã hóa đã tiếp xúc bài gốc nên không phải đánh giá mù. Mã hóa là diễn dịch có mục tiêu, không phải quy nạp độc lập, không có người đánh giá thứ hai hoặc kappa.','',
      'Ô chưa có bằng chứng được giữ là chưa đánh giá; nhãn bị rút sau rà soát có trạng thái needs_more_evidence. Cả hai đều không đổi thành 0. Một đoạn có thể hỗ trợ nhiều chủ đề; mỗi cặp tài liệu–chủ đề chỉ tính một lần. Tài liệu tổng quan có thể cùng trích dẫn nghiên cứu nền, nên không xem số nguồn là số bằng chứng độc lập.','',
      '## So sánh trên cùng tập tài liệu','',
      '| Chủ đề | Bài gốc: toàn bộ 37 | Bài gốc: cùng tập đã đọc | Bằng chứng mới | Cặp khớp | Cặp bổ sung | Chưa tìm lại |',
      '|---|---:|---:|---:|---:|---:|---:|']
    lines += ['| '+' | '.join(str(c[k]) for k in ['theme','published_all_37','published_on_coded_subset','newly_supported','shared_links','additional_links','published_links_not_yet_recovered'])+' |' for c in counts]
    lines += ['', '![Đối chiếu trên cùng tập tài liệu](literature/original_corpus_comparison.png)','',
      '## Diễn giải khác biệt','',
      'Cặp bổ sung nghĩa là lượt đọc này tìm được nội dung phù hợp với định nghĩa chủ đề nhưng Table A2 không đánh dấu cặp đó. Có thể do phạm vi mã hóa rộng hơn hoặc tác giả dùng tiêu chuẩn khác. Không kết luận tác giả sai. Cặp chưa tìm lại có thể do chưa đọc hết bảng/phụ lục, khác cách diễn giải hoặc thiếu ngữ cảnh; không kết luận chủ đề vắng mặt.','',
      'Codebook bản 2 phân biệt năng lực người báo cáo/điều tra với người phát triển phần mềm; validator định dạng không tự chứng minh chuẩn về sự cố và điều tra. Tham vấn thiết kế không tự chứng minh quyền sở hữu/trách nhiệm chung. Xem nhật ký rà soát để biết các ranh giới đã làm rõ và nguồn áp dụng.','',
      '## Bằng chứng giới hạn và đánh đổi','']
    cautions=json.loads((BASE/'cautions.json').read_text(encoding='utf-8'))
    lines += [f'- {c["record_id"]}, {c["locator"]}: {c["paraphrase"]} [Nguồn]({c["source_url"]}).' for c in cautions]
    lines += ['', '## Ví dụ cặp khác biệt cần thẩm định','', '| Tài liệu | Chủ đề | Trạng thái |','|---|---|---|']
    diff=[r for r in cells if r['comparison'] in ('additional_support','published_not_yet_recovered')]
    lines += [f'| {r["record_id"]} | {r["theme"]} | {r["comparison"]} |' for r in diff]
    lines += ['', '## Trạng thái 37 tài liệu','', '| Mã | Tài liệu | Truy cập | Mã hóa |','|---|---|---|']
    lines += [f'| {r["record_id"]} | {r["title"]} | {r["access_status"]} | {r["coding_status"]} |' for r in inventory]
    lines += ['', '## Phần chưa hoàn thành','',
      f'- {37-len(available)} tài liệu chưa lấy được toàn văn trong các tuyến truy cập đã thử. Không suy diễn rằng chúng không tồn tại hoặc không thể truy cập qua thư viện. Xem nhật ký truy cập và source_inventory.csv.',
      f'- {len(available)-len(coded)} toàn văn đã tải nhưng chưa mã hóa. Sách Johnson có 1.000 trang PDF; tải được file không có nghĩa đã đọc và mã hóa hết sách.',
      '- Các tài liệu có bằng chứng mới chỉ được trích xuất có mục tiêu; cần đọc đầy đủ và đánh giá cả 14 chủ đề, sau đó kiểm tra bởi người đánh giá độc lập.',
      '- Chưa chạy lại tìm kiếm trên cả bốn cơ sở dữ liệu của bài gốc, chưa tái lập quy trình mã hóa quy nạp MaxQDA.',
      '- Chưa kiểm chứng tác động thực tế của IRS đối với an toàn cybersecurity. Kết quả kiểm thử prototype và dữ liệu synthetic thuộc phần minh họa kỹ thuật riêng.','',
      '## Dữ liệu và cách chạy lại','',
      'Dữ liệu chính: [bằng chứng có vị trí nguồn](../literature/original_corpus/evidence.csv), [đối chiếu từng ô](../literature/original_corpus/cell_comparison.csv), [danh mục nguồn](../literature/original_corpus/source_inventory.csv), [protocol](../literature/original_corpus/protocol.md). Bảng tương tác ngoại tuyến: [tra cứu bằng chứng](literature/original_corpus_browser.html).','',
      'Chạy từ thư mục project bằng Python trong .venv: scripts/fetch_original_corpus.py → scripts/fetch_original_fallbacks.py → scripts/audit_original_coding.py → scripts/code_original_corpus.py → scripts/summarize_original_corpus.py → scripts/verify_original_corpus.py. Bản nộp có snapshot v1 và nhật ký quyết định để tái chạy bản 2. Bước tải cần mạng; các bước sau dùng cache cục bộ. PDF extraction cần PyMuPDF (requirements-research.txt). scripts/probe_original_access.py ghi nhật ký các tuyến truy cập bổ sung.','',
      'CSV mã hóa và codebook là dữ liệu phân tích do AI thực hiện, không phải nhãn do tác giả cung cấp. Không tự điều chỉnh chúng để tăng mức trùng. Bản ZIP không kèm toàn văn bên thứ ba; muốn kiểm tra lại các đoạn nguồn cần chạy bước tải hoặc dùng cache cục bộ.']
    report='\n'.join(lines)+'\n'
    (DOCS/'original_corpus_results.md').write_text(report,encoding='utf-8')
    document=Document();document.add_heading('DT151 — Tái hiện tổng quan trên corpus gốc',0)
    i=1
    while i<len(lines):
        line=lines[i]
        if line.startswith('|'):
            table_rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                values=[v.strip() for v in lines[i].strip('|').split('|')]
                if not all(re.fullmatch(r'[-: ]+',v) for v in values):table_rows.append(values)
                i+=1
            table=document.add_table(rows=0,cols=len(table_rows[0]));table.style='Light Shading Accent 1'
            for values in table_rows:
                for cell,value in zip(table.add_row().cells,values):cell.text=value
            continue
        if line.startswith('## '):document.add_heading(line[3:],1)
        elif line.startswith('!['):document.add_picture(str(out/'original_corpus_comparison.png'),width=Inches(6))
        elif line:document.add_paragraph(line)
        i+=1
    document.save(DOCS/'original_corpus_results.docx')
    trs=[]
    bycell={(r['record_id'],r['theme']):r['comparison'] for r in cells}
    for e in evidence:
        values=[e['record_id'],e['theme'],bycell[(e['record_id'],e['theme'])],e['locator'],e['paraphrase']]
        trs.append('<tr>'+''.join('<td>'+html.escape(v)+'</td>' for v in values)+'<td><a href="'+html.escape(e['source_url'],quote=True)+'">Nguồn</a></td></tr>')
    page='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Đối chiếu corpus gốc</title><style>body{font:16px system-ui;margin:2rem;color:#183044}input{padding:.7rem;width:min(90%,650px)}table{border-collapse:collapse;margin-top:1rem}td,th{border:1px solid #ccd5df;padding:.6rem;text-align:left}th{background:#e9f3f3}tr[hidden]{display:none}</style><h1>Bằng chứng trên corpus gốc</h1><p>Mã hóa diễn dịch có mục tiêu bởi một AI, chưa được con người xác nhận. Ô chưa ghi nhận không phải nhãn âm. Không diễn giải mức khớp là accuracy.</p><label for="q">Lọc theo tài liệu, chủ đề, vị trí hoặc diễn giải</label><br><input id="q" type="search"><p id="count" aria-live="polite"></p><table><thead><tr><th>Tài liệu</th><th>Chủ đề</th><th>Đối chiếu</th><th>Vị trí</th><th>Diễn giải</th><th>Nguồn</th></tr></thead><tbody>'''+''.join(trs)+'''</tbody></table><script>const rows=[...document.querySelectorAll('tbody tr')];function filter(){const q=document.querySelector('#q').value.toLowerCase();let n=0;for(const r of rows){r.hidden=!r.textContent.toLowerCase().includes(q);if(!r.hidden)n++;}document.querySelector('#count').textContent=n+' / '+rows.length+' liên kết bằng chứng';}document.querySelector('#q').addEventListener('input',filter);filter();</script></html>'''
    (out/'original_corpus_browser.html').write_text(page,encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=='__main__':main()

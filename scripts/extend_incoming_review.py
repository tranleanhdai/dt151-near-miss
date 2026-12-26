"""Reproducible six-source targeted supplement, with raw-PDF verification.

Interpretations are manually assigned by the same nonblind AI. Unknown cells are
not negative evidence. This version preserves both v2 and the initial supplement.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path
from code_incoming_supplement import CODES as INITIAL

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
OUT = BASE / 'supplement_20261026_v2'
sys.path.insert(0, str(ROOT / 'experiments/scratch/pdf_tools'))
import pymupdf

CODES = INITIAL + [
 ('bib130','Impunity','page_0015_block_002..page_0015_block_004','Supervisors blaming and punishing nurses discourages reporting; supportive responses are needed.'),
 ('bib130','Confidentiality','page_0015_block_007..page_0015_block_012','Lack of confidentiality and anonymity is identified as a reporting barrier.'),
 ('bib130','Ease of use','page_0017_block_020..page_0017_block_026','Difficult reporting processes, time constraints and workload deter reports.'),
 ('bib130','Competence','page_0018_block_004..page_0018_block_013','Training should address reporting skills and uncertainty about what constitutes a reportable error.'),
 ('bib130','Feedback','page_0017_block_013..page_0017_block_019','Absent feedback and follow-up make reporting appear futile.'),
 ('bib130','Management support','page_0018_block_014..page_0018_block_018','Nursing administration and organizational leaders should provide training and a supportive reporting environment.'),
 ('bib130','System orientation','page_0018_block_014..page_0018_block_018','Investigate system errors rather than blaming individual reporters.'),
 ('bib130','Speed and adaptivity','page_0018_block_019..page_0018_block_023','The discussion endorses timely corrective action as a condition of effective safety feedback.'),
 ('bib169','Independence','page_0064_block_004','Collection and analysis should be conducted by a respected body independent of stakeholder oversight pressures.'),
 ('bib169','Competence','page_0067_block_005','Experts must understand task details and context; classification alone cannot replace expertise.'),
 ('bib169','Case-focused','page_0067_block_005..page_0067_block_006','Preserve narratives and interpret individual incidents in context rather than merely counting categories.'),
 ('bib169','Confidentiality','page_0067_block_006','ASRS retains narratives while removing information needed to de-identify reports.'),
 ('bib169','Voluntariness','page_0065_block_004','Mandatory rules do not eliminate discretion and under-reporting; participation remains effectively voluntary.'),
 ('bib169','Feedback','page_0068_block_001','A de-identified aircraft incident was communicated to the parties needing to act.'),
 ('bib169','Speed and adaptivity','page_0068_block_001','The example describes communicating a serious hazard and initial handling within 24 hours.'),
 ('bib169','Shared ownership and accountability','page_0068_block_004','Stakeholders throughout the domain share responsibility for applying knowledge to research, regulation and operational decisions.'),
 ('bib118','Competence','page_0010_block_009','Education addressing knowledge and attitude gaps can increase adverse-reaction reporting.'),
 ('bib118','Ease of use','page_0010_block_003','Accessible forms and reduced bureaucratic burden can address barriers to reporting.'),
 ('bib118','Confidentiality','page_0010_block_003','Reluctance to disclose confidential patient information can deter reporting despite confidentiality guarantees.'),
]

def writecsv(path, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    OUT.mkdir(exist_ok=True)
    evidence = []
    for rid, theme, locator, rationale in CODES:
        raw = BASE / 'fulltexts' / (rid + '.pdf')
        paras = json.loads(raw.with_suffix('.paragraphs.json').read_text(encoding='utf-8'))
        index = {p['locator']: i for i,p in enumerate(paras)}
        ends = locator.split('..'); selected = paras[index[ends[0]]:index[ends[-1]]+1]
        assert selected
        with pymupdf.open(raw) as doc:
            for p in selected:
                actual = ' '.join(doc[p['page']-1].get_text('blocks')[p['block']-1][4].split())
                assert actual == p['text'], (rid, p['locator'])
        text = ' '.join(p['text'] for p in selected)
        evidence.append(dict(record_id=rid, theme=theme, locator=locator,
            pdf_pages=','.join(str(p) for p in sorted({p['page'] for p in selected})),
            paraphrase=rationale, source_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),
            paragraph_sha256=hashlib.sha256(text.encode()).hexdigest(),
            review_status='same_AI_source_checked_targeted_nonblind', human_validation='pending'))
    assert len({(r['record_id'],r['theme']) for r in evidence}) == len(evidence)
    writecsv(OUT / 'evidence.csv', evidence)
    # Published labels are loaded only after the evidence table has been written.
    with (ROOT/'literature/published_theme_matrix.csv').open(encoding='utf-8-sig',newline='') as f:
        published = {r['record_id']:r for r in csv.DictReader(f)}
    themes = [t for t in next(iter(published.values())) if t != 'record_id']
    ids = sorted({r['record_id'] for r in evidence})
    keys = {(r['record_id'],r['theme']) for r in evidence}
    cells = [dict(record_id=rid,theme=t,published=int(published[rid][t]),
                  evidence_status='supported' if (rid,t) in keys else 'unassessed') for rid in ids for t in themes]
    writecsv(OUT/'cells.csv',cells)
    shared = sum(c['published'] for c in cells if c['evidence_status']=='supported')
    summary = dict(documents=len(ids), evidence_links=len(evidence), shared_links=shared,
                   additional_links=len(evidence)-shared, unassessed_cells=len(cells)-len(evidence),
                   published_links_on_same_sources=sum(c['published'] for c in cells),
                   full_text_coding_complete=False, independent_validation=False,
                   raw_pdf_evidence_checks='passed', accuracy=None, kappa=None)
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    counts = [dict(theme=t,published=sum(int(published[rid][t]) for rid in ids),
                   supported=sum(r['theme']==t for r in evidence)) for t in themes]
    writecsv(OUT/'theme_counts.csv',counts)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(11,7)); y=list(range(len(themes)))
    ax.barh([v-.18 for v in y],[r['published'] for r in counts],height=.36,label='Published: same six sources',color='#73849b')
    ax.barh([v+.18 for v in y],[r['supported'] for r in counts],height=.36,label='Targeted evidence: same six sources',color='#087e8b')
    ax.set_yticks(y,themes);ax.invert_yaxis();ax.set_xlim(0,7)
    ax.set_xlabel('Documents with theme evidence; unknown cells are not negative')
    ax.set_title('Six-source supplement: nonblind, single-AI targeted reading')
    ax.legend();fig.tight_layout()
    fig.savefig(ROOT/'docs/literature/supplement_20261026_comparison.png',dpi=160);plt.close(fig)
    lines=['# Đối chiếu bổ sung trên sáu tài liệu mới','',
      f'Đã kiểm tra lại {len(evidence)} liên kết tài liệu–chủ đề theo văn bản PDF gốc: {shared} trùng Table A2, {len(evidence)-shared} liên kết bổ sung. Còn {len(cells)-len(evidence)}/84 ô chưa đánh giá, không phải nhãn âm.','',
      'Đây là lượt đọc có mục tiêu và tự rà soát bởi cùng AI đã biết bài báo. Chưa hoàn thành mã hóa toàn văn theo 14 chủ đề; không phải kiểm định độc lập, accuracy hoặc bằng chứng vượt kết quả paper. Bộ v2 chính vẫn giữ nguyên 95 liên kết.','',
      'Phạm vi lượt mới: bib130 đọc kết quả/thảo luận trang PDF 12–18; bib118 đọc kết quả/thảo luận/kết luận trang 8–10; bib169 đọc phần Billings bắt đầu trang 64 (dẫn chứng dùng trang 64–68), không mã hóa toàn bộ báo cáo chủ. Ba nguồn bib147/bib174/bib113 giữ các đoạn đọc có mục tiêu của bản bổ sung đầu.','',
      '![So sánh cùng sáu nguồn](literature/supplement_20261026_comparison.png)','',
      '| Nguồn | Chủ đề | Trang PDF | Diễn giải bằng chứng |','|---|---|---|---|']
    lines += [f"| {r['record_id']} | {r['theme']} | {r['pdf_pages']} | {r['paraphrase']} |" for r in evidence]
    lines += ['', '## Ý nghĩa với nguyên mẫu', '',
      '- Có dẫn chứng trực tiếp cho hướng bảo mật danh tính, giảm công sức nhập và trả phản hồi.',
      '- Phân loại bằng taxonomy không thay thế người phân tích có chuyên môn; Billings nhấn mạnh bối cảnh và tường thuật.',
      '- Thu nhận và chuyển thông tin chưa chứng minh rằng nguy cơ đã được khắc phục; cần người chịu trách nhiệm hành động.',
      '- Không thay đổi mã ứng dụng hoặc kết quả thực nghiệm mô phỏng chỉ vì có thêm tài liệu.', '',
      '## Giới hạn và việc còn lại', '',
      'Cần hoàn tất đánh giá các ô còn lại, đọc bảng/phụ lục liên quan và thẩm định diễn giải trước khi hợp nhất kết quả. Không ép nhãn chỉ để khớp tác giả. Các chủ đề thiếu bằng chứng trong lượt đọc này được giữ unassessed. Các nghiên cứu có thể trích dẫn nhau nên số tài liệu không phải số quan sát độc lập.', '',
      'Chạy lại: `.venv\\Scripts\\python.exe scripts/extend_incoming_review.py`. Script kiểm tra từng đoạn với PDF, ghi bằng chứng trước khi đối chiếu và xuất bảng 84 ô cùng biểu đồ.']
    (ROOT/'docs/incoming_review_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(summary))

if __name__ == '__main__':
    main()

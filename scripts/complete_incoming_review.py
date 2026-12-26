"""Explicit decisions for all 84 cells after reading the available source scope.

Same nonblind AI; not independent validation. Not-found means within the supplied
document, not proof of absence in missing supplements or the published version.
No labels are inferred from keywords or copied from the published matrix.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from extend_incoming_review import CODES as PRIOR, pymupdf

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT/'literature/original_corpus'
OUT = BASE/'supplement_20261026_v3'
THEMES = ['Case-focused','Competence','Confidentiality','Ease of use','Feedback',
          'Impunity','Independence','Integration','Management support',
          'Shared ownership and accountability','Speed and adaptivity',
          'Standardization','System orientation','Voluntariness']
SCOPES = {
 'bib147': ('PDF 1-17; Table 1 pp9-10; Figure 1 p14 visually inspected', list(range(1,18)), 'References pp17-20 excluded as standalone evidence.'),
 'bib174': ('PDF 1-5 including Table 1 p3', list(range(1,6)), 'References pp5-7 excluded as standalone evidence.'),
 'bib113': ('PDF 1-10 including Tables 1-4', list(range(1,11)), 'Separate online supplementary appendices/tables not supplied; conclusions bounded to main PDF.'),
 'bib118': ('PDF 1-10 including Tables I-II and both figures; conclusion continuation p11', list(range(1,12)), 'ArticlePlus supplementary material not supplied; references not evidence for a theme.'),
 'bib130': ('PDF 1-21 main text; Tables 1-4 pp35-42; p43 inspected visually', list(range(1,22))+list(range(35,44)), 'Accepted manuscript; p43 contains figure titles only, not the PRISMA/meta-aggregation graphics. References pp22-34 excluded.'),
 'bib169': ('Appendix B, PDF 64-73, including questions and answers', list(range(64,74)), 'Other parts of the 87-page host report excluded. Appendix C begins p74.'),
}
ADDITIONS = [
 ('bib147','Competence','page_0009_block_015..page_0009_block_018','Table 1 recommends initial and continuing reporting training tailored to professional groups.'),
 ('bib147','Impunity','page_0008_block_011','A just culture avoids punishment for unintentional errors and supports learning.'),
 ('bib147','Independence','page_0009_block_027..page_0009_block_028','External or independent analysis is proposed to protect reporters.'),
 ('bib147','Integration','page_0015_block_005','Reporting should be integrated into clinical workflow and the wider safety cycle.'),
 ('bib147','Management support','page_0016_block_004','Management provides time and financial resources for controls derived from reporting.'),
 ('bib147','Speed and adaptivity','page_0011_block_005..page_0011_block_006','Timely feedback is explicitly linked to trust and continued reporting; not a measured causal effect here.'),
 ('bib147','System orientation','page_0009_block_020..page_0009_block_021','Table 1 contrasts system-based causes with blaming individuals.'),
 ('bib147','Voluntariness','page_0005_block_004','Contrasts voluntary learning with mandatory accountability and their trade-offs.'),
 ('bib174','Case-focused','page_0002_block_013','Detailed reconstruction of an incident chain guides interventions to prevent recurrence.'),
 ('bib174','Ease of use','page_0004_block_015','Long forms and insufficient reporting time are organizational barriers.'),
 ('bib174','Impunity','page_0002_block_017','Replace routine assignment of blame with a mutual search for improvement.'),
 ('bib174','Independence','page_0002_block_004..page_0002_block_005','Data-input systems should be independent and non-punitive.'),
 ('bib174','Integration','page_0002_block_014','National reporting must work alongside local risk management for analysis and learning.'),
 ('bib174','Management support','page_0005_block_003..page_0005_block_004','Leadership action and executive walkrounds support use of reported information.'),
 ('bib174','Shared ownership and accountability','page_0005_block_005..page_0005_block_006','Three partner bodies jointly develop the reporting system and contribute distinct governance and professional responsibilities.'),
 ('bib174','Speed and adaptivity','page_0005_block_003','Timeliness of data and sustained feedback are identified as factors for improvement.'),
 ('bib174','System orientation','page_0003_block_002..page_0003_block_003','Analyze organizational conditions and latent failures rather than only frontline acts.'),
 ('bib113','Case-focused','page_0008_block_010','The safety cycle explicitly includes root-cause analysis of specific incidents and resulting preventive measures.'),
 ('bib113','Competence','page_0010_block_005','Trained experts should support analysis, feedback, implementation and follow-up.'),
 ('bib113','Independence','page_0005_block_092','Table 2 defines independence from authorities able to punish a reporter or hospital.'),
 ('bib113','Integration','page_0008_block_006','An integrated reporting approach across phases of a hospital stay captures contributing events.'),
 ('bib113','Management support','page_0010_block_002','Successful implementation requires local leadership and a safe reporting climate.'),
 ('bib113','Speed and adaptivity','page_0008_block_009','Effective feedback includes timely corrective action.'),
 ('bib113','System orientation','page_0007_block_003','Recommendations should change care systems and processes rather than target individual performance.'),
 ('bib118','Feedback','page_0007_block_013..page_0007_block_022','Table II includes feedback among factors associated with reporting; this records theme presence, not an effect size or direction.'),
 ('bib118','Impunity','page_0009_block_005','Fear of litigation/investigation is discussed but found less prominent than knowledge-related factors; not evidence that immunity is effective.'),
 ('bib118','Voluntariness','page_0001_block_006','The reviewed system is explicitly voluntary and its under-reporting limitation is central to the study.'),
 ('bib130','Case-focused','page_0003_block_022..page_0004_block_003','Analyzing and communicating an incident in its circumstances enables learning and recurrence prevention.'),
 ('bib130','Integration','page_0038_block_007..page_0038_block_009','Credible findings identify poor integration of computerized/conventional and multi-department reporting.'),
 ('bib130','Shared ownership and accountability','page_0005_block_006..page_0005_block_013','Restorative practice is linked to shared accountability and engagement in solutions.'),
 ('bib130','Standardization','page_0004_block_011..page_0004_block_019','Defines and classifies reportable incidents and explicitly sets reporting scope.'),
 ('bib130','Voluntariness','page_0019_block_009..page_0019_block_026','Contrasts voluntary protected learning systems with mandated adverse-event reports.'),
 ('bib169','Impunity','page_0071_block_004','Legal immunity for ASRS reports is described as essential to the survival of the reporting system.'),
 ('bib169','Standardization','page_0072_block_004','Common coded fields index narratives; classification complements rather than replaces expert reading.'),
 ('bib169','Integration','page_0068_block_003..page_0068_block_004','Reporting knowledge must be combined with analytical studies, research and stakeholder action; reporting alone is insufficient.'),
]
# Every remaining cell has an explicit decision and reason, never a blanket fill.
OTHER = [
 ('bib147','Case-focused','uncertain','page_0004_block_004..page_0004_block_005','Narrative detail and its analysis are discussed, but a distinct case-focused learning approach is less explicit than the aggregate/system model.'),
 ('bib147','Shared ownership and accountability','uncertain','page_0006_block_002','Clinician participation in design is clear; shared ownership/accountability is not established merely by consultation or division of safety roles.'),
 ('bib174','Confidentiality','not_found_in_scope','','No substantive anonymity/confidentiality design discussion found in main text/Table 1; a reference title mentioning anonymity is not sufficient.'),
 ('bib174','Voluntariness','not_found_in_scope','','Participation and under-reporting are discussed, but no explicit voluntary/mandatory design comparison was located in the main text; reference titles excluded.'),
 ('bib113','Shared ownership and accountability','uncertain','page_0007_block_001','Multidisciplinary implementation and discussion are present, but joint ownership/accountability is not explicit; missing online supplements may contain more detail.'),
 ('bib118','Case-focused','not_found_in_scope','','The supplied review analyzes reporting determinants rather than a case/narrative learning method; a thalidomide illustration alone does not establish that design theme.'),
 ('bib118','Independence','not_found_in_scope','','No independent collecting/analysing body proposed in supplied main text and tables.'),
 ('bib118','Integration','not_found_in_scope','','Database incorporation and online forms are mentioned, but no linkage with other workflows or safety programs meeting the codebook was found.'),
 ('bib118','Management support','not_found_in_scope','','Organizational leadership/resources for incident reporting not substantively discussed; research funding acknowledgment is not management support.'),
 ('bib118','Shared ownership and accountability','uncertain','page_0008_block_001','Some pharmacists see reporting as physicians responsibility, but shared ownership or a joint responsibility model is not established.'),
 ('bib118','Speed and adaptivity','uncertain','page_0010_block_010','Earlier public-health alerts are a hoped-for consequence of higher reporting; prompt processing/feedback by the reporting system is not directly specified.'),
 ('bib118','Standardization','not_found_in_scope','','Inman categories standardize this review analysis, not incident reporting or investigation; no qualifying reporting-standard design evidence found.'),
 ('bib118','System orientation','not_found_in_scope','','Focus is professional knowledge/attitudes; no explicit system-versus-individual causal investigation design found.'),
 ('bib130','Independence','uncertain','page_0038_block_018..page_0038_block_020','Managerial gatekeeping is described, but an independent reporting/analysis authority is not explicitly proposed; do not infer independence from criticism of managers.'),
 ('bib169','Ease of use','not_found_in_scope','','Narrative richness, analytical expertise and system cost are discussed; no explicit reduction of reporter effort/access barriers found within Appendix B.'),
 ('bib169','Management support','uncertain','page_0064_block_005..page_0065_block_002','Funding/expertise and agency sponsorship are discussed, but organizational management support is not cleanly separated from external governance.'),
 ('bib169','System orientation','uncertain','page_0068_block_001','The aircraft example identifies design conditions, but a general system-versus-individual orientation is not sufficiently explicit under the strict codebook.'),
]

def sha(data): return hashlib.sha256(data).hexdigest()
def writecsv(path, rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    decisions=[(r,t,'supported',loc,why) for r,t,loc,why in PRIOR+ADDITIONS]+OTHER
    expected={(r,t) for r in SCOPES for t in THEMES}
    assert len(decisions)==84 and {(r,t) for r,t,*_ in decisions}==expected
    OUT.mkdir(exist_ok=True)
    availability={r['record_id']:r for r in json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']}
    rows=[]; scopes=[]; raw_blocks=0
    for rid,(scope,pages,limitation) in SCOPES.items():
        path=BASE/'fulltexts'/f'{rid}.pdf'; digest=sha(path.read_bytes())
        assert digest==availability[rid]['sha256'], f'Source changed: {rid}'
        paras=json.loads(path.with_suffix('.paragraphs.json').read_text(encoding='utf-8'))
        idx={p['locator']:i for i,p in enumerate(paras)}
        with pymupdf.open(path) as pdf:
            for p in paras:
                if p['page'] in pages:
                    text=' '.join(pdf[p['page']-1].get_text('blocks')[p['block']-1][4].split())
                    assert text==p['text'],(rid,p['locator']);raw_blocks+=1
        scopes.append(dict(record_id=rid,pdf_pages=pages,scope=scope,limitation=limitation,
                           source_sha256=digest,reviewer='same_AI_nonblind',independent=False))
        for r,theme,status,loc,why in decisions:
            if r!=rid:continue
            selected=[]
            if loc:
                ends=loc.split('..');a,b=idx[ends[0]],idx[ends[-1]];assert a<=b
                selected=paras[a:b+1];assert all(p['page'] in pages for p in selected)
            rows.append(dict(record_id=rid,theme=theme,status=status,locator=loc,
                pdf_pages=','.join(map(str,sorted({p['page'] for p in selected}))),
                rationale=why,source_sha256=digest,
                paragraph_sha256=sha(' '.join(p['text'] for p in selected).encode()) if loc else '',
                reading_scope=scope,scope_limitations=limitation,
                reviewer_kind='AI',prior_labels_seen='yes',independent_validation='no'))
    # Save decisions before loading published labels. Earlier exposure is disclosed.
    writecsv(OUT/'decisions.csv',rows)
    (OUT/'reading_scope.json').write_text(json.dumps(scopes,ensure_ascii=False,indent=2),encoding='utf-8')
    with (ROOT/'literature/published_theme_matrix.csv').open(encoding='utf-8-sig',newline='') as f:
        pub={r['record_id']:r for r in csv.DictReader(f)}
    comparisons=[dict(**r,published=int(pub[r['record_id']][r['theme']]),
        comparison=('shared' if pub[r['record_id']][r['theme']]=='1' else 'additional_support') if r['status']=='supported'
        else ('published_link_uncertain' if r['status']=='uncertain' else 'published_link_not_found_in_scope') if pub[r['record_id']][r['theme']]=='1'
        else 'no_supported_link') for r in rows]
    writecsv(OUT/'comparison.csv',comparisons)
    old={(r,t) for r,t,_,_ in PRIOR}
    changes=[dict(record_id=r['record_id'],theme=r['theme'],previous_status='supported' if (r['record_id'],r['theme']) in old else 'unassessed',
                  current_status=r['status'],locator=r['locator'],rationale=r['rationale']) for r in rows]
    writecsv(OUT/'changes_from_v2.csv',changes)
    counts=Counter(r['status'] for r in rows)
    summary=dict(documents=6,cells=84,reviewed_cells=84,unassessed_cells=0,status_counts=dict(counts),
        shared_links=sum(r['comparison']=='shared' for r in comparisons),
        additional_links=sum(r['comparison']=='additional_support' for r in comparisons),
        published_links=sum(r['published'] for r in comparisons),
        scope_complete_for_available_files=True,all_supplements_available=False,
        independent_validation=False,accuracy=None,kappa=None,raw_pdf_blocks_verified=raw_blocks,
        retained_prior_supported=sum(r['status']=='supported' and (r['record_id'],r['theme']) in old for r in rows))
    (OUT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    plot(rows,pub)
    report(rows,summary)
    artifacts=[OUT/'decisions.csv',OUT/'comparison.csv',OUT/'changes_from_v2.csv',OUT/'reading_scope.json',OUT/'summary.json',
               ROOT/'docs/incoming_review_results.md',ROOT/'docs/literature/supplement_20261026_review_matrix.png',
               ROOT/'docs/literature/supplement_20261026_comparison.png',Path(__file__),
               BASE/'independent_review/codebook.md',ROOT/'literature/published_theme_matrix.csv']
    (OUT/'manifest.json').write_text(json.dumps({p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in artifacts},indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))

def plot(rows,pub):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch
    ids=list(SCOPES); lookup={(r['record_id'],r['theme']):r['status'] for r in rows}
    states=['supported','uncertain','not_found_in_scope']
    colors=['#087e8b','#e6ab36','#dce2e8']
    values=np.array([[states.index(lookup[(rid,t)]) for rid in ids] for t in THEMES])
    fig,ax=plt.subplots(figsize=(11,8));ax.imshow(values,cmap=ListedColormap(colors),vmin=0,vmax=2,aspect='auto')
    ax.set_xticks(range(6),ids);ax.set_yticks(range(14),THEMES)
    for i,t in enumerate(THEMES):
        for j,rid in enumerate(ids):
            mark=['S','?','NF'][values[i,j]]+('*' if pub[rid][t]=='1' else '')
            ax.text(j,i,mark,ha='center',va='center',color='white' if values[i,j]==0 else '#172f43')
    ax.set_title('84 cells reviewed within available source scope\n* = published link; S = evidence; ? = uncertain; NF = not found in scope')
    ax.legend(handles=[Patch(color=c,label=s) for c,s in zip(colors,['Supported','Uncertain','Not found within scope'])],
              loc='upper center',bbox_to_anchor=(.5,-.07),ncol=3)
    fig.tight_layout();fig.savefig(ROOT/'docs/literature/supplement_20261026_review_matrix.png',dpi=160);plt.close(fig)
    # Replace the formerly preliminary comparison image with a status-aware chart.
    fig,(ax,bx)=plt.subplots(1,2,figsize=(15,8),gridspec_kw={'width_ratios':[2,1]})
    y=np.arange(14)
    ax.barh(y-.18,[sum(int(pub[r][t]) for r in ids) for t in THEMES],height=.36,color='#73849b',label='Published: same six sources')
    ax.barh(y+.18,[sum(lookup[(r,t)]=='supported' for r in ids) for t in THEMES],height=.36,color=colors[0],label='Supported in source review')
    ax.set_yticks(y,THEMES);ax.invert_yaxis();ax.set_xlim(0,6.5);ax.legend(loc='lower right')
    left=np.zeros(14)
    for state,color in zip(states,colors):
        n=np.array([sum(lookup[(r,t)]==state for r in ids) for t in THEMES])
        bx.barh(y,n,left=left,color=color,label=state);left+=n
    bx.set_yticks(y,[]);bx.invert_yaxis();bx.set_xlim(0,6);bx.set_xticks(range(7))
    ax.set_xlabel('Documents with a theme link');bx.set_xlabel('All six source decisions by status')
    fig.suptitle('Six-source review: uncertainty shown separately; not model accuracy')
    fig.legend(handles=[Patch(color=c,label=s) for c,s in zip(colors,states)],loc='lower center',ncol=3)
    fig.tight_layout(rect=(0,.05,1,.95));fig.savefig(ROOT/'docs/literature/supplement_20261026_comparison.png',dpi=160);plt.close(fig)

def report(rows,s):
    labels={'supported':'Có bằng chứng','uncertain':'Chưa chắc','not_found_in_scope':'Không tìm thấy trong phạm vi đọc'}
    lines=['# Kết quả rà đủ 84 ô trên sáu tài liệu bổ sung','',
       '**Đã có quyết định cho 84/84 ô, không còn ô chưa đánh giá trong bộ sáu nguồn này.** Đây là mức hoàn thành bảng đánh giá, không phải tỷ lệ tái lập bài báo hay đánh giá độc lập.','',
       '| Trạng thái | Số ô |','|---|---:|']
    lines += [f'| {labels[k]} | {v} |' for k,v in s['status_counts'].items()]
    lines += ['',f"Có {s['shared_links']} liên kết có bằng chứng trùng Table A2 và {s['additional_links']} liên kết bổ sung. Nhãn có bằng chứng chỉ cho biết tài liệu thảo luận chủ đề, không chứng minh hiệu quả của biện pháp hoặc tác giả gốc sai.", '',
       'Cùng AI đã biết bài báo và các nhãn trước đó thực hiện đọc và tự rà soát. Không có người đánh giá thứ hai, không báo accuracy/kappa. Không tìm thấy trong phạm vi đọc không phải bằng chứng tuyệt đối về sự vắng mặt; nhãn chưa chắc không chuyển thành âm.','',
       '![Ma trận 84 ô](literature/supplement_20261026_review_matrix.png)','',
       '![Đối chiếu sáu nguồn](literature/supplement_20261026_comparison.png)','',
       '## Phạm vi và giới hạn nguồn','',
       '| Nguồn | Phần đã đọc | Giới hạn |','|---|---|---|']
    lines += [f'| {rid} | {scope} | {limit} |' for rid,(scope,_,limit) in SCOPES.items()]
    lines += ['', 'Đã kiểm tra bảng/hình quan trọng bằng ảnh PDF. Bib130 trang 43 chỉ có tiêu đề hình, thiếu hình thật; bib113 và bib118 còn thiếu phụ lục online. Không tuyên bố đã đọc những phần chưa có. Với bib169 chỉ mã hóa Appendix B (trang PDF 64–73), gồm phần hỏi đáp, không dùng các chương khác.', '',
       '## Những điểm thay đổi so với lượt trước','',
       f"Giữ {s['retained_prior_supported']}/32 nhãn có bằng chứng trước đó sau kiểm tra ngữ cảnh; 52 ô trước đây chưa đánh giá nay có lý do riêng. Không gán nhãn tự động từ từ khóa.", '',
       '- Table 1 của bib147 nêu rõ phân tích độc lập và đào tạo; không suy ra trách nhiệm chung chỉ từ tham vấn thiết kế.',
       '- Bảng 3 của bib130 có dẫn chứng về tích hợp hệ thống; các dòng bị tác giả đánh dấu UN (unsupported) không được dùng riêng để khẳng định chủ đề.',
       '- Table II của bib118 có mã fb = feedback; chỉ ghi nhận chủ đề, không tự gán mức tác động. Fear được bàn nhưng yếu hơn các yếu tố kiến thức, không khẳng định miễn trách nhiệm là hiệu quả.',
       '- Hỏi đáp của Billings mô tả cụ thể phân loại để tra cứu tường thuật và bảo vệ người báo cáo; taxonomy không thay thế chuyên gia.', '',
       '## Nhật ký từng ô','',
       '| Nguồn | Chủ đề | Quyết định | Trang PDF | Lý do |','|---|---|---|---|---|']
    lines += [f"| {r['record_id']} | {r['theme']} | {labels[r['status']]} | {r['pdf_pages'] or 'Xem phạm vi nguồn'} | {r['rationale']} |" for r in rows]
    lines += ['', '## Tệp và tái chạy','',
       '- `literature/original_corpus/supplement_20261026_v3/decisions.csv`: 84 quyết định, locator, checksum và lý do.',
       '- `comparison.csv`: đối chiếu chỉ thực hiện sau khi lưu quyết định.',
       '- `changes_from_v2.csv`: truy vết thay đổi của toàn bộ 84 ô.',
       '- `reading_scope.json`, `summary.json`: phạm vi, hạn chế và kiểm tra.',
       '- Chạy `.venv\\Scripts\\python.exe scripts/complete_incoming_review.py` để kiểm tra PDF và dựng lại kết quả.', '',
       'Bộ chính đã rà soát v2 (95 liên kết), app A/B và thực nghiệm mô phỏng không bị thay đổi. Bản bổ sung v1/v2 được giữ để truy vết. Báo cáo nộp PDF/PPTX/ZIP chưa dựng lại; dùng tài liệu này khi trích số mới. Bước tiếp theo là thẩm định các ô chưa chắc, rồi quyết định hợp nhất với bộ chính; không cần tạo thêm dữ liệu giả để lấp ô.']
    (ROOT/'docs/incoming_review_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

if __name__=='__main__':main()

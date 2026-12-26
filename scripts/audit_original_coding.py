"""Record a non-independent second-pass audit without erasing the first pass.

Decisions are made from source context and Table 2 scope, not from desired overlap.
Also revisits one originally matching Case-focused assignment for consistency.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from code_original_corpus import locate

ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'literature/original_corpus'

# Explicit judgments after rereading the cited source passages. No keyword rules.
REASONS={
('bib83','System orientation'): 'Phê bình tập trung lỗi cá nhân và yêu cầu xét yếu tố nhóm, tổ chức.',
('bib95','Case-focused'): 'Có chỗ ghi tường thuật chưa chứng minh học từ từng trường hợp là mục tiêu chính.',
('bib95','Confidentiality'): 'Mô tả rõ tính bảo mật của ASRS; bằng chứng mô tả, không phải thử nghiệm hiệu quả.',
('bib95','Ease of use'): 'Đề xuất giảm tải thao tác và kiểm tra khả dụng; giữ như khuyến nghị thiết kế.',
('bib95','Integration'): 'Đề xuất kết nối với dữ liệu an toàn khác; chưa chứng minh đã triển khai.',
('bib95','Shared ownership and accountability'): 'Tham vấn các bên khi thiết kế chưa đủ chứng minh phân chia quyền sở hữu/trách nhiệm.',
('bib95','Speed and adaptivity'): 'Tùy chỉnh theo văn hóa đơn vị khác thích nghi với diễn biến sự cố hoặc xử lý nhanh.',
('bib165','Case-focused'): 'Nêu trực tiếp học từ các trường hợp trước để xử lý trường hợp mới.',
('bib165','Confidentiality'): 'Bảo mật được nêu như yêu cầu thiết kế dữ liệu, chưa phải kiểm chứng bảo mật.',
('bib165','Ease of use'): 'Khuyến nghị biểu mẫu ngắn, rõ ràng.',
('bib165','Shared ownership and accountability'): 'Ngoài góp ý thiết kế, các đơn vị còn có nhóm chịu trách nhiệm báo cáo.',
('bib165','Standardization'): 'Khuyến nghị thống nhất định nghĩa và quy trình báo cáo.',
('bib173','Competence'): 'Đoạn nói về chuyên môn người phát triển hệ thống, không phải người báo cáo/điều tra.',
('bib173','Feedback'): 'Bàn rõ trao đổi hai chiều giữa người báo cáo và người xem xét.',
('bib173','Integration'): 'Kết nối dữ liệu báo cáo với ứng dụng lâm sàng phù hợp phạm vi chủ đề.',
('bib173','Speed and adaptivity'): 'Trao đổi tức thời giúp phản hồi kịp thời; giữ bằng chứng cho thành phần tốc độ.',
('bib173','Standardization'): 'Validator định dạng dữ liệu chưa đủ chứng minh chuẩn chung về sự cố và điều tra.',
('bib94','Case-focused'): 'Tường thuật giàu ngữ cảnh chưa đủ chứng minh ưu tiên học từ từng trường hợp; áp dụng như bib83/bib95.',
('bib94','Integration'): 'Nêu trực tiếp gắn báo cáo với cấu trúc hiện có và công việc thường ngày.',
('bib94','Shared ownership and accountability'): 'Tham gia thiết kế sản phẩm phản hồi chưa đủ xác lập quyền sở hữu và trách nhiệm chung.',
('bib94','Speed and adaptivity'): 'Dành thời gian chuyên trách để điều tra sự kiện nghiêm trọng kịp thời.',
('bib94','System orientation'): 'Liên kết sai hỏng tuyến đầu với các thành phần khác của hệ thống.',
('bib94','Voluntariness'): 'Có so sánh tự nguyện/bắt buộc; giữ như bằng chứng đánh đổi, không phải ưu thế tuyệt đối.',
('bib92','Case-focused'): 'Có học từ dữ liệu sự cố, nhưng chưa xác định rõ ưu tiên học từ từng trường hợp.',
('bib92','Integration'): 'Đề nghị nhiều phương thức theo dõi bổ sung cho báo cáo sự cố.',
('bib92','System orientation'): 'Phân tích nguyên nhân và sửa điểm yếu quy trình.',
('bib84','Feedback'): 'Chia sẻ kết quả với bệnh nhân/thân nhân thuộc phản hồi cho bên liên quan.',
('bib84','Integration'): 'Báo cáo được đặt trong chuỗi triển khai cải tiến an toàn rộng hơn.',
('bib84','Management support'): 'Hội đồng bệnh viện hỗ trợ ủy ban và hệ thống báo cáo.',
('bib84','Shared ownership and accountability'): 'Lấy ý kiến bệnh nhân/thân nhân chưa đủ chứng minh cùng sở hữu hoặc chịu trách nhiệm.',
('bib84','System orientation'): 'Xét cả yếu tố góp phần nằm ngoài quyền kiểm soát bệnh viện; bằng chứng về phạm vi phân tích.',
('bib175','Confidentiality'): 'Bảng tổng hợp ghi bảo mật là rào cản; chỉ là bằng chứng thứ cấp.',
('bib175','Ease of use'): 'Đề nghị báo cáo đơn giản, dễ tiếp cận để giảm gánh nặng.',
('bib175','Feedback'): 'Nêu vai trò phản hồi giữa các đơn vị đối với báo cáo tiếp diễn.',
('bib175','Integration'): 'Thiếu kết nối giữa các đơn vị làm hạn chế tiếp cận hệ thống.',
('bib175','Shared ownership and accountability'): 'Lãnh đạo và nhân viên đều được giao vai trò chủ động thúc đẩy báo cáo.',
('bib175','Standardization'): 'Hướng dẫn bằng văn bản và lưu đồ xác định thủ tục báo cáo.',
('bib178','Confidentiality'): 'Người tham gia muốn kênh bảo mật; giữ như sở thích được tổng hợp.',
('bib178','Feedback'): 'Thiếu phản hồi là trải nghiệm có thể cản trở báo cáo tiếp theo.',
('bib178','Impunity'): 'Xấu hổ, bị xem nhẹ hoặc thiếu phản hồi chưa tương đương bị đổ lỗi/trừng phạt.',
('bib178','Integration'): 'Gắn giáo dục báo cáo vào chăm sóc lấy người bệnh làm trung tâm.',
('bib178','Management support'): 'Hỗ trợ của chính phủ/cơ quan quản lý chưa đồng nghĩa hỗ trợ của lãnh đạo tổ chức.',
('bib178','Shared ownership and accountability'): 'Trách nhiệm của người bệnh và nhân viên được bàn trực tiếp, dù có quan điểm trái chiều.',
('bib26','Confidentiality'): 'Khuyến nghị bảo mật/ẩn danh để hỗ trợ an toàn tâm lý.',
('bib26','Feedback'): 'Thiếu vòng phản hồi được xác định là trở ngại học hỏi.',
('bib82','System orientation'): 'Cần diễn giải yếu tố con người và tổ chức, không chỉ sự kiện lâm sàng.',
('bib83','Case-focused'): 'Áp dụng cùng tiêu chí như bib95: lưu tường thuật chưa chứng minh mục tiêu chính là học từng ca.',
}
DOWNGRADE={('bib95','Case-focused'),('bib95','Shared ownership and accountability'),('bib95','Speed and adaptivity'),
           ('bib173','Competence'),('bib173','Standardization'),('bib94','Shared ownership and accountability'),
           ('bib84','Shared ownership and accountability'),('bib178','Management support'),('bib83','Case-focused'),('bib94','Case-focused')}
MISSING={('bib92','Case-focused'):'page_0002_block_005',('bib178','Impunity'):'body_p_0035'}
LOCATOR_UPDATES={('bib84','Speed and adaptivity'):'body_p_0003'}

def readcsv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def main():
    snapshot=BASE/'versions/v1';snapshot.mkdir(parents=True,exist_ok=True)
    prior_audit=BASE/'coding_audit_summary.json'
    if prior_audit.exists():
        hashes=json.loads(prior_audit.read_text(encoding='utf-8'))['baseline_hashes']
        for name,expected_hash in hashes.items():
            assert hashlib.sha256((snapshot/name).read_bytes()).hexdigest()==expected_hash, 'Baseline changed: '+name
    for name in ('evidence.csv','disagreements.csv','comparison_summary.json','protocol.md'):
        target=snapshot/name
        if not target.exists():target.write_bytes((BASE/name).read_bytes())
    old=readcsv(snapshot/'evidence.csv');oldmap={(r['record_id'],r['theme']):r for r in old}
    differences=readcsv(snapshot/'disagreements.csv')
    assert len(old)==105 and len(differences)==46
    expected={(r['record_id'],r['theme']) for r in differences}|{('bib83','Case-focused')}
    assert set(REASONS)==expected and DOWNGRADE<=set(oldmap)
    original_differences={(r['record_id'],r['theme']):r['comparison'] for r in differences}
    access={r['record_id']:r for r in json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']}
    # The other 60 original matching source passages were also reread. They
    # retain their scope-specific paraphrase; one receives a stronger locator.
    all_reasons=dict(REASONS)
    for key,e in oldmap.items():
        if key not in all_reasons:
            all_reasons[key]='Đã đọc lại đoạn nguồn và kiểm tra phạm vi Table 2: '+e['paraphrase']
    all_reasons[('bib84','Speed and adaptivity')]='Đổi dẫn chứng từ câu hỏi về thời gian sang đoạn giải thích định nghĩa sự cố thay đổi theo thời gian.'
    assert len(all_reasons)==107
    rows=[]
    for key,reason in all_reasons.items():
        rid,theme=key;source=access[rid]
        locator=MISSING[key] if key in MISSING else LOCATOR_UPDATES.get(key,oldmap[key]['locator'])
        p=locate(json.loads((BASE/'fulltexts'/(rid+'.paragraphs.json')).read_text(encoding='utf-8')),locator)
        decision='still_unresolved' if key in MISSING else 'needs_more_evidence' if key in DOWNGRADE else 'retain_supported'
        rows.append(dict(record_id=rid,theme=theme,previous_comparison=original_differences.get(key,'shared'),decision=decision,
                         rationale_vi=reason,locator=locator,source_url=source['source_url'],source_sha256=source['sha256'],
                         paragraph_sha256=hashlib.sha256(p['text'].encode()).hexdigest(),reviewer='same_AI_non_independent',human_validation='pending'))
    with (BASE/'coding_audit.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    result=dict(date='2026-10-18',scope='All 105 original evidence links and both unrecovered published links; source-passage audit, not exhaustive fulltext coding',
                decisions=dict(Counter(r['decision'] for r in rows)),baseline_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in snapshot.iterdir() if p.is_file()},
                independent_review=False,exhaustive_fulltext_review=False)
    (BASE/'coding_audit_summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    lines=['# Rà soát mã hóa: bản 2','',
           'Ngày 2026-10-18. Đã đọc lại đoạn dẫn chứng của toàn bộ 105 cặp bản 1 và rà hai cặp công bố chưa tìm lại. Cùng tiêu chí áp dụng cho cả 61 cặp từng khớp và 44 cặp bổ sung. Đây là lần tự rà soát của cùng AI, không phải đánh giá độc lập.','',
           'Kết quả: giữ 95 cặp (60 cặp khớp và 35 cặp bổ sung); chuyển 10 cặp sang cần thêm bằng chứng (9 cặp bổ sung và 1 cặp từng khớp); 2 cặp thiếu ban đầu vẫn chưa giải quyết. Không đổi nhãn chưa chắc thành vắng mặt. Một cặp giữ nhãn nhưng thay dẫn chứng phù hợp hơn.','',
           '## Quy tắc làm rõ','',
           '- Case-focused: chỉ có ô nhập hoặc lưu tường thuật chưa đủ; cần bằng chứng vai trò học từ từng trường hợp.',
           '- Competence: phân biệt năng lực người báo cáo/điều tra với năng lực đội phát triển phần mềm.',
           '- Shared ownership: tham vấn hoặc góp ý thiết kế chưa đủ chứng minh quyền sở hữu và trách nhiệm chung.',
           '- Speed/adaptivity: tùy chỉnh theo đơn vị chưa tự chứng minh xử lý nhanh hoặc thích nghi với hiểu biết sự cố thay đổi.',
           '- Standardization: validator định dạng chưa tự chứng minh chuẩn về sự cố, báo cáo hoặc điều tra.',
           '- Management support: hỗ trợ chính sách của nhà nước chưa tự chứng minh hỗ trợ lãnh đạo trong tổ chức.',
           '- Impunity: xấu hổ, bị xem nhẹ hoặc thiếu phản hồi chưa tự chứng minh đổ lỗi/trừng phạt.','',
           '## Nhật ký quyết định','', '| Tài liệu | Chủ đề | Quyết định | Lý do | Vị trí |','|---|---|---|---|---|']
    lines += ['| '+' | '.join(r[k] for k in ('record_id','theme','decision','rationale_vi','locator'))+' |' for r in rows]
    lines += ['', '## Phạm vi còn thiếu','',
              'Đã rà các đoạn dẫn chứng, nhưng chưa đọc/mã hóa toàn diện cả 11 tài liệu theo mọi chủ đề, bảng và phụ lục; không xem bản 2 là bộ nhãn cuối cùng. Không sửa nhãn chỉ để tăng tỷ lệ trùng; bản 1 vẫn giữ trong literature/original_corpus/versions/v1/.',
              '', 'Nguồn đối chiếu định nghĩa: Table 2, trang 7, cùng phần giải thích trang 6–10 của tyaf019.pdf. CSV kiểm toán có URL và hash đoạn nguồn cho từng quyết định.']
    (ROOT/'docs/original_coding_audit.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()

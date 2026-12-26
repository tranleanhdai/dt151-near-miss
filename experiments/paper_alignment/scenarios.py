"""Author-created scenarios grounded in Table 1, not original paper observations."""
import csv
import hashlib
import json
import random
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOI = '10.1093/cybsec/tyaf019'
VERSION = '1.0.0'
SEEDS = [42, 123, 2026]
# A case's primary focus is a deliberate annotation; entities can coexist in reality.
# Expected labels are authored separately from the decision rule in classify().
ARCHETYPES = [
 ('actor_01','threat_actor','actor',None,None,'phishing','Nhận diện nhóm giả mạo','Nhóm phân tích nhận diện một nhóm giả danh bộ phận hỗ trợ trong môi trường diễn tập. Quan sát tập trung vào tác nhân, chưa xác nhận một lần xâm nhập.'),
 ('actor_02','threat_actor','actor',None,None,'unauthorized_access','Quan sát tác nhân nội bộ','Bài diễn tập mô tả người có quyền đang tìm cách vượt phạm vi được cấp. Báo cáo mô tả tác nhân giả định; không quy kết một cá nhân có thật.'),
 ('actor_03','threat_actor','actor',None,None,'other','Nhận diện bên dò quét','Nhóm an ninh mô phỏng nhận diện một bên thực hiện dò quét có chủ đích. Trọng tâm là bên tạo nguy cơ, chưa có tác động được xác minh.'),
 ('source_01','threat_source','source',None,None,'unauthorized_access','Nguồn nguy cơ từ ý định khai thác','Tình huống mô phỏng ghi nhận ý định khai thác một dịch vụ chưa vá. Ý định và phương thức là đối tượng báo cáo; chưa khẳng định sự kiện đã xảy ra.'),
 ('source_02','threat_source','source',None,None,'other','Nguồn nguy cơ do thao tác lặp','Quy trình thử nghiệm có thao tác gửi hàng loạt tới nơi nhận theo cấu hình cũ. Đây là nguồn nguy cơ do điều kiện thao tác, chưa có lần gửi gây hại.'),
 ('source_03','threat_source','source',None,None,'suspicious_link','Phương thức dẫn dụ giả lập','Một chiến dịch diễn tập có kế hoạch dẫn người dùng đến tài nguyên giả. Báo cáo ghi phương thức và ý định, không phải một near-miss đã quan sát.'),
 ('marginal_01','marginal_incident','event',False,False,'unauthorized_access','Lần dò truy cập không có hậu quả lớn','Một yêu cầu thử vào tài nguyên rỗng bị chặn. Trong ngữ cảnh giả định này không có dữ liệu hay chức năng quan trọng có thể bị ảnh hưởng đáng kể.'),
 ('marginal_02','marginal_incident','event',False,False,'phishing','Thư thử nghiệm tới hộp thư vô hiệu','Một thư dẫn dụ thử nghiệm đến hộp thư không hoạt động và không nối hệ thống quan trọng. Theo giả định kịch bản, không có khả năng tác động lớn.'),
 ('marginal_03','marginal_incident','event',False,False,'suspicious_link','Liên kết vô hại trong sandbox','Liên kết tới trang thông báo nội bộ bị công cụ thử nghiệm cảnh báo. Không có mã thực thi, thông tin nhạy cảm hoặc khả năng gây tác động đáng kể.'),
 ('near_01','near_miss','event',True,False,'misconfiguration','Chặn công bố kho tài liệu','Kho tài liệu giả lập chứa dữ liệu quan trọng chuẩn bị mở quyền ngoài dự kiến. Kiểm tra trước công bố phát hiện và sửa quyền; log mô phỏng xác nhận chưa có truy cập.'),
 ('near_02','near_miss','event',True,False,'data_exposure','Dừng chia sẻ tới nhóm sai','Tài liệu nhạy cảm giả lập được xếp vào hàng đợi gửi tới nhóm không được phép. Người kiểm tra hủy trước khi gửi; chưa có tiết lộ, nhưng hậu quả tiềm tàng đáng kể.'),
 ('near_03','near_miss','event',True,False,'suspicious_link','Cách ly tệp trước thực thi','Một tệp nguy hiểm giả lập đã tới thiết bị thử nghiệm nhưng bị cách ly trước khi chạy. Nếu thực thi có thể phá dữ liệu quan trọng; chưa có tác động bất lợi.'),
 ('critical_01','critical_incident','event',True,True,'other','Dữ liệu thử nghiệm đã bị phá','Kịch bản diễn tập xác nhận nhiều tài nguyên quan trọng đã bị phá và hoạt động bị dừng. Thiệt hại đáng kể đã xảy ra trong giả định, nên không gọi là near-miss.'),
 ('critical_02','critical_incident','event',True,True,'data_exposure','Dữ liệu đã bị sao chép','Log giả lập xác nhận dữ liệu quan trọng đã bị sao chép ra ngoài. Hậu quả đã hiện thực hóa; dù phát hiện kịp lúc sau đó, đây không còn là near-miss.'),
 ('critical_03','critical_incident','event',True,True,'unauthorized_access','Dịch vụ đã bị gián đoạn','Một phiên truy cập giả lập trái phép đã sửa cấu hình và làm dịch vụ quan trọng ngừng hoạt động. Kịch bản xác nhận tác động lớn đã xảy ra.'),
 ('vuln_01','vulnerability','weakness',None,None,'misconfiguration','Quyền truy cập quá rộng','Kiểm tra cấu hình trong phòng lab phát hiện quyền ghi vượt nhu cầu. Chưa có sự kiện khai thác được quan sát; đối tượng báo cáo là điểm yếu kiểm soát.'),
 ('vuln_02','vulnerability','weakness',None,None,'unauthorized_access','Thiếu kiểm tra quyền ở dịch vụ','Review ứng dụng giả lập phát hiện một chức năng thiếu kiểm tra quyền. Đây là điểm yếu cần sửa; chưa có căn cứ khẳng định một near-miss đã diễn ra.'),
 ('vuln_03','vulnerability','weakness',None,None,'suspicious_auth','Cơ chế xác thực yếu','Kiểm tra phòng lab cho thấy một luồng xác thực có cấu hình yếu. Báo cáo tập trung vào khả năng bị khai thác, chưa ghi nhận sự kiện hay thiệt hại.'),
 ('condition_01','predisposing_condition','condition',None,None,'other','Thiếu thời gian rà soát thay đổi','Nhóm giả lập có lịch triển khai quá sát khiến việc review dễ bị bỏ qua. Đây là điều kiện tổ chức tăng nguy cơ, không phải một sự kiện near-miss cụ thể.'),
 ('condition_02','predisposing_condition','condition',None,None,'other','Hướng dẫn thao tác chưa rõ','Nhân sự thử nghiệm không được cung cấp hướng dẫn chia sẻ dữ liệu rõ ràng. Điều kiện này có thể làm tăng nguy cơ thao tác sai, chưa xác nhận sự kiện.'),
 ('condition_03','predisposing_condition','condition',None,None,'misconfiguration','Hệ thống cũ khó quản trị','Bối cảnh giả lập có nhiều cấu hình cũ và trách nhiệm bảo trì không rõ. Báo cáo mô tả điều kiện nền làm quản lý rủi ro khó hơn.'),
 ('impact_01','adverse_impact','impact',True,True,'data_exposure','Hậu quả từ dữ liệu bị lộ','Báo cáo giả lập tập trung vào hậu quả: nhóm bị ảnh hưởng phải thay quy trình và xử lý dữ liệu đã tiết lộ. Trọng tâm là tác động, không phải tác nhân.'),
 ('impact_02','adverse_impact','impact',True,True,'other','Tổn thất do ngừng dịch vụ','Bản tổng hợp diễn tập mô tả thời gian công việc bị đình trệ sau sự cố. Đối tượng được báo cáo là hậu quả; cùng câu chuyện có thể chứa critical incident.'),
 ('impact_03','adverse_impact','impact',True,True,'other','Khôi phục tài nguyên đã hỏng','Nhóm thử nghiệm ghi nhận phạm vi tài nguyên cần phục hồi và công việc bị ảnh hưởng. Trọng tâm của bản ghi là tác động bất lợi đã xác nhận.'),
 ('unknown_01','insufficient_information','event',True,None,'misconfiguration','Chưa rõ có người truy cập','Một kho dữ liệu giả lập có cấu hình mở nhưng log truy cập đang thiếu. Không đủ căn cứ để khẳng định hậu quả chưa xảy ra; cần điều tra bổ sung.'),
 ('unknown_02','insufficient_information','event',None,False,'suspicious_link','Chưa rõ mức hậu quả tiềm tàng','Một liên kết bị dừng trước khi mở. Chưa biết nội dung hoặc tài nguyên có thể bị ảnh hưởng; chưa đủ căn cứ phân biệt marginal incident với near-miss.'),
 ('unknown_03','insufficient_information','event',None,None,'suspicious_auth','Quan sát đăng nhập chưa xác minh','Một cảnh báo đăng nhập giả lập chưa được đối chiếu ngữ cảnh. Cả tác động thực tế lẫn khả năng gây hại đáng kể còn chưa biết.'),
]

def classify(facts):
    """Definition check over supplied structured facts, NOT natural-language classification."""
    focus = facts['observation_focus']
    direct = {'actor':'threat_actor','source':'threat_source','weakness':'vulnerability','condition':'predisposing_condition','impact':'adverse_impact'}
    if focus in direct:
        return direct[focus]
    if focus != 'event':
        raise ValueError('Unknown observation focus')
    impact = facts['significant_impact_occurred']
    potential = facts['significant_impact_possible']
    if impact is True:
        return 'critical_incident'
    if impact is None or potential is None:
        return 'insufficient_information'
    return 'near_miss' if potential else 'marginal_incident'

def generate(seed):
    rng = random.Random(seed)
    rows = []
    for case_id, expected, focus, potential, impact, category, title, narrative in ARCHETYPES:
        for replica in range(10):
            rows.append({'event_id':f'P{seed}-{case_id}-{replica:02}', 'archetype_id':case_id, 'seed':seed, 'replica':replica, 'title':f'{title} / {replica+1}', 'description':f'[SYNTHETIC] {narrative} Bối cảnh phòng lab {rng.randint(1,20)}.', 'operational_category':category, 'observation_focus':focus, 'significant_impact_possible':potential, 'significant_impact_occurred':impact, 'expected_primary_entity':expected, 'source_type':'author_created_synthetic', 'paper_reference':f'{DOI} Table 1', 'generator_version':VERSION, 'occurred_at':'2025-06-01T08:00:00+00:00', 'feedback_condition':['acknowledgement_only','internal_only','meaningful_public'][replica%3], 'planned_delay_seconds':rng.choice([1800,7200,86400]), 'delay_source':'DT151 scenario assumption; not estimated from paper'})
    rng.shuffle(rows)
    return rows

def generate_datasets(root=ROOT):
    target = root/'data/paper_aligned'
    target.mkdir(parents=True,exist_ok=True)
    manifest = {'generator_version':VERSION,'paper_doi':DOI,'paper_locator':'Table 1; Table 2; Methodology','created_at':datetime.now(timezone.utc).isoformat(),'source_type':'author_created_synthetic','original_paper_dataset':False,'license':'CC0-1.0 for authored scenarios; referenced taxonomy from CC-BY-4.0 paper','archetypes':len(ARCHETYPES),'replicas_per_archetype':10,'sampling_note':'Balanced coverage chosen by DT151; not paper frequencies or independent participants','files':[]}
    for seed in SEEDS:
        rows=generate(seed)
        path=target/f'scenarios_seed{seed}.json'
        path.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
        csv_path=target/f'scenarios_seed{seed}.csv'
        with csv_path.open('w',encoding='utf-8',newline='') as handle:
            writer=csv.DictWriter(handle,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
        for artifact in [path,csv_path]:
            manifest['files'].append({'path':artifact.relative_to(root).as_posix(),'sha256':hashlib.sha256(artifact.read_bytes()).hexdigest(),'seed':seed,'rows':len(rows),'duplicate_ids':len(rows)-len({r['event_id'] for r in rows}),'primary_entity_counts':dict(Counter(r['expected_primary_entity'] for r in rows))})
    (target/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    return manifest

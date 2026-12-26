"""Generate the Vietnamese report from measured artifacts; no fabricated results."""
import json
import sys
import re
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT/'docs'
summary = json.loads((ROOT/'experiments/processed_results/summary.json').read_text(encoding='utf-8'))
runs = sorted(summary['runs'],key=lambda r:(r['seed'],r['variant']))
statistics = json.loads((ROOT/'experiments/processed_results/statistics.json').read_text(encoding='utf-8'))
manifest = json.loads((ROOT/'data/manifests/dataset_manifest.json').read_text(encoding='utf-8'))
environment = json.loads((DOCS/'environment.json').read_text(encoding='utf-8'))
test_root = ET.parse(DOCS/'test-results.xml').getroot()
suite = test_root.find('testsuite')
tests = int(suite.attrib['tests'])
failures = int(suite.attrib['failures'])+int(suite.attrib['errors'])
runtime = json.loads((DOCS/'runtime-verification.json').read_text(encoding='utf-8'))
repro_path = DOCS/'reproducibility-verification.json'
repro = json.loads(repro_path.read_text(encoding='utf-8')) if repro_path.exists() else {'status':'pending'}
stamp = datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).strftime('%Y-%m-%d %H:%M %Z')
paper = 'https://doi.org/10.1093/cybsec/tyaf019'

def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(str(v) for v in row)+' |' for row in rows])

def fmt(value, digits=3):
    return 'N/A' if value is None else f'{value:.{digits}f}'

sections = []
def add(title, body):
    sections.append((title,body.strip()))

add('DT151 — Hệ thống báo cáo near-miss an ninh mạng',f'''
BÁO CÁO TRIỂN KHAI VÀ THỰC NGHIỆM CÓ THỂ TÁI LẬP

Vận dụng safety science vào báo cáo ẩn danh, phân loại và vòng phản hồi.

Nguồn yêu cầu: DT151_Master_Prompt_Codex.docx.

Nền tảng nghiên cứu: Ebert et al. (2025), Learning from safety science: designing incident reporting systems in cybersecurity. DOI: {paper}.

Xuất báo cáo: {stamp}. Môi trường kiểm chứng: Python {environment['python'].split()[0]}, Django {environment['packages']['Django']}, Windows.

Tóm tắt: Dự án xây dựng một ứng dụng Django chạy cục bộ, có hai biến thể biểu mẫu, cơ chế tra cứu bằng mã bí mật, phân loại, lịch sử trạng thái, phản hồi và dashboard riêng tư. Dữ liệu tổng hợp gồm ba bộ, mỗi bộ 300 sự kiện. Sáu lượt chính thức đã xử lý {sum(r['attempts'] for r in runs)} lượt gửi; có {sum(r['accepted'] for r in runs)} báo cáo được chấp nhận và {sum(r['system_errors'] for r in runs)} lỗi hệ thống được ghi nhận. Đầu vào không hợp lệ được chủ động tạo theo protocol, không phải quan sát hành vi con người.

Bằng chứng kiểm thử: {tests} test, {failures} thất bại/lỗi; HTTP E2E: {runtime['status']}; tái lập độc lập: {repro['status']}. Các giá trị được đọc từ artifact thực thi lúc tạo tài liệu.

Giới hạn trung tâm: chưa có khảo sát người dùng thật. Trust Score = Not Available. Báo cáo này không khẳng định B tăng lòng tin, giảm sự cố hoặc tái lập đầy đủ tổng quan tài liệu của paper.
''')

add('1. Bối cảnh, bài toán và đóng góp','''
Một nguy cơ được chặn trước khi gây thiệt hại thường không để lại một sự cố dễ nhận biết. Người quan sát có thể nghĩ rằng không cần báo cáo, không biết kênh nào phù hợp hoặc lo bị đánh giá vì thao tác của mình. Nếu thông tin chỉ dừng ở cá nhân, tổ chức khó biết các điều kiện nào đã khiến nguy cơ xuất hiện, biện pháp nào đã ngăn hậu quả và việc cải thiện nào nên áp dụng cho trường hợp tiếp theo.

DT151 giải quyết phần kỹ thuật của vấn đề này: tiếp nhận quan sát mà không bắt người gửi tạo tài khoản; hướng dẫn diễn đạt hoàn cảnh; cung cấp kênh phản hồi dựa trên mã; hỗ trợ người xử lý ghi nhận phân loại, hành động và trạng thái. Từ đầu, ứng dụng tránh coi số báo cáo lớn là dấu hiệu chắc chắn rằng tổ chức kém an toàn hoặc hệ thống hiệu quả. Một hệ thống tốt có thể làm số báo cáo tăng vì rào cản chia sẻ giảm, nhưng điều đó cần dữ liệu thực địa để xác định.

Đóng góp triển khai gồm source có phân lớp, database và migrations, giao diện tiếng Việt, kiểm soát truy cập, bộ dữ liệu synthetic có manifest, runner dùng cùng biểu mẫu ứng dụng, raw results và các tài liệu tái lập. Đóng góp phương pháp là phân biệt rõ phép đo kỹ thuật với giả thuyết hành vi và giữ lại cả lỗi validation có chủ đích. Không có mô hình học máy hay bộ dữ liệu sự cố thật được đưa vào dự án.

Phạm vi MVP là một máy local, một nhóm analyst nhỏ và thí nghiệm tuần tự. Những vấn đề về chính sách không trừng phạt, độc lập của bộ phận tiếp nhận, thẩm quyền và sự tin tưởng trong tổ chức được phân tích nhưng không thể hoàn thành bằng việc tạo giao diện. Người triển khai cần phân biệt tính sẵn sàng demo với tính sẵn sàng vận hành một kênh báo cáo thật.
''')

add('2. Near-miss và cách dùng khái niệm','''
Theo taxonomy được trình bày trong paper, near miss là tình huống có khả năng gây tác động bất lợi đáng kể nhưng hậu quả đó chưa hiện thực hóa. Điều kiện “có khả năng đáng kể” giúp phân biệt với một quan sát ít rủi ro; điều kiện “chưa xảy ra hậu quả” giúp phân biệt với critical incident. Phân loại cần ngữ cảnh: tài nguyên nào bị đe dọa, biện pháp nào đã ngăn hành động và hậu quả nào có thể xảy ra.

Trong DT151, một thư giả mạo không tự động được coi là near miss chỉ vì thuộc nhóm Phishing. Kịch bản synthetic mô tả rõ nguy cơ chiếm quyền và việc dừng thao tác trước khi nhập dữ liệu. Tương tự, một cấu hình chia sẻ sai được xem là near miss trong giả định dữ liệu quan trọng chưa bị truy cập. Nếu không biết dữ liệu đã bị xem hay chưa, analyst cần điều tra và không dùng sự thiếu bằng chứng như khẳng định chắc chắn rằng không có thiệt hại.

Safety science gợi ý quan sát các lớp bảo vệ và điều kiện tiềm ẩn, thay vì chỉ tìm người mắc lỗi cuối cùng. Một phản hồi hữu ích có thể đề xuất bước kiểm quyền trước chia sẻ, thay đổi mẫu hướng dẫn hoặc bổ sung kiểm tra mặc định. Việc ghi “đã xử lý” mà không nêu học được gì không đủ để chứng minh organizational learning.

Các nhóm giao diện của dự án là nhãn vận hành cho việc chuyển báo cáo đến người phù hợp. Chúng không thay thế taxonomy lý thuyết của paper và không bao phủ mọi loại hiện tượng mà một IRS có thể tiếp nhận. Mô tả tự do được giữ lại để analyst đọc từng trường hợp; điểm completeness chỉ kiểm dữ liệu hợp lệ về cấu trúc, không đánh giá đầy đủ giá trị của câu chuyện.

Nguồn khái niệm: Ebert et al. (2025), Table 1 và thảo luận case-based learning. Đây là diễn giải tiếng Việt của DT151.
''')

add('3. Paper gốc: câu hỏi, dữ liệu và phương pháp','''
Paper “Learning from safety science: designing incident reporting systems in cybersecurity” là review article xuất bản năm 2025 trên Journal of Cybersecurity. Bài đặt câu hỏi thiết kế IRS hiệu quả trong cybersecurity và khai thác kinh nghiệm lâu năm của safety science. Không có cơ sở để coi đây là công trình huấn luyện AI hoặc một ứng dụng A/B đã triển khai với 300 người dùng.

Trong phần Methodology, tác giả thực hiện review-of-reviews theo hướng concept-centric. Tìm kiếm được tiến hành ở Web of Science, Scopus, IEEE Xplore và ACM Digital Library; không giới hạn khoảng thời gian tìm, nhưng giới hạn tiếng Anh. Tiêu chí hướng vào công trình bàn về IRS nói chung; các nghiên cứu chỉ phân tích một hệ thống cụ thể hoặc dữ liệu sự cố không nằm trong cùng phạm vi. Snowballing qua Google Scholar bổ sung tài liệu nền tảng.

Corpus được mô tả gồm 33 toàn văn thuộc y tế và 4 thuộc hàng không, trong giai đoạn 1996–2023, cùng hai sách về báo cáo tai nạn. Phân tích chủ đề được thực hiện trên 37 toàn văn số với MaxQDA. Một người tạo mã ban đầu, sau đó nhóm nghiên cứu thảo luận và chỉnh các chủ đề. Hai sách không được tự cộng vào 37 văn bản số khi mô tả đơn vị phân tích.

Đầu ra chính là taxonomy, kênh báo cáo và chủ đề thiết kế, không phải benchmark completeness hay trust. Dự án đã đọc PDF, thực hiện tìm kiếm điều chỉnh trên Europe PMC và trích bằng chứng có mục tiêu trên một phần corpus gốc. Chưa tái lập độc lập toàn bộ tìm kiếm, sàng lọc và mã hóa của tác giả. Phiếu AI thứ hai và lượt sửa sau phản hồi được ghi riêng, không dùng thay kiểm định của người.

Nguồn: phần Methodology của bài, DOI 10.1093/cybsec/tyaf019. Tài liệu được phát hành CC BY 4.0; diễn giải đã được điều chỉnh sang ngữ cảnh dự án, không phải tuyên bố của tác giả về DT151.
''')

add('4. Taxonomy và kết quả định tính của paper','''
Table 1 của paper dựa trên Swiss Cheese Model và thuật ngữ cybersecurity. Bảng sau diễn giải cấu trúc ở mức đủ phục vụ thiết kế; không sao chép ví dụ trong bài.

'''+table(['Nhóm lý thuyết','Cách hiểu khi xem xét báo cáo'],[
['Threat actor','Tác nhân hoặc nhóm có liên quan đến nguồn đe dọa.'],
['Threat source','Ý định, cách thức hoặc điều kiện có thể khởi phát nguy cơ.'],
['Threat event','Phân biệt marginal incident, near miss và critical incident.'],
['Latent factors','Vulnerability và predisposing condition trong hệ thống.'],
['Adverse impact','Hậu quả bất lợi của sự kiện.']])+'''

DT151 dùng bảy nhóm vận hành: Phishing, Suspicious Link, Unauthorized Access Attempt, Misconfiguration, Data Exposure Risk, Suspicious Authentication và Other. Các nhóm giúp tổ chức giao diện và lọc hàng đợi. Một báo cáo Misconfiguration có thể đồng thời thể hiện một vulnerability, một predisposing condition và một near miss; quan hệ giữa hai taxonomy không phải ánh xạ một–một.

TaxonomyCategory có slug ổn định, mô tả, parent và active. Form chỉ cho chọn nhóm đang active; migration nạp nhóm ban đầu. Quan hệ parent cho phép mở rộng cấu trúc sau này nhưng MVP không tự động diễn giải nguyên nhân hoặc chuyển báo cáo sang taxonomy của paper. Tính nhất quán phân loại trong runner chỉ kiểm nhãn kỳ vọng do generator cấp có được lưu đúng; không phải độ chính xác chuyên gia hoặc classifier.

Nhóm Other giữ ngưỡng báo cáo thấp khi người gửi chưa chắc. Analyst có thể đổi nhóm và ưu tiên trong khu xử lý. Để dùng thật, cần pilot với người không chuyên và chuyên gia ngành nhằm phát hiện nhãn khó hiểu, trường hợp giao nhau và sự khác biệt giữa mức nguy cơ tiềm tàng với thiệt hại đã xảy ra.
''')

themes = [
('Case-based learning','Giữ mô tả, phản hồi hành động; chưa đo học hỏi tổ chức.'),('Competence','Hướng dẫn ngắn; đào tạo analyst chưa được nghiên cứu.'),('Confidentiality','Mã tra cứu, quyền đọc, giảm dữ liệu định danh.'),('Ease of use','Không cần tài khoản, giao diện tiếng Việt.'),('Feedback','B có tra cứu phản hồi public.'),('Impunity','Cần chính sách tổ chức; code không bảo đảm.'),('Independence','Chưa triển khai cơ quan tiếp nhận độc lập.'),('Integration','MVP độc lập, chưa nối SIEM/risk management.'),('Management support','Cần nguồn lực và cam kết ngoài phạm vi phần mềm.'),('Shared ownership/accountability','Cho người gửi biết kết quả qua mã B.'),('Speed/adaptivity','Ghi timestamps; tốc độ analyst thật chưa đo.'),('Standardization','Form, taxonomy, workflow và protocol.'),('System-orientation','Khuyến khích đề xuất thay đổi quy trình.'),('Voluntariness','Gửi tự nguyện, không bắt đăng nhập.')]
add('5. Từ chủ đề thiết kế đến tính năng',table(['Chủ đề trong Table 2','Vận dụng / giới hạn DT151'],themes)+'''

Bảo mật và ẩn danh có liên quan nhưng không đồng nhất. Người gửi không cung cấp tên không có nghĩa là nội dung hoặc hạ tầng không thể làm lộ danh tính. Vòng phản hồi bằng mã cho phép duy trì một mức liên hệ mà không thu email, nhưng bearer code có thể bị chia sẻ hoặc thất lạc.

Sự tồn tại của tính năng không phải phép kiểm chứng tác động của chủ đề. Ví dụ, có hướng dẫn chưa chứng minh form dễ dùng hơn; có phản hồi chưa chứng minh nội dung hữu ích. Những kết luận đó cần thiết kế nghiên cứu người dùng và quan sát hoạt động tổ chức.
''')

add('6. Phạm vi tái lập và câu hỏi mở','''
Dự án sử dụng năm nhãn trạng thái: Reproduced, Partially reproduced, Adapted, Not reproduced và Not verifiable. Trong phạm vi hiện tại, phần lớn hạng mục là Adapted vì sản phẩm vận dụng một khuyến nghị vào cấu trúc cụ thể rồi kiểm phần mềm, thay vì lặp lại phương pháp và dữ liệu gốc. Không gán Reproduced chỉ vì một bảng trong bài đã được đọc.

'''+table(['Thành phần','Trạng thái','Lý do'],[
['Tìm kiếm và sàng lọc tài liệu','Not reproduced','Chưa tìm lại trên bốn cơ sở và snowballing.'],
['Thematic analysis','Adapted','Dùng các chủ đề xuất bản để thiết kế tính năng.'],
['Coding artifacts gốc','Not verifiable','Chưa tải và kiểm chứng codebook/corpus.'],
['Taxonomy và feedback','Adapted','Có triển khai vận hành, không cùng phương pháp gốc.'],
['Impunity/independence','Not reproduced','Cần cơ chế tổ chức thực tế.'],
['A/B kỹ thuật','Adapted','Phép đo mới, không có bảng gốc tương ứng.'],
['Trust thực tế','Not reproduced','Chưa thu dữ liệu người tham gia thật.']])+'''

Các hạn chế cần quan tâm gồm chuyển giao safety sang cyber chưa đủ bằng chứng thực nghiệm; thiên lệch lựa chọn và diễn giải tài liệu; thiếu gray literature; corpus y tế chiếm ưu thế; giới hạn ngôn ngữ và review-of-reviews; định nghĩa near miss phụ thuộc ngành; chưa xác lập liên hệ dự báo giữa báo cáo nhỏ và sự cố lớn. Bốn điểm đầu và sự phụ thuộc ngữ cảnh được bàn trong paper; đánh giá tác động của giới hạn tiếng Anh là phân tích phương pháp của dự án.

Ma trận đầy đủ với sáu cột Paper Component, Original Method, Original Result, Our Implementation, Evaluation Method và Reproduction Status nằm trong docs/reproduction_matrix.md. Người đọc có thể kiểm từng khẳng định với paper_analysis.md thay vì suy diễn từ tên dự án rằng đã tái lập toàn bộ công trình.
''')

add('7. Câu hỏi nghiên cứu và tiêu chí thành công','''
RQ1 xem hướng dẫn và taxonomy có cải thiện completeness; H1 dự đoán B cao hơn A. RQ2 xem vòng feedback ảnh hưởng khả năng nhận và thời gian phản hồi; H2 dự đoán B nhận nội dung hữu ích sớm hơn trong điều kiện tương đương. RQ3 xem cơ chế ẩn danh ảnh hưởng trust; H3 dự đoán người thật chấm B cao hơn. RQ4 kiểm ổn định synthetic; H4 về task completion cao hơn vẫn cần phân biệt giữa tác vụ người và phép gửi tự động.

Protocol kỹ thuật được ghi trước khi chạy trong experiments/configs/protocol.json. Mỗi lượt có 300 payload, 240 hợp lệ và 60 bị làm sai theo quy tắc xác định. Tiêu chí đạt là không lỗi hệ thống, nhận mọi payload hợp lệ, từ chối mọi payload không hợp lệ và mọi báo cáo B được nhận có thể tra cứu phản hồi công khai. Không đặt tiêu chí B phải có mean cao hơn để tránh điều chỉnh generator phục vụ kết luận.

A và B dùng cùng dữ liệu và cùng validators. Đây là đối chứng âm hữu ích: nếu completeness khác nhau bất thường, cần tìm sai lệch ở code hoặc runner trước khi diễn giải đó là lợi ích của hướng dẫn. Synthetic không đọc gợi ý như con người, nên không có cơ sở tự tăng xác suất điền đủ của B.

Đối với nghiên cứu người dùng tương lai, cần phân nhóm ngẫu nhiên hoặc crossover cân bằng với tình huống tương đương, lịch analyst ngang nhau, rubric đánh giá hữu ích định trước và quản lý missing/dropout. Cỡ mẫu cần được biện minh sau pilot; dự án không đưa con số tùy ý. Phiếu Likert hiện chỉ là công cụ thu thập sẵn có, chưa là bằng chứng về độ tin cậy thang đo hoặc lòng tin trong tổ chức.
''')

add('8. Yêu cầu chức năng và kiến trúc','''
Người báo cáo có thể mở trang chủ, chọn A hoặc B, nhập sự việc và gửi mà không đăng nhập. B bổ sung hướng dẫn và trả mã bảo mật một lần. Tra cứu dùng POST để xem trạng thái và phản hồi public. Người quản trị đăng nhập, có quyền đọc/ghi tương ứng, lọc báo cáo, đổi phân loại, mức ưu tiên và trạng thái, thêm phản hồi và xem lịch sử.

Luồng xử lý: trình duyệt → middleware CSRF/rate limit → ReportForm → service transaction → SQLite. Lookup đi qua validator mã, rate limit và SHA-256, sau đó chỉ truy vấn report B. Dashboard nằm sau kiểm quyền. Experiment runner dùng Django test client gọi cùng public views, tạo phản hồi qua cùng service và lưu artifact bên ngoài DB demo.

Ứng dụng tách reports và dashboard. Config chứa settings/URL/WSGI/ASGI. Các thư mục experiments, data, docs, scripts, templates và static có vai trò riêng. Không dùng SPA, Redis hoặc tác vụ nền vì chưa có yêu cầu khiến chúng cần thiết. Giao diện render server hoạt động khi JavaScript tắt; JS chỉ hỗ trợ clipboard và chỉ báo trường đã điền.

Quyết định sử dụng Python 3.11 thay 3.12 xuất phát từ interpreter có sẵn trên máy. Django 5.2 đáp ứng nhánh 5.x của yêu cầu. UI dùng CSS local thay CDN Bootstrap để demo không cần Internet và không tạo request analytics/font bên thứ ba. Quyết định này được ghi rõ trong README, không được trình bày như đã dùng Bootstrap.

Kiến trúc ưu tiên khả năng đọc, chạy lại và kiểm chứng. Nó chưa giải quyết high availability, tải đồng thời lớn hoặc triển khai đa máy. SQLite có thể gặp tranh chấp writer; điều đó cần thí nghiệm khác thay vì suy ra từ một runner tuần tự thành công.
''')

add('9. Mô hình dữ liệu và tính toàn vẹn',table(['Model','Trách nhiệm và quan hệ'],[
['NearMissReport','UUID, variant, nội dung, category FK, severity, timestamps, status, completeness, token hash.'],
['TaxonomyCategory','Slug duy nhất, tên/mô tả, parent tùy chọn, active.'],
['ReportFeedback','FK report; acknowledgement/meaningful; public/internal; timestamp.'],
['ReportStatusHistory','FK report; old/new status; changed_at.'],
['ExperimentRun','Seed, variant, config JSON, started/finished, status.'],
['ExperimentResult','FK run; metric name/value và metadata.'],
['UsabilityResponse','Mã nghiên cứu, variant, task completion, 5 mục trust, verified_real.'],
['RateLimitBucket','HMAC key, count, expires_at; tách khỏi report.']])+'''

Migration ban đầu tạo schema và constraints; migration tiếp theo nạp bảy nhóm taxonomy. Foreign key category sử dụng PROTECT để tránh xóa một nhãn còn được báo cáo tham chiếu. Token hash unique, UUID unique; survey có unique participant_code + variant nhằm tránh cùng mã nộp lặp cho cùng phiên bản.

Service tạo report và lịch sử đầu tiên trong transaction. Service xử lý khóa đối tượng theo khả năng backend, kiểm transition, ghi report và history, rồi thêm feedback cùng transaction. Nếu chuyển trạng thái không hợp lệ, toàn bộ thay đổi bị hủy. Django admin chỉ đọc report để không bỏ qua service; taxonomy và xác minh survey có chức năng quản trị riêng.

Không lưu tên/email/IP trong NearMissReport. Participant_code không liên kết token. Lịch sử chưa ghi actor và chưa chống sửa ở cấp DB operator; đây là giới hạn audit đã ghi nhận. Database demo được giữ trống ban đầu để người dùng tự tạo báo cáo; các test và experiments dùng DB tách biệt.
''')

add('10. Workflow và vòng phản hồi','''
Quy trình gồm sáu bước: Submitted → Under Review → Classified → Action Required → Resolved → Closed. Chuyển bước theo thứ tự giúp tránh một báo cáo bị đánh dấu hoàn thành trước khi có xem xét. Có thể giữ nguyên trạng thái để thêm phản hồi hoặc chỉnh phân loại; không có chuyển lùi hoặc nhảy bước trong MVP.

Ví dụ demo bắt đầu bằng một cấu hình thư mục sắp công khai. Người gửi mô tả thao tác đã bị dừng trước khi có truy cập. Analyst chuyển báo cáo sang Under Review, xem bối cảnh, phân loại Misconfiguration và ghi đề nghị kiểm quyền trước khi chia sẻ. Sau bước phân loại, nhóm xác định hành động, xác nhận thực hiện và đóng. Hành động minh họa là dữ liệu demo, không phải kết quả xử lý một tổ chức thật.

B có hai loại phản hồi. Acknowledgement chỉ xác nhận hệ thống đã nhận và không tính vào time-to-feedback. Meaningful do analyst nhập, tối thiểu 20 ký tự, có lựa chọn phạm vi public hoặc internal. Giới hạn ký tự chỉ kiểm cấu trúc; app chưa có công cụ đánh giá ngữ nghĩa để bảo đảm nội dung thực sự hữu ích. Khi vận hành thật cần rubric và trách nhiệm của analyst.

Tra cứu chỉ trả phản hồi public của B. A không có kênh phản hồi nâng cao; ghi chú xử lý vẫn có thể lưu nội bộ. Người có mã B là người có quyền đọc nội dung, nên giữ mã chính là một phần bảo vệ báo cáo. Mất mã không được phục hồi bằng tìm tên hoặc email vì ứng dụng không thu các trường này.

MVP cung cấp phản hồi một chiều từ analyst đến người giữ mã, chưa có hội thoại để người gửi bổ sung sau khi nộp. Một vòng làm rõ hai chiều có thể cải thiện điều tra nhưng cũng tăng phạm vi dữ liệu, kiểm soát lạm dụng và thiết kế giao diện; được để lại cho giai đoạn tiếp theo.
''')

add('11. Bảo vệ danh tính và threat model','''
Tài sản cần bảo vệ gồm nội dung nhạy cảm, phản hồi nội bộ, token, tài khoản analyst và tính đúng của dữ liệu nghiên cứu. Ranh giới chính đi từ trình duyệt đến Django rồi SQLite; người vận hành máy hoặc DB có đặc quyền khác với người sử dụng web. Không có tuyên bố ẩn danh tuyệt đối.

'''+table(['Rủi ro','Kiểm soát MVP','Phần còn lại'],[
['XSS / CSRF / SQLi','Autoescape, CSP, CSRF token, ORM','Chưa pentest bên ngoài.'],
['Đoán mã / spam','256-bit token; hash; rate limit','Không chống bot phân tán.'],
['Rò token','POST; no-store; same-origin referrer; không log body','Người giữ mã có thể chia sẻ mã.'],
['Đọc dashboard trái phép','Staff + view/change permission','Admin login cần bảo vệ thêm khi production.'],
['PII trong free text','Nhắc nhở; regex email/password/token','Không nhận diện mọi PII.'],
['Insider misuse','Phân quyền, history, internal/public','DB operator vẫn có quyền, audit chưa bất biến.'],
['Metadata bên thứ ba','Không analytics/CDN/remote font','Proxy/thiết bị có thể ghi metadata.']])+'''

Rate limit dùng HMAC có secret, purpose, địa chỉ và cửa sổ phút; không lưu địa chỉ thô hoặc nối bucket với report. Bucket hết hạn sau 120 giây và được dọn khi có request giới hạn kế tiếp. Khi server rảnh, không có background job tự dọn. NAT có thể gom người dùng; reverse proxy cần cấu hình riêng, không tin tùy tiện X-Forwarded-For.

Production cần TLS, DEBUG=0, secret riêng, cấu hình hosts, backup/retention, bảo vệ đăng nhập và audit phù hợp. Các thiết lập production có trong settings nhưng chưa triển khai thực tế. Threat model chi tiết và test tương ứng nằm ở docs/threat_model.md.
''')

add('12. Giao diện A/B và khảo sát','''
Giao diện dùng navy, trắng và cyan; trang chủ giải thích near-miss bằng tình huống ngắn, ưu tiên hành động gửi và tra cứu. Các form có label, thông báo lỗi và đường dẫn điều hướng. CSS chuyển cột thành một cột trên màn hình nhỏ. Đây là thiết kế dự kiến hỗ trợ responsive; kiểm HTTP không thay cho việc quan sát layout trên nhiều thiết bị.

A gồm năm trường bắt buộc: title, description, category, occurred_at và severity. B giữ cùng năm trường và validation, thêm mô tả taxonomy, gợi ý cách kể sự việc, giải thích ẩn danh, kiểm tra sơ bộ trường điền, mã tra cứu và phản hồi. Chỉ báo phía trình duyệt được ghi là kiểm tra sơ bộ; server quyết định dữ liệu hợp lệ và không tin giá trị điểm gửi từ client.

Khảo sát có năm câu Likert 1–5: tin danh tính được bảo vệ; cảm thấy an toàn khi báo cáo; tin báo cáo được xử lý; hiểu cách dùng dữ liệu; sẵn sàng dùng tiếp. Có câu task completion và đồng ý tham gia. Mã P-XXXXXXXX do nghiên cứu cấp, khác hoàn toàn mã tra cứu. Không dùng tên/email làm mã.

Survey mới mặc định verified_real=False. Chỉ nhân sự có quyền và có bằng chứng phiên tham gia mới xác nhận trong admin. Dashboard chỉ tính câu trả lời đã xác minh, tính trung bình trong mỗi người trước khi tổng hợp theo variant. Hiện không có phiên tham gia thật. Unit test tạo survey giả để kiểm tính toán trong DB test rồi rollback; không đưa dữ liệu đó vào báo cáo nghiên cứu.

Sẵn có phiếu hỏi không chứng minh độ tin cậy hoặc giá trị đo của thang. Pilot cần kiểm mức hiểu từng câu, ảnh hưởng mong muốn xã hội, cảm giác bị giám sát và khác biệt thứ tự A/B. Form time và human task completion hiện chưa được tự động đo trong phiên thật.
''')

add('13. Synthetic data và manifest','''
Generator v1.0.0 dùng random.Random(seed). Ba seed 42, 123 và 2026 mỗi seed có 300 dòng, gồm Phishing 80, Unauthorized Access 50, Misconfiguration 60, Suspicious Link 50 và Other 60. Hai nhóm giao diện bổ sung không có kịch bản trong bộ mặc định. Tất cả thời điểm giả lập nằm trong năm 2025 và có timezone UTC.

Mỗi dòng có event_id, event_type, title, description, occurred_at, severity, expected_category, expected_required_fields, is_near_miss, source_type, generator_version và seed. Mô tả có nhãn SYNTHETIC và mã tình huống; không chứa tài khoản hoặc dữ liệu người thật. Nhãn near miss là giả định của kịch bản, chưa được chuyên gia độc lập phân loại.

Manifest ghi schema, generator version, timestamp tạo, SHA-256 bytes CSV, số dòng, trùng ID, trùng toàn dòng, ô thiếu và phân bố category. Trình đọc CSV từ chối schema sai, id trùng, category không hợp lệ, thời điểm không phù hợp và giá trị ngoài miền. Unit tests kiểm lỗi CSV và kiểm checksum sau sinh.

'''+table(['Seed','Dòng','Trùng ID','Thiếu ô'],[[f['seed'],f['quality']['rows'],f['quality']['duplicate_ids'],f['quality']['missing_cells']] for f in manifest['files']])+'''

Các câu chuyện dùng ít mẫu ngôn ngữ nên không độc lập về ý nghĩa. ID duy nhất và checksum tái lập chỉ chứng minh tính toàn vẹn bytes, không chứng minh tính đại diện của dữ liệu. Không dùng VCDB hoặc VERIS; không cần Internet khi sinh lại. Toàn bộ checksum dài và schema chi tiết có trong data/manifests/dataset_manifest.json và data/data_dictionary.md.
''')

add('14. Thiết kế và thực thi thí nghiệm','''
Mỗi seed được dùng cho cả A và B. Runner hoán đổi thứ tự biến thể theo seed, chạy cùng máy và cùng schema. Database thí nghiệm là file mới trong experiments/scratch, tách khỏi db.sqlite3 của demo. Các lượt chính thức lưu tất cả raw CSV/JSON, không bỏ lượt chậm hoặc lỗi. Khi chạy lại cùng thư mục, artifact cũ được archive.

Từ dataset đầy đủ, cứ mười payload thì một payload bị xóa mô tả và một payload bị thay ngày bằng chuỗi sai. Cả A/B nhận cùng quy tắc và cùng thứ tự kịch bản trong seed. Đây là phép thử có chủ đích của validation, không mô phỏng xác suất người dùng đọc hướng dẫn. 240 đầu vào còn lại phải qua validation.

Mỗi tình huống dùng Django test client với CSRF bật, lấy cookie từ form trước POST. Middleware, render template, ORM và service thật đều tham gia. Địa chỉ benchmark tách cho từng sự kiện để rate limiter không biến thử nghiệm xác thực đầu vào thành một bài kiểm throttling; rate limiter được kiểm riêng bằng negative tests. Test client chạy trong tiến trình, không mô phỏng độ trễ mạng hay JavaScript trình duyệt.

Sau khi nhận, script thực hiện phản hồi theo cùng lịch ngay lập tức ở cả hai biến thể: B public, A internal. B tiếp tục tra cứu và kiểm nội dung phản hồi xuất hiện. Mã chỉ dùng trong bộ nhớ rồi bỏ, không export. Raw record giữ event_id, seed, variant, validity từng trường, accepted/rejected, error_type, latency, status, feedback timestamps và nhãn synthetic/scripted.

Runtime dùng perf_counter; CPU dùng process_time; peak allocations dùng tracemalloc. Việc bật tracemalloc tạo overhead như nhau theo thiết kế, nhưng kết quả không tương đương performance production. Mỗi raw JSON có environment, checksum dữ liệu và protocol để người khác kiểm nguồn gốc phép đo.
''')

add('15. Định nghĩa metric và xử lý dữ liệu thiếu','''
Completeness đầu vào = tổng trọng số các trường hợp lệ chia tổng trọng số năm trường yêu cầu. Mỗi trọng số bằng 1. “Hợp lệ” là qua đúng field validator của ReportForm, bao gồm độ dài, enum, nhóm active, định dạng/ngưỡng ngày và kiểm mẫu nhạy cảm; không chỉ là khác rỗng. Runner lưu validity từng trường. Một payload sai một trường có điểm 0.8 và bị từ chối lưu.

Completeness đã nhận là điểm của report sau validation đầy đủ, do đó bằng 1.0 cho cả A/B. Đây là ceiling effect của form bắt buộc, không phải thước đo nội dung kể chuyện hoặc hiệu quả hướng dẫn. Để kiểm H1 ở người thật nên chấm nội dung/rubric bổ sung và quan sát bản nháp/lỗi sửa, với sự đồng ý phù hợp.

Time-to-feedback = timestamp phản hồi meaningful public đầu tiên trừ timestamp tạo report B. Acknowledgement và internal bị loại. B chưa có phản hồi là missing/censored tại thời điểm đo; A không có kênh public nên là Not applicable. Xuất mean, median, SD, P90, P95 và max cho giá trị quan sát; coverage dùng số B có phản hồi chia tổng B đã nhận, đồng thời ghi số censored.

Error rate hệ thống = số attempt có lỗi bất ngờ chia tổng attempt. Validation rejection rate được xuất riêng. Throughput là tổng attempt/runtime và bao gồm cả GET form, validation, write, review, lookup ở B; không phải benchmark một endpoint đồng nhất. Classification consistency là nhãn lưu khớp expected_category; không gọi là Accuracy của AI.

Trust score chỉ từ người thật đã xác minh; không có dữ liệu thì N/A, không thay bằng 0 hoặc các câu trả lời synthetic. Human task completion và form time hiện N/A. Các hàm describe lọc None và không biến missing feedback thành tốc độ phản hồi tức thì.
''')

add('16. Kết quả sáu lượt chính thức',table(['Seed','Variant','Lượt','Nhận','Từ chối','Lỗi HT','C đầu vào'],[[r['seed'],r['variant'],r['attempts'],r['accepted'],r['validation_rejected'],r['system_errors'],fmt(r['input_completeness_mean'])] for r in runs])+f'''

Nguồn: experiments/processed_results/summary.json và raw_results/seed*_*.json. Tổng {sum(r['attempts'] for r in runs)} lượt gửi được giữ trong bảng; không chọn một seed thuận lợi để thay thế toàn bộ. Mỗi lượt nhận 240/300 và từ chối 60/300 theo protocol; accepted completeness bằng 1.0. Với 80% payload điểm 1 và 20% điểm 0.8, mean completeness đầu vào 0.96 là hệ quả kiểm chứng được của quy tắc đã định trước.

Mean bằng nhau giữa A/B không kiểm bác H1. Script không có khả năng nhận thức hướng dẫn nên không tạo được bằng chứng hành vi. Kết quả cho thấy hai biến thể thực thi quy tắc dữ liệu ngang nhau và không làm sai kết quả vì khác giao diện. Lợi ích feedback của B được kiểm ở khả năng chuyển giao nội dung, không được diễn giải là thay đổi trust.

Lỗi hệ thống được đếm riêng với đầu vào không hợp lệ. Việc báo cáo 360 lần từ chối trên 1.800 attempt như “hệ thống lỗi 20%” sẽ làm sai kết luận. Ngược lại, 0 lỗi hệ thống trong kiểm thử tuần tự này không bảo đảm không còn lỗi trong tải đồng thời, backend khác hoặc dữ liệu ngoài phân bố đã sinh.

Các metric mới của dự án không được gán thành kết quả gốc của paper. Đây là báo cáo quan sát thực thi phần mềm; nguồn gốc, sự phụ thuộc dữ liệu và giới hạn suy luận đi cùng mọi biểu đồ ở các trang sau.
''')

add('17. Completeness và thời gian phản hồi','''
![Completeness đầu vào A/B](../experiments/figures/completeness_ab.png)

![Phân bố thời gian feedback B](../experiments/figures/feedback_distribution.png)

Hai cột completeness bằng nhau vì payload ghép cặp và cùng validator. Phân bố feedback chỉ chứa B với phản hồi public do script tạo ngay; không có chuỗi A bằng 0. Các đuôi thời gian phản ánh chi phí phần mềm, filesystem và điều kiện chạy, không phải sự chậm trễ của chuyên gia.
''')

add('18. Phân bố nhóm và trạng thái','''
![Phân bố nhóm quan sát](../experiments/figures/category_distribution.png)

![Trạng thái cuối của attempt](../experiments/figures/status_distribution.png)

Biểu đồ nhóm đếm một lần cho mỗi cặp A/B để tránh nhân đôi số tình huống. Trạng thái not_submitted là nhãn raw experiment cho payload bị từ chối, không phải một trạng thái của NearMissReport. Các report được nhận dừng ở Under Review theo kịch bản kỹ thuật; khả năng đi đủ sáu bước được kiểm riêng trong unit test.
''')

add('19. Độ ổn định và phân tích lỗi','''
![Độ ổn định giữa các seed](../experiments/figures/stability_across_seeds.png)

![Từ chối validation và lỗi hệ thống](../experiments/figures/error_rate.png)

A/B trùng đường không phải lỗi xuất biểu đồ: quy tắc đầu vào và kiểm tra giống nhau. Sáu lượt chính thức không có system error. Trong phát triển, test lookup sai mã từng gây AttributeError do dùng unbound form; lỗi đã được sửa và được kiểm lại. Lịch sử này có trong PROGRESS.md, không bị lẫn với lỗi của sáu lượt chính thức.
''')

feedback_table = table(['Seed','B median (s)','B P90 (s)','B P95 (s)','B max (s)','Coverage'],[[r['seed'],fmt(r['feedback_seconds']['median'],4),fmt(r['feedback_seconds']['p90'],4),fmt(r['feedback_seconds']['p95'],4),fmt(r['feedback_seconds']['max'],4),fmt(r['response_coverage'])] for r in runs if r['variant']=='B'])
cost_table = table(['Seed','Var','Wall (s)','CPU (s)','Peak Python MiB','Attempts/s'],[[r['seed'],r['variant'],fmt(r['runtime_seconds'],2),fmt(r['cpu_seconds'],2),fmt(r['python_peak_allocated_bytes']/1024**2,2),fmt(r['throughput_attempts_per_second'],2)] for r in runs])
add('20. Thống kê ghép cặp và chi phí tính toán',feedback_table+'\n\n'+cost_table+'\n\n'+table(['Metric','Mean Δ B−A','95% CI mô tả','Cohen dz','Sign-flip p'],[[k,fmt(v['difference_B_minus_A']),f"[{fmt(v['paired_t_95_ci_descriptive'][0])}, {fmt(v['paired_t_95_ci_descriptive'][1])}]",fmt(v['cohen_dz']),fmt(v['exact_sign_flip_p'])] for k,v in statistics['metrics'].items()])+'''

Đơn vị phân tích là ba cặp seed, không phải 300 người độc lập. CI dùng phân bố t có nhãn mô tả, Cohen dz chỉ xác định khi SD chênh khác 0; sign-flip exact chỉ có tám phép gán dấu. CI [0,0] ở metric không biến thiên là suy biến của dữ liệu kỹ thuật, không bảo đảm hiệu quả ở người bằng 0.

B thực hiện thêm acknowledgement và lookup nên runtime pipeline có nhiều công việc hơn A. Không dùng chênh runtime này để đánh giá cảm nhận nhanh/chậm của người điền form. Peak tracemalloc là Python allocation được theo dõi, không đo toàn RSS. Chi phí tính toán thay đổi khi chạy lại; kiểm tái lập chỉ yêu cầu cùng kết quả chức năng và cùng payload, không yêu cầu timestamp hoặc latency trùng từng byte.
''')

add('21. Kiểm thử và kiểm chứng tái lập',f'''
Bộ pytest đã thực thi {tests} test; thất bại/lỗi: {failures}. Bằng chứng là docs/test-results.xml. Django migrations đã áp dụng thành công; check không báo lỗi trong môi trường local. Các kiểm thử dùng database riêng, không tạo dữ liệu người thật trong DB demo.

Các nhóm kiểm tra bao gồm gửi đúng, thiếu/trống/quá dài, taxonomy inactive hoặc sai ID, ngày sai/tương lai, token hash và uniqueness, lookup sai, public/internal visibility, workflow đúng thứ tự và rollback, staff/view/change permission, CSRF, XSS escaping, SQLi token, rate limit qua nhiều client, các trang chính, CSV sai, dữ liệu trùng, manifest checksum, completeness thật sự kiểm validity, missing feedback và survey chưa xác minh.

Live HTTP E2E có trạng thái {runtime['status']} với {len(runtime['checks'])} response ghi nhận. Script khởi động runserver loopback, kiểm trang chủ/static, gửi B, tra cứu, đăng nhập admin bằng cookie/CSRF, thêm phản hồi qua dashboard và tra cứu lại. Tài khoản chỉ có trong DB verification, mật khẩu ngẫu nhiên không được in. Server tạm được dừng sau kiểm tra. Điều này không thay thế browser visual QA.

Tái lập độc lập: {repro['status']}. {'Đã đối chiếu '+str(repro.get('rows_compared'))+' dòng qua sáu seed/variant trên database mới.' if repro['status']=='passed' else 'Chưa có bằng chứng hoàn tất; cần chạy verify_reproduction.py.'} Các trường ổn định gồm event_id, completeness, field validity, accepted/rejected, lookup result, category và status. Các trường thời gian được loại có chủ đích. Chi tiết nằm trong docs/reproducibility-verification.json.

Checksum xác minh các CSV synthetic và artifact kết quả; không chứng minh tính đúng ngữ nghĩa hoặc tính đại diện nghiên cứu. Gói dependencies được khóa theo môi trường đã cài. Đã bổ sung Edge browser QA và thử tải local 1/5/10 worker, có screenshot và số đo trước/sau sửa trong phần kiểm tra mở rộng. Chưa chạy trên Linux, điện thoại vật lý hoặc máy chủ production.
''')

add('22. Hạn chế, hướng phát triển và kết luận','''
Giới hạn lớn nhất là thiếu dữ liệu người thật. H1–H4 liên quan trust/usability và tính hữu ích của phản hồi chưa được xác minh. Synthetic giúp phát hiện lỗi luồng, validation và xử lý missing, nhưng không phản ánh do dự, sợ bị đánh giá, cách hiểu near-miss hoặc độ tin cậy của một tổ chức. Các mẫu mô tả ít đa dạng; severity và nhãn expected được generator cấp.

Hạn chế sản phẩm gồm SQLite local, chưa có hội thoại bổ sung hai chiều, audit chưa ghi actor và chưa chống sửa, rate limit cửa sổ cố định, chưa chống spam phân tán, không file upload và chưa có chính sách retention tự động. Đã kiểm Edge desktop/mobile viewport và xem screenshot; chưa bảo đảm layout trên mọi trình duyệt hoặc điện thoại vật lý. Không có tuyên bố production-ready.

Bước tiếp theo nên là pilot người thật trước khi thêm kiến trúc nặng hơn: chuẩn hóa rubric nội dung; xây tình huống tương đương; cân bằng thứ tự; xác minh thang đo trust; ghi thất bại và dropout. Song song, cần quan sát analyst có thực sự rút ra cải thiện hệ thống hay chỉ thay đổi trạng thái. Nếu triển khai, phải xây chính sách không trừng phạt, độc lập phù hợp, audit, retention và quyền truy cập.

Kết luận được dữ liệu hỗ trợ: MVP có luồng báo cáo và phản hồi hoạt động, các kiểm soát đã được kiểm trong phạm vi local, pipeline chạy đủ ba seed cho mỗi biến thể và tạo artifact có thể kiểm tra. Dự án minh bạch về mặt nào là nội dung paper, mặt nào là thiết kế mới và mặt nào chưa có bằng chứng. Việc không tuyên bố B vượt trội khi chưa có nghiên cứu người dùng là một phần tính đúng của kết quả.

Kịch bản demo sáu phút và dàn ý mười hai slide nằm trong docs/demo_script.md và docs/presentation_outline.md. README có lệnh chạy lại, vị trí các artifact và cách tạo tài khoản quản trị riêng.
''')

add('23. Tài liệu tham khảo và hướng dẫn kiểm tra',f'''
1. Ebert, N., Schaltegger, T., Ambuehl, B., Geppert, T., Trammell, A., Knieps, M., & Zimmermann, V. (2025). Learning from safety science: designing incident reporting systems in cybersecurity. Journal of Cybersecurity, 11(1), tyaf019. {paper}. Đã đọc bản HTML xuất bản ngày 2026-10-11. Paper CC BY 4.0; nội dung diễn giải tiếng Việt được DT151 soạn lại và không ngụ ý được tác giả gốc xác nhận.

2. DT151_Master_Prompt_Codex.docx. Tài liệu yêu cầu do người dùng cung cấp. Đây là nguồn đặc tả, không phải nguồn bằng chứng khoa học.

3. DT151 synthetic generator v1.0.0, experiments/generate_events.py; data/manifests/dataset_manifest.json. Dữ liệu tự soạn, license CC0-1.0, không nhập dữ liệu VCDB/VERIS.

4. Kết quả thực thi DT151: experiments/raw_results, processed_results, figures và results_manifest.json. Thống kê được tính từ các artifact này bằng script đi kèm.

5. Bằng chứng kiểm thử: docs/test-results.xml; runtime-verification.json; reproducibility-verification.json; environment.json. Các tệp ghi trạng thái thực thi, không được trình bày như nguồn xuất bản ngoài.

Để kiểm báo cáo, bắt đầu từ bảng sáu lượt và mở raw JSON cùng seed/variant. So checksum dataset trong config với manifest, đọc field_validity của một payload bị từ chối và kiểm timestamp meaningful của B. Chạy scripts/verify_environment.py để kiểm bytes, rồi chạy đủ pipeline trên thư mục reproduction và đối chiếu fields ổn định. Không kỳ vọng latency và timestamp khớp hoàn toàn giữa máy hoặc lần chạy.

Báo cáo Word được dựng từ nội dung Markdown và các PNG bằng python-docx. Tài liệu đặt ngắt trang theo từng phần để hướng tới quy mô 20–30 trang; số trang hiển thị thực tế còn phụ thuộc Word/font và chưa được xác nhận bằng render PDF. Không gán số trang dự kiến thành số trang đã quan sát. Không có trích dẫn ngoài nào được thêm chỉ để làm dài danh mục.
''')

qa_path = DOCS/'qa/quality-gate.json'
if qa_path.exists():
    qa = json.loads(qa_path.read_text(encoding='utf-8'))
    add('24. Kiểm tra kỹ thuật mở rộng trên trình duyệt và tải đồng thời', f'''Bộ kiểm tra mới gồm {qa['pytest_tests']} pytest, {qa['browser_checks']} kiểm tra Edge và {qa['load_attempts_per_run']} lượt tải HTTP trong mỗi đợt. Trạng thái quality gate: {qa['status']}.

Hai lỗi thật đã được phát hiện sau bản MVP ban đầu: Edge gửi Origin:null khi policy no-referrer áp dụng trên HTTP local, và SQLite bị khóa khi writer đồng thời. Đã đổi referrer sang same-origin, vẫn chặn origin ngoài/null; đồng thời dùng transaction_mode=IMMEDIATE để tránh nâng khóa giữa transaction. Không tắt CSRF và không retry để giấu lỗi.

Lượt tải ban đầu có {qa['load_before_errors']} lỗi; lượt chẩn đoán có {qa['load_diagnostic_errors']} lỗi; sau sửa có {qa['load_after_errors']} lỗi, mỗi đợt {qa['load_attempts_per_run']} lượt. Tất cả raw kết quả được giữ lại trong experiments/load_results. Số bản ghi được đối chiếu với số báo cáo nhận; không bỏ các lượt thất bại.

![Tải HTTP trước và sau sửa](qa/load_errors.png)

![Thời gian task theo worker sau sửa](qa/load_latency.png)

Thử trên 3 seed, A/B, 1/5/10 worker bằng threaded runserver local, mọi input hợp lệ. Capacity mode chỉ nâng threshold trong QA settings, giữ công việc DB của limiter; giới hạn thật được kiểm riêng. A gồm GET+submit, B thêm lookup. Không diễn giải latency thành thời gian người điền form hoặc benchmark production.

Edge đã kiểm gửi A/B, copy mã, admin login, feedback, survey chưa xác minh, sáu ảnh thí nghiệm và viewport mobile không tràn ngang. Screenshot ở docs/qa. Chưa kiểm điện thoại vật lý hoặc các browser khác. Survey do script tạo chỉ phục vụ QA, Trust Score vẫn Not Available.

Báo cáo chi tiết: docs/qa_results.md. Lệnh tái chạy toàn bộ: python scripts/run_quality_gate.py, sau khi cài requirements-qa.txt và Microsoft Edge.''')
assert 24 <= len(sections) <= 25
for filename, title in [('paper_simulation_results.md', 'Mô phỏng đối chiếu paper'), ('literature_reproduction_results.md', 'Tái lập tổng quan tài liệu: kết quả và giới hạn'), ('literature_screening_results.md', 'Sàng lọc và mã hóa tài liệu thật'), ('original_corpus_results.md', 'Đối chiếu bằng chứng trên corpus gốc — 2026-10-18')]:
    appendix = DOCS / filename
    if appendix.exists():
        sections.append((title, appendix.read_text(encoding='utf-8')))

if '--submission' in sys.argv:
    sections = sections[:24]
sections.insert(1, ('Phạm vi nộp môn học và kết quả cập nhật — 19/10/2026', (DOCS/'submission_scope_20261019.md').read_text(encoding='utf-8')))
sections.append(('Đối chiếu tái lập có chọn lọc — 24/10/2026', (DOCS/'selective_reproduction.md').read_text(encoding='utf-8')))
if '--submission' in sys.argv:
    sections.append(('Bằng chứng lần chạy tái lập có chọn lọc', (DOCS/'paper_simulation_results.md').read_text(encoding='utf-8')))
markdown = '\n\n<!-- pagebreak -->\n\n'.join('# '+title+'\n\n'+body for title,body in sections)
(DOCS/('report_submission.md' if '--submission' in sys.argv else 'report.md')).write_text(markdown+'\n',encoding='utf-8')

def clean(text):
    return re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'\1 (\2)',text).replace('**','').replace('`','')

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(.65)
section.bottom_margin = Inches(.65)
section.left_margin = Inches(.7)
section.right_margin = Inches(.7)
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(6 if '--submission' in sys.argv else 8)
style.paragraph_format.line_spacing = 1.0 if '--submission' in sys.argv else 1.08
for name in ['Title','Heading 1','Heading 2']:
    doc.styles[name].font.color.rgb = RGBColor.from_string('102B46')
header = section.header.paragraphs[0]
header.text = 'DT151  /  NEAR-MISS LAB                                      BÁO CÁO NGHIÊN CỨU'
header.style = 'Caption'
footer = section.footer.paragraphs[0]
footer.text = 'Synthetic technical evaluation  •  Trust: Not Available                 '
field = OxmlElement('w:fldSimple')
field.set(qn('w:instr'),'PAGE')
footer._p.append(field)
footer.style = 'Caption'

for index,(title,body) in enumerate(sections):
    if index:
        doc.add_page_break()
    doc.add_heading(title,0 if index==0 else 1)
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('|'):
            cells = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                row = [clean(c.strip()) for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[-: ]+',c) for c in row):
                    cells.append(row)
                i += 1
            tab = doc.add_table(rows=1,cols=len(cells[0]))
            tab.style = 'Light Shading Accent 1'
            for j,value in enumerate(cells[0]):
                tab.rows[0].cells[j].text = value
            for values in cells[1:]:
                for cell,value in zip(tab.add_row().cells,values):
                    cell.text = value
            for row in tab.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        for run in paragraph.runs:
                            run.font.size = Pt(9)
            doc.add_paragraph()
            continue
        match = re.fullmatch(r'!\[(.*?)\]\((.*?)\)',line)
        if match:
            doc.add_picture(str((DOCS/match.group(2)).resolve()),width=Inches(5.75))
            doc.add_paragraph(match.group(1),style='Caption')
        else:
            doc.add_paragraph(clean(line))
        i += 1
doc.core_properties.title = 'DT151 — Hệ thống báo cáo near-miss an ninh mạng'
doc.core_properties.subject = 'Triển khai, thực nghiệm synthetic và giới hạn tái lập'
doc.core_properties.author = 'DT151'
doc.save(DOCS/('report_submission.docx' if '--submission' in sys.argv else 'report.docx'))
(DOCS/('report_submission-build.json' if '--submission' in sys.argv else 'report-build.json')).write_text(json.dumps({'sections':len(sections),'explicit_page_breaks':len(sections)-1,'embedded_figures':len(doc.inline_shapes),'word_count_markdown':len(markdown.split()),'actual_rendered_page_count':None,'reason':'DOCX pagination requires Word or PDF rendering; target 20–30 pages, not verified page count.','tests':tests,'failures':failures,'runtime':runtime['status'],'reproduction':repro['status'],'generated_at':stamp},ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Built report.md and report.docx: {len(sections)} sections, measured figures and results.')

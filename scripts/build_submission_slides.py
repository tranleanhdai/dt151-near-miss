"""Build a concise editable deck. Optional tool: python-pptx==1.0.2."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/'experiments/scratch/presentation_tools'))
from pptx import Presentation
from pptx.util import Inches, Pt

slides = [
('DT151 — Báo cáo near-miss', ['Nguyên mẫu anonymous reporting, taxonomy và feedback loop', 'Tái lập có chọn lọc Ebert et al. (2025), DOI 10.1093/cybsec/tyaf019', 'Đánh giá kỹ thuật; chưa có người tham gia thật']),
('Bài toán và câu hỏi', ['Làm sao gửi quan sát mà không cần tài khoản, rồi nhận được phản hồi?', 'RQ: completeness, khả năng nhận phản hồi và độ ổn định kỹ thuật', 'Giả thuyết về lòng tin và usability chưa được kiểm định']),
('Tái lập phần nào?', ['Paper là tổng quan tài liệu, không phải benchmark ML', 'Vận dụng taxonomy, confidentiality, ease of use và feedback', 'Bảng gốc: 37 tài liệu, 14 chủ đề, 209 liên kết; không coi việc chép bảng là xác minh độc lập']),
('Nguyên mẫu và quyền riêng tư', ['Django → validation/service → SQLite; workflow sáu trạng thái', 'Không yêu cầu tên/email; lookup qua mã bí mật, DB lưu hash', 'CSRF, giới hạn truy cập, phân quyền; không hứa ẩn danh tuyệt đối hoặc impunity bằng code']),
('Baseline và đóng góp riêng', ['A: tiếp nhận và xác nhận; B: hướng dẫn, mã tra cứu và phản hồi', 'Chung trường và validator, không cố ý làm baseline kém an toàn', 'Đóng góp: feedback không cần account, lịch sử xử lý và phân tách nội bộ/công khai']),
('Dữ liệu và thiết kế thực nghiệm', ['Synthetic tự soạn, CC0-1.0; schema, hash và manifest', 'Ba seed 42/123/2026 × hai biến thể × 300 attempts', 'Không huấn luyện ML; không coi bản lặp là người dùng độc lập']),
('Kết quả chính', ['1.800 attempts: 1.440 nhận, 360 từ chối validation có chủ đích', '0 lỗi hệ thống trong bộ thử chính', 'Completeness đầu vào A/B: 0,96; sau validation: 1,0 — có ceiling effect']),
('Phân tích thành phần feedback', ['B chỉ acknowledgement: 0/36 phản hồi có ý nghĩa', 'B chỉ ghi chú nội bộ: 0/27; B có public feedback: 27/27', '180 lượt A/B kiểm tra điều kiện đều đạt; đây là kết quả chức năng theo kịch bản, không phải tác động lên trust']),
('Lỗi, ổn định và chi phí', ['Đã phát hiện/sửa CSRF trên browser và SQLite lock khi ghi đồng thời', 'Load sau sửa: 0/540 lỗi; 64 pytest và 15 browser checks đạt ở lượt chốt', 'Có wall time, CPU, peak Python allocation; CI theo 3 seed chỉ mô tả kỹ thuật, chưa có chi phí cloud']),
('Đối chiếu tài liệu và AI', ['13 toàn văn; 95 liên kết trên 11 tài liệu: 60 trùng, 35 bổ sung cần thẩm định', 'AI_01 v2: 24 supported, 158 uncertain; 9 nhãn rút sau phản hồi', 'Bản sửa không phải lượt mù mới; không tính uncertain thành nhãn âm hoặc công bố accuracy']),
('Giới hạn đánh giá', ['Người tham gia thật: 0; Trust Score: Not Available', 'Kiểm thử tác vụ trên Edge không thay thế usability study', 'Chưa tách hiệu ứng hướng dẫn khỏi lookup; chưa chứng minh B tốt hơn hoặc giảm sự cố']),
('Demo và kết luận', ['Demo: gửi B → lưu mã → lookup → analyst phản hồi → lookup lại', 'Đạt nguyên mẫu và thực nghiệm kỹ thuật có thể chạy lại; đóng góp feedback và kiểm soát dữ liệu thiếu', 'Bước tiếp: pilot người thật, chấm nội dung và trust; trình bày trung thực giới hạn còn mở']),
]
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
for i, (title, bullets) in enumerate(slides, 1):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    slide.shapes.title.text_frame.paragraphs[0].font.size = Pt(32)
    frame = slide.placeholders[1].text_frame
    frame.clear()
    for n, bullet in enumerate(bullets):
        p = frame.paragraphs[0] if n == 0 else frame.add_paragraph()
        p.text = bullet; p.font.size = Pt(24); p.space_after = Pt(22)
    box = slide.shapes.add_textbox(Inches(.5), Inches(7), Inches(12), Inches(.3))
    box.text_frame.text = f'DT151 · 19/10/2026 · {i}/12 · Synthetic technical evaluation'
    box.text_frame.paragraphs[0].font.size = Pt(11)
prs.save(ROOT/'docs/presentation_submission.pptx')
print('Built 12 editable slides')

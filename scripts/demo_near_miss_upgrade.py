"""Offline presentation demo. Runs the actual baseline and upgraded decision rule."""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.near_miss_upgrade.decision import assess
from experiments.paper_alignment.scenarios import classify

RUN = ROOT / 'experiments/near_miss_upgrade_results/upgrade_20261129_v1'
LABELS = {
    'near_miss': 'SUYT GAY HAU QUA (near_miss)',
    'critical_incident': 'SU CO CO TAC DONG DANG KE (critical_incident)',
    'marginal_incident': 'SU KIEN KHONG CO TAC DONG DANG KE (marginal_incident)',
    'insufficient_information': 'CHUA DU THONG TIN (insufficient_information)',
    'vulnerability': 'DIEM YEU (vulnerability)',
}
STATUS = {'supported': 'Có căn cứ theo khai báo', 'unverified': 'Chưa xác minh',
          'conflicting': 'Nguồn đang mâu thuẫn'}


def scenes():
    base = {
        'facts': {'observation_focus': 'event', 'significant_impact_occurred': False,
                  'significant_impact_possible': True},
        'evidence': {
            'observation_focus': {'status': 'supported', 'basis': 'Diễn tập: một lần gửi bảng lương giả lập tới người không được phép.'},
            'significant_impact_occurred': {'status': 'unverified', 'basis': 'Người gửi nói đã hủy nhưng chưa kiểm tra log cổng gửi.'},
            'significant_impact_possible': {'status': 'supported', 'basis': 'Theo tiêu chí diễn tập, tiết lộ bảng lương nhạy cảm là tác động đáng kể.'},
        },
    }
    result = []

    def add(title, description, case, takeaway):
        result.append({'number': len(result) + 1, 'title': title, 'description': description,
                       'input': deepcopy(case), 'takeaway': takeaway})

    add('Lời khai chưa được xác minh',
        'Người gửi nghĩ đã hủy bảng lương trước khi gửi ra ngoài. Giá trị nhập là chưa có tác động, nhưng chưa có xác minh.',
        base, 'Khác biệt nằm ở căn cứ của giá trị False, không ở việc đổi định nghĩa near-miss.')
    conflict = deepcopy(base)
    conflict['evidence']['significant_impact_occurred'] = {
        'status': 'conflicting', 'basis': 'Diễn tập: ứng dụng báo hủy; cổng ra có dòng truyền chưa đối chiếu được với tài liệu.'}
    add('Hai nguồn chưa thống nhất',
        'Người phân tích đánh dấu nguồn mâu thuẫn; các giá trị True/False vẫn như bước 1.',
        conflict, 'Chương trình đọc dấu mâu thuẫn do người nhập; không tự đọc log để phát hiện mâu thuẫn.')
    supported = deepcopy(base)
    supported['evidence']['significant_impact_occurred'] = {
        'status': 'supported', 'basis': 'Giả định diễn tập: kiểm tra toàn bộ hàng đợi và cổng gửi xác nhận hủy trước khi truyền; không có bản sao ra ngoài.'}
    add('Bổ sung căn cứ: đã chặn trước khi gửi',
        'Sau kiểm tra trong tình huống giả định, xác nhận chưa có tiết lộ. Khả năng gây hậu quả đáng kể vẫn có.',
        supported, 'Bản mới vẫn đưa ra kết luận khi đủ căn cứ; không phải luôn trả chưa đủ thông tin.')
    harm = deepcopy(supported)
    harm['facts']['significant_impact_occurred'] = True
    harm['facts']['significant_impact_possible'] = None
    harm['evidence']['significant_impact_occurred']['basis'] = 'Nhánh giả định khác: cổng ra và máy nhận xác nhận tài liệu nhạy cảm đã bị chuyển ra ngoài.'
    harm['evidence']['significant_impact_possible'] = {'status': 'unverified', 'basis': 'Chưa đánh giá thêm khả năng tiềm tàng.'}
    add('Nhánh khác: thiệt hại đã xảy ra',
        'Đây là nhánh thay thế bước 3, không phải kết quả của cùng lần kiểm tra. Đã xác nhận tiết lộ đáng kể; tiềm năng còn để trống.',
        harm, 'Không gọi là near-miss sau khi tác động đáng kể đã xảy ra. Không chờ dữ kiện tiềm năng để nhận diện sự cố này.')
    marginal = deepcopy(supported)
    marginal['facts']['significant_impact_possible'] = False
    marginal['evidence']['observation_focus']['basis'] = 'Diễn tập khác: yêu cầu không hợp lệ trên máy thử tách mạng.'
    marginal['evidence']['significant_impact_occurred']['basis'] = 'Kiểm tra đầy đủ trong diễn tập: chưa có tác động đáng kể.'
    marginal['evidence']['significant_impact_possible']['basis'] = 'Máy chỉ chứa dữ liệu mẫu công khai, không kết nối hệ thống khác hoặc dùng lại thông tin đăng nhập; không có đường gây tác động đáng kể theo phạm vi xét.'
    add('Một sự kiện bị chặn chưa chắc là near-miss',
        'Yêu cầu bị chặn trên máy thử không có tài sản quan trọng hay đường gây hậu quả đáng kể.',
        marginal, 'Phải xét cả bối cảnh và khả năng gây tác động; không đồng nhất mọi lần bị chặn với near-miss.')
    weakness = deepcopy(base)
    weakness['facts'] = {'observation_focus': 'weakness', 'significant_impact_occurred': None, 'significant_impact_possible': None}
    weakness['evidence'] = {'observation_focus': {'status': 'supported', 'basis': 'Review mã diễn tập phát hiện thiếu kiểm tra quyền. Trọng tâm là lỗi kiểm soát, không phải một lần khai thác.'}}
    add('Điểm yếu chưa phải một sự kiện',
        'Review mã phát hiện thiếu kiểm tra quyền. Báo cáo đang mô tả điểm yếu; chưa xét một lần khai thác cụ thể.',
        weakness, 'Giữ phân biệt đối tượng trong taxonomy; không ép mọi báo cáo thành near-miss.')
    return result


def evaluate(scene):
    return {**scene, 'baseline': classify(scene['input']['facts']),
            'guided': assess(scene['input']).to_dict()}


def verified_metrics():
    """Only display saved metrics if their recorded source/artifact hashes match."""
    manifest = json.loads((RUN / 'manifest.json').read_text(encoding='utf-8'))
    for entry in manifest['files']:
        path = ROOT / entry['path']
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
            raise ValueError(f'Checksum mismatch: {entry["path"]}; rerun evaluation before presenting metrics')
    return json.loads((RUN / 'summary.json').read_text(encoding='utf-8'))


def render_scene(scene):
    row = evaluate(scene)
    case = row['input']
    value = {True: 'Có', False: 'Không', None: 'Chưa biết'}
    lines = ['=' * 76, f"BUOC {row['number']}/6 | {row['title']}", '', row['description'], '',
             f"Đối tượng: {case['facts']['observation_focus']}",
             f"Tác động đáng kể đã xảy ra: {value[case['facts']['significant_impact_occurred']]}",
             f"Có khả năng tác động đáng kể: {value[case['facts']['significant_impact_possible']]}"]
    for field, evidence in case['evidence'].items():
        lines.extend([f"  {field}: {STATUS[evidence['status']]}", f"    {evidence['basis']}"])
    lines.extend(['', f"BAN CU : {LABELS.get(row['baseline'], row['baseline'])}",
                  f"BAN MOI: {LABELS.get(row['guided']['label'], row['guided']['label'])}",
                  f"Lý do: {row['guided']['reason']}"])
    for question in row['guided']['questions']:
        lines.append(f'Cần hỏi thêm: {question}')
    lines.extend(['', f"ĐIỂM CẦN NÓI: {row['takeaway']}", ''])
    return '\n'.join(lines)


def render_metrics():
    data = verified_metrics()
    lines = ['=' * 76, 'KET QUA DA LUU — KIEM CHUNG KY THUAT', '',
             '27 kịch bản gốc x 7 điều kiện = 189 ca có liên hệ.',
             'Không phải 189 người hoặc một benchmark độc lập.', '',
             'Phiên bản                       Kết luận thiếu căn cứ     Tỷ lệ đưa kết luận']
    for name, values in data['variants'].items():
        lines.append(f"{name:<32}{values['unsupported_decisions']:>8}{values['decision_coverage']:>28.1%}")
    lines.extend(['', 'Đánh đổi: yêu cầu xác minh thêm giúp tuân thủ quy tắc căn cứ nhưng giảm số ca kết luận ngay.',
                  'Nhãn mục tiêu do dự án thiết kế. Không diễn giải thành accuracy trên thực tế.',
                  'Chưa có thử nghiệm người thật; không kết luận tăng trust hoặc giảm sự cố.', ''])
    return '\n'.join(lines)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--auto', action='store_true', help='Run every step without waiting')
    parser.add_argument('--case', type=int, choices=range(1, 7), help='Show one step')
    args = parser.parse_args()
    print('DT151 | DEMO CAI TIEN NHAN DIEN NEAR-MISS')
    print('Tất cả tình huống và căn cứ dưới đây là giả định diễn tập. Hai hàm phân loại chạy thật.\n')
    selected = [s for s in scenes() if args.case is None or s['number'] == args.case]
    try:
        # Verify before beginning so a damaged artifact does not interrupt midway.
        metrics_text = render_metrics()
        for scene in selected:
            print(render_scene(scene))
            if not args.auto and sys.stdin.isatty():
                command = input('Enter để tiếp tục | q rồi Enter để dừng: ').strip().lower()
                if command == 'q':
                    return
        if args.case is None:
            print(metrics_text)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Demo could not verify inputs: {exc}\n')
    except (EOFError, KeyboardInterrupt):
        print('\nĐã dừng demo.')


if __name__ == '__main__':
    main()

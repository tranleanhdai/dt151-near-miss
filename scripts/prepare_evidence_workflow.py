"""Generate explicit synthetic demo inputs, not human-study responses."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/near_miss_upgrade/workflow'


def example():
    context = {'report_id': 'DEMO-01', 'scope': 'Bang luong gia lap / cong gui A',
               'window': '2026-12-07T08:00+07:00/2026-12-07T09:00+07:00'}
    events = []

    def add(key, field, value, source, basis, reviewed=True, **overrides):
        record = {**context, 'id': key, 'field': field, 'value': value, 'source': source,
                  'basis': basis, 'reviewed': reviewed, 'observed_at': '2026-12-07T09:00:00+07:00', **overrides}
        events.append({'action': 'add', 'at': '2026-12-07T10:00:00+07:00',
                       'actor': 'Nguoi phan tich demo', 'record': record})

    add('E1', 'observation_focus', 'event', 'Biên bản diễn tập',
        'Giả lập một lần gửi nhầm tài liệu; đối tượng đang xét là sự kiện.')
    add('E2', 'significant_impact_occurred', False, 'Lời khai người gửi',
        'Người gửi nghĩ đã hủy; chưa đối chiếu căn cứ.', False)
    add('E3', 'significant_impact_occurred', False, 'Kết quả rà soát diễn tập',
        'Giả định kiểm tra đầy đủ hàng đợi và các đường gửi: chưa có bản sao ra ngoài.')
    add('E4', 'significant_impact_possible', True, 'Tiêu chí diễn tập',
        'Giả định tài liệu nhạy cảm và có đường gửi ra ngoài; lộ tài liệu là tác động đáng kể.')
    add('E5', 'significant_impact_occurred', True, 'Nguồn báo cáo đến muộn',
        'Nguồn thứ hai khai báo đã truyền ra ngoài trong cùng phạm vi; cần đối chiếu.', False)
    events.append({'action': 'withdraw', 'at': '2026-12-07T10:01:00+07:00',
                   'actor': 'Nguoi phan tich demo', 'evidence_id': 'E5',
                   'reason': 'Diễn tập: đối chiếu ID cho thấy E5 gắn nhầm tài liệu. Rút khỏi hồ sơ này, giữ lịch sử.'})
    add('E6', 'significant_impact_occurred', True, 'Báo cáo máy khác',
        'Tác động ở máy khác không xác định tác động của phạm vi hiện tại.', scope='May B')
    events[-1]['at'] = '2026-12-07T10:02:00+07:00'
    return {'schema_version': 1, 'context': context, 'events': events}


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'example.json').write_text(json.dumps(example(), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

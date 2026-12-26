"""Audit a returned AI screen without changing its judgments or the main corpus."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from compare_independent_review import read_sheet

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'literature/original_corpus'
OUT = BASE / 'independent_review/returned_AI_01'

# Manual concerns after reading all 33 cited positive passages. These are
# requests for contextual review, not substituted reviewer decisions.
CONCERNS = {
    ('bib26', 'System orientation'): 'Đoạn này liệt kê từ khóa tìm kiếm trong Methods; chưa phải lập luận hoặc kết quả hỗ trợ chủ đề.',
    ('bib173', 'System orientation'): 'Đoạn định nghĩa chất lượng dữ liệu nhắc root cause analysis; cần bằng chứng rõ về nguyên nhân/cải tiến cấp hệ thống.',
    ('bib165', 'System orientation'): 'Nhắc công cụ root cause analysis chưa tự chứng minh phân tích nguyên nhân cấp hệ thống; cần thêm ngữ cảnh.',
}


def main():
    submitted = ROOT / 'reviewer_AI_evidence_screen.csv'
    rows, reviewers = read_sheet(submitted)
    expected, _ = read_sheet(BASE / 'independent_review/blank_reviewer_A.csv')
    if rows.keys() != expected.keys():
        raise ValueError('Returned cells differ from the issued template')
    OUT.mkdir(exist_ok=True)
    frozen = OUT / 'submitted.csv'
    if frozen.exists() and frozen.read_bytes() != submitted.read_bytes():
        raise ValueError('Submission changed: create a new version instead of overwriting')
    frozen.write_bytes(submitted.read_bytes())
    availability = {r['record_id']: r for r in json.loads((BASE/'availability.json').read_text(encoding='utf-8'))['records']}
    paragraphs = {}
    for rid in {key[0] for key in rows}:
        record = availability[rid]
        source = BASE / 'fulltexts' / f"{rid}.{record.get('format', 'xml')}"
        assert hashlib.sha256(source.read_bytes()).hexdigest() == record['sha256']
        paragraphs[rid] = {p['locator']: p for p in json.loads((BASE/'fulltexts'/f'{rid}.paragraphs.json').read_text(encoding='utf-8'))}
    audit = []
    for key, row in rows.items():
        assert row['source_sha256'] == expected[key]['source_sha256'] == availability[key[0]]['sha256']
        locator = re.split(r'\s|\(', row['locator'].strip())[0]
        if locator and locator not in paragraphs[key[0]]:
            raise ValueError(f'Unknown locator: {key}: {locator}')
        concern = CONCERNS.get(key, '') if row['decision'] == 'supported' else ''
        if row['decision'] == 'supported' and key[0] in {'bib23', 'bib95', 'bib175'}:
            concern = 'Dẫn chứng là một dòng/cụm bị tách; cần đọc câu, hàng bảng và đoạn lân cận trước khi kết luận.'
        audit.append(dict(record_id=key[0], theme=key[1], submitted_decision=row['decision'],
                          normalized_locator=locator, locator_exists=bool(locator),
                          source_hash_matches=True, concern=concern,
                          semantic_validation='needs_context_review' if concern else 'not_certified'))
    with (OUT/'intake_checks.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=audit[0]); writer.writeheader(); writer.writerows(audit)
    with (BASE/'evidence.csv').open(encoding='utf-8-sig') as stream:
        previous = {(r['record_id'], r['theme']) for r in csv.DictReader(stream)}
    positive = {key for key, row in rows.items() if row['decision'] == 'supported'}
    summary = dict(submission_sha256=hashlib.sha256(submitted.read_bytes()).hexdigest(),
        reviewers=sorted(reviewers), cells=len(rows), documents=len(paragraphs),
        decisions=dict(Counter(r['decision'] for r in rows.values())),
        scopes=dict(Counter(r['scope'] for r in rows.values())),
        prior_labels_seen=dict(Counter(r['prior_labels_seen'] for r in rows.values())),
        locators_checked=sum(bool(r['normalized_locator']) for r in audit),
        supported_cells_flagged=sum(bool(r['concern']) for r in audit),
        positive_overlap_with_prior_ai=len(positive & previous),
        submitted_positive_without_prior_positive=len(positive - previous),
        prior_positive_now_uncertain=sum(rows[k]['decision']=='uncertain' for k in previous if k in rows),
        agreement=None, kappa=None, independence_verified=False,
        status='intake_checked_not_adjudicated')
    (OUT/'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['# Kiểm tra phiếu AI_01 trả về', '',
        f"Phiếu có {len(rows)} ô trên {len(paragraphs)} tài liệu: 33 supported, 149 uncertain. Tất cả khai scope=targeted và prior_labels_seen=no; đây là khai báo của AI, chưa xác minh độc lập.", '',
        'Đã kiểm tra đúng tập ô, hash 13 file nguồn và mọi locator được điền. Đã đọc các đoạn được dẫn cho 33 nhãn supported. Hash/vị trí hợp lệ không chứng minh nhãn diễn giải đúng.', '',
        f"Có {summary['supported_cells_flagged']} nhãn supported được gắn cờ cần thêm ngữ cảnh. Các nhãn còn lại không được tự coi là đã kiểm định độc lập.", '',
        f"Có {summary['positive_overlap_with_prior_ai']} nhãn supported trùng tập dương của AI trước; {summary['submitted_positive_without_prior_positive']} nhãn supported chưa có trong tập dương trước. Đây là giao tập nhãn, không phải accuracy hoặc độ đồng thuận nhị phân.", '',
        '149 ô uncertain không được đổi thành nhãn âm. Không tính kappa trên giao tập chỉ gồm nhãn dương. Chưa nhập phiếu này vào evidence.csv hoặc thay đổi kết quả 95 liên kết.', '',
        '## Các vị trí cần rà soát', '']
    lines += [f"- {r['record_id']} / {r['theme']} / {r['normalized_locator']}: {r['concern']}" for r in audit if r['concern']]
    lines += ['', '## Yêu cầu gửi lại AI chấm', '',
        'Đọc ngữ cảnh đầy đủ của các vị trí gắn cờ; bổ sung locator đủ câu/đoạn và lý do theo codebook. Không dùng từ khóa trong chiến lược tìm kiếm làm bằng chứng nội dung. Với 149 ô uncertain, đọc thêm tài liệu nếu có thể; giữ uncertain khi chưa đủ cơ sở. Không sửa nhãn để khớp AI trước. Lưu phiếu sửa thành phiên bản mới, giữ nguyên bản đã nộp.', '',
        'Đây là hậu kiểm của AI đã làm dự án, không phải một lượt chấm mù mới.']
    (ROOT/'docs/returned_ai_review.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

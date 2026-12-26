"""DT151 extension of the existing Table 1 operationalization.

Evidence is declared by an analyst, not independently verified by this program.
Unknowns and contradictory observations must not silently become false.
"""
from dataclasses import asdict, dataclass

FIELDS = ('observation_focus', 'significant_impact_occurred', 'significant_impact_possible')
FOCI = {'actor', 'source', 'weakness', 'condition', 'impact', 'event'}
DIRECT = {'actor': 'threat_actor', 'source': 'threat_source',
          'weakness': 'vulnerability', 'condition': 'predisposing_condition',
          'impact': 'adverse_impact'}
QUESTIONS = {
    'observation_focus': 'Báo cáo đang tập trung vào sự kiện cụ thể, điểm yếu, điều kiện nền, tác nhân, nguồn nguy cơ hay hậu quả? Nêu căn cứ.',
    'significant_impact_occurred': 'Tác động bất lợi đáng kể đã xảy ra chưa? Nêu phạm vi và thời gian kiểm tra; không có log không có nghĩa là không có tác động.',
    'significant_impact_possible': 'Trong bối cảnh này, sự kiện có khả năng gây tác động đáng kể không? Nêu tài sản, đường gây hại và tiêu chí mức đáng kể.',
}


@dataclass(frozen=True)
class Decision:
    label: str
    reason: str
    needed_fields: tuple
    questions: tuple
    trace: tuple
    warnings: tuple

    def to_dict(self):
        return asdict(self)


def validate(case):
    if not isinstance(case, dict) or not isinstance(case.get('facts'), dict):
        raise ValueError('Input must contain a facts object')
    facts = case['facts']
    if facts.get('observation_focus') not in FOCI | {None}:
        raise ValueError('Unknown observation_focus')
    for field in FIELDS[1:]:
        if facts.get(field) is not None and type(facts[field]) is not bool:
            raise ValueError(f'{field} must be true, false or null')
    evidence = case.get('evidence', {})
    if not isinstance(evidence, dict) or set(evidence) - set(FIELDS):
        raise ValueError('Invalid evidence fields')
    for field, entry in evidence.items():
        if not isinstance(entry, dict) or set(entry) != {'status', 'basis'}:
            raise ValueError(f'{field}: evidence needs status and basis')
        if entry['status'] not in {'supported', 'unverified', 'conflicting'}:
            raise ValueError('Invalid evidence status')
        if not isinstance(entry['basis'], str):
            raise ValueError('Evidence basis must be text')
    return facts, evidence


def assess(case, *, require_evidence=True, check_conflicts=True):
    """Return a primary-focus label, explanation and minimal follow-up questions.

    Flags are for ablation experiments only. No text/expected labels are read.
    """
    facts, evidence = validate(case)
    trace = []
    warnings = ['Căn cứ do người nhập khai báo; chương trình không xác minh log hoặc đọc hiểu tường thuật.']

    def usable(field):
        entry = evidence.get(field, {})
        if facts.get(field) is None:
            trace.append(f'{field}: missing')
            return False
        if check_conflicts and entry.get('status') == 'conflicting':
            trace.append(f'{field}: conflicting')
            return False
        if require_evidence and (entry.get('status') != 'supported' or not entry.get('basis', '').strip()):
            trace.append(f'{field}: unsupported')
            return False
        trace.append(f'{field}: usable')
        return True

    def result(label, reason, needed=()):
        return Decision(label, reason, tuple(needed), tuple(QUESTIONS[x] for x in needed),
                        tuple(trace), tuple(warnings))

    if not usable('observation_focus'):
        return result('insufficient_information', 'Cần xác định đối tượng chính trước khi phân loại.', ('observation_focus',))
    focus = facts['observation_focus']
    if focus in DIRECT:
        return result(DIRECT[focus], 'Phân loại theo đối tượng chính; các thực thể khác có thể cùng tồn tại.')
    if not usable('significant_impact_occurred'):
        return result('insufficient_information', 'Chưa xác nhận được tình trạng tác động thực tế.', ('significant_impact_occurred',))
    if facts['significant_impact_occurred']:
        warnings.append('Ưu tiên quy trình xử lý sự cố của tổ chức; không chờ hoàn tất phân loại.')
        return result('critical_incident', 'Tác động đáng kể đã được khai báo có căn cứ; không cần chờ đánh giá tiềm năng.')
    if not usable('significant_impact_possible'):
        return result('insufficient_information', 'Chưa đủ căn cứ về mức tác động tiềm tàng.', ('significant_impact_possible',))
    if facts['significant_impact_possible']:
        return result('near_miss', 'Có khả năng tác động đáng kể và có căn cứ cho thấy tác động đó chưa xảy ra.')
    return result('marginal_incident', 'Có căn cứ cho thấy không có tác động đáng kể thực tế hoặc tiềm tàng trong phạm vi đã xét.')

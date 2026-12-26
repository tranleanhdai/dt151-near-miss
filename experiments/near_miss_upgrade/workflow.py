"""Replayable structured evidence ledger. No NLP or source authentication."""
from copy import deepcopy
from datetime import datetime

from .decision import FIELDS, FOCI, QUESTIONS, assess


def text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{name}: non-empty text required')
    return value


def timestamp(value):
    text(value, 'timestamp')
    try:
        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError as exc:
        raise ValueError('Invalid ISO timestamp') from exc
    if parsed.utcoffset() is None:
        raise ValueError('Timestamp needs timezone')
    return parsed


def exact_keys(obj, keys, name):
    if not isinstance(obj, dict) or set(obj) != set(keys):
        raise ValueError(f'{name}: expected fields {sorted(keys)}')


class EvidenceWorkflow:
    """Append-only in memory; JSON event replay reconstructs every decision.

    Scope/window IDs are analyst-defined exact matches. A different window is
    excluded, not interpreted as non-overlapping by an inference engine.
    """

    def __init__(self, report_id, scope, window):
        self._context = {k: text(v, k) for k, v in
                        zip(('report_id', 'scope', 'window'), (report_id, scope, window))}
        self._events = []
        self._records = {}
        self._withdrawn = set()
        self._history = []

    @property
    def context(self):
        return deepcopy(self._context)

    def evaluate(self):
        facts, evidence, fields = {}, {}, {}
        excluded = []
        active = []
        for key, record in self._records.items():
            reason = ('withdrawn' if key in self._withdrawn else
                      'different_context' if any(record[k] != v for k, v in self.context.items()) else None)
            if reason:
                excluded.append({'id': key, 'reason': reason})
            else:
                active.append(record)
        for field in FIELDS:
            records = [r for r in active if r['field'] == field]
            known = [r for r in records if r['value'] is not None]
            values = {r['value'] for r in known}
            confirmed = [r for r in known if r['reviewed']]
            if len(values) > 1:
                status, value = 'conflicting', None
            elif confirmed:
                status, value = 'supported', confirmed[0]['value']
            else:
                status, value = 'unverified', None
            facts[field] = value
            evidence[field] = {'status': status, 'basis': '; '.join(r['id'] for r in confirmed)}
            fields[field] = {'status': status, 'value': value,
                             'record_ids': [r['id'] for r in records],
                             'reviewed_ids': [r['id'] for r in confirmed],
                             'conflict_ids': [r['id'] for r in known] if status == 'conflicting' else []}
        decision = assess({'facts': facts, 'evidence': evidence}).to_dict()
        questions = []
        for field in decision['needed_fields']:
            info = fields[field]
            question = QUESTIONS[field]
            if info['status'] == 'conflicting':
                question = ('Đối chiếu các căn cứ trái nhau: ' + ', '.join(info['conflict_ids']) +
                            '. Rút căn cứ sai bằng lý do cụ thể hoặc tách phạm vi báo cáo. ' + question)
            questions.append({'field': field, 'question': question,
                              'evidence_ids': info['record_ids']})
        decision['questions'] = [q['question'] for q in questions]
        return {'context': deepcopy(self.context), 'decision': decision, 'fields': fields,
                'next_questions': questions, 'excluded': excluded,
                'limitations': ['Reviewed là khai báo của người phân tích, không phải xác minh tự động.',
                                'Chỉ đối chiếu giá trị có cấu trúc trong context trùng hoàn toàn.',
                                'Nguồn đối lập chưa reviewed vẫn chặn kết luận; không bỏ phiếu theo số nguồn.']}

    def append(self, event):
        if (not isinstance(event, dict) or not isinstance(event.get('action'), str)
                or event['action'] not in {'add', 'withdraw'}):
            raise ValueError('Expected add or withdraw action')
        common = {'action', 'at', 'actor'}
        exact_keys(event, common | ({'record'} if event['action'] == 'add' else {'evidence_id', 'reason'}), 'event')
        when = timestamp(event['at'])
        text(event['actor'], 'actor')
        if self._events and when < timestamp(self._events[-1]['at']):
            raise ValueError('Events must be chronological')
        if event['action'] == 'add':
            r = event['record']
            exact_keys(r, {'id', 'report_id', 'scope', 'window', 'field', 'value',
                           'source', 'observed_at', 'basis', 'reviewed'}, 'record')
            for key in ('id', 'report_id', 'scope', 'window', 'source', 'basis'):
                text(r[key], key)
            if r['id'] in self._records:
                raise ValueError('Evidence ID already exists, including withdrawn IDs')
            if not isinstance(r['field'], str) or r['field'] not in FIELDS:
                raise ValueError('Unknown field')
            value = r['value']
            if r['field'] == FIELDS[0]:
                if value is not None and (not isinstance(value, str) or value not in FOCI):
                    raise ValueError('Invalid focus')
            elif value is not None and type(value) is not bool:
                raise ValueError('Truth value must be boolean or null')
            if type(r['reviewed']) is not bool:
                raise ValueError('reviewed must be boolean')
            if timestamp(r['observed_at']) > when:
                raise ValueError('Evidence observation cannot be after submission')
        else:
            text(event['evidence_id'], 'evidence_id')
            text(event['reason'], 'reason')
            if event['evidence_id'] not in self._records or event['evidence_id'] in self._withdrawn:
                raise ValueError('Cannot withdraw missing or already withdrawn evidence')
        # All validation happens before mutation.
        before = self.evaluate()['decision']['label']
        saved = deepcopy(event)
        if saved['action'] == 'add':
            self._records[saved['record']['id']] = saved['record']
        else:
            self._withdrawn.add(saved['evidence_id'])
        self._events.append(saved)
        result = self.evaluate()
        self._history.append({'revision': len(self._events), 'event': deepcopy(saved),
                              'previous_label': before, 'result': deepcopy(result)})
        return result

    def export(self):
        return deepcopy({'schema_version': 1, 'context': self.context, 'events': self._events})

    def history(self):
        return deepcopy(self._history)

    @classmethod
    def replay(cls, document):
        exact_keys(document, {'schema_version', 'context', 'events'}, 'ledger')
        if type(document['schema_version']) is not int or document['schema_version'] != 1:
            raise ValueError('Unsupported schema version')
        exact_keys(document['context'], {'report_id', 'scope', 'window'}, 'context')
        if not isinstance(document['events'], list):
            raise ValueError('events must be a list')
        flow = cls(**document['context'])
        for event in document['events']:
            flow.append(event)
        return flow

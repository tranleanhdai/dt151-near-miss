from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from experiments.near_miss_upgrade.decision import assess, FIELDS
from experiments.near_miss_upgrade.workflow import EvidenceWorkflow
from experiments.paper_alignment.scenarios import classify

LABEL = dict(near_miss='Near-miss', critical_incident='Sự cố nghiêm trọng',
             marginal_incident='Sự kiện ít tác động', insufficient_information='Chưa đủ thông tin')
VALUES = {'no': False, 'yes': True, 'unknown': None}
NAMES = ['Tác động đáng kể đã xảy ra?', 'Có khả năng gây hại đáng kể?']
INITIAL = [['no', 'unverified', 'Người gửi cho biết đã hủy thư.'],
           ['yes', 'supported', 'Thư chứa bảng lương nhạy cảm.']]
STATUS = dict(unverified='Chưa xác minh', supported='Có căn cứ', conflicting='Mâu thuẫn')


def new_flow():
    flow = EvidenceWorkflow('DEMO', 'Máy A', 'Ca sáng')
    add(flow, FIELDS[0], 'event', 'Biên bản', 'Một lần gửi nhầm thư.', True, 'Máy A')
    return flow


def add(flow, field, value, source, basis, reviewed, scope):
    now = timezone.now().isoformat()
    record = {**flow.context, 'scope': scope, 'field': field, 'value': value,
              'source': source, 'basis': basis, 'reviewed': reviewed, 'observed_at': now,
              'id': f'E{len(flow.history()) + 1}'}
    flow.append(dict(action='add', at=now, actor='Người demo', record=record))


@require_http_methods(['GET', 'POST'])
def demo(request):
    saved = request.session.get('manual_demo', {})
    flow = EvidenceWorkflow.replay(saved['ledger']) if saved else new_flow()
    rows = saved.get('rows', INITIAL)
    p = request.POST
    error = ''
    if request.method == 'POST':
        try:
            action = p['action']
            if action == 'reset':
                request.session.pop('manual_demo', None)
                return redirect('manual_demo')
            if len(flow.history()) >= 60:
                raise ValueError('Đã đủ 60 bước. Hãy bắt đầu lại.')
            if action == 'compare':
                rows = [[p[f'value{i}'], p[f'status{i}'], p[f'basis{i}'].strip()] for i in range(2)]
                if any(v not in VALUES or s not in STATUS or len(b)>500 for v,s,b in rows):
                    rows = saved.get('rows', INITIAL)
                    raise ValueError('Kiểm tra lại dữ kiện.')
            elif action == 'add':
                source, basis = p['source'].strip(), p['basis'].strip()
                if not source or not basis or len(source)>100 or len(basis)>500:
                    raise ValueError('Cần nhập nguồn và nội dung căn cứ.')
                add(flow, {'actual':FIELDS[1], 'potential':FIELDS[2]}[p['field']],
                    VALUES[p['value']], source, basis, 'reviewed' in p,
                    'Máy B' if 'other' in p else 'Máy A')
            elif action == 'withdraw':
                reason = p['reason'].strip()
                if not reason or len(reason)>300 or p['id']=='E1':
                    raise ValueError('Kiểm tra lại lý do rút.')
                flow.append(dict(action='withdraw', at=timezone.now().isoformat(),
                                 actor='Người demo', evidence_id=p['id'], reason=reason))
            else:
                raise KeyError
            request.session['manual_demo'] = dict(rows=rows, ledger=flow.export())
            return redirect('/demo/#' + ('v1' if action=='compare' else 'v2'))
        except (KeyError, ValueError) as exc:
            error = str(exc) if isinstance(exc, ValueError) else 'Dữ liệu chưa hợp lệ.'
    facts = {FIELDS[0]:'event'}
    evidence = {FIELDS[0]:dict(status='supported', basis='Một lần gửi nhầm thư.')}
    for field,(value,status,basis) in zip(FIELDS[1:],rows):
        facts[field] = VALUES[value]
        evidence[field] = dict(status=status,basis=basis)
    guided = assess(dict(facts=facts,evidence=evidence))
    current = flow.evaluate()
    history = flow.history()
    removed = {h['event'].get('evidence_id') for h in history}
    for h in history:
        h['label'] = LABEL[h['result']['decision']['label']]
        r = h['event'].get('record')
        if r:
            h['removed'] = r['id'] in removed
            h['fact'] = dict(zip(FIELDS,['Sự kiện', 'Đã có tác động', 'Có khả năng gây hại']))[r['field']]
            h['answer'] = {True:'Có',False:'Không',None:'Chưa rõ','event':'Gửi nhầm thư'}[r['value']]
    return render(request,'manual_demo.html',dict(rows=zip(NAMES,rows), statuses=STATUS.items(),
        old=LABEL[classify(facts)], v1=LABEL[guided.label], guided=guided,
        v2=LABEL[current['decision']['label']], current=current, history=history[::-1], error=error))


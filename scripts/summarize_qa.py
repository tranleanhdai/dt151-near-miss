import argparse
import hashlib
import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'experiments/scratch/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument('--load-label',default='after_fix')
args=parser.parse_args()
load_dir = (ROOT/'experiments/load_results'/args.load_label).resolve()
assert load_dir.is_relative_to(ROOT/'experiments/load_results')
before = json.loads((ROOT/'experiments/load_results/before_fix/summary.json').read_text(encoding='utf-8'))
diagnosis = json.loads((ROOT/'experiments/load_results/diagnosis/summary.json').read_text(encoding='utf-8'))
after = json.loads((load_dir/'summary.json').read_text(encoding='utf-8'))
browser = json.loads((ROOT/'docs/qa/browser-results.json').read_text(encoding='utf-8'))
suite = ET.parse(ROOT/'docs/test-results.xml').getroot().find('testsuite')
ab = json.loads((ROOT/'experiments/processed_results/summary.json').read_text(encoding='utf-8'))['runs']
repro = json.loads((ROOT/'docs/reproducibility-verification.json').read_text(encoding='utf-8'))
raw = pd.read_csv(load_dir/'raw.csv')
rows = []
for (variant,concurrency),group in raw.groupby(['variant','concurrency']):
    errors = int(group.error_type.notna().sum())
    rows.append({'variant':variant,'concurrency':int(concurrency),'attempts':len(group),'errors':errors,'p50_task_ms':float(group.task_ms.median()),'p95_task_ms':float(group.task_ms.quantile(.95)),'max_task_ms':float(group.task_ms.max())})
out=ROOT/'docs/qa'
pd.DataFrame(rows).to_csv(out/'load_summary.csv',index=False)
plt.figure(figsize=(7,4))
labels=['Initial','Diagnostic repeat','After fix']
values=[before['errors']/before['attempts'],diagnosis['errors']/diagnosis['attempts'],after['errors']/after['attempts']]
bars=plt.bar(labels,values,color=['#b45309','#9a3412','#07818a'])
for bar,value in zip(bars,values):
    plt.text(bar.get_x()+bar.get_width()/2,value+.003,f'{value:.1%}',ha='center')
plt.ylim(0,max(values)+.05);plt.ylabel('Unexpected task error fraction');plt.title('Local concurrent HTTP: before and after fix')
plt.figtext(.02,.01,'540 tasks/run; 3 seeds; 1/5/10 workers; capacity thresholds; synthetic only',fontsize=8)
plt.tight_layout(rect=(0,.04,1,1));plt.savefig(out/'load_errors.png',dpi=160);plt.close()
plt.figure(figsize=(7,4))
frame=pd.DataFrame(rows)
for variant,color in [('A','#18334c'),('B','#07818a')]:
    part=frame[frame.variant==variant]
    plt.plot(part.concurrency,part.p95_task_ms,marker='o',color=color,label=variant)
plt.xticks([1,5,10]);plt.xlabel('Concurrent worker limit');plt.ylabel('Task latency P95 (ms)');plt.legend();plt.title('After fix: real HTTP task latency')
plt.figtext(.02,.01,'A: GET+submit; B: GET+submit+lookup. Local runserver, not human form time.',fontsize=8)
plt.tight_layout(rect=(0,.04,1,1));plt.savefig(out/'load_latency.png',dpi=160);plt.close()

passed = int(suite.attrib['failures'])==0 and int(suite.attrib['errors'])==0 and browser['status']=='passed' and after['errors']==0 and after['database_consistent'] and repro['status']=='passed' and all(r['system_errors']==0 for r in ab)
report = {'status':'passed' if passed else 'failed','generated_at':datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat(),'pytest_tests':int(suite.attrib['tests']),'browser_checks':len(browser['checks']),'browser_issues':len(browser['issues']),'load_before_errors':before['errors'],'load_diagnostic_errors':diagnosis['errors'],'load_after_errors':after['errors'],'load_attempts_per_run':after['attempts'],'load_label':args.load_label,'ab_attempts':sum(r['attempts'] for r in ab),'ab_system_errors':sum(r['system_errors'] for r in ab),'reproduction':repro['status'],'load_cases':rows,'trust_score':None,'trust_status':'Not Available'}
(out/'quality-gate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
table='\n'.join(['| Variant | Worker đồng thời | Lượt | Lỗi | P50 (ms) | P95 (ms) | Max (ms) |','|---|---:|---:|---:|---:|---:|---:|']+[f"| {r['variant']} | {r['concurrency']} | {r['attempts']} | {r['errors']} | {r['p50_task_ms']:.1f} | {r['p95_task_ms']:.1f} | {r['max_task_ms']:.1f} |" for r in rows])
text=f'''# Báo cáo kiểm tra kỹ thuật mở rộng DT151

Thời điểm tổng hợp: {report['generated_at']}. Trạng thái các kiểm tra tự động: **{report['status']}**.

## Kết quả chính

- Pytest: **{report['pytest_tests']} test đạt**, không thất bại/lỗi.
- Edge {browser['browser_version']}: **{len(browser['checks'])} kiểm tra đạt**, {len(browser['issues'])} lỗi browser ghi nhận.
- A/B chuẩn sau sửa: **{report['ab_attempts']} lượt**, **{report['ab_system_errors']} lỗi hệ thống**. Từ chối validation chủ đích được giữ tách biệt.
- Tái lập A/B trên DB mới: **{repro['status']}**, {repro.get('rows_compared')} bản ghi được đối chiếu.
- Load HTTP sau sửa: **{after['attempts']} lượt / {len(after['cases'])} ca**, **{after['errors']} lỗi**, số bản ghi khớp số nhận: **{after['database_consistent']}**.
- Survey trong browser QA là giả lập, chưa xác minh, chỉ tồn tại trong DB scratch. **Trust Score = Not Available**.

## Hai lỗi thật đã phát hiện và sửa

### 1. Browser form bị CSRF 403 trên HTTP local

Edge gửi `Origin: null` khi form chịu `Referrer-Policy: no-referrer`. Server từ chối đúng theo kiểm tra Origin, khiến người dùng không gửi được form dù Django test client trước đó đạt. Bằng chứng được giữ tại `docs/qa/browser-csrf-diagnosis.json`.

Đổi chính sách sang `same-origin` ở settings và middleware. Browser giữ ngữ cảnh cùng origin; không gửi referrer đến site ngoài. Không tắt CSRF, không thêm `null` vào trusted origins. Regression test kiểm origin đúng được nhận, origin lạ và null vẫn 403. Kiểm browser thật đã xác nhận gửi A/B, clipboard, đăng nhập và feedback.

### 2. SQLite bị khóa khi nhiều yêu cầu cùng ghi

Lượt đầu: **{before['errors']}/{before['attempts']}** lỗi task. Lượt chẩn đoán độc lập: **{diagnosis['errors']}/{diagnosis['attempts']}** lỗi; log exception được rút gọn xác nhận `OperationalError: database is locked`, không ghi nội dung request hay mã tra cứu.

Đổi SQLite transaction mode sang `IMMEDIATE` để transaction xin quyền ghi ngay khi bắt đầu, tránh nâng read lock sang write lock ở giữa transaction. Giữ timeout 30 giây; không retry giấu lỗi hoặc bỏ qua request thất bại. Sau sửa, cùng protocol đạt **{after['errors']}/{after['attempts']}** lỗi. Điều này không chứng minh SQLite chịu được mọi tải; write vẫn được tuần tự hóa.

![Lỗi trước/sau](qa/load_errors.png)

## Kết quả tải đồng thời sau sửa

{table}

Mỗi hàng tổng hợp ba seed, 30 lượt/seed. P50/P95 tính trên thời gian task thực tế của 90 lượt, dùng mô tả kỹ thuật, không suy luận người dùng. A gồm GET form và POST; B thêm lookup. Không so thời gian này như hai tác vụ có chi phí ngang nhau.

![Latency tải](qa/load_latency.png)

Protocol định trước: `experiments/configs/load_protocol.json`. Raw và summary trước sửa/chẩn đoán/sau sửa nằm trong `experiments/load_results/`. Mỗi summary có checksum source và protocol. Toàn bộ dữ liệu synthetic, không thay đổi DB demo. Chạy trên threaded runserver loopback, không phải máy chủ production.

Để đo tranh chấp ghi thay vì bị giới hạn ngay ở địa chỉ loopback chung, QA capacity nâng threshold submit/lookup trong settings riêng. **Không tắt công việc DB của rate limiter** và không thay giới hạn của ứng dụng thật. Giới hạn thật được kiểm riêng trong pytest. Vì vậy 540 lượt tải không chứng minh server production sẽ chấp nhận 540 lượt từ một IP trong một phút.

## Browser và giao diện

Đã kiểm gửi B → lấy/copy mã → lookup → admin login → phản hồi → lookup lại; gửi A không có mã; survey giữ chưa xác minh; sáu chart load được. Desktop viewport 1440×1000 và mobile viewport 390×844. Không tràn ngang ở home, form B, lookup, survey trong viewport mobile. Screenshot home/form desktop và mobile đã được xem để kiểm bố cục. Đây là giả lập viewport Edge, chưa phải Safari/Firefox hoặc điện thoại vật lý.

Ảnh nằm trong `docs/qa/`: home-desktop.png, home-mobile.png, form-desktop.png, form-mobile.png, analyst-desktop.png, feedback-desktop.png, experiments-desktop.png và các trang mobile khác. Không chụp màn hình chứa token tra cứu hoặc mật khẩu. Server QA dừng sau mỗi script.

## Phạm vi kết luận

Có bằng chứng tốt hơn cho tính đúng của luồng demo và độ ổn định ở tải local đã thử. Không tuyên bố không còn lỗi, production-ready hoặc B cải thiện trust/usability. Chưa có khảo sát thật, expert labeling, đo tác động tổ chức, external pentest, kiểm tải kéo dài hay nhiều máy. Kết quả trước sửa được giữ đầy đủ, không thay bằng các lượt đẹp sau sửa.

## Chạy lại

```powershell
.venv\\Scripts\\python.exe -m pip install -r requirements-qa.txt
.venv\\Scripts\\python.exe scripts/verify_browser.py
.venv\\Scripts\\python.exe scripts/run_load_test.py --label my_new_run
.venv\\Scripts\\python.exe scripts/run_quality_gate.py
```

Edge cần được cài trên máy; Playwright dùng channel msedge, không cần tải browser riêng. Load label phải mới để không ghi đè bằng chứng cũ. Quality gate chạy tuần tự kiểm tra, A/B, tái lập và xuất báo cáo; không sửa hoặc reset database demo.
'''
(ROOT/'docs/qa_results.md').write_text(text,encoding='utf-8')
paths=[p for p in out.rglob('*') if p.is_file() and p.name!='qa-manifest.json' and 'runs' not in p.relative_to(out).parts]
paths += [p for p in (ROOT/'experiments/load_results').rglob('*') if p.is_file()]
(out/'qa-manifest.json').write_text(json.dumps({'files':{str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}},indent=2),encoding='utf-8')
print(f'QA report generated: status={report["status"]}; pytest={report["pytest_tests"]}; browser={len(browser["checks"])}; load errors={after["errors"]}')
raise SystemExit(0 if passed else 1)

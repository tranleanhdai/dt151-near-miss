"""Real Edge headless browser QA, isolated DB, screenshots contain no real data."""
import json
import secrets
import traceback
from datetime import datetime, timezone
from qa_support import ROOT, prepare, server, source_hashes

prepare('browser')
from django.contrib.auth.models import User
from reports.models import NearMissReport, UsabilityResponse
from playwright.sync_api import sync_playwright, expect

password = secrets.token_urlsafe(32)
User.objects.create_superuser('browser-qa',password=password)
folder = ROOT/'docs/qa'
folder.mkdir(parents=True, exist_ok=True)
checks, issues, screenshots = [], [], []
result = {'status':'running','started_at':datetime.now(timezone.utc).isoformat(),'checks':checks,'issues':issues,'screenshots':screenshots,'source_hashes':source_hashes(),'scope':'Edge desktop and emulated mobile viewport; not physical phones; isolated synthetic data'}

def record(name):
    checks.append(name)
    print('PASS: '+name, flush=True)

def screenshot(page, name):
    path = folder/f'{name}.png'
    page.screenshot(path=str(path),full_page=True)
    screenshots.append(str(path.relative_to(ROOT)).replace('\\','/'))

def watch(page):
    page.on('pageerror',lambda exc:issues.append({'kind':'javascript','message':str(exc)[:300]}))
    page.on('console',lambda message:issues.append({'kind':'console','message':message.text[:300]}) if message.type=='error' and 'favicon' not in message.text else None)
    def response_seen(response):
        if response.status == 403 and response.request.method == 'POST':
            issues.append({'kind':'csrf_diagnostic','origin':response.request.headers.get('origin'),'referer':response.request.headers.get('referer'),'reason':response.json().get('csrf_reason')})
    page.on('response', response_seen)

try:
    with server() as base, sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge',headless=True)
        result['browser_version'] = browser.version
        context = browser.new_context(viewport={'width':1440,'height':1000},permissions=['clipboard-read','clipboard-write'])
        page = context.new_page(); watch(page)
        page.goto(base)
        expect(page.get_by_role('heading',name='Chưa thành sự cố.',exact=False)).to_be_visible()
        screenshot(page,'home-desktop'); record('desktop_home')
        page.get_by_role('link',name='Báo cáo một near-miss').click()
        expect(page.locator('#report-form')).to_be_visible()
        screenshot(page,'form-desktop')
        page.locator('#id_title').fill('SYNTHETIC browser near-miss')
        page.locator('#id_description').fill('Synthetic observation: sharing was stopped before sensitive information could be accessed.')
        page.locator('#id_category').select_option(label='Misconfiguration')
        page.locator('#id_occurred_at').fill('2025-01-01T12:00')
        page.locator('#id_severity').select_option('high')
        expect(page.locator('#completion')).to_contain_text('5/5')
        page.get_by_role('button',name='Gửi báo cáo').click()
        expect(page.locator('#lookup-code')).to_be_visible()
        token = page.locator('#lookup-code').inner_text()
        assert len(token)==43
        page.locator('#copy-code').click()
        expect(page.locator('#copy-status')).to_contain_text('Đã sao chép')
        assert page.evaluate('navigator.clipboard.readText()')==token
        record('submit_B_and_clipboard')
        page.get_by_role('link',name='Đến trang tra cứu').click()
        page.locator('#id_token').fill(token)
        page.get_by_role('button',name='Tra cứu phản hồi').click()
        expect(page.get_by_role('heading',name='SYNTHETIC browser near-miss')).to_be_visible()
        record('lookup_B')

        admin_context = browser.new_context(viewport={'width':1440,'height':1000})
        admin = admin_context.new_page(); watch(admin)
        admin.goto(base+'/admin/login/?next=/dashboard/')
        admin.locator('#id_username').fill('browser-qa')
        admin.locator('#id_password').fill(password)
        admin.locator('input[type=submit]').click()
        expect(admin).to_have_url(base+'/dashboard/')
        record('admin_login_browser')
        admin.get_by_role('link',name='Xử lý báo cáo').click()
        admin.get_by_role('link',name='SYNTHETIC browser near-miss').click()
        admin.locator('#id_status').select_option('under_review')
        admin.locator('#id_feedback_text').fill('Synthetic browser feedback: restrict sharing and verify access permissions before publication.')
        admin.get_by_role('button',name='Lưu và ghi lịch sử').click()
        expect(admin.get_by_text('Đã lưu xử lý và lịch sử.')).to_be_visible()
        screenshot(admin,'analyst-desktop'); record('analyst_feedback_browser')
        page.goto(base+'/lookup/')
        page.locator('#id_token').fill(token)
        page.get_by_role('button',name='Tra cứu phản hồi').click()
        expect(page.get_by_text('Synthetic browser feedback:',exact=False)).to_be_visible()
        screenshot(page,'feedback-desktop'); record('feedback_delivery_browser')

        page.goto(base+'/reports/a/')
        page.locator('#id_title').fill('SYNTHETIC baseline browser')
        page.locator('#id_description').fill('Synthetic baseline report: the risky action was prevented before an adverse impact materialized.')
        page.locator('#id_category').select_option(label='Other')
        page.locator('#id_occurred_at').fill('2025-01-01T12:00')
        page.locator('#id_severity').select_option('medium')
        page.get_by_role('button',name='Gửi báo cáo').click()
        expect(page.get_by_role('heading',name='Cảm ơn bạn đã lên tiếng.')).to_be_visible()
        assert page.locator('#lookup-code').count()==0
        record('baseline_browser_no_token')
        page.goto(base+'/survey/')
        page.locator('#id_participant_code').fill('P-QATEST01')
        page.locator('#id_variant').select_option('B')
        page.locator('#id_task_completion').check()
        for i in range(1,6):
            page.locator(f'#id_trust_q{i}').select_option('4')
        page.locator('#id_consent').check()
        page.get_by_role('button',name='Gửi khảo sát').click()
        expect(page.get_by_text('Đã ghi nhận.',exact=False)).to_be_visible()
        record('survey_submission_browser_unverified')

        admin.goto(base+'/dashboard/experiments/')
        figures = admin.locator('figure img')
        expect(figures).to_have_count(6)
        for image in figures.all():
            expect(image).to_be_visible()
            assert image.evaluate('(e)=>e.complete && e.naturalWidth>0')
        screenshot(admin,'experiments-desktop'); record('six_figures_loaded_browser')
        admin.goto(base+'/dashboard/paper/')
        expect(admin.get_by_role('heading',name='Mô phỏng bám paper.')).to_be_visible()
        paper_images=admin.locator('figure img')
        expect(paper_images).to_have_count(2)
        for picture in paper_images.all():
            expect(picture).to_be_visible()
            assert picture.evaluate('(e)=>e.complete && e.naturalWidth>0')
        screenshot(admin,'paper-desktop'); record('paper_aligned_results_and_figures')
        mobile = browser.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1)
        phone = mobile.new_page(); watch(phone)
        for path,name in [('/','home-mobile'),('/reports/b/','form-mobile'),('/lookup/','lookup-mobile'),('/survey/','survey-mobile')]:
            phone.goto(base+path)
            assert phone.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), name
            expect(phone.locator('main')).to_be_visible()
            screenshot(phone,name)
            record(name+'_no_horizontal_overflow')
        context.close(); admin_context.close(); mobile.close(); browser.close()
    # ORM must run outside sync_playwright, after its event loop stops.
    assert NearMissReport.objects.count()==2
    assert UsabilityResponse.objects.count()==1
    assert not UsabilityResponse.objects.get().verified_real
    record('browser_DB_integrity')
    result['status'] = 'passed' if not issues else 'failed'
except Exception as exc:
    result['status']='failed'
    result['failure_type']=type(exc).__name__
    # Avoid potentially secret-filled page snapshots in output.
    print(f'Browser QA failed after {len(checks)} checks: {type(exc).__name__}',flush=True)
finally:
    result['finished_at']=datetime.now(timezone.utc).isoformat()
    (folder/'browser-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Browser QA {result["status"]}: {len(checks)} checks, {len(issues)} browser issues.')
raise SystemExit(0 if result['status']=='passed' else 1)

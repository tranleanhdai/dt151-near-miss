"""Live local HTTP E2E using a fresh verification DB, no user data changes."""
import http.cookiejar
import json
import os
import re
import secrets
import socket
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
scratch = ROOT/'experiments/scratch'
scratch.mkdir(parents=True,exist_ok=True)
os.environ['DT151_DB'] = str(scratch/f'http_{time.time_ns()}.sqlite3')
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'
os.environ['DJANGO_DEBUG'] = '1'
os.environ['DJANGO_SECURE_SSL_REDIRECT'] = '0'
import django
django.setup()
from django.core.management import call_command
from django.contrib.auth.models import User
from reports.models import TaxonomyCategory, NearMissReport
call_command('migrate',verbosity=0,interactive=False)
password = secrets.token_urlsafe(32)
User.objects.create_superuser('http-verification',password=password)
with socket.socket() as sock:
    sock.bind(('127.0.0.1',0))
    port = sock.getsockname()[1]
base = f'http://127.0.0.1:{port}'
process = subprocess.Popen([sys.executable,'manage.py','runserver',f'127.0.0.1:{port}','--noreload'],cwd=ROOT,env=os.environ.copy(),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
jar = http.cookiejar.CookieJar()
client = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
checks = []
def get(path):
    with client.open(base+path,timeout=10) as response:
        checks.append({'path':path,'status':response.status})
        return response.read().decode('utf-8')
def post(path,data):
    data = dict(data)
    data['csrfmiddlewaretoken'] = next(c.value for c in jar if c.name=='csrftoken')
    with client.open(urllib.request.Request(base+path,urllib.parse.urlencode(data).encode(),headers={'Referer':base+path}),timeout=10) as response:
        checks.append({'path':path,'status':response.status,'method':'POST'})
        return response.read().decode('utf-8')
try:
    for attempt in range(40):
        try:
            get('/')
            break
        except (OSError,urllib.error.URLError):
            if process.poll() is not None:
                raise RuntimeError('Server exited unexpectedly')
            time.sleep(.25)
    else:
        raise RuntimeError('HTTP server startup timeout')
    assert 'Chưa thành sự cố' in get('/')
    assert '--navy' in get('/static/css/app.css')
    assert 'clipboard' in get('/static/js/app.js')
    get('/reports/b/')
    category = TaxonomyCategory.objects.get(slug='phishing')
    submitted = post('/reports/b/', {'title':'HTTP synthetic verification', 'description':'Synthetic scenario: a suspicious message was stopped before any harmful action.', 'category':category.pk,'severity':'high','occurred_at':'2025-01-01T12:00'})
    token = re.search(r'<code id="lookup-code">([^<]+)</code>',submitted).group(1)
    assert 'HTTP synthetic verification' in post('/lookup/',{'token':token})
    get('/admin/login/')
    page = post('/admin/login/',{'username':'http-verification','password':password,'next':'/dashboard/'})
    assert 'Từ quan sát đến hành động' in page
    report = NearMissReport.objects.get()
    get(f'/dashboard/reports/{report.pk}/')
    post(f'/dashboard/reports/{report.pk}/',{'status':'under_review','category':category.pk,'severity':'high','feedback_text':'HTTP verified feedback: reviewed the scenario and proposed a protective action.','visibility':'public'})
    assert 'HTTP verified feedback' in post('/lookup/',{'token':token})
    get('/dashboard/experiments/')
    output = {'status':'passed','executed_at':datetime.now(timezone.utc).isoformat(),'checks':checks,'database':'isolated scratch DB','browser_visual_verification':False,'notes':'Real loopback HTTP, cookies, CSRF, admin login, submit, analyst feedback, lookup; secrets omitted.'}
    (ROOT/'docs/runtime-verification.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
    print(f'Live HTTP E2E passed: {len(checks)} responses; temporary server stopped.')
finally:
    process.terminate()
    process.wait(timeout=10)

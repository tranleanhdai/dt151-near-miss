import hashlib
import os
import socket
import subprocess
import sys
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def prepare(label, capacity=False):
    sys.path.insert(0, str(ROOT))
    scratch = ROOT / 'experiments/scratch'
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ.update(DT151_DB=str(scratch / f'{label}_{time.time_ns()}.sqlite3'), DJANGO_SETTINGS_MODULE='config.qa_settings', DT151_QA='1', DT151_QA_CAPACITY='1' if capacity else '0')
    import django
    django.setup()
    from django.core.management import call_command
    call_command('migrate', verbosity=0, interactive=False)

def source_hashes():
    return {str(p.relative_to(ROOT)).replace('\\', '/'): hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['config','reports','dashboard'] for p in sorted((ROOT/folder).rglob('*.py'))}

@contextmanager
def server():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    process = subprocess.Popen([sys.executable, 'manage.py', 'runserver', f'127.0.0.1:{port}', '--noreload', '--insecure'], cwd=ROOT, env=os.environ.copy(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                with urllib.request.urlopen(base, timeout=2) as response:
                    if response.status == 200:
                        break
            except OSError:
                if process.poll() is not None:
                    raise RuntimeError('QA server exited before readiness')
                time.sleep(.2)
        else:
            raise RuntimeError('QA server startup timed out')
        yield base
    finally:
        process.terminate()
        process.wait(timeout=15)

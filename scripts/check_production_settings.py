import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
env = os.environ.copy()
env.update({'DJANGO_DEBUG':'0','DJANGO_SECURE_SSL_REDIRECT':'1','DJANGO_ALLOWED_HOSTS':'localhost'})
result = subprocess.run([sys.executable,'manage.py','check','--deploy'],cwd=root,env=env,capture_output=True,text=True)
output = (result.stdout+result.stderr).strip()
(root/'docs/deployment-settings-check.txt').write_text(output+'\n',encoding='utf-8')
print(output)
raise SystemExit(result.returncode)

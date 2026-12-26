"""Bundle reviewable source and measured artifacts, excluding local secrets/state."""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
target = ROOT.parent/'DT151_submission.zip'
excluded_dirs = {'.venv','.git','__pycache__','.pytest_cache','scratch','archive','staticfiles'}
files = []
for path in ROOT.rglob('*'):
    if not path.is_file():
        continue
    relative = path.relative_to(ROOT)
    # Keep third-party full text and bulk abstracts in the local research cache.
    # Distribute metadata, source URLs, hashes, paraphrases and retrieval scripts.
    if relative.parts[:3] in {('literature','review','fulltexts'),('literature','review','access_cache'),('literature','original_corpus','fulltexts'),('literature','original_corpus','cache')}:
        continue
    if relative.parts[:2] == ('literature','searches') and path.name.startswith('page_') and path.suffix=='.json':
        continue
    if any(part in excluded_dirs or part.startswith('matplotlib-') for part in relative.parts):
        continue
    if path.name == '.env' or path.suffix in {'.sqlite3','.pyc'} or '.sqlite3-' in path.name:
        continue
    files.append(path)
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(files):
        archive.write(path,'dt151-near-miss/'+path.relative_to(ROOT).as_posix())
with zipfile.ZipFile(target) as archive:
    assert archive.testzip() is None
    assert not any(name.endswith('/.env') or '/.venv/' in name or '.sqlite3' in name for name in archive.namelist())
print(json.dumps({'archive':target.name,'files':len(files),'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'excluded':'local .env, venv, databases, caches, scratch, archives'},indent=2))

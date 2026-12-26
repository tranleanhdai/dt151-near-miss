import hashlib
import importlib.metadata
import json
import platform
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
from experiments.generate_events import read_events

def verify():
    manifest = json.loads((ROOT/'data/manifests/dataset_manifest.json').read_text(encoding='utf-8'))
    for item in manifest['files']:
        path = ROOT/item['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==item['sha256'], f'Checksum mismatch: {path.name}'
        assert len(read_events(path))==300
    results = ROOT/'experiments/results_manifest.json'
    if results.exists():
        for name, checksum in json.loads(results.read_text(encoding='utf-8'))['files'].items():
            assert hashlib.sha256((ROOT/'experiments'/name).read_bytes()).hexdigest()==checksum, name
    environment = {'python':sys.version,'platform':platform.platform(),'packages':{name:importlib.metadata.version(name) for name in ['Django','pandas','numpy','scipy','matplotlib','pytest','pytest-django']},'datasets_verified':len(manifest['files']),'results_manifest_verified':results.exists()}
    (ROOT/'docs/environment.json').write_text(json.dumps(environment,indent=2),encoding='utf-8')
    print(json.dumps(environment,indent=2))

if __name__=='__main__':
    verify()

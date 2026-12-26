import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from experiments.generate_events import generate_all
manifest = generate_all()
print(f"Generated {len(manifest['files'])} datasets, 300 synthetic events each; manifest written.")

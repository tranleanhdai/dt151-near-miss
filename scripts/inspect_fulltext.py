import json
import sys
from pathlib import Path
BASE=Path(__file__).resolve().parent.parent/'literature/review/fulltexts'
if len(sys.argv)==1:
    for file in BASE.glob('*.paragraphs.json'):
        rows=json.loads(file.read_text(encoding='utf-8'))
        print(file.stem, len(rows), sum(len(r['text'].split()) for r in rows))
        for section in dict.fromkeys(r['section'] for r in rows):print('  '+section)
else:
    rows=json.loads((BASE/(sys.argv[1]+'.paragraphs.json')).read_text(encoding='utf-8'))
    start=int(sys.argv[2]) if len(sys.argv)>2 else 1
    end=int(sys.argv[3]) if len(sys.argv)>3 else len(rows)
    for r in rows[start-1:end]:print(r['locator']+' | '+r['section']+'\n'+r['text']+'\n')

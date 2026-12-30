"""Produce a page-located reading aid; a cue hit is not an open question."""
import json
from pathlib import Path
import re

corpus = json.loads(Path('threads/auslander-questions/CORPUS.json').read_text())
cue = re.compile(r'conjectur\w*|\bquestions?\b|\bproblems?\b|not know|unknown|unresolved|it would be|we would|remains open|we ask|unsolved', re.I)
rows = []
for item in corpus['files']:
    if not item['full_text'] or item['kind'] == 'contents-only':
        continue
    bits = re.split(r'===== PAGE (\d+) / \d+ =====', Path(item['full_text']).read_text())
    for i in range(1, len(bits), 2):
        page = re.sub(r'\s+', ' ', bits[i+1]).strip()
        intervals = []
        for m in cue.finditer(page):
            start, end = max(0, m.start()-180), min(len(page), m.end()+600)
            if intervals and start <= intervals[-1][1]:
                intervals[-1][1] = max(intervals[-1][1], end)
            else:
                intervals.append([start, end])
        if intervals:
            rows.append({'file': item['id'], 'page': int(bits[i]),
                         'contexts': [page[a:b] for a,b in intervals]})
out = Path('data/auslander-questions/source-cues.json')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({'method': 'Case-insensitive cue scan of whitespace-normalized page-delimited derivatives; no claim of exhaustive question recognition.', 'pages': rows}, ensure_ascii=False, indent=2)+'\n')
print(f'{len(rows)} pages with cues; {out}')

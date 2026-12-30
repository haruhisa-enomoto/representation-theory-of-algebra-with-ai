"""Prepare missing text with repository tooling; checkpoint after each source."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.reference_utils import slugify

parser = argparse.ArgumentParser()
parser.add_argument('ids', nargs='+')
args = parser.parse_args()
path = Path('threads/auslander-questions/CORPUS.json')
corpus = json.loads(path.read_text())
for row in corpus['files']:
    if row['id'] not in args.ids or row['full_text']:
        continue
    slug = slugify(row['item_id'].split(':', 1)[1])
    candidates = [Path(f'references/derived/text/{slug}.ocr.metadata.json'),
                  Path(f'references/derived/text/{slug}.metadata.json')]
    result_path = next((p for p in candidates if p.exists()), None)
    if result_path is None:
        cmd = ['uv', 'run', 'python', 'tools/prepare_reference.py', row['local'], '--slug', slug]
        print('PREPARE', row['id'], row['source'], flush=True)
        subprocess.run(cmd, check=True, stdout=sys.stdout, stderr=sys.stderr)
        result_path = next((p for p in candidates if p.exists()), None)
    if result_path is None:
        raise RuntimeError(f'Preparation returned no metadata for {row["id"]}')
    meta = json.loads(result_path.read_text())
    if len(meta['source_pages']) != row['pages']:
        raise RuntimeError(f'Incomplete derivative for {row["id"]}')
    row['full_text'] = meta['output_text']
    row['derivatives'].append({'text':meta['output_text'],'metadata':str(result_path),'pages':meta['source_pages']})
    path.write_text(json.dumps(corpus,ensure_ascii=False,indent=2)+'\n')
    print('COMPLETE',row['id'],flush=True)

"""Import Maurice Auslander's Benson corpus; retain originals and reuse derivatives.

Run from the repository root with uv run. This is an inventory/import operation,
not a certificate that all questions in each work have been found.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.prepare_reference import pdf_has_usable_text, pdf_page_count, prepare

BENSON = Path('local literature archive')
THREAD = Path('threads/auslander-questions')
EXCLUDED = {
    'auslander_b': 'Bernice Auslander, not Maurice',
    'auslander_j': 'Joe Auslander, not Maurice',
    'auslander_l': 'Louis Auslander, not Maurice',
    'auslander-brezin': 'Louis Auslander and Jonathan Brezin',
    'auslander-mackenzie': 'Louis Auslander and Robert E. MacKenzie',
    'auslander-tolimieri': 'Louis Auslander and Richard Tolimieri',
    'auslander-tolimieri-winograd': 'Louis Auslander, Richard Tolimieri, Shmuel Winograd',
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare-native', action='store_true')
    args = parser.parse_args()
    if (THREAD / 'CORPUS.json').exists():
        raise SystemExit('Initial import already recorded; use prepare_corpus.py for missing text. Do not overwrite the enriched corpus manifest.')
    now = datetime.now().astimezone().isoformat(timespec='seconds')
    folders = []
    for tree in ('maths-papers', 'maths-otherbooks'):
        for bucket in os.scandir(BENSON / tree):
            if bucket.is_dir():
                for entry in os.scandir(bucket.path):
                    if 'auslander' in entry.name.lower() and entry.is_dir():
                        folders.append(Path(entry.path))

    derivatives = {}
    for path in Path('references/derived/text').glob('*.metadata.json'):
        try:
            meta = json.loads(path.read_text())
        except (ValueError, OSError):
            continue
        sha = meta.get('source_sha256')
        text = meta.get('output_text')
        if sha and text and Path(text).is_file():
            derivatives.setdefault(sha, []).append({
                'text': text, 'metadata': str(path),
                'pages': meta.get('source_pages', meta.get('pages_extracted', [])),
            })

    files, exclusions = [], []
    for folder in sorted(folders):
        for source in sorted(folder.rglob('*')):
            if not source.is_file() or source.suffix.lower() not in ('.pdf', '.djvu', '.djv'):
                continue
            if folder.name in EXCLUDED:
                exclusions.append({'source': str(source.relative_to(BENSON)), 'reason': EXCLUDED[folder.name]})
                continue
            rel = source.relative_to(BENSON)
            slug = 'benson-' + re.sub(r'[^a-z0-9]+', '-', folder.name.lower() + '-' + source.stem.lower()).strip('-')
            item = Path('references/items/papers') / slug
            dest = item / 'original' / source.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            if dest.exists():
                if hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
                    raise RuntimeError(f'Existing imported file differs: {dest}')
            else:
                shutil.copy2(source, dest)
            pages = pdf_page_count(dest) if source.suffix.lower() == '.pdf' else None
            meta_path = item / 'item.json'
            if not meta_path.exists():
                meta = {
                    'schema_version': 2, 'id': 'paper:' + slug, 'kind': 'paper', 'key': slug,
                    'bibliographic_identity': {'authors': [], 'title': source.stem.replace('-', ' '), 'year': None,
                        'arxiv_id': None, 'doi': None, 'venue': None, 'keywords': [], 'msc': [],
                        'abstract': None, 'persistent_identifier': None,
                        'exact_version': 'Benson archive file; retyped' if 'retyped' in source.stem else 'Benson archive file'},
                    'metadata_provenance': {'title': 'archive filename: requires bibliographic verification'},
                    'checked_at': now, 'item_path': str(item.relative_to('references')),
                    'source_origin': {'collection': 'Benson', 'path': str(source)},
                    'resources': {'pdf': {'path': str(dest.relative_to('references')), 'sha256': digest, 'bytes': dest.stat().st_size}},
                }
                meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2)+'\n')
            derivs = derivatives.get(digest, [])
            full = next((d for d in derivs if pages and len(set(d['pages'])) == pages), None)
            auxiliary = 'toc' in source.stem.lower()
            book = source.name == 'representation-theory-of-Artin-algebras.pdf' or folder.name == 'auslander-bridger'
            if full is None and args.prepare_native and pages and pdf_has_usable_text(dest, list(range(1, pages+1))):
                result = prepare(dest, slug=slug, invocation=['uv run python experiments/auslander-questions/import_benson_corpus.py --prepare-native'])
                full = {'text': result['text'], 'metadata': result['metadata'], 'pages': result['pages']}
                derivs.append(full)
                derivatives[digest] = derivs
            files.append({'id': f'AUS-F{len(files)+1:03}', 'source': str(rel), 'local': str(dest),
                'item_id': 'paper:'+slug, 'sha256': digest, 'pages': pages,
                'kind': 'contents-only' if auxiliary else ('book' if book else 'paper'),
                'derivatives': derivs, 'full_text': full['text'] if full else None,
                'question_audit': 'pending'})
            print(files[-1]['id'], source.name, pages, 'text' if full else 'needs text', flush=True)
    THREAD.mkdir(parents=True, exist_ok=True)
    out = {'date': now, 'agent': 'codex', 'archive_root': str(BENSON),
           'discovery': 'Author-directory-name scan at depth two in maths-papers and maths-otherbooks; all matching directories traversed.',
           'files': files, 'excluded_files': exclusions}
    (THREAD/'CORPUS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'files':len(files),'excluded':len(exclusions),'pages':sum(f['pages'] or 0 for f in files),
          'full_text':sum(bool(f['full_text']) for f in files)}),flush=True)


if __name__ == '__main__':
    main()

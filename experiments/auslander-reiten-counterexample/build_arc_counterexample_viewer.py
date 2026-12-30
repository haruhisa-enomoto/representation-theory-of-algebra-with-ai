"""Build a self-contained, offline viewer from the two tracked ARC lists.

This is presentation tooling, not an algebra computation. No local data/ files,
QPA installation, JavaScript package manager, CDN, or web server is required.
"""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / 'results/auslander-reiten-counterexample'
ASSETS = Path(__file__).with_name('arc-viewer')


def dataset():
    algebra_path = RESULTS / 'arc-expanded-bound-quiver.md'
    module_path = RESULTS / 'arc-expanded-witness.md'
    algebra = algebra_path.read_text()
    module = module_path.read_text()
    vertices = re.search(r'^Vertices: (.*)\.$', algebra, re.M).group(1).split(', ')
    assert vertices == re.search(r'^Vertices: (.*)\.$', module, re.M).group(1).split(', ')
    dimensions = list(map(int, re.search(r'^Dimension vector: (.*)\.$', module, re.M).group(1).split(', ')))
    assert dimensions == [26, 30, 40, 13, 0, 0, 0, 1]
    blocks = re.findall(r'```text\n(.*?)\n```', algebra, re.S)
    assert len(blocks) == 2
    arrows = []
    for line in blocks[0].splitlines():
        match = re.fullmatch(r'(\w+): (\w+) -> (\w+)', line)
        assert match is not None
        name, source, target = match.groups()
        assert source in vertices and target in vertices
        arrows.append({'name': name, 'source': source, 'target': target})
    by_name = {a['name']: a for a in arrows}
    assert len(arrows) == len(by_name) == 43
    relations = []
    for index, line in enumerate(blocks[1].splitlines(), 1):
        terms, endpoints = [], set()
        for term in line.replace(' - ', ' + -').split(' + '):
            sign = -1 if term.startswith('-') else 1
            word = term.removeprefix('-').split('*')
            coefficient = sign * int(word.pop(0)) if word[0].isdigit() else sign
            assert coefficient and len(word) >= 2 and all(n in by_name for n in word)
            source = current = by_name[word[0]]['source']
            for name in word:
                a = by_name[name]
                assert current == a['source']
                current = a['target']
            endpoints.add((source, current))
            terms.append({'coefficient': str(coefficient), 'word': word})
        assert len(endpoints) == 1
        source, target = endpoints.pop()
        layer = source[0] if source[0] == target[0] else 'B'
        relations.append({'id': f'R{index}', 'index': index, 'source': source,
                          'target': target, 'layer': layer, 'terms': terms})
    assert len(relations) == 106
    assert Counter(r['layer'] for r in relations) == {'L': 31, 'U': 31, 'B': 44}
    blocks = re.findall(r'```text\n(.*?)\n```', module, re.S)
    assert len(blocks) == 1
    active = None
    matrix_names = []
    seen = set()
    for line in blocks[0].splitlines():
        if active is None:
            match = re.fullmatch(r'(\w+): (\w+) -> (\w+); shape (\d+) x (\d+)', line)
            assert match is not None
            name, source, target, rows, cols = match.groups()
            assert name in by_name and name not in matrix_names
            matrix_names.append(name)
            active = by_name[name]
            assert (active['source'], active['target']) == (source, target)
            rows, cols = int(rows), int(cols)
            assert [rows, cols] == [dimensions[vertices.index(source)], dimensions[vertices.index(target)]]
            active.update(rows=rows, cols=cols, entries=[])
            seen = set()
        elif line == 'end':
            active = None
        else:
            row, col, value = line.split()
            row, col, value = int(row), int(col), Fraction(value)
            assert 1 <= row <= active['rows'] and 1 <= col <= active['cols']
            assert value and (row, col) not in seen
            seen.add((row, col))
            active['entries'].append([row, col, str(value)])
    assert active is None and matrix_names == list(by_name)
    assert sum(len(a['entries']) for a in arrows) == 439
    return {'field': 'Q', 'algebra_dimension': 7708, 'module_dimension': 110,
            'matrix_convention': 'Column vectors; one-based sparse indices. An arrow s->t acts from Z_t to Z_s.',
            'path_convention': 'Traversal order; a*b means first a, then b.',
            'evidence_scope': 'Finite presentation and matrix certificates over Q; all-degree ARC and identification retain proved/agent status. This viewer is not an Ext computation.',
            'vertices': [{'id': v, 'dimension': d} for v, d in zip(vertices, dimensions, strict=True)],
            'arrows': arrows, 'relations': relations,
            'sources': [{'path': str(p.relative_to(ROOT)), 'sha256': sha256(p.read_bytes()).hexdigest()}
                        for p in [algebra_path, module_path]]}


def build():
    html = (ASSETS / 'page.html').read_text()
    substitutions = {'@@STYLE@@': (ASSETS / 'style.css').read_text(),
                     '@@SCRIPT@@': (ASSETS / 'app.js').read_text(),
                     '@@DATA@@': json.dumps(dataset(), separators=(',', ':')).replace('<', '\\u003c')}
    for token, value in substitutions.items():
        assert html.count(token) == 1
        html = html.replace(token, value)
    assert not re.search(r'@@\w+@@', html)
    assert not re.search(r'<(?:script|link)\b[^>]*(?:src|href)=["\']https?://', html)
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=RESULTS / 'arc-counterexample-viewer.html')
    parser.add_argument('--check', action='store_true', help='Check the existing generated artifact without rewriting it')
    args = parser.parse_args()
    html = build()
    if args.check:
        assert args.output.read_text() == html, 'Viewer is stale; regenerate it.'
        print('PASS: self-contained HTML matches both tracked lists and viewer sources.')
    else:
        args.output.write_text(html)
        print(f'Wrote {args.output} ({len(html.encode())} bytes).')


if __name__ == '__main__':
    main()

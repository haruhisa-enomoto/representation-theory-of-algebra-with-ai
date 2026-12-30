"""Exact degree-two-pattern census and QPA checks for FDA23-043.

Run from the repository root with uv run python and --output PATH.
The integer census is independent of the coefficient field. QPA uses Q.
"""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from itertools import permutations, product
from pathlib import Path

import qpa


VERTICES = range(3)
EDGES = [(i, j) for i in VERTICES for j in VERTICES if i != j]
PERMUTATIONS = list(permutations(VERTICES))


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def determinant(a, d):
    out = [0] * 7
    for p in PERMUTATIONS:
        term = [1]
        for i in VERTICES:
            term = multiply(term, [int(i == p[i]), a[i][p[i]], d[i][p[i]]])
        sign = (-1) ** sum(p[i] > p[j] for i in VERTICES for j in VERTICES if i < j)
        for i, coefficient in enumerate(term):
            out[i] += sign * coefficient
    return out


def canonical(a, d):
    return min(
        tuple(a[p[i]][p[j]] for i in VERTICES for j in VERTICES)
        + tuple(d[p[i]][p[j]] for i in VERTICES for j in VERTICES)
        for p in PERMUTATIONS
    )


def census():
    patterns = {}
    tested = passed = 0
    for mask in product(range(2), repeat=6):
        a = [[0] * 3 for _ in VERTICES]
        for (i, j), bit in zip(EDGES, mask):
            a[i][j] = bit
        paths = [[sum(a[i][h] * a[h][j] for h in VERTICES) for j in VERTICES] for i in VERTICES]
        for ds in product(*(range(paths[i][j] + 1) for i in VERTICES for j in VERTICES)):
            tested += 1
            d = [list(ds[3 * i:3 * i + 3]) for i in VERTICES]
            if determinant(a, d) != [1, 0, 0, 0, 0, 0, 0]:
                continue
            passed += 1
            patterns[canonical(a, d)] = {
                'arrows': a, 'degree_two': d,
                'dimension': 3 + sum(mask) + sum(ds),
                'mixing_vertices': [i for i in VERTICES if paths[i][i] == 2 and d[i][i] == 1],
            }
    assert (tested, passed, len(patterns)) == (3473, 229, 41)
    return tested, passed, list(patterns.values())


def check_mixed(pattern):
    a, d = pattern['arrows'], pattern['degree_two']
    assert len(pattern['mixing_vertices']) == 1
    c = pattern['mixing_vertices'][0]
    quadratics = [(i, h, j) for i, h, j in product(VERTICES, repeat=3) if a[i][h] and a[h][j]]
    orientations = []
    for h in VERTICES:
        if not (a[c][h] and a[h][c]):
            continue
        tips = {p for p in quadratics if d[p[0]][p[2]] == 0} | {(c, h, c)}
        normal_cubics = [
            p for p in product(VERTICES, repeat=4)
            if all(a[p[i]][p[i + 1]] for i in range(3))
            and p[:3] not in tips and p[1:] not in tips
        ]
        if not normal_cubics:
            orientations.append((c, h, c))
    assert len(orientations) == 1

    field = qpa.Field.rational()
    edges = [(i, j) for i, j in EDGES if a[i][j]]
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver(
        ['0', '1', '2'], [(str(i), str(j), f'a{i}{j}') for i, j in edges]))
    arrows = {(i, j): path_algebra.generator(f'a{i}{j}') for i, j in edges}
    relations = []
    for i, j in product(VERTICES, repeat=2):
        paths = [arrows[i, h] * arrows[h, j] for h in VERTICES if a[i][h] and a[h][j]]
        if d[i][j] == 0:
            relations.extend(paths)
        elif len(paths) == 2 and d[i][j] == 1:
            relations.append(paths[0] - paths[1])
    algebra = path_algebra.quotient(relations)
    assert int(algebra.dimension()) == pattern['dimension']
    assert algebra.loewy_length == 3
    pds = [s.projective_dimension(4) for s in algebra.simple_modules()]
    assert None not in pds and sorted(pds) == [2, 3, 4]
    return dict(pattern, leading_mixed_path=orientations[0], simple_projective_dimensions_over_Q=pds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    tested, passed, patterns = census()
    mixed = [check_mixed(p) for p in patterns if p['mixing_vertices']]
    assert len(mixed) == 4
    result = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'python': platform.python_version(), 'engine': 'qpa-rust',
        'engine_version': importlib.metadata.version('qpa-rust'),
        'field': 'Q for module checks; integer combinatorial census',
        'module_side': 'right', 'path_multiplication': 'traversal order',
        'labelled_patterns_tested': tested, 'determinant_one_patterns': passed,
        'canonical_patterns': patterns, 'mixed_patterns': mixed,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('labelled_patterns_tested', 'determinant_one_patterns', 'engine_version')}))
    print(f'41 canonical patterns, four mixed cases checked; output: {args.output}')


if __name__ == '__main__':
    main()

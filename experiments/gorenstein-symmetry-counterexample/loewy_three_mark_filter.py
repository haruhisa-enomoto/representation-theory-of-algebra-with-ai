"""Test small right-module markings on two-vertex radical-cube-zero monomial algebras."""

from __future__ import annotations

from collections import Counter
from importlib.metadata import version
from itertools import product
from pathlib import Path
import argparse
import json
import sys

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.ar_knitting_qpa import isomorphism_class_index


def matrices(s, t):
    for entries in product((0, 1), repeat=s * t):
        yield [list(entries[i*t:(i+1)*t]) for i in range(s)]


def nonzero_matrix(value):
    return any(any(row) for row in value)


def representations(arrows):
    for dims in ((1, 1), (1, 2), (2, 1)):
        choices = []
        for a, b, _ in arrows:
            s, t = dims[a], dims[b]
            if a != b:
                choices.append(list(matrices(s, t)))
            elif s == 2:
                choices.append([[[0, 0], [0, 0]], [[0, 1], [0, 0]]])
            else:
                choices.append([[[0]]])
        for action in product(*choices):
            if not any(nonzero_matrix(m) for (a, b, _), m in zip(arrows, action) if a != b):
                continue
            yield dims, [(name, m) for (_, _, name), m in zip(arrows, action) if nonzero_matrix(m)]


def syzygy_closure(seeds):
    modules = []
    for m in seeds:
        if isomorphism_class_index(modules, m) is None:
            modules.append(m)
    next_indices = []
    i = 0
    while i < len(modules):
        syzygy = modules[i].first_syzygy()
        next_row = set()
        if not syzygy.is_zero:
            for summand in syzygy.decompose():
                j = isomorphism_class_index(modules, summand)
                if j is None:
                    j = len(modules)
                    modules.append(summand)
                next_row.add(j)
        next_indices.append(next_row)
        i += 1
    return modules, next_indices


def test_finite_cone(algebra, projectives, mark, mult):
    simples = algebra.simple_modules()
    modules, graph = syzygy_closure(simples + [mark])
    mark_id = isomorphism_class_index(modules, mark)
    current = {isomorphism_class_index(modules, s) for s in simples}
    for _ in modules:
        current = {y for x in current for y in graph[x]}
    # Precisely the labels reachable after arbitrarily many steps: once a path
    # has the graph's length, some point of it lies on a cycle.
    late = set(current)
    seen = set()
    queue = list(current)
    while queue:
        x = queue.pop()
        if x in seen:
            continue
        seen.add(x)
        late.update(graph[x])
        queue.extend(graph[x] - seen)
    mark_paths = set()
    queue = [mark_id]
    while queue:
        x = queue.pop()
        if x in mark_paths:
            continue
        mark_paths.add(x)
        queue.extend(graph[x] - mark_paths)
    current = {mark_id}
    for _ in modules:
        current = {y for x in current for y in graph[x]}
    if not current:
        return 'finite_mark'
    for x in sorted(late | mark_paths):
        n = modules[x].ext1_dimension(mark)
        if modules[x].ext1_dimensions(projectives) != [n * m for m in mult]:
            return 'failed_full_dimensions'
    return 'passed_full_dimensions'


def test_presentation(k, arrows, preps, mask, index, stats):
    names = [a[2] for a in arrows]
    quiver = qpa.Quiver.indexed(2, [(i + 1, j + 1, name) for i, j, name in arrows])
    paths = qpa.PathAlgebra(k, quiver)
    gens = [paths.generator(n) for n in names]
    length2 = [(i, j) for i, a in enumerate(arrows) for j, b in enumerate(arrows) if a[1] == b[0]]
    allowed = {p for b, p in enumerate(length2) if (mask >> b) & 1}
    relations = [gens[i] * gens[j] for i, j in length2 if (i, j) not in allowed]
    relations.extend(gens[i] * gens[j] * gens[t] for i, j in allowed for s, t in allowed if s == j)
    algebra = paths.quotient(relations)
    projectives = algebra.indecomposable_projectives()
    known_good = [p.injective_dimension(2) is not None for p in projectives]
    stats['algebras'] += 1
    if all(known_good):
        stats['all_good_within_two'] += 1
        return
    seen = []
    for dims, action in preps:
        try:
            v = algebra.module_from_integer_matrices(list(dims), action)
        except qpa.RelationNotSatisfiedError:
            continue
        if v.hom_dimension_to(v) != 1 or isomorphism_class_index(seen, v) is not None:
            continue
        seen.append(v)
        stats['brick_inputs'] += 1
        m = [v.hom_dimension_to(p) for p in projectives]
        if not any(m) or any(n and good for n, good in zip(m, known_good)):
            continue
        stats['possible_support'] += 1
        ext = v.ext1_dimension(v)
        if v.ext1_dimensions(projectives) != [ext*n for n in m]:
            continue
        stats['passed_ext1'] += 1
        outcome = test_finite_cone(algebra, projectives, v, m)
        stats[outcome] += 1
        if outcome == 'passed_full_dimensions':
            print('passed', index, mask, sorted((names[i], names[j]) for i,j in allowed), dims, action, m, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('shape', type=int, choices=range(4))
    parser.add_argument('--first', type=int, default=1)
    parser.add_argument('--last', type=int, help='exclusive mask upper bound')
    args = parser.parse_args()
    arrows = [(0, 1, 'a'), (1, 0, 'b'), (0, 0, 'x')]
    if args.shape in (1, 3):
        arrows.append((1, 1, 'y'))
    if args.shape in (2, 3):
        arrows.append((0, 1, 'c'))
    preps = list(representations(arrows))
    n2 = sum(a[1] == b[0] for a in arrows for b in arrows)
    field, stats = qpa.Field.prime(2), Counter()
    stop = min(args.last or 2**n2, 2**n2)
    for mask in range(args.first, stop):
        test_presentation(field, arrows, preps, mask, args.shape, stats)
    print(json.dumps({
        'field': 'GF(2)', 'qpa-rust': version('qpa-rust'), 'modules': 'right',
        'shape': args.shape, 'first_mask': args.first, 'exclusive_stop': stop,
        'counts': dict(stats),
    }, sort_keys=True), flush=True)

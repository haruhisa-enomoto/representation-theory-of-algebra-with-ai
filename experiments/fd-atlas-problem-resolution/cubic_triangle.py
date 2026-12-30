"""Classify the one-zero-rotation cubic stratum on a doubled directed triangle.

Presentation enumeration is combinatorial; quotient bases and resolutions use QPA.
The output checkpoints completed cases and resumes by exact presentation.
"""

import argparse
import importlib.metadata
import itertools
import json
from collections import Counter
from datetime import datetime
from functools import reduce
from operator import mul
from pathlib import Path

import qpa
import sympy as sp


LETTERS = ['ab', 'cd', 'ef']
CYCLES = {
    ('ace', 'acf', 'ade', 'bcf', 'deb', 'dfb', 'ebc', 'fad'):
        ['bc', 'f', 'ad', 'e'],
    ('ace', 'acf', 'bce', 'bde', 'cfb', 'dea', 'fad', 'fbd'):
        ['cf', 'b', 'de', 'a'],
}


def presentations():
    triples = [''.join(x) for x in itertools.product(*LETTERS)]
    words2 = {a+b for i in range(3) for a in LETTERS[i] for b in LETTERS[(i+1) % 3]}
    words3 = {w[j:]+w[:j] for w in triples for j in range(3)}
    symmetries = []
    for rot in range(3):
        for choices in itertools.product([0, 1], repeat=3):
            symmetries.append({a: LETTERS[(i+rot) % 3][j ^ choices[i]]
                               for i in range(3) for j, a in enumerate(LETTERS[i])})
    classes = Counter()
    for choices in itertools.product(range(3), repeat=8):
        zero = frozenset(w[i:]+w[:i] for w, i in zip(triples, choices))
        edges = [(w[:2], w[1:]) for w in words3-zero]
        remaining = set(words2)
        while remaining:
            sources = {v for v in remaining
                       if not any(y == v and x in remaining for x, y in edges)}
            if not sources:
                break
            remaining -= sources
        if remaining:
            continue
        key = min(tuple(sorted(''.join(s[a] for a in w) for w in zero))
                  for s in symmetries)
        classes[key] += 1
    assert sum(classes.values()) == 3063 and len(classes) == 140
    return classes


def algebra_for(relations):
    quiver = qpa.Quiver(['0', '1', '2'],
                        [(str(i), str((i+1) % 3), a)
                         for i, arrows in enumerate(LETTERS) for a in arrows])
    path_algebra = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    return path_algebra.quotient([
        reduce(mul, (path_algebra.generator(a) for a in w)) for w in relations])


def check_cycle(algebra, cycle):
    def path(w):
        return reduce(mul, (algebra.generator(a) for a in w))
    checks = []
    for u, v in zip(cycle, cycle[1:] + cycle[:1]):
        assert not path(u).is_zero and not path(v).is_zero
        assert path(u+v).is_zero
        for j in range(1, len(v)):
            assert not path(u+v[:j]).is_zero
        checks.append({'source': u, 'minimal_right_annihilator': v})
    return checks


def evaluate(relations):
    algebra = algebra_for(relations)
    basis = algebra.canonical_basis()
    z = sp.Symbol('z')
    cartan = sp.zeros(3)
    maximum_length = 0
    for element in basis:
        path, _ = element.representative.terms[0]
        cartan[int(path.source), int(path.target)] += z**path.length
        maximum_length = max(maximum_length, path.length)
    determinant = sp.expand(cartan.det())
    row = {'dimension': len(basis), 'loewy_length': maximum_length+1,
           'graded_determinant': str(determinant)}
    if determinant != 1:
        row.update(global_dimension='infinite', reason='graded Euler obstruction')
    elif relations in CYCLES:
        row.update(global_dimension='infinite', reason='principal-ideal syzygy cycle',
                   cycle_checks=check_cycle(algebra, CYCLES[relations]))
    else:
        # Six is an optimization budget, not a coverage cap. Retry to completion.
        bound = 6
        while True:
            value = algebra.global_dimension_bounded(bound)
            if value != 'exceeds_bound':
                break
            bound *= 2
        if value == 'infinity':
            raise RuntimeError('Unexpected infinite case: explicit evidence required')
        row.update(global_dimension=int(value), reason='QPA simple resolutions')
    return row


def summarize(rows):
    finite = [row for row in rows if isinstance(row['global_dimension'], int)]
    return {
        'presentations_considered': 3**8,
        'finite_dimensional_presentations': sum(r['multiplicity'] for r in rows),
        'finite_dimensional_symmetry_classes': len(rows),
        'finite_global_dimension_classes': len(finite),
        'finite_global_dimension_presentations': sum(r['multiplicity'] for r in finite),
        'global_dimension_distribution_classes': dict(sorted(Counter(r['global_dimension'] for r in finite).items())),
        'global_dimension_distribution_presentations': dict(sorted(Counter({d: sum(r['multiplicity'] for r in finite if r['global_dimension'] == d) for d in {r['global_dimension'] for r in finite}}).items())),
        'maximum_finite_gldim': max(r['global_dimension'] for r in finite),
        'maximum_dimension_among_finite_gldim': max(r['dimension'] for r in finite),
        'maximum_loewy_length_among_finite_gldim': max(r['loewy_length'] for r in finite),
        'infinite_gldim_reasons_classes': dict(Counter(r['reason'] for r in rows if r['global_dimension'] == 'infinite')),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--verify-extension', action='store_true',
                        help='Verify the 209-dimensional longer-relation example only')
    args = parser.parse_args()
    output = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
              'sympy_version': sp.__version__, 'field': 'Q', 'module_side': 'right',
              'path_multiplication': 'traversal order', 'rows': []}
    if args.verify_extension:
        relations = ('ace', 'acf', 'ade', 'adfbce', 'bde', 'ceb', 'cfb', 'fad', 'fbd')
        row = {'relations': list(relations), **evaluate(relations)}
        assert (row['dimension'], row['global_dimension'], row['loewy_length']) == (209, 6, 17)
        output.update(scope='One longer-relation example on the doubled triangle', rows=[row])
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, indent=2)+'\n')
        print(json.dumps(output, indent=2))
        return
    classes = presentations()
    cached = {}
    if args.output.exists():
        old = json.loads(args.output.read_text())
        assert old['field'] == 'Q' and old['module_side'] == 'right'
        cached = {tuple(r['relations']): r for r in old['rows']}
        output['initial_computation_date'] = old.get('initial_computation_date', old['date'])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for i, (relations, multiplicity) in enumerate(sorted(classes.items())):
        row = cached.get(relations)
        if row is None:
            row = {'relations': list(relations), 'multiplicity': multiplicity,
                   **evaluate(relations)}
            print(json.dumps({'case': i, **row}), flush=True)
        assert row['multiplicity'] == multiplicity
        assert isinstance(row['global_dimension'], int) or row['global_dimension'] == 'infinite'
        output['rows'].append(row)
        args.output.write_text(json.dumps(output, indent=2)+'\n')
    output['summary'] = summarize(output['rows'])
    args.output.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(output['summary'], indent=2))


if __name__ == '__main__':
    main()

"""Verify the finite path witnesses in the Badkobeh--Ochem trace obstruction.

Word factors generate presentations; all quotient and path checks use QPA.
The unbounded-family assertion uses the paper's conjugacy-avoidance theorem.
"""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from functools import reduce
from operator import mul
from pathlib import Path

import qpa

F = dict(zip('01234', ['01203', '0124', '0120323', '01240324', '01240323']))
G = dict(zip('01234', ['abcdeacd', 'abcdbecd', 'abcdeacdbe',
                      'abcdbecdeacdbecd', 'abcdbecdeacdbe']))
ARROWS = ['ab', 'ac', 'bc', 'be', 'cd', 'da', 'db', 'de', 'ea', 'ec']
CYCLES = {1: ['ac', 'cd', 'da'],
          2: ['ab', 'be', 'eac', 'cd', 'dab', 'bc', 'cda'],
          3: ['be', 'eac', 'cde', 'eab']}


def language(maximum):
    """Exact finite factors, using occurrence closure and two image blocks."""
    letters, pairs = {'0'}, set()
    while True:
        new_letters = letters | set(''.join(F[x] for x in letters))
        new_pairs = pairs | {s[i:i+2] for x in letters for s in [F[x]]
                             for i in range(len(s)-1)}
        new_pairs |= {F[x][-1]+F[y][0] for x, y in pairs}
        if (new_letters, new_pairs) == (letters, pairs):
            break
        letters, pairs = new_letters, new_pairs
    h = dict(G)
    depth = 0
    while min(map(len, h.values())) < maximum:
        h = {x: ''.join(h[c] for c in F[x]) for x in letters}
        depth += 1
    blocks = sorted(h.values()) + [h[x]+h[y] for x, y in sorted(pairs)]
    factors = {n: {s[i:i+n] for s in blocks for i in range(len(s)-n+1)}
               for n in range(1, maximum+1)}
    return factors, {'source_letters': sorted(letters), 'source_pairs': sorted(pairs),
                     'image_depth': depth, 'minimum_image_length': min(map(len, h.values()))}


def presentation(n, factors):
    allowed = {m: factors[m] if m <= n+1 else set() for m in range(1, n+3)}
    relations = set()
    for m in range(3, n+3):
        for w in allowed[m-1]:
            for last in 'abcde':
                v = w+last
                if v[-2:] in ARROWS and v not in allowed[m] and v[1:] in allowed[m-1]:
                    relations.add(v)
    return sorted(relations)


def evaluate(n, factors):
    relations = presentation(n, factors)
    quiver = qpa.Quiver(list('abcde'), [(x, y, x+y) for x, y in ARROWS])
    path_algebra = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    def product(algebra, word):
        return reduce(mul, (algebra.generator(word[i:i+2]) for i in range(len(word)-1)))

    algebra = path_algebra.quotient([product(path_algebra, w) for w in relations])
    basis = algebra.canonical_basis()
    assert len(basis) == sum(len(factors[m]) for m in range(1, n+2))
    assert max(v.representative.terms[0][0].length for v in basis) == n
    cycle = CYCLES[n]
    checks = []
    for u, v in zip(cycle, cycle[1:]+cycle[:1]):
        assert u[-1] == v[0]
        assert not product(algebra, u).is_zero
        assert not product(algebra, v).is_zero
        assert product(algebra, u+v[1:]).is_zero
        for j in range(2, len(v)):
            assert not product(algebra, u+v[1:j]).is_zero
        checks.append({'path_ideal': u, 'minimal_right_annihilator': v,
                       'zero_product': u+v[1:]})
    return {'N': n, 'dimension': len(basis), 'loewy_length': n+1,
            'relations_as_vertex_words': relations, 'cycle_checks': checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    factors, factor_scope = language(5)
    assert sorted(factors[2]) == ARROWS
    # These four absent words and three present words certify that the last
    # cycle survives in every truncation N >= 3, independently of longer factors.
    absent = ['abe', 'beac', 'acde', 'deab']
    present = ['bea', 'eacd', 'cdea']
    for w in absent:
        assert w not in factors[len(w)]
    for w in present:
        assert w in factors[len(w)]
    output = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'engine': 'qpa Python bindings to QPA Rust port',
              'engine_version': importlib.metadata.version('qpa-rust'),
              'python_version': platform.python_version(), 'field': 'Q',
              'module_side': 'right', 'path_multiplication': 'traversal order',
              'encoding': 'A vertex word has one fewer arrows than letters.',
              'source': 'arXiv:1811.08231v1, arxiv-source.tex lines 133-159',
              'quiver_arrows': ARROWS, 'factor_scope': factor_scope,
              'factors_through_length_five': {str(n): sorted(v) for n, v in factors.items()},
              'uniform_cycle_absent_words': absent, 'uniform_cycle_present_words': present,
              'rows': [evaluate(n, factors) for n in (1, 2, 3)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({k: v for k, v in output.items() if k != 'factors_through_length_five'}, indent=2))


if __name__ == '__main__':
    main()

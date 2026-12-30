"""Exact grouped quantum-cube differential algebra and discrepancy for ARC 396."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from importlib.metadata import version
from itertools import product
from pathlib import Path
import argparse
import json
import qpa

def add(vec, term, scalar):
    value = vec.get(term, 0) + scalar
    if value:
        vec[term] = value
    else:
        vec.pop(term, None)

def combine(target, source, scalar):
    for term, coeff in source.items():
        add(target, term, scalar * coeff)

def reduce(vec, basis):
    vec = dict(vec)
    for p in sorted(basis):
        if p in vec:
            combine(vec, basis[p], -vec[p])
    return vec

def insert(basis, vec):
    vec = reduce(vec, basis)
    if not vec:
        return
    lead = min(vec)
    scale = Fraction(1, vec[lead])
    vec = {term: coeff * scale for term, coeff in vec.items()}
    for row in basis.values():
        if lead in row:
            combine(row, vec, -row[lead])
    basis[lead] = vec

def span(rows):
    ans = {}
    for row in rows:
        insert(ans, row)
    return ans

def intersection(left, right):
    # Track L coefficients through elimination of (L+R)/R.
    pivots = {}
    result = {}
    for p, row in left.items():
        image = reduce(row, right)
        coeff = {p: 1}
        for j in sorted(pivots):
            if j in image:
                vec, coordinates = pivots[j]
                scalar = -image[j]
                combine(image, vec, scalar)
                combine(coeff, coordinates, scalar)
        if image:
            j = min(image)
            scale = Fraction(1, image[j])
            pivots[j] = ({a: b * scale for a, b in image.items()},
                         {a: b * scale for a, b in coeff.items()})
        else:
            vec = {}
            for a, b in coeff.items():
                combine(vec, left[a], b)
            insert(result, vec)
    return result

def compute():
    field = qpa.Field.rational()
    pa = qpa.PathAlgebra(field, qpa.Quiver(['e'], [('e', 'e', 'x'), ('e', 'e', 'y')]))
    x, y = (pa.generator(w) for w in ('x', 'y'))
    ring = pa.quotient([x * x, y * y, y * x - (x * y).scale_left(field.element(2))])
    cb = ring.canonical_basis_object()
    elements = cb.basis_vectors
    words = [''.join(p.name for p in a.representative.terms[0][0].walk_or_vertex()) for a in elements]
    factors = {}
    for i, j in product(range(len(words)), repeat=2):
        values = cb.coefficients(elements[i] * elements[j])
        factors[words[i], words[j]] = {w: Fraction(int(c.numerator), int(c.denominator))
                                        for w, c in zip(words, values) if not c.is_zero}

    def length(w):
        return 0 if w == 'e' else len(w)
    def endpoint(path):
        return tuple(v ^ (length(w) % 2) for v, w in zip(*path))
    @cache
    def path_product(left, right):
        if endpoint(left) != right[0]:
            return {}
        a, b, z = left[1]
        c, d, u = right[1]
        if z == u == 'z':
            return {}
        last = 'z' if 'z' in (z, u) else 'e'
        return {(left[0], (s, t, last)): i * j for s, i in factors[a, c].items()
                for t, j in factors[b, d].items()}
    def multiply(a, b):
        result = {}
        for p, i in a.items():
            for q, j in b.items():
                combine(result, path_product(p, q), i * j)
        return result
    def close(gens):
        result = span(gens)
        while True:
            n = len(result)
            for row in list(result.values()):
                for gen in gens:
                    insert(result, multiply(row, gen))
            if len(result) == n:
                return result

    vertices = list(product(range(2), repeat=3))
    groups = [{} for _ in range(4)]
    templates = defaultdict(lambda: defaultdict(dict))
    for v in vertices:
        s = sum(v)
        groups[s][v, ('e', 'e', 'e')] = 1
        for i in range(3):
            d = -1 if v[i] else i
            t = s + (-1 if v[i] else 1)
            sign = (-1) ** sum(v[:i])
            ws = ['e'] * 3
            ws[i] = 'z' if i == 2 else 'y'
            templates[s, t, d]['constant'][v, tuple(ws)] = sign
            if i < 2:
                ws[i] = 'x'
                templates[s, t, d][str(i)][v, tuple(ws)] = -sign
    algebra = close([*groups, *(v for by in templates.values() for v in by.values())])
    # Rebuild each of the two 224-dimensional pair algebras inside the cube.
    tip = {'r': (0, 0), 'p': (1, 0), 'q': (0, 1), 's': (1, 1)}
    elementary = []
    for mode in ('23', '13'):
        def corner(p, w):
            j, z = tip[p]
            bits = (0, j, z) if mode == '23' else (j, 0, z)
            part = ('e', 'z') if w == 'z' else (w, 'e')
            ws = ('e', *part) if mode == '23' else (part[0], 'e', part[1])
            return (bits, ws)
        def gen(*terms):
            return {corner(p, w): c for p, w, c in terms}
        gs = [gen(('r', 'e', 1)), gen(('s', 'e', 1)),
              gen(('p', 'e', 1), ('q', 'e', 1))]
        for p, ws in [('r', 'xyz'), ('q', 'xy'), ('p', 'zx'), ('s', 'x')]:
            gs.extend(gen((p, w, 1)) for w in ws)
        gs.extend((gen(('s', 'y', 1), ('s', 'z', -1)),
                   gen(('p', 'y', 1), ('q', 'z', 1))))
        tip_basis = close(gs)
        assert len(tip_basis) == 28
        vectors = []
        for i, w, row in product(range(2), words, tip_basis.values()):
            vec = {}
            pos = 0 if mode == '23' else 1
            for (vs, ws), c in row.items():
                vs, ws = list(vs), list(ws)
                vs[pos], ws[pos] = i, w
                monomial = (tuple(vs), tuple(ws))
                target = endpoint(monomial)
                sign = (-1) ** (vs[1] * vs[2] + target[1] * target[2]) if mode == '13' else 1
                vec[monomial] = sign * c
            vectors.append(vec)
        elementary.append(span(vectors))
    pair_intersection = intersection(*elementary)
    assert [len(o) for o in elementary] == [224, 224]
    assert len(pair_intersection) == 196 and len(algebra) == 192
    assert all(not reduce(row, pair_intersection) for row in algebra.values())
    quotient = span(reduce(row, algebra) for row in pair_intersection.values())
    dims = defaultdict(int)
    summands = defaultdict(list)
    for lead, row in quotient.items():
        corners = {(sum(v), sum(endpoint((v, ws)))) for v, ws in row}
        assert len(corners) == 1
        cc = next(iter(corners))
        dims[cc] += 1
        summands[cc].append(row)
    def result(s, t):
        vec = {}
        for coeff in templates[s, t, -1].values():
            combine(vec, coeff, 1)
        return vec
    action = {}
    for side in ('left', 'right'):
        ranks = {}
        last = defaultdict(int)
        for degree in (range(4) if side == 'left' else range(3, -1, -1)):
            other = degree + (1 if side == 'left' else -1)
            for fixed in range(4):
                args = (other, degree) if side == 'left' else (degree, other)
                op = result(*args)
                terms = summands[(degree, fixed) if side == 'left' else (fixed, degree)]
                images = [reduce(multiply(op, term) if side == 'left' else multiply(term, op),
                                 algebra) for term in terms]
                assert all(not reduce(img, quotient) for img in images)
                r = len(span(images))
                assert len(terms) == r + last[fixed]
                last[fixed] = r
                if r:
                    ranks[f'{fixed}/{degree}/{other}'] = r
        action[side] = ranks
    return {'field': 'Q', 'engine': f'qpa-rust {version("qpa-rust")}',
            'scope': 'Exact rational subalgebra closure and discrepancy ranks. Independent quantum-coordinate rescaling and the half-index filtration prove the all-degree statements.',
            'pair_subalgebra_dimensions': [len(o) for o in elementary],
            'pair_intersection_dimension': len(pair_intersection),
            'differential_subalgebra_dimension': len(algebra),
            'discrepancy_corners': {f'{i}/{j}': d for (i, j), d in sorted(dims.items())},
            'nonzero_differential_ranks_fixed_source_target': action,
            'source_arc_dimension': 400, 'arc_dimension': 400 - len(quotient)}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    opts = parser.parse_args()
    rendered = json.dumps(compute(), indent=2) + '\n'
    if opts.output:
        opts.output.write_text(rendered)
    else:
        print(rendered, end='')

"""Certify paired-Tor Euler obstructions on 23 named loop quotients.

This tests N_1 over Q, not the finitistic dimensions of these algebras.
QPA owns algebra/module operations; SymPy handles Cartan linear algebra.
"""
from collections import Counter
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import qpa

def build(source, extra):
    field = qpa.Field.rational()
    quiver = qpa.Quiver([str(v) for v in source['vertices']], [tuple(a) for a in source['arrows']])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in source['relations'] + extra:
        r = path.zero()
        for coefficient, word in terms:
            r += path.element(quiver.path(word)).scale_left(field.element(coefficient))
        relations.append(r)
    return path.quotient(relations)

def wedge(a, b):
    if a & b:
        return (0, 0)
    inversions = sum(((b & (1 << i) - 1).bit_count() for i in range(4) if a >> i & 1))
    return (a | b, (-1) ** inversions)

def d0(mask):
    generators = [i for i in range(4) if mask >> i & 1]
    differentials = {0: [(-2, 4, 1)], 1: [(2, 4, 2)], 2: [(-1, 1, 2)], 3: []}
    result = Counter()
    for j, x in enumerate(generators):
        for c, a, b in differentials[x]:
            factors = [1 << y for y in generators[:j]] + [a, b] + [1 << y for y in generators[j + 1:]]
            target, coefficient = (0, c * (-1) ** j)
            for factor in factors:
                target, sign = wedge(target, factor)
                coefficient *= sign
            result[target] += coefficient
    return {a: c for a, c in result.items() if c}

def family_module(algebra, m):
    bases = [[(mask, j) for mask in range(16) if mask.bit_count() == 4 - i for j in range(m + 1)] for i in range(5)]
    positions = [{v: n for n, v in enumerate(b)} for b in bases]
    actions = []
    for i in range(4):
        for x in 'EFHts':
            matrix = [[0] * len(bases[i]) for _ in bases[i + 1]]
            for row, (mask, j) in enumerate(bases[i + 1]):
                if x != 's':
                    target, c = wedge(1 << 'EFHt'.index(x), mask)
                    if c:
                        matrix[row][positions[i][target, j]] += c
                else:
                    for target, c in d0(mask).items():
                        matrix[row][positions[i][target, j]] += c
                    for generator, v, c in [(0, j - 1, j), (1, j + 1, m - j), (2, j, m - 2 * j), (3, j, -m)]:
                        target, sign = wedge(1 << generator, mask)
                        if c and sign:
                            matrix[row][positions[i][target, v]] += sign * c
            actions.append((f'{x}{i}', matrix))
    return algebra.module_from_matrices([len(b) for b in bases], actions)

def extra_relations(poly, side, levels):
    return [[(c, [f'{x}{i}', f'{u}{i}'] if si == 'left' else [f'{u}{i}', f'{x}{i}']) for c, x in poly] for i in levels for u in 'uv' for si in (['left', 'right'] if side == 'both' else [side])]

def dual_columns(algebra, gamma, gamma_source):
    # D(J e_i), with arrow actions dual to left multiplication.
    result = []
    allbases = []
    f = qpa.Field.rational()
    q = algebra.quiver
    p = algebra.original_path_algebra
    basis = [b for b in algebra.canonical_basis() if any((str(x)[0] in 'uv' for x in b.leading_monomial.walk))]

    def key(path):
        return tuple((str(x) for x in path.walk))
    for target in range(5):
        bases = [[b for b in basis if str(b.leading_monomial.source) == str(v) and str(b.leading_monomial.target) == str(target)] for v in range(5)]
        positions = [{key(b.leading_monomial): i for i, b in enumerate(bs)} for bs in bases]
        allbases.append(bases)
        dims = [len(bs) for bs in bases]
        actions = []
        for av, bv, name in gamma_source['arrows']:
            v, w = (int(av), int(bv))
            matrix = [[0] * dims[w] for _ in range(dims[v])]
            arrow = algebra.element(p.element(q.path([name])))
            for j, b in enumerate(bases[w]):
                for word, c in (arrow * b).representative.terms:
                    matrix[positions[v][key(word)]][j] = Fraction(str(c))
            if not dims[v] or not dims[w]:
                continue
            actions.append((name, matrix))
        result.append(gamma.module_from_matrices(dims, actions))
    return (result, allbases)

def functor(algebra, gamma, gamma_source):
    cols, bases = dual_columns(algebra, gamma, gamma_source)
    q = algebra.quiver
    p = algebra.original_path_algebra
    maps = []
    for av, bv, name in gamma_source['arrows']:
        i, j = (int(av), int(bv))
        arrow = algebra.element(p.element(q.path([name])))
        matrices = []
        for v in range(5):
            positions = {tuple((str(x) for x in b.leading_monomial.walk)): n for n, b in enumerate(bases[j][v])}
            matrix = [[0] * len(bases[i][v]) for _ in bases[j][v]]
            for k, b in enumerate(bases[i][v]):
                for word, c in (b * arrow).representative.terms:
                    matrix[positions[tuple((str(x) for x in word.walk))]][k] = Fraction(str(c))
            if not cols[j].dimension_vector[v] or not cols[i].dimension_vector[v]:
                matrix = [[0] * max(1, cols[i].dimension_vector[v]) for _ in range(max(1, cols[j].dimension_vector[v]))]
            matrices.append(matrix)
        maps.append(cols[j].homomorphism_to(cols[i], matrices))

    # D Tor_d(N,J)e_i = Ext^d(N,D(J e_i)); right multiplication
    # on J induces the coefficient-module maps used below.
    def tensor(n, degree=0):
        if degree == 0:
            spaces = [n.hom_basis_with_coefficients_to(c) for c in cols]
        else:
            syz = n.nth_syzygy(degree - 1)
            spaces = [syz.ext1(c) for c in cols]
        dims = [space.dimension for space in spaces]
        actions = []
        for (av, bv, name), t in zip(gamma_source['arrows'], maps):
            i, j = (int(av), int(bv))
            if not dims[i] or not dims[j]:
                continue
            matrix = [[0] * dims[j] for _ in range(dims[i])]
            for k, h in enumerate(spaces[j].basis):
                coeff = spaces[i].coefficients(h.compose(t))
                assert coeff is not None
                for l, c in enumerate(coeff):
                    matrix[l][k] = c
            actions.append((name, matrix))
        return gamma.module_from_matrices(dims, actions)
    return tensor


def module_record(module):
    return {'dimension_vector': module.dimension_vector,
            'arrow_matrices': [[[str(x) for x in row] for row in matrix]
                               for matrix in module.arrow_matrices]}


def isomorphism_record(source, target, expected_hom_dimension):
    basis = source.hom_basis_to(target)
    assert len(basis) == expected_hom_dimension
    # These fixed coefficients are checked, not searched by the verifier.
    witness = source.zero_map_to(target)
    for hom in basis:
        witness = witness + hom
    assert witness.is_isomorphism
    return {'hom_basis_dimension': len(basis), 'coefficients': [1]*len(basis),
            'matrices': [[[str(x) for x in row] for row in matrix]
                         for matrix in witness.vertex_matrices]}



def main():
    import sympy as sp
    input_path = Path('data/openai-homological-counterexample-audit/gamma336-verification.json')
    raw = input_path.read_bytes()
    assert sha256(raw).hexdigest() == '638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b'
    source = json.loads(raw)
    gamma_source = {**source,
                    'arrows': [a for a in source['arrows'] if a[2][0] not in 'uv'],
                    'relations': source['relations'][:45]}
    gamma = build(gamma_source, [])
    assert int(gamma.dimension()) == 80
    assert [s.projective_dimension(4) for s in gamma.simple_modules()] == [0, 1, 2, 3, 4]
    G = sp.Matrix(gamma.cartan_matrix())
    n0, n1 = [family_module(gamma, m) for m in [0, 1]]
    original_F = functor(build(source, []), gamma, gamma_source)
    calibration = [isomorphism_record(n0, original_F(n1, d), 1) for d in [0, 1]]
    cases = [(f'all-{x}', [(1, x)], list(range(4))) for x in 'EFHt']
    cases += [(f'all-s{a:+d}t', [(1, 's'), (a, 't')], list(range(4)))
              for a in [-3, -2, -1, 1, 2, 3]]
    for x, masks in [('E', [15]), ('F', [15]),
                     ('H', [1, 3, 5, 7, 11, 13, 15]),
                     ('t', [1, 3, 7, 15])]:
        cases += [(f'partial-{x}-{mask}', [(1, x)],
                   [i for i in range(4) if mask >> i & 1]) for mask in masks]
    assert len(cases) == 23
    records = []
    for label, poly, levels in cases:
        extra = extra_relations(poly, 'right', levels)
        algebra = build(source, extra)
        F = functor(algebra, gamma, gamma_source)
        tor = [F(n1, d) for d in range(5)]
        assert not tor[0].is_zero and all(t.is_zero for t in tor[2:])
        identification = isomorphism_record(tor[0], tor[1], 1)
        C = sp.Matrix(algebra.cartan_matrix())
        D = G.inv() * (C - G)
        h = sp.Matrix([tor[0].dimension_vector])
        orbit = h * D**5
        assert any(orbit)
        # Finite exact check of the Euler action, including its orientation.
        next_tor = [F(tor[0], d) for d in range(5)]
        next_euler = sp.zeros(1, 5)
        for d, t in enumerate(next_tor):
            next_euler += (-1)**d * sp.Matrix([t.dimension_vector])
        assert next_euler == h * D
        assert all(F(n0, d).is_zero for d in range(5))
        records.append({'label': label, 'relations': extra,
                        'dimension': int(algebra.dimension()),
                        'cartan': algebra.cartan_matrix(),
                        'first_tor_dimensions': [t.dimension_vector for t in tor],
                        'root_module': module_record(tor[0]),
                        'Tor0_to_Tor1': identification,
                        'root_next_tor_dimensions': [t.dimension_vector for t in next_tor],
                        'euler_operator': [[str(x) for x in row] for row in D.tolist()],
                        'root_euler_orbit5': [str(x) for x in orbit],
                        'all_Tor_of_N0_vanish': True})
        print(label, algebra.dimension(), 'N1 obstruction certified', flush=True)
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'backend': 'qpa-rust', 'version': version('qpa-rust'),
              'sympy_version': sp.__version__, 'field': 'Q',
              'convention': 'right modules over the opposite PDF algebra; traversal products',
              'input': str(input_path), 'input_sha256': sha256(raw).hexdigest(),
              'scope': 'N1 on 23 named quotients, including repeats; no findim bound',
              'gamma_cartan': gamma.cartan_matrix(),
              'original_calibration': calibration, 'cases': records}
    out = Path('data/openai-homological-counterexample-audit/gamma336-loop-euler-obstructions.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(out, flush=True)


if __name__ == '__main__':
    main()

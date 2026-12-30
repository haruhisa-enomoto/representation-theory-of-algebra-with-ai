"""Check cyclic-graded and coordinate-generated base reductions of A_336.

QPA supplies the exact quotient, homogeneous basis, products and subspace
images. SymPy performs only Cartan linear algebra. No smaller FDC witness
is asserted; the accompanying note states the precise family obstructions.
"""
from collections import Counter
from datetime import datetime
from fractions import Fraction
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
from importlib.metadata import version
from itertools import product
from math import gcd
from pathlib import Path
import json
import qpa
import sympy as sp

INPUT = Path('data/openai-homological-counterexample-audit/gamma336-verification.json')
EXPECTED_HASH = '638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b'
z = sp.Symbol('z')
h = sp.Matrix([[z**4, 4*z**3, 6*z**2, 4*z, 1]])


def matrix(profile, value):
    result = sp.zeros(5)
    for (i, j, d), n in profile.items():
        result[i, j] += n*value**d
    return result


def acyclic(profile):
    graph = {i: set() for i in range(5)}
    for (i, j, d), n in profile.items():
        if d and n:
            graph[j].add(i)
    try:
        return list(TopologicalSorter(graph).static_order())
    except CycleError:
        return None


def polynomial_test(profile, row):
    C2 = matrix(profile, 2)
    if C2.det():
        value = row.subs(z, 2)*C2.inv()
        if any(x.q != 1 for x in value):
            return {'polynomial': False, 'method': 'nonintegral_at_2',
                    'value': [str(x) for x in value]}
    coords = [sp.cancel(x) for x in row*matrix(profile, z).inv()]
    return {'polynomial': all(len(sp.Poly(sp.denom(x), z).terms()) == 1
                              for x in coords),
            'method': 'rational_functions', 'coordinates': [str(x) for x in coords]}


def profile_record(profile):
    return [[*key, value] for key, value in sorted(profile.items())]


def cyclic_reductions(source, basis):
    profiles, components = {}, {}
    for modulus in range(2, 9):
        for a, b in product(range(modulus), repeat=2):
            if a == b == 0:
                continue
            weights = {'E': a+2*b, 'F': a-2*b, 'H': a, 't': a,
                       's': a, 'u': b, 'v': -b}
            assert all(len({sum(weights[x[0]] for x in word) % modulus
                            for _, word in rel}) == 1 for rel in source['relations'])
            base, parts = Counter(), [Counter() for _ in range(modulus)]
            for elt in basis:
                path = elt.leading_monomial
                word = [str(x) for x in path.walk]
                residue = sum(weights[x[0]] for x in word) % modulus
                key = (int(str(path.source)), int(str(path.target)), path.length)
                if any(x[0] in 'uv' for x in word):
                    parts[residue][key] += 1
                elif residue == 0:
                    base[key] += 1
            nonempty = [r for r, part in enumerate(parts) if part]
            for mask in range(1, 1 << len(nonempty)):
                chosen = [r for j, r in enumerate(nonempty) if mask >> j & 1]
                profile = base.copy()
                for r in chosen:
                    profile.update(parts[r])
                dimension = sum(profile.values())
                if dimension >= 336:
                    continue
                signature = tuple(sorted(profile.items()))
                parameters = {'modulus': modulus, 'a': a, 'b': b, 'residues': chosen}
                if signature not in profiles:
                    test = polynomial_test(profile, h)
                    order = acyclic(profile)
                    assert test['polynomial'] == (order is not None)
                    profiles[signature] = {'parameters': parameters,
                        'dimension': dimension, 'graded_cartan': profile_record(profile),
                        'test': test, 'topological_order': order}
                if profiles[signature]['topological_order'] is not None:
                    continue
                groups = {}
                g = gcd(2*b, modulus)
                for i in range(5):
                    groups.setdefault(a*(4-i) % g, []).append(i)
                for vertices in groups.values():
                    if len(vertices) == 1:
                        continue
                    key = (signature, tuple(vertices))
                    if key in components:
                        continue
                    row = sp.Matrix([[h[i] if i in vertices else 0 for i in range(5)]])
                    test = polynomial_test(profile, row)
                    assert not test['polynomial']
                    components[key] = {'parameters': parameters,
                        'dimension': dimension, 'vertices': vertices,
                        'graded_cartan': profile_record(profile), 'slope_test': test}
        print('cyclic modulus', modulus, 'profiles', len(profiles),
              'component slopes', len(components), flush=True)
    assert len(profiles) == 962 and len(components) == 1222
    assert sum(r['test']['polynomial'] for r in profiles.values()) == 44
    assert sum(r['slope_test']['method'] == 'rational_functions'
               for r in components.values()) == 2
    return list(profiles.values()), list(components.values())


def generated_bases(algebra, source, basis, field):
    """Generate each coordinate base inside A using exact QPA span images."""
    q, p = algebra.quiver, algebra.original_path_algebra
    bydegree = {d: [b for b in basis if b.leading_monomial.length == d]
                for d in range(7)}
    positions = {d: {tuple(str(x) for x in b.leading_monomial.walk): j
                     for j, b in enumerate(bs)} for d, bs in bydegree.items()}
    scalar_algebra = qpa.PathAlgebra(field, qpa.Quiver(['k'], []))
    J = Counter()
    for b in basis:
        path = b.leading_monomial
        if any(str(x)[0] in 'uv' for x in path.walk):
            J[int(str(path.source)), int(str(path.target)), path.length] += 1
    records = []
    for mask in range(31):
        names = [x for j, x in enumerate('EFHts') if mask >> j & 1]
        arrows = [algebra.element(p.element(q.path([name])))
                  for _, _, name in source['arrows'] if name[0] in names]
        previous = bydegree[0]
        profile = J.copy()
        profile.update({(i, i, 0): 1 for i in range(5)})
        for degree in range(1, 5):
            rows = []
            for b in previous:
                for arrow in arrows:
                    if b.leading_monomial.target != arrow.leading_monomial.source:
                        continue
                    value = b*arrow
                    if value.is_zero:
                        continue
                    row = [field.element(0)]*len(bydegree[degree])
                    for word, c in value.representative.terms:
                        row[positions[degree][tuple(str(x) for x in word.walk)]] = c
                    rows.append(row)
            if not rows:
                break
            domain = scalar_algebra.module_from_matrices([len(rows)], [])
            target = scalar_algebra.module_from_matrices([len(bydegree[degree])], [])
            inclusion = domain.homomorphism_to(target, [rows]).image_inclusion()
            previous = []
            for row in inclusion.vertex_matrices[0][:inclusion.source.dimension]:
                value = algebra.zero()
                for b, c in zip(bydegree[degree], row):
                    if str(c) != '0':
                        value += b.scale_left(c)
                previous.append(value)
                path = value.leading_monomial
                assert all(w.source == path.source and w.target == path.target
                           for w, _ in value.representative.terms)
                profile[int(str(path.source)), int(str(path.target)), degree] += 1
        test = polynomial_test(profile, h)
        assert not test['polynomial']
        records.append({'generators': names, 'dimension': sum(profile.values()),
                        'graded_cartan': profile_record(profile), 'test': test})
    assert len(records) == 31
    print('31 coordinate-generated base reductions excluded', flush=True)
    return records


def main():
    raw = INPUT.read_bytes()
    assert sha256(raw).hexdigest() == EXPECTED_HASH
    source = json.loads(raw)
    field = qpa.Field.rational()
    q = qpa.Quiver([str(i) for i in source['vertices']],
                  [tuple(a) for a in source['arrows']])
    p = qpa.PathAlgebra(field, q)
    relations = []
    for terms in source['relations']:
        value = p.zero()
        for c, word in terms:
            value += p.element(q.path(word)).scale_left(field.element(c))
        relations.append(value)
    algebra = p.quotient(relations)
    assert int(algebra.dimension()) == 336
    basis = algebra.canonical_basis()
    profiles, components = cyclic_reductions(source, basis)
    generated = generated_bases(algebra, source, basis, field)
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'backend': 'qpa-rust', 'version': version('qpa-rust'),
        'sympy_version': sp.__version__, 'field': 'Q',
        'convention': 'right modules over the opposite PDF algebra; traversal products',
        'input': str(INPUT), 'input_sha256': EXPECTED_HASH,
        'scope': 'cyclic gradings of orders 2 through 8 and all proper uniform coordinate bases',
        'cyclic_profiles': profiles, 'component_slope_tests': components,
        'generated_bases': generated}
    out = Path('data/openai-homological-counterexample-audit/gamma336-graded-base-reductions.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(out, flush=True)


if __name__ == '__main__':
    main()

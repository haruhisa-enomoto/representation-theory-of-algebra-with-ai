"""Build a 64-dimensional Koszul-dual base over Q, not an FDC witness.

QPA computes the quadratic perpendicular, quotients, modules and resolutions.
The host code encodes presentations and the finite Cherednik coefficients.
"""

from collections import Counter
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def relation(path, terms):
    field, quiver = qpa.Field.rational(), path.quiver
    result = path.zero()
    for coefficient, word in terms:
        coefficient = Fraction(coefficient)
        result += path.element(quiver.path(word)).scale_left(
            field.element(coefficient.numerator, coefficient.denominator))
    return result


def build():
    field = qpa.Field.rational()
    flip = {'p': 'n', 'n': 'p'}
    arrows = [(v, flip[v] if x in 'xy' else v, x + v)
              for v in ['p', 'n'] for x in 'xych']
    quiver = qpa.Quiver(['p', 'n'], arrows)
    path = qpa.PathAlgebra(field, quiver)
    relations = []

    def word(v, letters):
        result = []
        for x in letters:
            result.append(x + v)
            v = flip[v] if x in 'xy' else v
        return result

    for v in ['p', 'n']:
        for x, y in [('x', 'c'), ('y', 'c'), ('x', 'h'),
                     ('y', 'h'), ('c', 'h')]:
            relations.append(relation(path, [(1, word(v, x+y)),
                                             (-1, word(v, y+x))]))
        relations.append(relation(path, [
            (1, word(v, 'yx')), (-1, word(v, 'xy')),
            (-1, word(v, 'hh')), (2 if v == 'p' else -2, word(v, 'ch'))]))
    dual_path, dual_relations = path.quadratic_perpendicular_of_path_algebra_ideal(relations)
    dual = dual_path.quotient(dual_relations)
    hilbert = Counter(b.leading_monomial.length for b in dual.canonical_basis())
    assert [hilbert[i] for i in range(5)] == [2, 8, 12, 8, 2]
    assert int(dual.dimension()) == 32
    raw = [[(str(c), [str(a) for a in w.walk]) for w, c in r.terms]
           for r in dual_relations]
    vertices = [f'{i}{v}_op' for i in range(4) for v in ['p', 'n']]
    arrows = [(f'{i+1}{a}', f'{i}{b}', f'{name}_{i}')
              for i in range(3) for a, b, name in dual_path.quiver.arrows]
    quiver = qpa.Quiver(vertices, arrows)
    path = qpa.PathAlgebra(field, quiver)
    lifted = [[(c, [f'{w[0]}_{i+1}', f'{w[1]}_{i}']) for c, w in terms]
              for i in range(2) for terms in raw]
    algebra = path.quotient([relation(path, terms) for terms in lifted])
    assert int(algebra.dimension()) == 64
    simple_pd = [s.projective_dimension(3) for s in algebra.simple_modules()]
    assert simple_pd == [0, 0, 1, 1, 2, 2, 3, 3]
    return algebra, {
        'dual_dimension': 32, 'dual_hilbert': [hilbert[i] for i in range(5)],
        'dual_arrows': dual_path.quiver.arrows, 'dual_relations': raw,
        'vertices': vertices, 'arrows': arrows, 'relations': lifted,
        'dimension': 64, 'cartan': algebra.cartan_matrix(),
        'simple_projective_dimensions': simple_pd}


def family_module(algebra, m):
    field, path, quiver = qpa.Field.rational(), algebra.original_path_algebra, algebra.quiver
    projectives = algebra.indecomposable_projectives()
    indices = [6 + j % 2 for j in range(2*m+1)]
    summands = [projectives[i] for i in indices]
    target = qpa.MatrixModule.direct_sum(summands)
    generators = []
    for i, summand, inclusion in zip(indices, summands, target.direct_sum_inclusions()):
        coordinates = [[field.element(0)]*d for d in summand.dimension_vector]
        coordinates[i] = [field.element(1)]
        generators.append(inclusion.image(summand.element(coordinates)))
    maps = []
    for j in range(2*m+1):
        parity = 'p' if j % 2 == 0 else 'n'

        def action(k, x):
            arrow = path.element(quiver.path([f'{x}{parity}_op_2']))
            return generators[k].act_by(algebra.element(arrow))

        # The minus sign before the y coefficient is essential for right
        # modules over the quadratic perpendicular with QPA traversal order.
        r = action(j, 'h') + action(j, 'c').scale_left(field.element(2*m+1, 2))
        if j < 2*m:
            r += action(j+1, 'x')
        coefficient = j - (2*m+1)*(j % 2)
        if j and coefficient:
            r -= action(j-1, 'y').scale_left(field.element(coefficient))
        maps.append(r.hom_from_projective())
    source = qpa.MatrixModule.direct_sum([f.source for f in maps])
    matrices = []
    for v in range(8):
        rows = [row[:target.dimension_vector[v]] for f in maps
                for row in f.vertex_matrices[v][:f.source.dimension_vector[v]]]
        if source.dimension_vector[v] == 0 or target.dimension_vector[v] == 0:
            rows = [[0]*max(1, target.dimension_vector[v])
                    for _ in range(max(1, source.dimension_vector[v]))]
        matrices.append(rows)
    return source.homomorphism_to(target, matrices).cokernel()


def main():
    algebra, presentation = build()
    modules = []
    for m in range(4):
        module = family_module(algebra, m)
        expected = [m+1, m, 3*m+1, 3*m+2, 3*m+1, 3*m+2, m+1, m]
        assert module.dimension_vector == expected
        assert module.projective_dimension(3) == 3
        syzygies, tops = [], []
        current = module
        for degree in range(4):
            syzygies.append(current.dimension_vector)
            top = current.top().dimension_vector
            expected_top = [0]*8
            expected_top[6-2*degree:8-2*degree] = [m+1, m]
            assert top == expected_top, (m, degree, top)
            tops.append(top)
            current = current.nth_syzygy(1)
        assert current.is_zero
        modules.append({'m': m, 'dimension_vector': expected, 'pd': 3,
                        'syzygy_dimensions': syzygies, 'projective_multiplicities': tops})
        print(f'm={m}: dim={module.dimension}, pd=3', flush=True)
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'backend': 'qpa-rust', 'version': version('qpa-rust'), 'field': 'Q',
              'convention': 'right modules; QPA traversal products',
              'scope': 'base algebra and m=0,1,2,3; no return bimodule or FDC witness',
              'presentation': presentation, 'modules': modules}
    out = Path('data/openai-homological-counterexample-audit/cherednik-base64.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(out)


if __name__ == '__main__':
    main()

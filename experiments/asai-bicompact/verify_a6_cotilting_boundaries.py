"""Check fixed cotilting boundaries over the six-dimensional algebra A6."""
import importlib.metadata
import json
from pathlib import Path

import qpa


def verify(field_name, field):
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(
        2, [(1, 2, 'a'), (1, 2, 'b'), (2, 2, 'y')]))
    b, y = path.generator('b'), path.generator('y')
    algebra = path.quotient([y*y, b*y])
    assert int(algebra.dimension()) == 6

    def n(t):
        w = 2*t+2
        am = [[int(j == 2*i) for j in range(w)] for i in range(t)]
        bm = [[int(j == 2*i+3) for j in range(w)] for i in range(t)]
        ym = [[int(i % 2 == 0 and j == i+1) for j in range(w)]
              for i in range(w)]
        arrows = [('y', ym)]
        if t:
            arrows += [('a', am), ('b', bm)]
        return algebra.module_from_integer_matrices([t, w], arrows)

    def e(r):
        v, w = 2*r-1, 4*r-1
        am = [[0]*w for _ in range(v)]
        bm = [[0]*w for _ in range(v)]
        ym = [[0]*w for _ in range(w)]
        for i in range(r):
            am[i][2*i] = 1
            ym[2*i][2*i+1] = 1
            bm[i][2*r if i == 0 else 2*i-1] = 1
        for j in range(r-1):
            am[r+j][2*r+1+2*j] = 1
            bm[r+j][2*r+2+2*j] = 1
            bm[j+1][2*r+1+2*j] = 1
        return algebra.module_from_integer_matrices(
            [v, w], [('a', am), ('b', bm), ('y', ym)])

    ns = [n(t) for t in range(5)]
    hom = [[ns[s].hom_dimension_to(ns[t]) for t in range(5)]
           for s in range(5)]
    ext = [[ns[s].ext1_dimension(ns[t]) for t in range(5)]
           for s in range(5)]
    assert hom == [[t+1+max(t-s+1, 0) for t in range(5)]
                   for s in range(5)]
    assert ext == [[max(s-t-1, 0) for t in range(5)]
                   for s in range(5)]
    ids = [m.dual().projective_dimension(2) for m in ns]
    assert ids == [1]*5, (field_name, ids)
    assert all(qpa.MatrixModule.direct_sum([ns[t-1], ns[t]]).dual().is_tau_rigid
               for t in range(1, 5))
    for r in range(2, 7):
        assert e(r).transpose().dual().isomorphic_to(ns[r-2]), (field_name, r)
    return {'field': field_name, 'N_indices': list(range(5)),
            'Hom_matrix': hom, 'Ext1_matrix': ext, 'injective_dimensions': ids,
            'adjacent_dual_tau_rigid': True, 'tau_E_indices_checked': list(range(2, 7)),
            'tau_E_r_equals_N_r_minus_2': True}


if __name__ == '__main__':
    rows = [verify(name, field) for name, field in [
        ('Q', qpa.Field.rational()), ('F2', qpa.Field.prime(2)),
        ('F3', qpa.Field.prime(3))]]
    output = Path('data/asai-bicompact/a6-cotilting-boundaries.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
        'conventions': 'right modules; traversal-order paths; row-action matrices',
        'checks': rows}, indent=2) + '\n')
    print(f'All fixed checks passed over Q, F2, F3; {output}')

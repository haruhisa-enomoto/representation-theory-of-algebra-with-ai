"""Verify the finite prefix of the quantum source-extension obstruction.

All algebra/module operations use the Rust QPA Python binding.  The symbolic
infinite tail is proved separately; this program does not infer it from a prefix.
"""
import importlib.metadata
import json
from pathlib import Path

import qpa

CERT = Path('data/homological-implications/quantum-source-extension.json')
OUT = Path('data/homological-implications/quantum-source-extension-verification.json')


def algebra():
    k = qpa.Field.rational()
    q = qpa.Quiver(['v1', 'v2', 'new'], [
        ('v1', 'v1', 'x'), ('v1', 'v2', 'a'),
        ('v2', 'v1', 'b'), ('new', 'v2', 'c')])
    p = qpa.PathAlgebra(k, q)
    x, a, b, c = [p.generator(s) for s in ['x', 'a', 'b', 'c']]
    A = p.quotient([x*x, (x*a*b).scale_left(k.element(2))+a*b*x,
                    (x*a).scale_left(k.element(-1, 2))+a*b*a, b*x*a,
                    (b*x).scale_left(k.element(1, 4))+b*a*b, c*b])
    return k, A


def load_module(k, A, record):
    vertices = [v.name for v in A.quiver.vertex_objects]
    mats = [(arrow[2], [[k.element(*v) for v in row] for row in matrix])
            for arrow, matrix in zip(A.quiver.arrows, record['matrices'])
            if record['dimensions'][vertices.index(arrow[0])]
            and record['dimensions'][vertices.index(arrow[1])]]
    return qpa.QuiverAlgebra.from_quotient_algebra(A).right_module_over_path_algebra_with_dimensions(
        record['dimensions'], mats)


def band(k, A, numerator, denominator=1):
    r = k.element(numerator, denominator)
    z, one = k.element(0), k.element(1)
    return qpa.QuiverAlgebra.from_quotient_algebra(A).right_module_over_path_algebra_with_dimensions(
        [2, 1, 0], [('x', [[z, one], [z, z]]), ('a', [[one], [z]]),
                    ('b', [[z, r]])])


def regular_ext(M, regular, bound):
    values = []
    for _ in range(bound):
        values.append(M.ext1(regular).dimension)
        M = M.first_syzygy()
    return values


def verify():
    k, A = algebra()
    assert int(A.dimension()) == 12
    ps, ins = A.indecomposable_projectives(), A.indecomposable_injectives()
    regular = qpa.MatrixModule.direct_sum(ps)
    G = qpa.MatrixModule.direct_sum(ps + [I for I in ins
        if not any(I.isomorphic_to(P) for P in ps)])
    saved = json.loads(CERT.read_text())
    stages = [load_module(k, A, row['module']) for row in saved['stages']]
    X = A.simple_modules()[1].first_syzygy().first_syzygy()
    assert X.isomorphic_to(stages[0])
    assert X.isomorphic_to(band(k, A, -3, 8))
    assert stages[4].isomorphic_to(band(k, A, 3, 2))
    prefix = []
    for i in range(4):
        f = stages[i].minimal_left_add_approximation(G)
        assert f.kernel().is_zero
        assert f.cokernel().isomorphic_to(stages[i+1])
        prefix.append({'stage': i, 'middle': f.range.dimension_vector,
                       'cokernel': stages[i+1].dimension_vector})
        print(f'verified relative stage {i}', flush=True)
    projective_prefix = []
    Y = X
    for i in range(3):
        f = Y.minimal_left_add_approximation(regular)
        K, C = f.kernel(), f.cokernel()
        projective_prefix.append({'stage': i, 'middle': f.range.dimension_vector,
                                  'kernel': K.dimension_vector,
                                  'cokernel': C.dimension_vector})
        if i < 2:
            assert K.is_zero
        else:
            assert K.isomorphic_to(ps[2])
        Y = C
    for p in (3, 7):
        N = band(k, A, p, 2)
        f = N.minimal_left_add_approximation(G)
        assert f.kernel().is_zero and f.range.isomorphic_to(ps[0])
        assert f.cokernel().isomorphic_to(band(k, A, 2*p+1, 2))
    ext = regular_ext(X, regular, 12)
    assert ext == [0]*12
    tci = regular_ext(qpa.MatrixModule.direct_sum(ins), regular, 3)
    assert tci == [0, 1, 1]
    result = {'verified': True, 'engine': 'Rust QPA Python binding',
              'version': importlib.metadata.version('qpa-rust'), 'field': 'Q',
              'side': 'right', 'path_order': 'traversal', 'matrices': 'row action',
              'relative_prefix': prefix, 'projective_prefix': projective_prefix,
              'X_regular_ext_degrees_1_to_12': ext,
              'DA_regular_ext_degrees_1_to_3': tci,
              'symbolic_tail_checks': ['r=3/2', 'r=7/2']}
    OUT.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    verify()

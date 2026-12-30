"""Verify the square-zero-loop canonical boundary over Q.

The accompanying proof supplies the all-field classification and periodic
resolution. QPA performs all module and homomorphism computations here.
"""

import argparse
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


DEFAULT = Path('data/brick-semibrick-bicompact/boundary-infinite-projective-dimension.json')
ARROWS = [('0', '1', 'b'), ('1', '1', 'x')]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def underlying(h):
    matrix = [[0]*h.range.dimension for _ in range(h.source.dimension)]
    si = ti = 0
    for s, t, block in zip(h.source.dimension_vector, h.range.dimension_vector,
                            h.vertex_matrices):
        for i in range(s):
            for j in range(t):
                matrix[si+i][ti+j] = block[i][j]
        si += s
        ti += t
    return matrix


def compute():
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(['0', '1'], ARROWS))
    A = path.quotient([path.generator('x').pow(2)])
    P, I, S = (A.indecomposable_projectives(), A.indecomposable_injectives(),
               A.simple_modules())
    D = A.module_from_integer_matrices([1, 1], [('b', [[1]]), ('x', [[0]])])
    U = P[0]
    V = A.module_from_integer_matrices([1, 2],
        [('b', [[0, 1]]), ('x', [[0, 1], [0, 0]])])
    W = A.module_from_integer_matrices([2, 2],
        [('b', [[1, 0], [0, 1]]), ('x', [[0, 1], [0, 0]])])
    modules = [S[0], S[1], P[1], D, U, V, W]
    names = ['S0', 'S1', 'P1', 'D', 'U', 'V', 'W']
    require(sum(p.dimension for p in P) == 5, 'Wrong dimension of A')
    labels = [D, U]
    hom = [[a.hom_dimension_to(b) for b in labels] for a in labels]
    ext = [[a.ext1_dimension(b) for b in labels] for a in labels]
    require(hom == [[1, 0], [1, 1]], 'Wrong label Hom matrix')
    require(ext == [[1, 0], [0, 0]], 'Wrong label Ext matrix')
    require(not U.annihilator(), 'Upper label is not faithful')
    require(all(D.hom_dimension_to(p) == 0 for p in P), 'A is not in F')
    require(all(i.hom_dimension_to(U) == 0 for i in I), 'DA is not in T')
    torsion = [n for n, m in zip(names, modules) if m.hom_dimension_to(U) == 0]
    free = [n for n, m in zip(names, modules) if D.hom_dimension_to(m) == 0]
    require(torsion == ['S0', 'D', 'W'], 'Torsion list differs')
    require(free == ['S1', 'P1', 'U'], 'Torsion-free list differs')
    d_in_v = D.hom_basis_to(V)[0]
    require(d_in_v.kernel().is_zero and d_in_v.cokernel().isomorphic_to(S[1]),
            'The remaining indecomposable has the wrong torsion sequence')
    require(W.isomorphic_to(I[1]), 'W is not the second injective')

    # R has one arrow U -> D in traversal convention. Construct its natural
    # representation and its A-vertex fibers, then the regular restriction B_A.
    R = qpa.PathAlgebra(field, qpa.Quiver(['D', 'U'], [('U', 'D', 'h')]))
    h = U.hom_basis_to(D)[0]
    natural = R.module_from_matrices([D.dimension, U.dimension], [('h', underlying(h))])
    fibers, homs, projections = [], [], []
    for v in range(2):
        fiber = R.module_from_matrices([m.dimension_vector[v] for m in labels],
                                       [('h', h.vertex_matrices[v])])
        basis = natural.hom_basis_with_coefficients_to(fiber)
        blocks = []
        for m in labels:
            offset, d = sum(m.dimension_vector[:v]), m.dimension_vector[v]
            blocks.append([[int(i == offset+j) for j in range(d)]
                           for i in range(m.dimension)])
        projections.append(basis.coefficients(natural.homomorphism_to(fiber, blocks)))
        fibers.append(fiber)
        homs.append(basis)
    actions = []
    for ai, (s, t, name) in enumerate(ARROWS):
        s, t = int(s), int(t)
        act = fibers[s].homomorphism_to(fibers[t], [m.arrow_matrices[ai] for m in labels])
        actions.append((name, [homs[t].coefficients(z.compose(act)) for z in homs[s].basis]))
    B = A.module_from_matrices([z.dimension for z in homs], actions)
    inclusion = B.subrepresentation_inclusion([B.element(projections)])
    C = inclusion.cokernel()
    require(inclusion.source.isomorphic_to(qpa.MatrixModule.direct_sum(P)),
            'The action image is not the regular A-module')
    require(B.dimension == natural.hom_dimension_to(natural) == 7,
            'Wrong double-centralizer dimension')
    require(B.isomorphic_to(qpa.MatrixModule.direct_sum([U, U, S[1]])),
            'The regular restriction is not U^2 + S1')
    require(C.isomorphic_to(D), 'The boundary cokernel is not D')
    for name, m in [('B', B), ('C', C), ('S1', S[1])]:
        require(m.projective_cover().kernel().isomorphic_to(S[1]),
                f'The first syzygy of {name} is not S1')
    require(not S[1].is_projective, 'The periodic simple is projective')
    # D Tor_i(C,C) has dimension Ext^i(C,D(_A C)); the proof identifies
    # D(_A C) with S1^2. These are finite-degree checks of the periodic proof.
    dual_left_c = qpa.MatrixModule.direct_sum([S[1], S[1]])
    require(C.hom_dimension_to(dual_left_c) == 0, 'Tensor-square dual is nonzero')
    syzygy, tor_dimensions = C, []
    for _ in range(4):
        tor_dimensions.append(syzygy.ext1_dimension(dual_left_c))
        syzygy = syzygy.projective_cover().kernel()
    require(tor_dimensions == [2]*4, 'Positive Tor dimensions differ')
    return {
        'field': 'Q', 'module_side': 'right; row action; traversal path products',
        'vertices': ['0', '1'], 'arrows': ARROWS, 'relations': ['xx'],
        'indecomposable_names': names,
        'indecomposable_dimensions': [m.dimension_vector for m in modules],
        'torsion_indecomposables': torsion, 'torsion_free_indecomposables': free,
        'label_Hom': hom, 'label_Ext1': ext, 'upper_label_faithful': True,
        'A_in_F': True, 'DA_in_T': True, 'dimensions_A_R_B_C': [5, 3, 7, 2],
        'B_dimension_vector': B.dimension_vector, 'B_summands': ['U', 'U', 'S1'],
        'C_is_D': True, 'first_syzygies_B_C_S1': ['S1']*3,
        'Tor_1_through_4_dimensions': tor_dimensions,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--certificate', type=Path, default=DEFAULT)
    args = parser.parse_args()
    witness = json.loads(json.dumps(compute()))
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps({
            'backend': 'qpa-rust', 'backend_version': version('qpa-rust'),
            'python_version': platform.python_version(), 'witness': witness,
        }, indent=2)+'\n')
    else:
        require(json.loads(args.certificate.read_text())['witness'] == witness,
                'Certificate differs from exact recomputation')
    print(json.dumps({'verified': True, 'field': 'Q',
                      'dimensions_A_R_B_C': witness['dimensions_A_R_B_C'],
                      'certificate': str(args.certificate)}))


if __name__ == '__main__':
    main()

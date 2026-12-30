"""Generate/replay the complete F5 census for a faithful nonbrick simple cut.

The fixed algebra has dimension ten, 57 indecomposables, and 17 bricks.
Replay reconstructs the saved modules, verifies split local End residues,
pairwise nonisomorphism, all projective/injective/simple seeds and all AR
neighbors. It also checks the explicit faithful brick M, its faithful
indecomposable nonbrick codimension-one submodule N, local Hom/Ext margins,
and all simple cuts over F5. The unique six-dimensional brick has no
monomorphism to M and no epimorphism from M: the relevant Hom dimensions
are zero and one. Together with split-census transport, this certifies
inaccessibility over the algebraic closure of F5.

Only Python's standard library, QPA, and the repository's maintained AR
knitting library are imported. There are no discovery or scratch inputs.
"""
import argparse
from datetime import datetime
import hashlib
import importlib.metadata
from itertools import product
import json
from pathlib import Path
import platform
import sys
import time
import qpa

for repository_root in [Path.cwd(), *Path(__file__).resolve().parents]:
    if (repository_root / 'lib/ar_knitting_qpa.py').is_file():
        sys.path.insert(0, str(repository_root))
        break
else:
    raise RuntimeError('Run inside the repository containing lib/ar_knitting_qpa.py')
from lib.ar_knitting_qpa import (
    _knitting_neighbors, isomorphism_class_index, knit_indecomposables,
)

INPUT = {
    'vertices': ['c', '0', 'e', 'b'],
    'arrows': [['c', '0', 'u'], ['0', '0', 'x'], ['0', 'e', 'v'], ['c', 'b', 'w']],
    'relations': [['x', 'x'], ['x', 'v']],
    'M': {
        'dimension_vector': [2, 3, 1, 1],
        'arrow_matrices': [
            [[1, 0, 0], [0, 1, 0]],
            [[0, 0, 1], [0, 0, 0], [0, 0, 0]],
            [[1], [1], [0]], [[0], [1]],
        ],
    },
    'N': {
        'dimension_vector': [1, 3, 1, 1],
        'arrow_matrices': [
            [[1, 1, 0]],
            [[0, 0, 1], [0, 0, 0], [0, 0, 0]],
            [[1], [1], [0]], [[1]],
        ],
    },
    'inclusion_vertex_matrices': [
        [[1, 1]], [[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[1]], [[1]],
    ],
}


def algebra():
    P = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        INPUT['vertices'], [tuple(a) for a in INPUT['arrows']]))
    x, v = P.generator('x'), P.generator('v')
    return P.quotient([x*x, x*v])


def module(A, row):
    support = {v for v, d in zip(INPUT['vertices'], row['dimension_vector']) if d}
    return A.module_from_integer_matrices(row['dimension_vector'], [
        (name, matrix) for (u, v, name), matrix in zip(INPUT['arrows'], row['arrow_matrices'])
        if u in support and v in support])


def integer_matrices(matrices):
    return [[[x.representative for x in row] for row in matrix] for matrix in matrices]


def encoded(M):
    end = M.endomorphism_algebra()
    return {'dimension_vector': M.dimension_vector,
            'arrow_matrices': integer_matrices(M.arrow_matrices),
            'endomorphism_dimension': end.dimension,
            'radical_endomorphism_dimension': len(end.radical_basis_matrices),
            'annihilator_dimension': len(M.annihilator())}


def homdim(M, N):
    return len(M.hom_basis_to(N) or [])


def normalized_maps(M, N):
    basis = M.hom_basis_to(N) or []
    assert len(basis) <= 2, 'This fixed example needs only Hom spaces of dimension at most two'
    for pivot in range(len(basis)):
        for tail in product(range(5), repeat=len(basis)-pivot-1):
            coefficients = [0]*pivot + [1] + list(tail)
            h = basis[pivot]
            for index, c in enumerate(tail, pivot+1):
                if c:
                    h = h + basis[index].scale(qpa.Field.prime(5).element(c))
            yield coefficients, h


def verify(certificate, *, generate=False):
    assert certificate['schema'] == 'faithful-nonbrick-cut-v1'
    assert certificate['input'] == INPUT
    assert certificate['field'] == 'F5'
    A = algebra()
    assert A.dimension() == '10'
    modules = [module(A, row) for row in certificate['modules']]
    assert len(modules) == 57
    for index, (B, row) in enumerate(zip(modules, certificate['modules'])):
        assert not B.is_zero
        assert encoded(B) == row, ('module invariant mismatch', index)
        assert row['endomorphism_dimension'] - row['radical_endomorphism_dimension'] == 1, (
            'nonsplit End residue', index)
        assert isomorphism_class_index(modules[:index], B) is None, ('duplicate', index)
    seeds = []
    for family in [A.indecomposable_projectives(), A.indecomposable_injectives(), A.simple_modules()]:
        indices = [isomorphism_class_index(modules, B) for B in family]
        assert None not in indices, ('missing seed', indices)
        seeds.append(indices)
    neighbors = []
    for index, B in enumerate(modules):
        found = [isomorphism_class_index(modules, C) for C in _knitting_neighbors(B)]
        assert None not in found, ('missing AR neighbor', index)
        neighbors.append(sorted(set(found)))

    M, N = module(A, INPUT['M']), module(A, INPUT['N'])
    inclusion = N.homomorphism_to(M, [
        [[A.field.element(x) for x in row] for row in matrix]
        for matrix in INPUT['inclusion_vertex_matrices']])
    assert inclusion.is_injective
    assert inclusion.cokernel().dimension_vector == [1, 0, 0, 0]
    assert inclusion.cokernel().isomorphic_to(A.simple_modules()[0])
    m_index, n_index = (isomorphism_class_index(modules, B) for B in [M, N])
    assert m_index is not None and n_index is not None
    assert homdim(M, M) == 1 and len(M.annihilator()) == 0
    n_end = N.endomorphism_algebra()
    assert n_end.dimension == 2 and len(n_end.radical_basis_matrices) == 1
    assert len(N.annihilator()) == 0

    simples = A.simple_modules()
    d, s, t = M.dimension_vector, M.socle().dimension_vector, M.top().dimension_vector
    e = [M.ext1(S).dimension for S in simples]
    f = [S.ext1(M).dimension for S in simples]
    tau, inverse_tau = M.d_tr(), M.tr_d()
    a, b = homdim(M, tau), homdim(inverse_tau, M)
    U = sum(dd*(ss-ee) for dd, ss, ee in zip(d, s, e))
    V = sum(dd*(tt-ff) for dd, tt, ff in zip(d, t, f))
    assert s == e == [0, 1, 1, 1] and t == f == [2, 0, 0, 0]
    assert (a, b, U, V) == (2, 0, 0, 0)
    assert U+V == 2-a-b
    margins = {'d': d, 's': s, 't': t, 'e': e, 'f': f,
               'socle_margins': [ss-ee for ss, ee in zip(s, e)],
               'top_margins': [tt-ff for tt, ff in zip(t, f)],
               'U': U, 'V': V, 'a': a, 'b': b,
               'self_ext1': M.ext1(M).dimension,
               'syzygy_is_socle': M.first_syzygy().isomorphic_to(M.socle()),
               'cosyzygy_is_top': M.injective_envelope().cokernel().isomorphic_to(M.top())}

    cuts = []
    for vertex, S in enumerate(simples):
        for kind, source, target in [('submodule', M, S), ('quotient', S, M)]:
            for coefficients, h in normalized_maps(source, target):
                assert h.is_surjective if kind == 'submodule' else h.is_injective
                B = h.kernel() if kind == 'submodule' else h.cokernel()
                row = encoded(B)
                assert sum(row['dimension_vector']) == 6
                assert row['endomorphism_dimension'] > 1
                cuts.append({'kind': kind, 'simple_vertex': vertex,
                             'hom_basis_coefficients': coefficients,
                             'census_index': isomorphism_class_index(modules, B),
                             'cut': row})
    assert len(cuts) == 9

    bricks = [i for i, row in enumerate(certificate['modules']) if row['endomorphism_dimension'] == 1]
    faithful_bricks = [i for i in bricks if certificate['modules'][i]['annihilator_dimension'] == 0]
    dimension_six = []
    for i in bricks:
        B = modules[i]
        if B.dimension != 6:
            continue
        forward, backward = M.hom_basis_to(B) or [], B.hom_basis_to(M) or []
        dimension_six.append({'index': i, 'dimension_vector': B.dimension_vector,
                              'annihilator_dimension': len(B.annihilator()),
                              'Hom_M_B_dimension': len(forward), 'Hom_B_M_dimension': len(backward),
                              'M_to_B_basis_maps': [{'vertex_matrices': integer_matrices(h.vertex_matrices),
                                                    'image_dimension_vector': h.image_module().dimension_vector,
                                                    'cokernel_dimension_vector': h.cokernel().dimension_vector,
                                                    'is_surjective': h.is_surjective} for h in forward],
                              'all_F5_maps_M_B_nonsurjective': all(not h.is_surjective for _, h in normalized_maps(M, B)),
                              'all_F5_maps_B_M_noninjective': all(not h.is_injective for _, h in normalized_maps(B, M))})
    assert len(bricks) == 17 and len(faithful_bricks) == 3
    assert len(dimension_six) == 1
    assert dimension_six[0]['Hom_M_B_dimension'] == 1
    assert dimension_six[0]['Hom_B_M_dimension'] == 0
    assert not dimension_six[0]['M_to_B_basis_maps'][0]['is_surjective']
    checks = {'algebra_dimension': 10, 'module_count': 57, 'brick_count': 17,
              'brick_dimensions': sorted({modules[i].dimension for i in bricks}),
              'faithful_bricks': [{'index': i, 'dimension_vector': modules[i].dimension_vector} for i in faithful_bricks],
              'seed_indices': seeds, 'ar_neighbor_indices': neighbors,
              'all_endomorphism_residues_are_F5': True, 'AR_neighbor_closed': True,
              'M_index': m_index, 'N_index': n_index,
              'M_endomorphism_dimension': 1, 'M_annihilator_dimension': 0,
              'N_endomorphism_dimension': 2, 'N_radical_endomorphism_dimension': 1,
              'N_annihilator_dimension': 0,
              'inclusion_injective': True, 'cokernel_dimension_vector': [1, 0, 0, 0],
              'local_margins': margins, 'simple_cuts_over_F5': cuts,
              'simple_cut_scope': 'Nine F5-rational simple cuts checked directly; inaccessibility over F5bar follows from the unique brick6 and its Hom dimensions zero and one with nonsurjective generator, using split census and Hom base change',
              'no_brick_simple_cut_over_F5bar': True,
              'tau_M': {'census_index': isomorphism_class_index(modules, tau), **encoded(tau)},
              'inverse_tau_M': {'census_index': isomorphism_class_index(modules, inverse_tau), **encoded(inverse_tau)},
              'dimension_six_bricks': dimension_six}
    if generate:
        certificate['checks'] = checks
    else:
        assert certificate['checks'] == checks, 'Stored certificate checks differ from exact replay'
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--generate', type=Path, help='write a newly generated fixed certificate')
    mode.add_argument('--verify', type=Path, help='replay an existing fixed certificate')
    parser.add_argument('--output', type=Path, help='write a compact replay report')
    args = parser.parse_args()
    started = time.monotonic()
    if args.generate:
        A = algebra()
        census = knit_indecomposables(A)
        assert census.complete and census.module_count == 57
        certificate = {
            'schema': 'faithful-nonbrick-cut-v1',
            'date': datetime.now().astimezone().isoformat(),
            'provenance': 'Explicit M,N construction: /root/brick_nogap_structure; complete census and replay: /root/brick_nogap_search',
            'engine': 'qpa-rust Python binding', 'engine_version': importlib.metadata.version('qpa-rust'),
            'python': platform.python_version(), 'field': 'F5', 'module_side': 'right',
            'path_product': 'traversal order; row-vector action',
            'scope': 'Complete 57-module F5 AR census with split End residues; the separate split finite-type base-change argument transports the census to F5bar',
            'input': INPUT, 'modules': [encoded(B) for B in census.modules]}
        checks = verify(certificate, generate=True)
        args.generate.parent.mkdir(parents=True, exist_ok=True)
        args.generate.write_text(json.dumps(certificate, indent=2)+'\n')
        path = args.generate
    else:
        path = args.verify
        certificate = json.loads(path.read_text())
        checks = verify(certificate)
    report = {'verified': True, 'certificate': str(path),
              'certificate_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
              'verifier_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
              'seconds': time.monotonic()-started,
              'checks': {k: v for k, v in checks.items() if k not in ['ar_neighbor_indices', 'seed_indices', 'simple_cuts_over_F5']}}
    if args.output:
        args.output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

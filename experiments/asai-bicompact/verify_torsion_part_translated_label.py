"""Verify the fixed translated-label counterexample with exact QPA operations."""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa

ARROWS = [(2, 1, 'a'), (3, 2, 'b'), (2, 4, 'c'), (1, 5, 'd'),
          (3, 6, 'e'), (7, 6, 'f')]
UPPER = [{1, 5}, {6, 7}, {2, 4}, {3, 6}]


def verify(field_name: str, thick: bool) -> dict:
    field = qpa.Field.rational() if field_name == 'Q' else qpa.Field.prime(5)
    arrows = ARROWS + ([(i, i, f'z{i}') for i in range(1, 8)] if thick else [])
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(7, arrows))
    relations = [path.generator('b') * path.generator('a')]
    if thick:
        relations += [path.generator(f'z{i}').pow(2) for i in range(1, 8)]
        relations += [path.generator(f'z{i}') * path.generator(a)
                      - path.generator(a) * path.generator(f'z{j}')
                      for i, j, a in ARROWS]
    algebra = path.quotient(relations)

    def thin(vertices: set[int]):
        return algebra.module_from_integer_matrices(
            [int(i in vertices) for i in range(1, 8)],
            [(a, [[1]]) for i, j, a in ARROWS if i in vertices and j in vertices])

    upper = [thin(v) for v in UPPER]
    generator = qpa.MatrixModule.direct_sum(upper)
    hom_upper = [[x.hom_dimension_to(y) for y in upper] for x in upper]
    assert hom_upper == [[int(i == j) for j in range(4)] for i in range(4)]
    hom_injectives = [[i.hom_dimension_to(u) for u in upper]
                     for i in algebra.indecomposable_injectives()]
    assert hom_injectives == [[0] * 4 for _ in range(7)]
    x = thin({1})
    assert x.hom_dimension_to(generator) == 0
    label = upper[2]
    translated = label.dual().transpose()
    expected = [0, 2, 2, 2, 0, 2, 0] if thick else [0, 1, 1, 0, 0, 1, 0]
    assert translated.dimension_vector == expected
    assert translated.projective_dimension(2) == 1

    # Repeated rejects, rather than a single reject, compute the torsion part.
    # At termination it lies in ^perp U; every torsion submodule survives
    # each reject, so this is the largest such submodule.
    torsion = translated
    chain = []
    while torsion.hom_dimension_to(generator):
        chain.append(torsion.dimension_vector)
        smaller = torsion.reject_of(generator).source
        assert smaller.dimension < torsion.dimension
        torsion = smaller
    assert torsion.isomorphic_to(thin({2}))
    assert torsion.ext1_dimension(x) == 1
    maps = torsion.hom_basis_to(translated)
    assert len(maps) == 1 and maps[0].kernel().is_zero
    quotient = maps[0].cokernel()
    assert translated.ext1_dimension(x) == 0
    assert quotient.first_syzygy().ext1_dimension(x) == 1

    if not thick:
        projectives = algebra.indecomposable_projectives()
        # The two nontrivial filtrations putting the regular module in F(U).
        for source, target, kernel in [(projectives[1], upper[2], upper[0]),
                                       (projectives[2], upper[3], upper[2])]:
            basis = source.hom_basis_to(target)
            assert len(basis) == 1
            assert basis[0].cokernel().is_zero
            assert basis[0].kernel().isomorphic_to(kernel)
        assert projectives[0].isomorphic_to(upper[0])
        assert projectives[6].isomorphic_to(upper[1])
        for simple, target in [(3, 2), (4, 0), (5, 3)]:
            basis = projectives[simple].hom_basis_to(upper[target])
            assert len(basis) == 1 and basis[0].kernel().is_zero

    return {'field': field_name, 'thickened': thick,
            'algebra_dimension': int(algebra.dimension()),
            'upper_dimensions': [u.dimension_vector for u in upper],
            'upper_hom_matrix': hom_upper, 'injective_to_upper_hom': hom_injectives,
            'inverse_translate': translated.dimension_vector,
            'reject_chain': chain, 'torsion_part': torsion.dimension_vector,
            'quotient': quotient.dimension_vector,
            'ext1_torsion_to_S1': 1, 'ext2_quotient_to_S1': 1,
            'all_checks_passed': True}


def verify_faithful_family(field_name: str, n: int) -> dict:
    field = (qpa.Field.rational() if field_name == 'Q'
             else qpa.Field.prime(int(field_name[1:])))
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(
        3, [(1, 2, 'a'), (3, 2, 'b'), (2, 2, 'x')]))
    algebra = path.quotient([path.generator('x').pow(2)])

    def brick_matrices(r: int):
        size = 2 * r + 1
        loop = [[0] * size for _ in range(size)]
        first = [[0] * size for _ in range(r)]
        second = [[0] * size for _ in range(r)]
        for i in range(r):
            loop[i][r + i] = 1
            first[i][i] = second[i][i] = 1
            second[i][r + i + 1 if i < r - 1 else 2 * r] = 1
        return first, second, loop

    def brick(r: int):
        a, b, x = brick_matrices(r)
        return algebra.module_from_integer_matrices(
            [r, 2 * r + 1, r], [('a', a), ('b', b), ('x', x)])

    label, expected_torsion = brick(n), brick(n + 1)
    a, b, x = brick_matrices(n)
    size = 2 * n + 1

    def double(matrix):
        rows, columns = len(matrix), len(matrix[0])
        out = [[0] * (2 * columns) for _ in range(2 * rows)]
        for i in range(rows):
            for j in range(columns):
                out[i][j] = out[rows + i][columns + j] = matrix[i][j]
        return out

    loop = double(x)
    loop[size - 1][2 * size - 1] = 1
    cogenerator = algebra.module_from_integer_matrices(
        [2 * n, 2 * size, 2 * n],
        [('a', double(a)), ('b', double(b)), ('x', loop)])
    assert cogenerator.dual().is_tau_rigid
    assert cogenerator.dual().projective_dimension(2) == 1
    assert cogenerator.ext1_dimension(cogenerator) == 0
    assert cogenerator.hom_dimension_to(cogenerator) == 2

    rank = n + 2
    loop_v = [[0] * (2 * rank) for _ in range(2 * rank)]
    first = [[0] * (2 * rank) for _ in range(n + 1)]
    second = [[0] * (2 * rank) for _ in range(n + 1)]
    for i in range(rank):
        loop_v[i][rank + i] = 1
    for i in range(n + 1):
        first[i][i] = second[i][i] = 1
        second[i][rank + i + 1] = 1
    translated = algebra.module_from_integer_matrices(
        [n + 1, 2 * rank, n + 1],
        [('a', first), ('b', second), ('x', loop_v)])
    assert translated.isomorphic_to(label.dual().transpose())
    assert translated.projective_dimension(2) == 1
    reject = translated.reject_of(cogenerator)
    torsion = reject.source
    assert torsion.isomorphic_to(expected_torsion)
    simple = algebra.simple_modules()[1]
    assert reject.cokernel().isomorphic_to(simple)
    for module in [label, expected_torsion]:
        assert not module.annihilator()
        assert module.hom_dimension_to(module) == 1
        assert module.ext1_dimension(module) == 1
    assert expected_torsion.hom_dimension_to(label) == 0
    assert translated.ext1_dimension(expected_torsion) == 0
    assert simple.first_syzygy().ext1_dimension(expected_torsion) == 1
    assert all(i.hom_dimension_to(label) == 0
               for i in algebra.indecomposable_injectives())
    regular = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
    assert regular.reject_of(cogenerator).source.is_zero
    return {'field': field_name, 'family_index': n, 'algebra_dimension': 8,
            'label': label.dimension_vector,
            'inverse_translate': translated.dimension_vector,
            'torsion_part': torsion.dimension_vector,
            'quotient': simple.dimension_vector,
            'label_and_torsion_faithful': True,
            'ext1_torsion_self': 1, 'ext2_quotient_to_torsion': 1,
            'all_checks_passed': True}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(
        'data/asai-bicompact/torsion-part-translated-label.json'))
    args = parser.parse_args()
    record = {'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
              'conventions': 'right modules; row matrices; paths in traversal order',
              'base_arrows': ARROWS, 'base_zero_relation': ['b', 'a'],
              'checks': [verify(field, thick) for field in ['Q', 'F5']
                         for thick in [False, True]],
              'faithful_family_checks': [verify_faithful_family(field, n)
                                        for field in ['Q', 'F2', 'F5']
                                        for n in [1, 2, 3]]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'checks': len(record['checks']),
                      'faithful_family_checks': len(record['faithful_family_checks']),
                      'all_passed': True, 'qpa_rust': record['version']}))


if __name__ == '__main__':
    main()

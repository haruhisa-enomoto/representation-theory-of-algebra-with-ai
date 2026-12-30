#!/usr/bin/env python3
"""Check periodic self-Ext obstructions over unbalanced Kronecker extensions."""

import argparse
import itertools
import json
import sys
from importlib.metadata import version
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure


def build(r, characteristic):
    parent = qpa.PathAlgebra(qpa.Field.prime(characteristic), qpa.Quiver(
        ['v0', 'v1'], [('v0', 'v1', 'a'), ('v0', 'v1', 'b')]
        + [('v1', 'v0', f'c{i}') for i in range(r)]))
    a, b = parent.generator('a'), parent.generator('b')
    c = [parent.generator(f'c{i}') for i in range(r)]
    algebra = parent.quotient(
        [a * c[i] - b * c[i + 1] for i in range(r - 1)]
        + [a * c[-1], b * c[0]] + [x * b for x in c])
    assert int(algebra.dimension()) == 4 * r + 2
    assert [p.dimension_vector for p in algebra.indecomposable_projectives()] == [[r, r + 1]] * 2
    return algebra


def presentation(algebra, m):
    a, b = algebra.generator('a'), algebra.generator('b')
    zero = a - a
    return algebra.homomorphism_of_projectives_from_matrix(
        [[b if i == j else a if i == j + 1 else zero for j in range(m)]
         for i in range(m + 1)], [2] * m, [1] * (m + 1))


def verify(r, characteristic):
    algebra = build(r, characteristic)
    k_module = algebra.module_from_integer_matrices([1, 1], [('a', [[1]])])
    l_module = k_module.first_syzygy()
    assert l_module.dimension_vector == [r - 1, r]
    assert l_module.first_syzygy().isomorphic_to(k_module)
    records = []
    for m in range(r - 1, r + 3):
        sigma = presentation(algebra, m)
        module = sigma.cokernel()
        copies = m - r + 1
        assert module.dimension_vector == [m + 1, m + 2]
        assert len(module.hom_basis_to(module) or []) == 1
        kernel = sigma.kernel()
        if copies:
            summands = kernel.decompose()
            assert len(summands) == copies
            assert all(s.isomorphic_to(k_module) for s in summands)
            assert module.first_syzygy().first_syzygy().isomorphic_to(kernel)
        else:
            assert kernel.is_zero and module.projective_dimension(1) == 1
        current, profile = module, []
        for degree in range(1, 9):
            value = current.ext1(module).dimension
            profile.append(value)
            assert value == (copies if degree >= 3 and degree % 2 else 0)
            current = current.first_syzygy()
            if current.is_zero:
                profile += [0] * (8 - degree)
                break
        records.append(dict(m=m, dimension=module.dimension_vector,
                            second_syzygy_k_copies=copies, self_ext_1_through_8=profile))
    return dict(return_arrows=r, characteristic=characteristic,
                algebra_dimension=int(algebra.dimension()),
                periodic_modules=[k_module.dimension_vector, l_module.dimension_vector],
                records=records)


def census():
    algebra = build(3, 2)
    pool = list(qpa.QuiverAlgebra.from_quotient_algebra(algebra).all_indec_modules_of_length_at_most(5))
    bounded_count = len(pool)
    for module in algebra.indecomposable_projectives() + algebra.indecomposable_injectives():
        if not any(module.dimension_vector == other.dimension_vector and module.isomorphic_to(other)
                   for other in pool):
            pool.append(module)
    certified, unresolved = {}, []
    for index, module in enumerate(pool):
        check = self_orthogonal_closure(module, 128, 2048)
        if check.status == 'certified':
            certified[index] = check
        elif check.status == 'unresolved':
            unresolved.append([index, module.dimension_vector])
    edges = [[i, j] for i, j in itertools.combinations(certified, 2)
             if mutually_orthogonal(pool[i], certified[i], pool[j], certified[j])]
    return dict(bounded_length=5, bounded_count=bounded_count, total=len(pool),
                certified=[dict(i=i, dim=pool[i].dimension_vector,
                                pd=pool[i].projective_dimension(4),
                                id=pool[i].injective_dimension(4),
                                syzygies=[s.dimension_vector for s in certified[i].types])
                           for i in certified], unresolved=unresolved, edges=edges)


def small_pool():
    algebra = build(3, 2)
    pool = algebra.indecomposable_projectives() + algebra.indecomposable_injectives()
    pool += [presentation(algebra, m).cokernel() for m in [1, 2]]
    names = ['P0', 'P1', 'I0', 'I1', 'N1', 'N2']
    assert all(not pool[i].isomorphic_to(pool[j]) for i, j in itertools.combinations(range(6), 2))
    checks = [self_orthogonal_closure(module, 128, 2048) for module in pool]
    assert all(check.status == 'certified' for check in checks)
    return dict(names=names, dimensions=[m.dimension_vector for m in pool],
                edges=[[names[i], names[j]] for i, j in itertools.combinations(range(6), 2)
                       if mutually_orthogonal(pool[i], checks[i], pool[j], checks[j])])


def complex_profiles():
    from lib.presilting_window_qpa import TensorWindow, ext_profile, hom_data, module_data, syzygy_chain

    algebra = build(3, 2)
    window = TensorWindow(algebra, 3)
    records = []
    for m in [3, 4, 5]:
        resolution = presentation(algebra, m).cokernel().projective_resolution()
        for length in [2, 3, 4]:
            terms = [resolution.object(i) for i in reversed(range(length))]
            differentials = [resolution.differential(i) for i in reversed(range(1, length))]
            data = [module_data(term) for term in terms]
            module = window.tensor_module_from_data(
                [x[0] for x in data], [x[1] for x in data],
                [hom_data(d) for d in differentials], 0)
            profile = ext_profile(syzygy_chain(module, 3), module)
            expected = {2: [0, 0, 0], 3: [0, (m - 2) * (m + 1), 0],
                        4: [0, 0, m - 2]}[length]
            assert profile == expected
            records.append(dict(m=m, length=length,
                                projective_terms=[t.top().dimension_vector for t in terms],
                                positive_self_hom_1_through_3=profile))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['verify', 'census', 'complexes'], default='verify')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = dict(engine='QPA Rust port through Python bindings', engine_version=version('qpa-rust'),
                  module_side='right', path_product='traversal order', mode=args.mode)
    if args.mode == 'verify':
        result.update(checks=[verify(r, p) for p in [2, 3] for r in [2, 3, 4, 5]],
                      six_object_pool_GF2=small_pool())
    elif args.mode == 'complexes':
        result.update(field='GF(2)', return_arrows=3, records=complex_profiles())
    else:
        result.update(field='GF(2)', return_arrows=3, census=census())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

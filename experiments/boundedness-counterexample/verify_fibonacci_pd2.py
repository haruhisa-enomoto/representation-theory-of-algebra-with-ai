#!/usr/bin/env python3
"""Check the Fibonacci pd-two obstruction and the first A_4 module pool."""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def build(n):
    arrows = [('v0', 'v1', f'r{i}') if i % 2 else ('v1', 'v0', f'r{i}')
              for i in range(1, n + 1)]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(['v0', 'v1'], arrows))
    return parent.quotient([
        parent.generator(f'r{i}') * parent.generator(f'r{j}')
        for i in range(1, n + 1) for j in range(1, i) if (i - j) % 2
    ])


def ext_profile(source, target, bound):
    profile = []
    for _ in range(bound):
        profile.append(source.ext1(target).dimension)
        source = source.first_syzygy()
    assert source.is_projective
    return profile


def check_structure(n):
    algebra = build(n)
    p0, p1 = algebra.indecomposable_projectives()
    assert [len(p.radical_series()) for p in (p0, p1)] == [n + 1, n]
    simple_pd = [s.projective_dimension(n) for s in algebra.simple_modules()]
    assert max(simple_pd) == n
    first_arrow = algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator('r1')]], [2], [1])
    assert first_arrow.kernel().is_zero
    k_module = first_arrow.cokernel()
    assert k_module.projective_dimension(1) == 1
    assert k_module.first_syzygy().isomorphic_to(p1)
    loop = algebra.generator('r1') * algebra.generator('r2')
    loop_map = algebra.homomorphism_of_projectives_from_matrix([[loop]], [1], [1])
    module = loop_map.cokernel()
    assert module.projective_dimension(2) == 2
    assert module.top().dimension_vector == [1, 0]
    assert module.first_syzygy().isomorphic_to(k_module)
    ext2 = module.first_syzygy().ext1(module).dimension
    assert ext2 >= 1
    return dict(n=n, algebra_dimension=int(algebra.dimension()), simple_pd=simple_pd,
                projective_dimensions=[p0.dimension_vector, p1.dimension_vector],
                K_dimension=k_module.dimension_vector, pd2_quotient_dimension=module.dimension_vector,
                pd2_quotient_ext2=ext2)


def check_a4_pool():
    algebra = build(4)
    pool = list(qpa.QuiverAlgebra.from_quotient_algebra(algebra)
                .all_indec_modules_of_length_at_most(5))
    bounded_size = len(pool)
    for module in algebra.indecomposable_projectives() + algebra.indecomposable_injectives():
        if not any(module.dimension_vector == other.dimension_vector
                   and module.isomorphic_to(other) for other in pool):
            pool.append(module)
    k_module = algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator('r1')]], [2], [1]).cokernel()
    p1 = algebra.indecomposable_projectives()[1]
    records, rigid_indices = [], []
    for index, module in enumerate(pool):
        pd = module.projective_dimension(4)
        profile = ext_profile(module, module, 4)
        assert pd != 2 or profile[1] > 0, index
        record = dict(index=index, dimension_vector=module.dimension_vector,
                      projective_dimension=pd, self_ext=profile,
                      in_bounded_census=index < bounded_size)
        if pd == 2 and module.top().dimension_vector[1] == 0:
            u, v = 0, 0
            for summand in module.first_syzygy().decompose():
                if summand.isomorphic_to(k_module):
                    u += 1
                else:
                    assert summand.isomorphic_to(p1)
                    v += 1
            t = module.top().dimension_vector[0]
            assert u > 0 and u + v <= t and profile[1] >= u * u
            record['resolution_multiplicities'] = dict(u=u, v=v, t=t)
        if not any(profile):
            rigid_indices.append(index)
            record['injective_dimension'] = module.injective_dimension(4)
        records.append(record)
    edges, profiles = [], []
    for i in rigid_indices:
        for j in rigid_indices:
            value = ext_profile(pool[i], pool[j], 4)
            profiles.append(dict(source=i, target=j, ext=value))
            if i < j and not any(value) and not any(ext_profile(pool[j], pool[i], 4)):
                edges.append([i, j])
    assert len(rigid_indices) == 4 and len(edges) == 2
    assert all(records[i]['projective_dimension'] == 0
               or records[i]['injective_dimension'] == 0 for i in rigid_indices)
    assert set(sum(edges, [])) == set(rigid_indices)
    return dict(length_bound=5, bounded_pool_size=bounded_size, pool_size=len(pool),
                modules=records, self_orthogonal_indices=rigid_indices,
                compatibility_edges=edges, self_orthogonal_cross_profiles=profiles,
                clique_number=2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = dict(field='GF(2)', module_side='right', path_product='traversal order',
                  engine='QPA Rust port through Python bindings', engine_version=version('qpa-rust'),
                  presentation='r_i:0->1 for odd i, r_i:1->0 for even i; r_i*r_j=0 for i>j and i-j odd',
                  structural_checks=[check_structure(n) for n in range(3, 9)],
                  A4_pool=check_a4_pool())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(structural_checks=result['structural_checks'],
                         A4_pool={key: result['A4_pool'][key] for key in
                                  ('bounded_pool_size', 'pool_size', 'self_orthogonal_indices',
                                   'compatibility_edges', 'clique_number')})))


if __name__ == '__main__':
    main()

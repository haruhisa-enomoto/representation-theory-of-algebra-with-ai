#!/usr/bin/env python3
"""Finite QPA checks of the rank-two global-dimension-two syzygy formula.

This checks small module pools, not the all-module theorem in the proof note.
All algebra, decomposition, resolution, and Ext operations are delegated to QPA.
"""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def build_algebra(p, q):
    arrows = [('v0', 'v1', f'a{i}') for i in range(p)]
    arrows += [('v1', 'v0', f'c{j}') for j in range(q)]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(['v0', 'v1'], arrows))
    return parent.quotient([
        parent.generator(f'c{j}') * parent.generator(f'a{i}')
        for j in range(q) for i in range(p)
    ])


def check_pool(p, q, bound):
    algebra = build_algebra(p, q)
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    assert int(algebra.dimension()) == 2 + p + q + p * q
    assert [m.projective_dimension(2) for m in simples] == [1, 2]
    assert [m.dimension_vector for m in projectives] == [[1 + p * q, p], [q, 1]]
    pool = list(qpa.QuiverAlgebra.from_quotient_algebra(algebra)
                .all_indec_modules_of_length_at_most(bound))
    bounded_pool_size = len(pool)
    for module in projectives + algebra.indecomposable_injectives():
        if not any(module.dimension_vector == other.dimension_vector
                   and module.isomorphic_to(other) for other in pool):
            pool.append(module)

    records, syzygies = [], []
    for index, module in enumerate(pool):
        syzygy = module.first_syzygy()
        syzygies.append(syzygy)
        u, v = 0, 0
        for summand in ([] if syzygy.is_zero else syzygy.decompose()):
            if summand.isomorphic_to(simples[0]):
                u += 1
            else:
                assert summand.isomorphic_to(projectives[1]), (p, q, index)
                v += 1
        defect = simples[0].ext1(module).dimension
        pd = module.projective_dimension(2)
        idim = module.injective_dimension(2)
        assert (pd == 2) == (u > 0), (p, q, index)
        assert (idim == 2) == (defect > 0), (p, q, index)
        ext1 = module.ext1(module).dimension
        ext2 = syzygy.ext1(module).dimension
        assert ext2 == u * defect, (p, q, index)
        assert (ext2 == 0) == (pd <= 1 or idim <= 1), (p, q, index)
        records.append(dict(
            index=index, dimension_vector=module.dimension_vector,
            in_bounded_census=index < bounded_pool_size,
            syzygy_S0_multiplicity=u, syzygy_P1_multiplicity=v,
            ext1_S0_to_module=defect, projective_dimension=pd,
            injective_dimension=idim, self_ext1=ext1, self_ext2=ext2,
        ))

    ext2_matrix = []
    for i, first in enumerate(records):
        row = []
        for j, second in enumerate(records):
            value = syzygies[i].ext1(pool[j]).dimension
            assert value == first['syzygy_S0_multiplicity'] * second['ext1_S0_to_module']
            assert (value == 0) == (first['projective_dimension'] <= 1
                                   or second['injective_dimension'] <= 1)
            row.append(value)
        ext2_matrix.append(row)
    return dict(p=p, q=q, length_bound=bound, algebra_dimension=int(algebra.dimension()),
                bounded_pool_size=bounded_pool_size, pool_size=len(pool), modules=records,
                ordered_pairs_checked=len(pool) ** 2, ext2_matrix=ext2_matrix)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = dict(
        field='GF(2)', module_side='right', path_product='traversal order',
        engine='QPA Rust port through Python bindings', engine_version=version('qpa-rust'),
        presentations='p arrows a_i:0->1, q arrows c_j:1->0, relations c_j*a_i=0',
        scope='bounded indecomposable census plus all indecomposable projectives and injectives',
        pools=[check_pool(p, q, bound) for p, q, bound in [(2, 2, 4), (3, 1, 3), (1, 3, 3)]],
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(engine_version=result['engine_version'], pools=[
        {key: pool[key] for key in ('p', 'q', 'length_bound', 'bounded_pool_size',
                                   'pool_size', 'ordered_pairs_checked')}
        for pool in result['pools']
    ])))


if __name__ == '__main__':
    main()

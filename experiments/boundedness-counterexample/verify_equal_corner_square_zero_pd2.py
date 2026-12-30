#!/usr/bin/env python3
"""Finite checks of second-Ext nonvanishing for square-zero Kronecker extensions."""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def identity(r):
    return [[int(i == j) for j in range(r)] for i in range(r)]


def zero(r):
    return [[0] * r for _ in range(r)]


def build(left, right):
    """Normalized actions L_b=1 and R_a=1; matrices act on columns."""
    m, r = len(left), len(left[0])
    names = ['a', 'b'] + [f'd{i}' for i in range(m - 2)]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        ['v0', 'v1'], [('v0', 'v1', name) for name in names]
        + [('v1', 'v0', f'c{j}') for j in range(r)]))
    forwards = [parent.generator(name) for name in names]
    returns = [parent.generator(f'c{j}') for j in range(r)]
    relations = []
    for x, forward in enumerate(forwards):
        for j, ret in enumerate(returns):
            if x != 1:
                value = forward * ret
                for i in range(r):
                    if left[x][i][j]:
                        value = value - forwards[1] * returns[i]
                relations.append(value)
            if x != 0:
                value = ret * forward
                for i in range(r):
                    if right[x][i][j]:
                        value = value - returns[i] * forwards[0]
                relations.append(value)
    relations += [x * a * y for x in returns for a in forwards for y in returns]
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == 2 + m + 4 * r
    assert [p.dimension_vector for p in algebra.indecomposable_projectives()] == [
        [r + 1, m + r], [r, r + 1]]
    assert [len(p.radical_series()) for p in algebra.indecomposable_projectives()] == [4, 3]
    return algebra, names


def verify(label, left, right, inflated):
    algebra, names = build(left, right)
    m = len(names)
    if inflated:
        module = algebra.module_from_integer_matrices([1, m], [
            (name, [[int(i == j) for j in range(m)]]) for i, name in enumerate(names)])
    else:
        loop = algebra.generator('b') * algebra.generator('c0')
        module = algebra.homomorphism_of_projectives_from_matrix([[loop]], [1], [1]).cokernel()
    assert module.projective_dimension(2) == 2
    resolution = module.projective_resolution()
    top0, top1, top2 = [resolution.object(i).top().dimension_vector for i in range(3)]
    t, u, v, s = top0[0], top1[0], top1[1], top2[1]
    assert top0[1] == top2[0] == 0 and s == u > 0
    assert v < t
    ext2 = module.first_syzygy().ext1(module).dimension
    lower_bound = u * ((m - 1) * t - v)
    assert ext2 >= lower_bound > 0
    return dict(label=label, forward_arrows=m, return_arrows=len(left[0]),
                left_actions=left, right_actions=right, algebra_dimension=int(algebra.dimension()),
                module_construction='inflated hereditary P0' if inflated else 'P0/(b*c0)A',
                module_dimension=module.dimension_vector,
                resolution_multiplicities=dict(t=t, u=u, v=v, s=s),
                self_ext1=module.ext1(module).dimension, self_ext2=ext2,
                self_ext2_lower_bound=lower_bound)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    z, one = zero(2), identity(2)
    nil = [[0, 0], [1, 0]]
    diag = [[0, 0], [0, 1]]
    irred = [[0, 1], [1, 1]]
    records = [verify(f'old-normal-{i}', [s, one], [one, t], True)
               for i, (s, t) in enumerate([(z, z), (z, nil), (z, diag), (z, irred), (nil, nil)])]
    records.append(verify('three-forward', [z, one, z], [one, nil, nil], False))
    nil3 = [[0, 0, 0], [1, 0, 0], [0, 1, 0]]
    nil3_square = [[0, 0, 0], [0, 0, 0], [1, 0, 0]]
    records.append(verify('four-forward', [zero(3), identity(3), zero(3), zero(3)],
                          [identity(3), nil3, nil3, nil3_square], False))
    result = dict(field='GF(2)', module_side='right', path_product='traversal order',
                  engine='QPA Rust port through Python bindings', engine_version=version('qpa-rust'),
                  records=records)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps([{key: row[key] for key in ('label', 'module_dimension', 'self_ext2',
                                               'self_ext2_lower_bound')} for row in records]))


if __name__ == '__main__':
    main()

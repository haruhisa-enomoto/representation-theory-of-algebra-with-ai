"""Construct the two D(3) AR graphs and an exact prescribed-pair oracle.

QPA supplies all module operations. The oracle enumerates projective
coordinates in Ext^1 and weights each representative by q-1. Scaling a
nonzero extension class preserves its middle isomorphism class.
"""
import argparse
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.ar_knitting_qpa import knit_indecomposables, isomorphism_class_index


def construct(nonstandard):
    field = qpa.Field.extension(2, 2)
    edges = [('0', '0', 'a')] + [(str(i), str((i+1) % 3), f'b{i}')
                                for i in range(3)]
    paths = qpa.PathAlgebra(field, qpa.Quiver(['0', '1', '2'], edges))
    a = paths.generator('a')
    bs = [paths.generator(f'b{i}') for i in range(3)]
    def product(factors):
        result = factors[0]
        for factor in factors[1:]:
            result = result*factor
        return result
    relations = [a*a-product(bs), bs[-1]*bs[0] -
                 (bs[-1]*a*bs[0] if nonstandard else paths.zero())]
    for i in (range(3) if nonstandard else range(1, 2)):
        relations.append(product(bs[i:]+[a]+bs[:i+1]))
    algebra = paths.quotient(relations)
    assert int(algebra.dimension()) == 18
    catalog = knit_indecomposables(algebra, expected_count=48)
    assert catalog.complete
    modules = list(catalog.modules)
    n = len(modules)

    def multiplicities(module):
        result = [0]*n
        if not module.is_zero:
            for summand in module.decompose():
                result[isomorphism_class_index(modules, summand)] += 1
        return result

    hom = [[len(x.hom_basis_to(y)) for y in modules] for x in modules]
    theta, tau = [[0]*n for _ in modules], [[0]*n for _ in modules]
    for j, module in enumerate(modules):
        if module.is_projective:
            middle, translate = multiplicities(module.radical()), [0]*n
        else:
            injection, projection = module.almost_split_sequence()
            middle = multiplicities(projection.source)
            translate = multiplicities(injection.source)
        for t in range(n):
            theta[t][j], tau[t][j] = middle[t], translate[t]

    # This is the first higher-rank ambiguity found on this graph. Labels are
    # the deterministic knitting order, not the dimension-vector ordering.
    u, v = 12, 17
    assert modules[u].dimension_vector == [4, 1, 2]
    assert modules[v].dimension_vector == [2, 2, 2]
    extension = modules[v].ext1(modules[u])
    assert extension.dimension == 4
    scalars = [field.element_from_coefficients(list(c))
               for c in itertools.product(range(2), repeat=2)]
    one = scalars.index(field.element(1))
    direct_sum = qpa.MatrixModule.direct_sum([extension.syzygy_inclusion.range, modules[u]])
    ip, iu = direct_sum.direct_sum_inclusions()
    split = tuple(int(i == u)+int(i == v) for i in range(n))
    counts, witnesses = Counter({split: 1}), {split: (0,)*extension.dimension}
    for coordinates in itertools.product(range(4), repeat=extension.dimension):
        if not any(coordinates) or next(c for c in coordinates if c) != one:
            continue
        morphism = extension.basis[0].zero()
        for coefficient, basis_map in zip(coordinates, extension.basis):
            if coefficient:
                morphism = morphism.add(basis_map.scale(scalars[coefficient]))
        injection = extension.syzygy_inclusion.compose(ip).add(morphism.negate().compose(iu))
        middle = tuple(multiplicities(injection.cokernel()))
        counts[middle] += 3
        witnesses.setdefault(middle, coordinates)
    assert sum(counts.values()) == 4**extension.dimension
    case = dict(m=3, nonstandard=nonstandard, field=4,
                dimensions=[module.dimension_vector for module in modules],
                hom=hom, theta=theta, tau=tau,
                pair_oracles=[dict(u=u, v=v, ext=extension.dimension,
                                   counts=[dict(m=m, count=count, witness=witnesses[m])
                                           for m, count in sorted(counts.items())])])
    print('nonstandard', nonstandard, 'indecs', n, 'pair middles', len(counts), flush=True)
    return case


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path(
        'data/extension-closed-subcategories/d3-completion-input.json'))
    args = parser.parse_args()
    cases = [construct(False), construct(True)]
    assert cases[0]['theta'] == cases[1]['theta'] and cases[0]['tau'] == cases[1]['tau']
    assert cases[0]['hom'] == cases[1]['hom']
    assert cases[0]['pair_oracles'] == cases[1]['pair_oracles']
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(dict(complete=True, cases=cases), indent=2)+'\n')


if __name__ == '__main__':
    main()

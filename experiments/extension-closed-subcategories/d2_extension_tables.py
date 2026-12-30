"""Produce complete D(2), D(2)' extension-middle tables over F2 and F4.

QPA supplies all algebra/module operations. These are verification inputs,
not the AR-only realization algorithm. See the accompanying result report.
"""
import argparse
import importlib.metadata
import itertools
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
from lib.ar_knitting_qpa import knit_indecomposables, isomorphism_class_index


def compute(nonstandard, degree):
    field = qpa.Field.prime(2) if degree == 1 else qpa.Field.extension(2, degree)
    scalars = [field.element_from_coefficients(list(c))
               for c in itertools.product(range(2), repeat=degree)]
    quiver = qpa.Quiver(['1', '2'], [('1', '1', 'a'), ('1', '2', 'b'), ('2', '1', 'c')])
    paths = qpa.PathAlgebra(field, quiver)
    a, b, c = [paths.generator(x) for x in ('a', 'b', 'c')]
    relations = ([a*a-b*c, c*b-c*a*b, b*c*a*b, c*a*b*c] if nonstandard
                 else [a*a-b*c, c*b])
    algebra = paths.quotient(relations)
    assert int(algebra.dimension()) == 10
    catalog = knit_indecomposables(algebra, expected_count=20)
    assert catalog.complete
    modules = list(catalog.modules)
    n = len(modules)

    def vector(module):
        result = [0]*n
        if not module.is_zero:
            for summand in module.decompose():
                index = isomorphism_class_index(modules, summand)
                assert index is not None
                result[index] += 1
        assert sum(result[i]*modules[i].dimension for i in range(n)) == module.dimension
        return result

    hom = [[len(x.hom_basis_to(y)) for y in modules] for x in modules]
    theta, tau = [[0]*n for _ in modules], [[0]*n for _ in modules]
    for j, module in enumerate(modules):
        if module.is_projective:
            middle, translate = vector(module.radical()), [0]*n
        else:
            first, second = module.almost_split_sequence()
            middle, translate = vector(second.source), vector(first.source)
        for i in range(n):
            theta[i][j], tau[i][j] = middle[i], translate[i]
    result = dict(nonstandard=nonstandard, field=2**degree, dimension=10,
                  dimensions=[m.dimension_vector for m in modules], hom=hom,
                  theta=theta, tau=tau, ext=[[0]*n for _ in modules], middles=[])
    for v in range(n):
        for u in range(n):
            ext = modules[v].ext1(modules[u])
            result['ext'][v][u] = ext.dimension
            middles = {tuple(int(i == u)+int(i == v) for i in range(n))}
            if ext.dimension:
                inclusion = ext.syzygy_inclusion
                ambient = qpa.MatrixModule.direct_sum([inclusion.range, modules[u]])
                into_projective, into_submodule = ambient.direct_sum_inclusions()
                for coefficients in itertools.product(range(2**degree), repeat=ext.dimension):
                    if not any(coefficients):
                        continue
                    representative = ext.basis[0].zero()
                    for coefficient, basis_map in zip(coefficients, ext.basis):
                        if coefficient:
                            representative = representative.add(basis_map.scale(scalars[coefficient]))
                    injection = inclusion.compose(into_projective).add(
                        representative.negate().compose(into_submodule))
                    assert injection.is_injective
                    middles.add(tuple(vector(injection.cokernel())))
            result['middles'].append(dict(u=u, v=v, m=sorted(middles)))
        print(f"D2 nonstandard={nonstandard} field={2**degree} quotient={v}", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    payload = dict(date=datetime.now().astimezone().isoformat(), engine='qpa-rust',
                   version=importlib.metadata.version('qpa-rust'), complete=False,
                   conventions='right modules, traversal-order paths, zero-based AR labels', cases=[])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    try:
        for degree in (1, 2):
            for nonstandard in (False, True):
                payload['cases'].append(compute(nonstandard, degree))
                args.out.write_text(json.dumps(payload, indent=2)+'\n')
        payload['complete'] = True
    finally:
        args.out.write_text(json.dumps(payload, indent=2)+'\n')


if __name__ == '__main__':
    main()

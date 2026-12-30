"""Bound one-step lower-block tilting mutations of the 7708 ARC algebra.

The QPA calculation uses only the 190-dimensional diagonal algebra and J.
It does not materialize the connecting bimodule or the final ARC algebra.
--completed-run accepts the raw output of the completed discovery calculation;
without it the fourteen proper subsets are calculated afresh by QPA.
"""
import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import platform
import time

import qpa
import sympy as sp


CARTAN = [[20, 12, 16, 6], [12, 20, 16, 2],
          [16, 16, 24, 8], [6, 2, 8, 6]]
MULTIPLICITIES = [[2, 2, 2, 0], [2, 2, 2, 2],
                  [14, 10, 24, 12], [20, 28, 32, 8]]
J_MULTIPLICITIES = [14, 10, 16, 6]


def multiply(x, y):
    return [[sum(a * b for a, b in zip(row, col, strict=True))
             for col in zip(*y, strict=True)] for row in x]


def calculate(record):
    start = time.monotonic()
    field = qpa.Field.rational()

    def scalar(value):
        value = Fraction(value)
        return field.element(value.numerator, value.denominator)

    path = qpa.PathAlgebra(field, qpa.Quiver(
        record['vertices'], [tuple(a) for a in record['arrows']]))
    relations = []
    for terms in record['relations']:
        value = path.zero()
        for names, coefficient in terms:
            term = path.generator(names[0])
            for name in names[1:]:
                term *= path.generator(name)
            value += term.scale_left(scalar(coefficient))
        relations.append(value)
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 190
    interface = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    jr = interface.right_module_over_path_algebra_with_dimensions(
        record['j_dimension_vector'],
        [(name, [[scalar(c) for c in row] for row in matrix])
         for name, matrix in record['j_arrow_matrices']])
    # Native right modules over R^op represent mathematical left R-modules.
    projectives = algebra.opposite().indecomposable_projectives()
    j = jr.dual()
    assert [p.dimension_vector for p in projectives] == CARTAN
    assert j.dimension_vector == [2, 6, 8, 2]
    connecting = [
        [sum(CARTAN[i][l] * MULTIPLICITIES[l][t] for l in range(4))
         + j.dimension_vector[i] * J_MULTIPLICITIES[t] for t in range(4)]
        for i in range(4)]
    assert sum(map(sum, connecting)) == 7328
    rows = []
    for size in range(1, 4):
        for subset in combinations(range(4), size):
            complement = [i for i in range(4) if i not in subset]
            others = qpa.MatrixModule.direct_sum(
                [projectives[i] for i in complement])
            change = [[int(i == t) for t in range(4)] for i in range(4)]
            residual, kernels, approximations = [], [], []
            for i in subset:
                reject = projectives[i].reject_of(others)
                onto = reject.cokernel_projection()
                inject = onto.range.injective_envelope()
                standard = inject.range.projective_cover()
                assert standard.is_isomorphism
                approximation = onto.compose(inject).compose(standard.inverse())
                counts = [approximation.range.projective_description().count(t + 1)
                          for t in range(4)]
                assert all(counts[t] == 0 for t in subset)
                kernel, cokernel = approximation.kernel(), approximation.cokernel()
                assert all(kernel.dimension_vector[t] == 0 for t in complement)
                dj = (j.dimension_vector[i]
                      - sum(counts[t] * j.dimension_vector[t] for t in range(4))
                      + len(cokernel.hom_basis_to(j)))
                assert dj >= 0
                d = [sum(kernel.dimension_vector[l] * MULTIPLICITIES[l][t]
                         for l in range(4)) + dj * J_MULTIPLICITIES[t]
                     for t in range(4)]
                for t in range(4):
                    change[t][i] = counts[t] - int(t == i)
                residual.append(d)
                kernels.append(kernel.dimension_vector)
                approximations.append(counts)
            changed = multiply(multiply(list(map(list, zip(*change))), CARTAN), change)
            bottom_sum = list(map(sum, change))
            cross = [sum(bottom_sum[i] * connecting[i][t] for i in range(4))
                     for t in range(4)]
            row = {
                'subset': list(subset), 'approximation_multiplicities': approximations,
                'kernel_dimensions': kernels, 'residual_Hom_vectors': residual,
                'total_residual_vector': [sum(d[t] for d in residual) for t in range(4)],
                'bottom_change': change, 'bottom_sum': bottom_sum,
                'bottom_core_dimension': sum(map(sum, changed)), 'cross_vector': cross,
                'base_Euler_dimension': 190 + sum(map(sum, changed)) + sum(cross)}
            rows.append(row)
            print('completed subset', list(subset), flush=True)
    return {'cartan': CARTAN, 'connecting_corner_matrix': connecting,
            'cases': rows, 'native_elapsed_seconds': time.monotonic() - start}


def add_bounds(raw):
    assert raw['cartan'] == CARTAN
    c = sp.Matrix(CARTAN)
    f = sp.Matrix(raw['connecting_corner_matrix'])
    assert f == c * sp.Matrix(MULTIPLICITIES) + sp.Matrix([2, 6, 8, 2]) * sp.Matrix([J_MULTIPLICITIES])
    one = sp.ones(4, 1)
    p = [int(x) for x in c * one]
    minors = [int(c[:n, :n].det()) for n in range(1, 5)]
    assert minors == [20, 256, 2048, 4096]
    expected = {tuple(s) for n in range(1, 4) for s in combinations(range(4), n)}
    assert {tuple(row['subset']) for row in raw['cases']} == expected
    assert len(raw['cases']) == len(expected) == 14
    for row in raw['cases']:
        d = sp.Matrix(row['bottom_change'])
        v = d * one
        assert list(v) == row['bottom_sum']
        assert int(sum(d.T * c * d)) == row['bottom_core_dimension']
        assert list(v.T * f) == row['cross_vector']
        assert row['total_residual_vector'] == [
            sum(x[t] for x in row['residual_Hom_vectors']) for t in range(4)]
        base = 190 + row['bottom_core_dimension'] + sum(row['cross_vector'])
        assert base == row['base_Euler_dimension']
        assert all(b > 0 for b in row['cross_vector'])
        rho = 2 + min(Fraction(b, pj) for b, pj in zip(row['cross_vector'], p, strict=True))
        s = sum(row['total_residual_vector'])
        bound = base + rho * s + Fraction(s * s, 190)
        row.update({'total_residual_dimension': s, 'rho': str(rho),
                    'rational_lower_bound': str(bound),
                    'integer_lower_bound': -(-bound.numerator // bound.denominator)})
        assert row['integer_lower_bound'] > 7708
    # For the full subset, m C >= 1^t F implies dimension >= 7708.
    # Equality requires m C = 1^t F, whose unique solution is not nonnegative.
    full_solution = (one.T * f) * c.inv()
    assert list(full_solution) == [-sp.Rational(45, 4), sp.Rational(55, 4), 83, 88]
    raw.update({'leading_principal_minors': minors,
                'proper_subset_minimum_lower_bound': min(x['integer_lower_bound'] for x in raw['cases']),
                'full_subset_equality_solution': [str(x) for x in full_solution],
                'full_subset_strictly_larger_than': 7708})
    assert raw['proper_subset_minimum_lower_bound'] == 11377
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--corner', type=Path, default=Path(
        'data/auslander-reiten-counterexample/factor-swap-core-corner.json'))
    parser.add_argument('--completed-run', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    raw = (json.loads(args.completed_run.read_text()) if args.completed_run
           else calculate(json.loads(args.corner.read_text())))
    result = add_bounds(raw)
    result.update({
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'backend': 'Python QPA', 'qpa_version': version('qpa-rust'),
        'python_version': platform.python_version(), 'field': 'Q',
        'input': str(args.corner), 'input_sha256': sha256(args.corner.read_bytes()).hexdigest(),
        'conventions': 'Traversal-order paths; right R^op modules represent left R-modules.',
        'scope': 'Fourteen proper lower-block subsets and a separate full-subset inequality. No final ARC action matrices or full tilting approximations computed.',
        'completed_native_run': str(args.completed_run) if args.completed_run else None,
        'processing_elapsed_seconds': time.monotonic() - started})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print('All fifteen nonempty lower-block mutations exceed 7708; proper-subset lower bound:',
          result['proper_subset_minimum_lower_bound'])


if __name__ == '__main__':
    main()

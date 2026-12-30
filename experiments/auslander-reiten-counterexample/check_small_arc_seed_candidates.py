"""Check two proposed reductions of the ARC construction's tensor seed.

The exact scope is one two-term complex over C tensor C and fifteen specified
endomorphism algebras over Q. Only the distinguished simple in each latter
algebra is tested. This does not exclude other modules or establish any
all-degree vanishing. Algebra and module operations use Python QPA.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import time

import qpa


def check_two_term_complex(field, core_path):
    record = json.loads(core_path.read_text())
    paths = qpa.PathAlgebra(field, qpa.Quiver(record['vertices'],
                                           [tuple(a) for a in record['arrows'][:-1]]))
    relations = []
    for expression in record['relations'][:21]:
        terms = re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)', expression)
        assert '+'.join(f'({c})*{w}' for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split('*'):
                name, _, exponent = factor.partition('^')
                for _ in range(int(exponent or '1')):
                    generator = paths.generator(name)
                    term = generator if term is None else term * generator
            value += term.scale_left(field.element(int(coefficient)))
        relations.append(value)
    base = paths.quotient(relations)
    assert base.dimension() == '100'
    differential = base.homomorphism_of_projectives_from_matrix(
        [[base.generator('t2_e')], [base.generator('t1_e')]], [1], [2, 3])
    kernel = differential.kernel()
    cokernel = differential.cokernel()
    assert differential.source.projective_description() == [1]
    assert differential.range.projective_description() == [2, 3]
    assert kernel.dimension_vector == [4, 2, 2, 1]
    assert cokernel.dimension_vector == [4, 6, 6, 5]
    negative_hom = base.indecomposable_projectives()[3].hom_basis_to(kernel)
    assert negative_hom is not None and len(negative_hom) == 1
    return {
        'algebra_dimension': 100, 'vertices': record['vertices'],
        'complex_degrees': [-1, 0],
        'differential': [['t2_e'], ['t1_e']],
        'source_projectives': [1], 'target_projectives': [2, 3],
        'kernel_dimension_vector': kernel.dimension_vector,
        'cokernel_dimension_vector': cokernel.dimension_vector,
        'Hom_P_ff_to_kernel_dimension': len(negative_hom),
        'consequence': 'Hom(P_ff,T[-1]) has dimension one; adjoining the other stalk projectives does not give a tilting complex.',
    }


def check_shared_variable(field, r, s):
    def scalar(value):
        value = Fraction(value)
        return field.element(value.numerator, value.denominator)

    paths = qpa.PathAlgebra(field, qpa.Quiver(['e'],
                                           [('e', 'e', name) for name in ['x', 'y', 'z']]))
    x, y, z = [paths.generator(name) for name in ['x', 'y', 'z']]
    ambient = paths.quotient([x*x, y*y, z*z, x*y+(y*x).scale_left(scalar(2)),
                             x*z+(z*x).scale_left(scalar(r)),
                             y*z+(z*y).scale_left(scalar(s))])
    assert ambient.dimension() == '8'
    x, y, z = [ambient.generator(name) for name in ['x', 'y', 'z']]
    ell_1, ell_2 = x+y, x+z
    n_1 = ambient.homomorphism_of_projectives_from_matrix([[ell_1]], [1], [1]).cokernel()
    n_2 = ambient.homomorphism_of_projectives_from_matrix([[ell_2]], [1], [1]).cokernel()
    n_12 = ambient.homomorphism_of_projectives_from_matrix([[ell_1, ell_2]], [1, 1], [1]).cokernel()
    parts = [ambient.indecomposable_projectives()[0], n_1, n_2, n_12]
    assert [m.dimension for m in parts] == [8, 4, 4, 2]
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(parts)
    assert not result.relations_may_be_incomplete
    algebra = result.quotient_algebra
    assert algebra is not None
    simple = algebra.simple_modules()[3]
    resolution = simple.projective_resolution()
    betti = []
    for degree in range(5):
        row = resolution.object(degree).projective_description()
        betti.append(row)
        if degree > 0 and 4 in row:
            break
    regular_ext = []
    if all(4 not in row for row in betti[1:]):
        syzygy = simple
        for _ in range(1, 5):
            regular_ext.append([syzygy.ext1(p).dimension
                                for p in algebra.indecomposable_projectives()])
            syzygy = syzygy.first_syzygy()
        assert any(any(row) for row in regular_ext)
    row = {
        'parameters': {'q_xy': '2', 'q_xz': r, 'q_yz': s},
        'ambient_dimension': 8, 'generator_summand_dimensions': [8, 4, 4, 2],
        'endomorphism_algebra_dimension': int(algebra.dimension()),
        'quiver': result.quiver.arrows,
        'cartan': [p.dimension_vector for p in algebra.indecomposable_projectives()],
        'distinguished_vertex': 4,
        'minimal_projective_descriptions': betti,
        'self_ext_dimensions_in_computed_degrees': [b.count(4) for b in betti],
        'regular_ext_by_projective_in_degrees_1_to_4': regular_ext,
    }
    if r == s == '1/2':
        assert row['endomorphism_algebra_dimension'] == 50
        assert row['cartan'] == [[8,4,4,2],[4,4,2,2],[4,2,4,2],[2,2,2,2]]
        assert betti == [[4], [2, 3], [1, 4]]
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--core', type=Path, default=Path('data/auslander-reiten-counterexample/tensor-first-core.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    field = qpa.Field.rational()
    complex_obstruction = check_two_term_complex(field, args.core)
    print('two-term-complex obstruction checked', flush=True)
    parameters = [(r, r) for r in ['1', '2', '3', '-1', '-2', '-1/2', '1/2']]
    parameters += [(r, '1/2') for r in ['1', '2', '3', '-1', '-2', '-1/2']]
    parameters += [('2', '3'), ('3', '2')]
    cases = []
    for r, s in parameters:
        row = check_shared_variable(field, r, s)
        cases.append(row)
        print(json.dumps({'r': r, 's': s, 'dimension': row['endomorphism_algebra_dimension'],
                          'self_ext': row['self_ext_dimensions_in_computed_degrees'],
                          'regular_ext': row['regular_ext_by_projective_in_degrees_1_to_4']}), flush=True)
    certificate = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'engine': 'Python QPA', 'qpa_version': version('qpa-rust'),
        'python_version': platform.python_version(), 'field': 'Q',
        'conventions': 'Right modules, row actions, traversal-order paths, QPA basic-endomorphism vertex order',
        'core_source': str(args.core), 'two_term_complex': complex_obstruction,
        'shared_variable_cases': cases,
        'scope': 'One negative Hom obstruction and fifteen fixed distinguished-simple tests; no all-module or all-degree assertion.',
        'elapsed_seconds': time.monotonic()-start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2)+'\n')


if __name__ == '__main__':
    main()

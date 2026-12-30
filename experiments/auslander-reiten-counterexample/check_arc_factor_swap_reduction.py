"""Check finite inputs and dimension arithmetic for the factor-swap ARC corner.

Python QPA checks the 200-dimensional core's involution and corner traces,
and the degree-three obstruction in the 44-dimensional ordinary seed corner.
The large connecting bimodule, its equivariant Euler identity, and all-degree
ARC vanishings belong to the accompanying proof, not this computation.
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


def scalar_string(value):
    return str(Fraction(int(value.numerator), int(value.denominator)))


def make_algebra(field, record, dual=True):
    arrows = record['arrows'] if dual else record['arrows'][:-1]
    paths = qpa.PathAlgebra(field, qpa.Quiver(record['vertices'], [tuple(a) for a in arrows]))
    expressions = record['relations'] if dual else record['relations'][:21]
    relations = []
    for expression in expressions:
        terms = re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)', expression)
        assert '+'.join(f'({c})*{w}' for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split('*'):
                name, separator, exponent = factor.partition('^')
                for _ in range(int(exponent) if separator else 1):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            value += term.scale_left(field.element(int(coefficient)))
        relations.append(value)
    return paths.quotient(relations), relations


def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,column)) for column in zip(*b)] for row in a]


def folded_matrix(dimensions, traces):
    # Primitive order ee+, ee-, the ef/fe orbit, ff+.
    d, t = dimensions, traces
    result = [
        [(d[0][0]+t[0][0])//2, (d[0][0]-t[0][0])//2, d[0][1], (d[0][3]+t[0][1])//2],
        [(d[0][0]-t[0][0])//2, (d[0][0]+t[0][0])//2, d[0][1], (d[0][3]-t[0][1])//2],
        [d[1][0], d[1][0], d[1][1]+d[1][2], d[1][3]],
        [(d[3][0]+t[1][0])//2, (d[3][0]-t[1][0])//2, d[3][1], (d[3][3]+t[1][1])//2],
    ]
    for i, j in [(0,0),(0,3),(3,0),(3,3)]:
        assert (d[i][j]+t[i//3][j//3]) % 2 == 0
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--core', type=Path, default=Path('data/auslander-reiten-counterexample/tensor-first-core.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    record = json.loads(args.core.read_text())
    field = qpa.Field.rational()
    core, relations = make_algebra(field, record)
    assert core.dimension() == '200'
    vertices = record['vertices']
    names = vertices + [a[2] for a in record['arrows']]
    swap = {v: v[::-1] for v in vertices}
    swap.update({a[2]: a[2].replace('1_', 'TEMP_').replace('2_', '1_').replace('TEMP_', '2_')
                 for a in record['arrows']})

    def act(polynomial):
        result = core.zero()
        for path, coefficient in polynomial.terms:
            term = None
            for generator in path.walk_or_vertex():
                image = core.generator(swap[generator.name])
                term = image if term is None else term * image
            result += term.scale_left(coefficient)
        return result

    assert all(act(r).is_zero for r in relations)
    assert all(act(act(core.generator(n).representative).representative) == core.generator(n) for n in names)
    basis_object = core.canonical_basis_object()
    basis = basis_object.basis_vectors
    dimensions = [[0]*4 for _ in range(4)]
    traces = [[Fraction(0)]*2 for _ in range(2)]
    involution_diagonal = []
    for index, vector in enumerate(basis):
        support = [(i,j) for i,vi in enumerate(vertices) for j,vj in enumerate(vertices)
                   if core.generator(vi)*vector*core.generator(vj) == vector]
        assert len(support) == 1
        i, j = support[0]
        dimensions[i][j] += 1
        coefficient = basis_object.coefficients(act(vector.representative))[index]
        diagonal = Fraction(int(coefficient.numerator), int(coefficient.denominator))
        involution_diagonal.append(str(diagonal))
        if i in [0,3] and j in [0,3]:
            traces[i//3][j//3] += diagonal
    traces = [[int(v) for v in row] for row in traces]
    assert dimensions == [[32,16,16,8],[16,16,8,8],[16,8,16,8],[8,8,8,8]]
    assert traces == [[8,4],[4,4]]
    print('core involution and four traces checked', flush=True)

    # These are consequences of the equivariant Euler identity proved in the
    # note; they do not constitute a computed action of the group on F.
    square = matmul(traces, traces)
    connecting_traces = [[-square[i][j]-traces[i][1]*traces[1][j]+4*traces[i][j]
                          for j in range(2)] for i in range(2)]
    assert connecting_traces == [[-64,-48],[-48,-32]]
    connecting_dimensions = [[4096,2624,2624,1696],[2624,1728,1696,1120],
                             [2624,1696,1728,1120],[1696,1120,1120,736]]
    new_core = folded_matrix(dimensions, traces)
    new_connecting = folded_matrix(connecting_dimensions, connecting_traces)
    assert sum(map(sum,new_core)) == 190
    assert sum(map(sum,new_connecting)) == 28096
    new_dimension = 2*sum(map(sum,new_core))+sum(map(sum,new_connecting))
    assert new_dimension == 28476
    # Character of the right-projective multiplicity spaces in F: T_F A^-1.
    inverse = [[Fraction(1,4),Fraction(-1,4)],[Fraction(-1,4),Fraction(1,2)]]
    multiplicity_traces = matmul(connecting_traces, inverse)
    assert multiplicity_traces == [[-4,-8],[-4,-4]]
    lower_module_traces = [multiplicity_traces[0][1]+traces[0][1],
                           multiplicity_traces[1][1]+traces[1][1]-1]
    assert lower_module_traces == [-4,-1]
    lower_module_dimensions = [(56-4)//2,(56+4)//2,40,(27-1)//2]
    assert lower_module_dimensions == [26,30,40,13]
    assert 1+sum(lower_module_dimensions) == 110

    # A genuine module calculation checks the tempting ordinary corner.
    base, _ = make_algebra(field, record, dual=False)
    assert base.dimension() == '100'
    projectives = base.indecomposable_projectives()
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic([projectives[i] for i in [1,2,3]])
    corner = result.quotient_algebra
    assert corner is not None and not result.relations_may_be_incomplete
    assert corner.dimension() == '44'
    resolution = corner.simple_modules()[2].projective_resolution()
    betti = [resolution.object(i).projective_description() for i in range(4)]
    assert betti == [[3],[1,2],[1,1,2,2],[1,1,1,2,2,2,3]]
    print('44-dimensional ordinary corner has Ext^3(S_ff,S_ff)=Q', flush=True)

    certificate = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'engine': 'Python QPA', 'qpa_version': version('qpa-rust'),
        'python_version': platform.python_version(), 'field': 'Q',
        'conventions': 'Traversal-order paths; the small corner calculation uses right modules',
        'core_source': str(args.core), 'core_dimension': 200,
        'swap_on_generators': swap, 'swap_preserves_relations': True,
        'swap_is_involution': True, 'core_cartan': dimensions,
        'fixed_corner_order': ['ee','ff'], 'fixed_corner_traces': traces,
        'core_basis_swap_diagonal': involution_diagonal,
        'proof_dependent_arithmetic': {
            'connecting_corner_traces': connecting_traces,
            'new_vertex_order': ['ee+','ee-','m','ff+'],
            'new_core_cartan': new_core, 'new_connecting_corner_dimensions': new_connecting,
            'new_core_dimension': 190, 'new_connecting_dimension': 28096,
            'new_ARC_dimension': new_dimension, 'new_raw_witness_dimension': 110,
            'new_witness_lower_dimension_vector': lower_module_dimensions,
            'symmetric_extension_dimension': 2*new_dimension,
        },
        'ordinary_corner_obstruction': {
            'selected_vertices': ['ef','fe','ff'], 'dimension': 44,
            'minimal_projective_descriptions_degrees_0_to_3': betti,
            'self_ext_dimensions_degrees_0_to_3': [b.count(3) for b in betti],
        },
        'scope': 'Finite core involution and traces, a degree-three obstruction, and arithmetic from the agent proof. No final large action matrices or all-degree Ext computation.',
        'elapsed_seconds': time.monotonic()-start,
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps({'ARC_dimension':new_dimension,'raw_witness_dimension':110,
                      'elapsed_seconds':time.monotonic()-start}),flush=True)


if __name__ == '__main__':
    main()

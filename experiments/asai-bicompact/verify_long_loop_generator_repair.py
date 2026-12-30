"""Check the explicit generator replacement over kQ/(y^l,by)."""
import importlib.metadata
import json
from pathlib import Path

import qpa


def verify(field_name, field, length, r):
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(
        2, [(1, 2, 'a'), (1, 2, 'b'), (2, 2, 'y')]))
    y = path.generator('y')
    power = y
    for _ in range(length-1):
        power = power*y
    algebra = path.quotient([power, path.generator('b')*y])
    assert int(algebra.dimension()) == 2*length+2
    p1 = algebra.module_from_integer_matrices([1, length+1], [
        ('a', [[1]+[0]*length]), ('b', [[0]*length+[1]]),
        ('y', [[int(j == i+1 and i < length-1)
                for j in range(length+1)] for i in range(length+1)])])
    p2 = algebra.module_from_integer_matrices([0, length], [
        ('y', [[int(j == i+1) for j in range(length)]
                for i in range(length)])])
    w = length*r+1
    m = algebra.module_from_integer_matrices([r, w], [
        ('a', [[int(j == length*i) for j in range(w)] for i in range(r)]),
        ('b', [[int(j == (length*r if i == 0 else length*i-1))
                for j in range(w)] for i in range(r)]),
        ('y', [[int(i < length*r and i % length < length-1 and j == i+1)
                for j in range(w)] for i in range(w)])])
    assert m.hom_dimension_to(m) == 1
    assert m.ext1_dimension(m) == 0
    assert len(m.annihilator()) == 0

    copies = length*(r-1)+1
    target = qpa.MatrixModule.direct_sum([p1]*copies)
    source = qpa.MatrixModule.direct_sum([p2]*(r-1))
    rows = []
    for j in range(r-1):
        first = [0]*((length+1)*copies)
        first[(j+1)*(length+1)+length] = 1
        first[j*(length+1)+length-1] = -1
        for k in range(1, length):
            block = r+j*(length-1)+k-1
            first[block*(length+1)+length-1-k] = -1
        for degree in range(length):
            row = [0]*len(first)
            for block in range(copies):
                for exponent in range(length-degree):
                    row[block*(length+1)+exponent+degree] = first[
                        block*(length+1)+exponent]
                if degree == 0:
                    row[block*(length+1)+length] = first[block*(length+1)+length]
            rows.append(row)
    # The binding uses a dummy zero row for a zero-dimensional source component.
    inclusion = source.homomorphism_to(target, [[[0]*copies], rows])
    assert inclusion.is_injective
    e = inclusion.cokernel()
    assert e.dimension_vector == [copies, length*copies+1]
    assert e.projective_dimension(2) == 1
    assert e.ext1_dimension(e) == 0
    assert e.is_tau_rigid
    end_dimension = e.hom_dimension_to(e)
    assert end_dimension == 1+(length-1)*(r-1)
    assert e.hom_dimension_to(m) == 1
    assert e.ext1_dimension(m) == 0
    return {'field': field_name, 'loop_length': length, 'r': r,
            'M_dimension': m.dimension_vector, 'M_faithful_brick_and_rigid': True,
            'presentation_injective': True, 'E_dimension': e.dimension_vector,
            'E_projective_dimension': 1, 'E_Ext1_self': 0,
            'E_tau_rigid': True, 'E_End_dimension': end_dimension,
            'Hom_E_M': 1, 'Ext1_E_M': 0}


if __name__ == '__main__':
    checks = []
    for name, field in [('Q', qpa.Field.rational()), ('F2', qpa.Field.prime(2)),
                        ('F3', qpa.Field.prime(3))]:
        for length in range(2, 6):
            for r in range(2, 5):
                checks.append(verify(name, field, length, r))
        print(f'{name}: all 12 fixed inputs passed', flush=True)
    output = Path('data/asai-bicompact/long-loop-generator-repair.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
        'conventions': 'right modules; traversal-order paths; row-action matrices',
        'checks': checks}, indent=2)+'\n')
    print(output)

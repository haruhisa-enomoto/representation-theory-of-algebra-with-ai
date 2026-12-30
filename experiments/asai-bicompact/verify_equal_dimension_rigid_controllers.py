"""Check fixed equal-dimension controllers; no module enumeration is used."""
import importlib.metadata
import json
from pathlib import Path

import qpa


def verify(name, field):
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(
        3, [(1, 2, 'a'), (1, 2, 'b'), (2, 3, 'c'), (2, 3, 'd')]))
    a, b, c, d = [path.generator(x) for x in 'abcd']
    algebra = path.quotient([a*d, b*c])
    m = algebra.module_from_integer_matrices(
        [1, 1, 1], [('a', [[1]]), ('c', [[1]])])
    n = algebra.module_from_integer_matrices(
        [1, 1, 1], [('b', [[1]]), ('d', [[1]])])
    w = algebra.module_from_integer_matrices([0, 1, 0], [])
    pair = [m, n]
    hom = [[x.hom_dimension_to(y) for y in pair] for x in pair]
    ext1 = [[x.ext1_dimension(y) for y in pair] for x in pair]
    ext2 = [[x.first_syzygy().ext1_dimension(y) for y in pair] for x in pair]
    pd = [x.projective_dimension(3) for x in pair]
    assert int(algebra.dimension()) == 9
    assert hom == [[1, 0], [0, 1]], (name, hom)
    assert ext1 == [[0, 0], [0, 0]], (name, ext1)
    assert ext2 == [[0, 1], [1, 0]], (name, ext2)
    assert pd == [2, 2], (name, pd)
    assert m.hom_dimension_to(w) == w.hom_dimension_to(n) == 0
    simple_tests = [[m.hom_dimension_to(s), s.hom_dimension_to(n)]
                    for s in algebra.simple_modules()]
    assert simple_tests == [[1, 0], [0, 0], [0, 1]], (name, simple_tests)
    return {'field': name, 'algebra_dimension': 9, 'hom': hom,
            'ext1': ext1, 'ext2': ext2, 'projective_dimensions': pd,
            'witness_dimension_vector': w.dimension_vector,
            'simple_hom_tests': simple_tests, 'all_checks_passed': True}


if __name__ == '__main__':
    checks = [verify(name, field) for name, field in
              [('Q', qpa.Field.rational()), ('F2', qpa.Field.prime(2)),
               ('F5', qpa.Field.prime(5))]]
    output = Path('data/asai-bicompact/equal-dimension-rigid-controllers.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({'engine': 'qpa-rust',
        'version': importlib.metadata.version('qpa-rust'), 'checks': checks}, indent=2) + '\n')
    print(f'{len(checks)} fixed cases passed; {output}')

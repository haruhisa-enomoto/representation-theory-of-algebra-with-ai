"""Verify the degree-18 certificate for the two-vertex translation algebra."""

import argparse
import json
from importlib.metadata import version
from itertools import product
from pathlib import Path

import qpa


CERTIFICATE = Path('data/auslander-reiten-counterexample/translation-circle.json')
SLOPES = (0, 1, 2, -1)
LAST_DEGREE = 18


def algebra_over(field: qpa.Field) -> qpa.QuiverAlgebra:
    vertices = ['v0', 'v1']
    arrows = [(vertices[i], vertices[1 - i], f'{letter}{i}')
              for i in range(2) for letter in ('x', 'y')]
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    pairs = [(parent.generator(f'x{i}'), parent.generator(f'y{i}')) for i in range(2)]
    relations = []
    for i in range(2):
        x, y = pairs[i]
        next_x, next_y = pairs[1 - i]
        socle = x * next_y
        square_relation = x * next_x + socle if i == 1 else x * next_x
        relations.extend([square_relation, y * next_x + socle, y * next_y])
        relations.extend(a * b * c for a, b, c in product(pairs[i], pairs[1 - i], pairs[i]))
    quotient = parent.quotient(relations)
    if quotient.dimension() != '8':
        raise ValueError(f'Expected dimension 8, got {quotient.dimension()}')
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def slope_module(algebra: qpa.QuiverAlgebra, field: qpa.Field, slope: int) -> qpa.MatrixModule:
    actions = [('x0', -slope), ('y0', 1), ('x1', 0), ('y1', 0)]
    return algebra.right_module_over_path_algebra_with_dimensions(
        [1, 1], [(arrow, [[field.element(value)]]) for arrow, value in actions]
    )


def check_field(characteristic: int) -> dict:
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    algebra = algebra_over(field)
    if not algebra.is_selfinjective_algebra():
        raise ValueError(f'Self-injectivity check failed in characteristic {characteristic}')
    targets = [slope_module(algebra, field, slope) for slope in SLOPES]
    current = targets[0]
    rows = [[current.hom_dimension_to(module) for module in targets]]
    for degree in range(1, LAST_DEGREE + 1):
        rows.append(current.ext1_dimensions(targets))
        current = current.first_syzygy()
        if degree % 2 == 0:
            expected = slope_module(algebra, field, degree // 2)
            if not current.isomorphic_to(expected):
                raise ValueError(f'Syzygy mismatch at {characteristic=}, {degree=}')
    for degree, row in enumerate(rows):
        for slope, actual in zip(SLOPES, row, strict=True):
            difference = degree // 2 - slope
            predicted = difference % characteristic == 0 if characteristic else difference == 0
            if actual != int(predicted):
                raise ValueError(f'Unexpected Ext dimension at {characteristic=}, {degree=}, {slope=}')
    return {'characteristic': characteristic, 'dimension': 8, 'selfinjective': True,
            'even_syzygies_match': True, 'hom_and_ext_rows': rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate the local certificate')
    args = parser.parse_args()
    result = {'backend': f'qpa-rust {version("qpa-rust")}', 'source_slope': 0,
              'target_slopes': list(SLOPES), 'last_degree': LAST_DEGREE,
              'fields': [check_field(p) for p in (0, 2, 3, 5)]}
    if args.write:
        CERTIFICATE.parent.mkdir(parents=True, exist_ok=True)
        CERTIFICATE.write_text(json.dumps(result, indent=2) + '\n')
    elif result != json.loads(CERTIFICATE.read_text()):
        raise ValueError('The recomputed result differs from the saved certificate')
    print(f'Checked Q, F2, F3 and F5 through degree {LAST_DEGREE}.')


if __name__ == '__main__':
    main()

"""Compare integral graded Hom ranks with QPA for four cubic covers."""

import json

import qpa
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix
import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_cubic_qpa import (
    fixed_pullback_parts,
    integral_hom_dimension,
    modules,
    spaces,
)


def main():
    models = modules() + list(fixed_pullback_parts())
    field = qpa.Field.prime(2) if sys.argv[1:] == ["gf2"] else qpa.Field.rational()
    qpa_models = spaces(field, models)
    numbers = QQ.cyclotomic_field(3)
    profiles = [
        ("cyclic", range(12), (1, -2)),
        ("with_K", range(13), (1, 4)),
        ("with_K_Y", range(14), (-1, 2)),
        ("with_K_Y_gY", range(15), (1, 1)),
        ("fixed_pullback", [*range(13), 15, 16], (1, 4)),
    ]
    hom_spaces = {}
    determinants = {}
    for name, indices, expected in profiles:
        for i in indices:
            for j in indices:
                if (i, j) in hom_spaces:
                    continue
                graded_dims = [
                    integral_hom_dimension(models[i], models[j], shift)
                    for shift in range(3)
                ]
                assert graded_dims == [
                    qpa_models[i][0].hom_dimension_to(target)
                    for target in qpa_models[j]
                ]
                hom_spaces[i, j] = graded_dims
        evaluations = []
        for root in (numbers.one, numbers.unit):
            matrix = [
                [
                    sum(
                        (
                            coefficient * root**degree
                            for degree, coefficient in enumerate(hom_spaces[i, j])
                        ),
                        numbers.zero,
                    )
                    for j in indices
                ]
                for i in indices
            ]
            value = numbers.to_sympy(
                DomainMatrix(matrix, (len(indices), len(indices)), numbers).det()
            )
            assert value.is_Integer
            evaluations.append(int(value))
        assert tuple(evaluations) == expected
        ordinary, cubic = evaluations
        determinants[name] = {
            "at_one": ordinary,
            "at_cube_root": cubic,
            "cover": ordinary * cubic**2,
        }
    print(
        json.dumps(
            {
                "QPA_field": str(field),
                "integer_Hom_systems": len(hom_spaces) * 3,
                "determinants": determinants,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

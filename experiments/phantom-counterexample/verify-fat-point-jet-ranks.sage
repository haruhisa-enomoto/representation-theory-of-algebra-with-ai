"""Verify the two fat-point interpolation ranks used in the phantom scan.

Run from the repository root with

    sage experiments/phantom-counterexample/verify-fat-point-jet-ranks.sage \
      data/phantom-counterexample/fat-point-jet-ranks.json
"""

import json
import sys

from sage.all import GF, Matrix, binomial


PRIME = 32003
FIELD = GF(PRIME)
POINTS = [
    (1, 2),
    (3, 7),
    (5, 19),
    (11, 13),
    (17, 29),
    (23, 31),
    (37, 41),
    (43, 59),
    (61, 71),
    (73, 89),
]

CASES = [
    {
        "label": "|-2F-D_i|",
        "degree": 44,
        "multiplicities": [13] + [14] * 9,
        "expected_rows": 1036,
        "expected_columns": 1035,
        "expected_rank": 1035,
    },
    {
        "label": "|K_X-2F-D_i|",
        "degree": 41,
        "multiplicities": [12] + [13] * 9,
        "expected_rows": 897,
        "expected_columns": 903,
        "expected_rank": 897,
    },
]


def jet_matrix(degree, multiplicities):
    """Return the affine jet-evaluation matrix for homogeneous plane forms."""
    monomials = [
        (i, j)
        for i in range(degree + 1)
        for j in range(degree + 1 - i)
    ]
    rows = []
    for (x_value, y_value), multiplicity in zip(POINTS, multiplicities):
        x_value = FIELD(x_value)
        y_value = FIELD(y_value)
        for a in range(multiplicity):
            for b in range(multiplicity - a):
                rows.append(
                    [
                        FIELD(0)
                        if i < a or j < b
                        else FIELD(binomial(i, a) * binomial(j, b))
                        * x_value ** (i - a)
                        * y_value ** (j - b)
                        for i, j in monomials
                    ]
                )
    return Matrix(FIELD, rows)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("expected one output JSON path")

    results = []
    for case in CASES:
        matrix = jet_matrix(case["degree"], case["multiplicities"])
        observed = {
            "label": case["label"],
            "degree": int(case["degree"]),
            "multiplicities": [int(value) for value in case["multiplicities"]],
            "rows": int(matrix.nrows()),
            "columns": int(matrix.ncols()),
            "rank": int(matrix.rank()),
        }
        observed["kernel_dimension"] = observed["columns"] - observed["rank"]
        assert observed["rows"] == case["expected_rows"]
        assert observed["columns"] == case["expected_columns"]
        assert observed["rank"] == case["expected_rank"]
        results.append(observed)

    payload = {
        "backend": "SageMath 9.5",
        "coefficient_field": f"GF({PRIME})",
        "points_affine_z_equals_1": [
            [int(x_value), int(y_value)] for x_value, y_value in POINTS
        ],
        "results": results,
    }
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    with open(sys.argv[1], "w", encoding="utf-8") as output_file:
        output_file.write(encoded)
    print(encoded, end="")


main()

"""Certify the plane interpolation conditions in Krah's collection at ten rational points.

Run from the repository root with
    uv run sage -python experiments/self-orthogonal-pathologies/verify_krah_rational_points.py

Pass --forward to certify the rectangular systems for projected point complexes.
"""

import argparse
import json
from math import comb
from pathlib import Path

from sage.all import GF, matrix, version


POINTS = (
    (16, 13), (8, 25), (23, 21), (25, 14), (20, 14),
    (0, 11), (7, 18), (10, 7), (10, 21), (30, 16),
)
PRIME = 1009
OUTPUT = Path("data/self-orthogonal-pathologies/krah-ten-rational-points.json")
FORWARD_OUTPUT = OUTPUT.with_name("krah-ten-rational-points-forward.json")


def derivative_values(coordinate, degree, multiplicity):
    """Coefficients of u^i in (coordinate+u)^a, reduced modulo PRIME."""
    return [
        [
            comb(a, i) * pow(coordinate, a - i, PRIME) % PRIME if i <= a else 0
            for a in range(degree + 1)
        ]
        for i in range(multiplicity)
    ]


def interpolation_matrix(degree, multiplicities):
    monomials = [(a, d - a) for d in range(degree + 1) for a in range(d + 1)]
    rows = []
    for (x, y), multiplicity in zip(POINTS, multiplicities):
        x_values = derivative_values(x, degree, multiplicity)
        y_values = derivative_values(y, degree, multiplicity)
        for order in range(multiplicity):
            for i in range(order + 1):
                j = order - i
                rows.append([x_values[i][a] * y_values[j][b] % PRIME for a, b in monomials])
    return matrix(GF(PRIME), rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forward", action="store_true",
                        help="certify the rectangular systems for forward second extensions")
    args = parser.parse_args()
    # Degree, common multiplicity, change at one distinguished point.
    if args.forward:
        cases = ((3, 1, -1), (10, 3, 1), (16, 5, 0), (29, 9, 1), (35, 11, 0))
        output = FORWARD_OUTPUT
    else:
        cases = ((6, 2, -1), (13, 4, 1), (19, 6, 0), (32, 10, 1), (38, 12, 0))
        output = OUTPUT
    records = []
    for degree, common, change in cases:
        indices = range(len(POINTS)) if change else [None]
        for index in indices:
            multiplicities = [common] * len(POINTS)
            if index is not None:
                multiplicities[index] += change
            values = interpolation_matrix(degree, multiplicities)
            record = {"degree": degree, "multiplicities": multiplicities}
            if args.forward:
                pivots = values.pivots()
                if len(pivots) != values.nrows():
                    raise ValueError(f"Rank deficiency in degree {degree} at index {index}")
                omitted = sorted(set(range(values.ncols())).difference(pivots))
                record["columns"] = values.ncols()
                record["omitted_columns_zero_based"] = omitted
                minor = values.matrix_from_columns(pivots)
            else:
                if values.nrows() != values.ncols():
                    raise ValueError(f"Unexpected matrix shape {values.dimensions()}")
                minor = values
            residue = int(minor.det())
            if residue == 0:
                raise ValueError(f"Singular degree {degree} minor at index {index}")
            record.update(order=minor.nrows(), determinant_mod_p=residue)
            records.append(record)

    certificate = {
        "prime": PRIME,
        "points_xy": POINTS,
        "backend": version(),
        "records": records,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(records)} nonzero determinants. Wrote {output}.")


if __name__ == "__main__":
    main()


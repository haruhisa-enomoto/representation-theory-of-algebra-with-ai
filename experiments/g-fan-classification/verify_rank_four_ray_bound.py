"""Verify the normal-subset census by an independent lattice-point census.

Cramer's rule and Hadamard's inequality bound every integral solution of
N v = 1 by 16 when N is an invertible ternary 4 by 4 matrix. We enumerate
all such lattice points up to coordinate permutation, and test the exact
rank of their supporting ternary normals. No cofactor code is shared with
the generator.
"""

import argparse
from datetime import datetime
from itertools import combinations_with_replacement, permutations, product
import json
from pathlib import Path
import platform
import sys

from sympy import Matrix, __version__ as sympy_version


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    normals = [v for v in product((-1, 0, 1), repeat=4) if any(v)]
    vertices = set()
    tested = 0
    for v in combinations_with_replacement(range(-16, 17), 4):
        if abs(sum(v)) > 1:
            continue
        tested += 1
        supporting = [a for a in normals if sum(x*y for x, y in zip(a, v)) == 1]
        if len(supporting) >= 4 and Matrix(supporting).rank() == 4:
            vertices.update(permutations(v))
    expected = {tuple(v) for v in certificate["vertices"]}
    assert vertices == expected, (len(vertices - expected), len(expected - vertices))
    bound = max(max(map(abs, v)) for v in vertices)
    assert bound == certificate["coordinate_bound"] == 10
    result = {
        "date": datetime.now().astimezone().isoformat(),
        "command": [sys.executable, *sys.argv],
        "python": platform.python_version(), "sympy": sympy_version,
        "scope": "All nondecreasing integer four-tuples in [-16,16] with |sum| <= 1; exact supporting-normal rank and permutation expansion",
        "sorted_points_tested": tested, "candidate_vertices": len(vertices),
        "coordinate_bound": bound, "certificate_matches": True,
    }
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

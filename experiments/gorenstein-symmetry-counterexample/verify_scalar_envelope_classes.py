"""Verify the exact orders of two classes in the rational 41-vertex Cartan lattice.

Input is the fivefold cover of the 5,376-dimensional base in schurian-hosts.json.
"""

import argparse
import hashlib
import json
from pathlib import Path


# Five residues per old vertex, followed by the marked coordinate.
CHARACTER = [
    1, -3, 1, 1, -3,    -4, 0, 0, -4, 0,     8, 0, -4, -4, 0,    0, 4, 0, 4, 0,
    -5, -1, -5, -1, -1,  0, -4, 0, -4, 0,    -4, 4, -4, 0, 0,    8, 8, -4, 8, -4,
    4,
]

OLD_PROJECTIVE_CHARACTER = [
    3, 2, 1, 0, 4,    1, 2, 3, 4, 0,    2, 2, 2, 2, 2,    1, 1, 1, 1, 1,
    3, 0, 2, 4, 1,    3, 1, 4, 2, 0,    1, 1, 1, 1, 1,    3, 3, 3, 3, 3,
    0,
]

MULTIPLES = [
    (
        [1, -4, 5, -4, 3, 3, -6, 4, -3, -2, -7, 4, 0, -3, 5, -2, 3, -1, 3, -4, 2, 0, 0, 1, -4, 2, -1, 1, 1, 0, 1, -1, 1, -2, -1, 0, -2, -1, -1, -2, 10],
        [0, 1, 0, 1, -1, -3, 0, 0, 0, 0, 1, 0, 1, 2, -1, 2, -2, 1, -1, -3, -4, 1, 3, -5, 5, -5, 4, -1, -2, 5, -4, 6, -6, 2, 0, -2, -1, 3, -2, 4, 10],
    ),
    (
        [1, -3, 2, -2, 0, 2, -3, 2, 0, -2, -2, 1, 1, -2, 3, -1, 2, -1, 0, 0, 1, 0, 2, 0, 0, 0, -1, 0, -1, 0, 1, -3, 1, -2, 1, -1, -2, -1, 1, -1, 3],
        [1, -1, -1, 0, -2, -2, 2, -2, 3, 0, 4, 0, 1, 0, -2, 3, -2, 0, 0, 1, -3, 1, 3, -4, 5, -4, 2, -1, -2, 4, -3, 5, -5, 1, 0, -1, -1, 3, -2, 3, 9],
    ),
]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path,
        default=Path("data/gorenstein-symmetry-counterexample/schurian-hosts.json"),
    )
    parser.add_argument(
        "--output", type=Path, help="Write the checked congruences and integral combinations as JSON",
    )
    args = parser.parse_args()
    raw = args.input.read_bytes()
    record = json.loads(raw)["constructions"]["5376"]
    cartan = record["cartan"]
    assert len(cartan) == 41 and all(len(row) == 41 for row in cartan)
    transpose = list(zip(*cartan, strict=True))
    assert record["vertices"][19] == "L3_4"
    assert record["vertices"][40] == "marked"
    assert all(dot(row, CHARACTER) % 16 == 0 for row in cartan + transpose)
    for rows, expected in ((cartan, [0] * 41), (transpose, [0] * 40 + [1])):
        assert [dot(row, OLD_PROJECTIVE_CHARACTER) % 5 for row in rows] == expected
    classes = []
    for indices, (projectives, injectives) in zip(((40,), (19, 40)), MULTIPLES, strict=True):
        target = [int(i in indices) for i in range(41)]
        assert dot(target, CHARACTER) % 16 == 4
        combination = [
            dot(projectives, column) + dot(injectives, row)
            for row, column in zip(cartan, transpose, strict=True)
        ]
        assert combination == [4 * v for v in target]
        classes.append({
            "nonzero_coordinates": list(indices),
            "order": 4,
            "character_value_mod_16": 4,
            "four_times_class": {"projective_rows": projectives, "injective_rows": injectives},
        })
        print(indices, "has order 4")

    if args.output:
        certificate = {
            "input_sha256": hashlib.sha256(raw).hexdigest(),
            "input_record": "5376",
            "vertex_order": record["vertices"],
            "common_character_mod_16": CHARACTER,
            "old_projective_character_mod_5": OLD_PROJECTIVE_CHARACTER,
            "classes": classes,
            "arithmetic": "integer rows and columns, exact modular reductions",
        }
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")


if __name__ == "__main__":
    main()

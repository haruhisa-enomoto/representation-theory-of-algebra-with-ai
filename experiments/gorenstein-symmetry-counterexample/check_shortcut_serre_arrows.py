"""Check explicit identity minors in previously constructed rational modules.

This does not reconstruct modules, compute their cohomology, or audit their
Serre interpretation. It checks the new arrow-surjectivity certificate used
by the nonideal rank-(2,1) return argument.
"""

import argparse
import hashlib
import json
from pathlib import Path
import zipfile


DEFAULT_ARCHIVE = Path("data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip")
MEMBER = "higher_serre_modules.json"
MEMBER_SHA256 = "d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf"
ROWS = {
    "E": [3, 7, 9, 14, 18, 22, 25, 30, 35, 39, 44, 49],
    "F": [3, 7, 11],
    "G": [2],
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def certificate(archive):
    with zipfile.ZipFile(archive) as bundle:
        raw = bundle.read(MEMBER)
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == MEMBER_SHA256, "Archive member hash does not match the durable manifest")
    source = json.loads(raw)
    certificates = {}
    for name, rows in ROWS.items():
        entry = source["positive"][name]
        dimensions = entry["dimension_vector"]
        matrix = entry["matrices"][8]
        # The retained matrices use source rows and target columns.
        require(len(matrix) == dimensions[1], f"M_{name}: incorrect source dimension")
        require(all(len(row) == dimensions[2] for row in matrix), f"M_{name}: incorrect target dimension")
        require(len(rows) == dimensions[2], f"M_{name}: incorrect minor size")
        for i, row_index in enumerate(rows):
            for j, scalar in enumerate(matrix[row_index]):
                numerator, denominator = map(int, scalar)
                require(denominator != 0, f"M_{name}: zero denominator")
                require(
                    numerator == denominator * int(i == j),
                    f"M_{name}: b5 selected minor is not identity at ({i},{j})",
                )
        certificates[name] = {
            "dimension_vector": dimensions,
            "arrow": "b5",
            "zero_based_rows": rows,
            "zero_based_columns": list(range(dimensions[2])),
            "minor": "identity",
            "minor_determinant": 1,
            "rank": dimensions[2],
        }
        b1_scalar = entry["matrices"][4][0][0]
        expected = {"E": (2, 1), "F": (2, 1), "G": (1, 3)}[name]
        numerator, denominator = map(int, b1_scalar)
        require(denominator != 0, f"M_{name}: b1 zero denominator")
        require(
            numerator * expected[1] == expected[0] * denominator,
            f"M_{name}: unexpected b1 entry",
        )
        certificates[name]["b1_nonzero_entry"] = {
            "row": 0,
            "column": 0,
            "value": list(expected),
        }
    return {
        "schema_version": 1,
        "field": "Q",
        "source_member": MEMBER,
        "source_sha256": digest,
        "matrix_convention": "source rows, target columns; arrows a1..a4,b1..b5",
        "scope": "three b5 identity minors and three nonzero b1 entries only",
        "certificates": certificates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=DEFAULT_ARCHIVE)
    parser.add_argument("--output", type=Path, help="Write the exact JSON certificate")
    parser.add_argument("--verify", type=Path, help="Compare an existing JSON certificate with the archived entries")
    args = parser.parse_args()
    result = certificate(args.archive)
    if args.verify is not None:
        recorded = json.loads(args.verify.read_text())
        require(recorded == result, "Recorded certificate differs from the archived-entry check")
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    if args.verify is not None:
        print(f"Verified {args.verify}: three b5 identity minors and three nonzero b1 entries over Q")
    elif args.output is not None:
        print(f"Wrote {args.output}")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

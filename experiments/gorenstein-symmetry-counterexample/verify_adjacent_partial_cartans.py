"""Certify integer Cartan-lattice obstructions for 256 projective subsets.

The Hom matrices are supplied by the accompanying constructing-agent proof.
This checks integer arithmetic only, not the algebra construction or its Hom
dimensions. Generation uses SymPy; verification uses integer dot products.
"""

import argparse
from datetime import datetime
import json
from math import lcm
from pathlib import Path


G = [[32, 16, 16, 8], [16, 16, 8, 8],
     [16, 8, 16, 8], [8, 8, 8, 8]]
D = [[1024, 832, 832, 672], [832, 672, 672, 528],
     [832, 672, 672, 528], [672, 528, 528, 400]]
M = [624, 496, 496, 382, 64, 48, 48, 34]
L = [64, 48, 48, 34, 624, 496, 496, 382]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def cartan(mask):
    indices = [i for i in range(8) if mask >> i & 1]
    n = len(indices)
    c = [[0] * (n + 2) for _ in range(n + 2)]
    for a, i in enumerate(indices):
        for b, j in enumerate(indices):
            c[a][b] = (2 * G[i % 4][j % 4] if i // 4 == j // 4
                       else D[i % 4][j % 4])
        c[a][n] = c[n][a] = M[i]
        c[a][n + 1] = c[n + 1][a] = L[i]
    c[n][n] = c[n + 1][n + 1] = 54
    c[n][n + 1] = 362
    c[n + 1][n] = 364
    return c


def make_witness(matrix):
    import sympy as sp

    a = sp.Matrix(matrix)
    if a.det():
        inverse = a.inv()
        coordinates = inverse * a.T
        i, j = next((i, j) for i in range(a.rows) for j in range(a.rows)
                    if coordinates[i, j].q != 1)
        row = list(inverse.row(i))
        modulus = lcm(*(int(x.q) for x in row))
        weights = [int(x * modulus) for x in row]
    else:
        for vector in a.T.nullspace():
            products = vector.T * a.T
            if any(products):
                j = next(j for j in range(a.rows) if products[j])
                denominator = lcm(*(int(x.q) for x in vector))
                weights = [int(x * denominator) for x in vector]
                modulus = 0
                break
        else:
            raise ValueError("No annihilator witness; this generator needs extension")
    return {"weights": weights, "modulus": modulus, "target_column": j}


def verify_witness(matrix, witness):
    weights = witness["weights"]
    modulus = witness["modulus"]
    column = witness["target_column"]
    n = len(matrix)
    assert len(weights) == n and all(type(x) is int for x in weights)
    assert type(modulus) is int and modulus >= 0
    assert type(column) is int and 0 <= column < n
    values = [sum(weights[i] * matrix[i][j] for i in range(n))
              for j in range(n)]
    target = sum(weights[i] * matrix[column][i] for i in range(n))
    if modulus:
        assert all(x % modulus == 0 for x in values)
        assert target % modulus != 0
    else:
        assert all(x == 0 for x in values)
        assert target != 0


def verify(payload):
    assert payload["schema"] == 1
    assert payload["inputs"] == {"G": G, "D": D, "M": M, "L": L,
                                  "last_block": [[54, 362], [364, 54]]}
    rows = payload["rows"]
    assert len(rows) == 256
    assert [row["mask"] for row in rows] == list(range(256))
    for row in rows:
        c = cartan(row["mask"])
        assert row["dimension"] == sum(map(sum, c))
        verify_witness(c, row["columns_of_transpose_not_in_columns"])
        verify_witness(transpose(c), row["columns_not_in_columns_of_transpose"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--generate", type=Path)
    modes.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        verify(json.loads(args.verify.read_text()))
        print("Verified both integer-lattice obstructions for all 256 subsets.")
        return
    import sympy

    rows = []
    for mask in range(256):
        c = cartan(mask)
        rows.append({"mask": mask, "dimension": sum(map(sum, c)),
                     "columns_of_transpose_not_in_columns": make_witness(c),
                     "columns_not_in_columns_of_transpose": make_witness(transpose(c))})
    payload = {
        "schema": 1, "date": datetime.now().astimezone().isoformat(),
        "agent": "/root; /root/cotilting_construction",
        "sympy_generation_version": sympy.__version__,
        "scope": "Integer-matrix obstructions for the 256 specified Cartan matrices; the Hom dimensions and ordinary algebra construction are proved/agent inputs, not verified here.",
        "field_of_algebras": "Q",
        "inputs": {"G": G, "D": D, "M": M, "L": L,
                   "last_block": [[54, 362], [364, 54]]},
        "rows": rows,
    }
    verify(payload)
    args.generate.parent.mkdir(parents=True, exist_ok=True)
    args.generate.write_text(json.dumps(payload, indent=2) + "\n")
    print("Generated and verified 512 integer-lattice witnesses for 256 subsets.")


if __name__ == "__main__":
    main()

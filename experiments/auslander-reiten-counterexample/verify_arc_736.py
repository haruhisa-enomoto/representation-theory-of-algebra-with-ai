"""Cartan calculation for the two-vertex tilting mutation of the 808 algebra."""

import argparse
import json
from pathlib import Path
from sympy import Matrix, eye


def build(record):
    c = Matrix(record["degree_zero_cartan"])
    n = Matrix(record["multiplicities"])
    top = 2 * eye(4) + n.T
    assert top.tolist() == [[4, 0, 0, 0], [4, 4, 0, 0], [0, 0, 4, 0], [0, 0, 0, 2]]
    keep = [0, 1, 2, 3, 6, 7]
    assert all(c[j, i] == 0 for j in keep for i in (4, 5))
    g = eye(8)
    for q in range(2):
        i = q + 4
        g[i, i] = -1
        g[:4, i] = top[q, :].T
        g[6 + q, i] = 2
    mat = g.T * c * g
    assert min(mat) >= 0 and sum(mat) == 736 and abs(g.det()) == 1
    return {
        "field": "Q",
        "left_mutation": [4, 5],
        "retained_projectives": keep,
        "first_block_row_tops": top.tolist(),
        "class_change": g.tolist(),
        "degree_zero_cartan": mat.tolist(),
        "dimension": int(sum(mat)),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    rec = json.loads(json.dumps(build(json.loads(args.input.read_text())), default=int))
    if args.check:
        assert json.loads(args.output.read_text()) == rec
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(rec, indent=2) + "\n")
    print("Derived-equivalent algebra dimension", rec["dimension"])

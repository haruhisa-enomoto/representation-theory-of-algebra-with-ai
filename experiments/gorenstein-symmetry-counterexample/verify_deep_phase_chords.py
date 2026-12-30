"""Check the all-height reciprocal Cartan residue for every pair of adjacent orbit incidences."""

import argparse
from itertools import product
import json
from pathlib import Path
import sympy as S

BASE_DIMS = [
    [1, 1, 1],
    [0, 1, 2],
    [1, 2, 3],
    [0, 1, 2],
    [1, 2, 3],
    [0, 1, 2],
    [1, 2, 3],
    [1, 4, 7],
    [3, 9, 15],
]
BASE_HOM = [
    [1, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 2, 0, 0, 0, 0, 1, 2],
    [1, 0, 1, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 1, 2, 0, 0, 1, 2],
    [1, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 1, 2, 1, 2],
    [1, 0, 0, 0, 0, 0, 1, 0, 0],
    [2, 0, 1, 0, 1, 0, 1, 1, 2],
    [4, 0, 2, 0, 2, 0, 2, 1, 3],
]
z, h = S.symbols("z h")
d = h * (h + 1) / 2
ids = list(range(9)) + [1, 2]
B = S.Matrix([[1, 0, 0], [3, 1, 0], [6, 3, 1]])
U = S.Matrix(BASE_DIMS).T[:, ids]
H = S.Matrix(BASE_HOM).extract(ids, ids)
for i in range(9):
    for j in (9, 10):
        H[j, i] = 0
        H[i, j] = -(U[1, i] - U[0, i]) if i else -1
C = (B + z * B.T).row_join(U).col_join((z * U.T).row_join(H))
iv = C.inv()


def pairing(i, spec, q, which):
    # The normalized Hom of two virtual suspensions is the ordinary Hom plus
    # the indicated directed alternating sum of stable Ext on all intersecting sheets.
    # which='col' means source old i and target extra; 'row' means the reverse.
    rank = (
        [(0, 0, 0)]
        + [tuple(int(k == a) for k in range(3)) for a in range(3) for _ in range(2)]
        + [(1, 1, 1), (2, 2, 2), (1, 0, 0), (1, 0, 0)]
    )
    t = [1] + [h] * 6 + [3 * h - 2, 6 * h - 3, h, h]
    s = [h] + [0] * 10
    phase = int(i > 8)

    def ext(shift):
        value = 0
        for j in range(-2, 3):
            degree = shift + 3 * j
            if degree not in (0, 1, 2):
                continue
            if j == 0:
                hom, dual = t[i], s[i]
            else:
                transport = j if which == "col" else -j
                hom = sum(e * h for e, a in zip(rank[i], spec) if a == transport)
                dual = 0
            local = (
                [hom, hom + dual, dual] if which == "col" else [dual, hom + dual, hom]
            )
            value += z**j * local[degree]
        return value

    val = t[i] if which == "col" else s[i]
    n = (phase - q) if which == "col" else (q - phase)
    for j in range(abs(n)):
        val -= (-1) ** j * ext(-j if n > 0 else j + 1)
    return val


def test(spec, q):
    # Border the fixed base matrix by the extra row R and column P, then apply
    # the Schur complement to the first old coordinate in each reciprocal comparison.
    P = S.Matrix([d] * 3 + [pairing(i, spec, q, "col") for i in range(11)])
    R = S.Matrix([[z * d] * 3 + [pairing(i, spec, q, "row") for i in range(11)]])
    rd = (R * iv).applyfunc(S.cancel)
    cp = (iv * P).applyfunc(S.cancel)
    cm = S.cancel(d - (rd * P)[0])
    ps = P.subs(z, 1 / z).T
    rs = R.subs(z, 1 / z).T
    x = S.cancel((ps * iv)[0] + ((ps * cp)[0] - d) * rd[0] / cm)
    y = S.cancel((iv * rs)[0] + ((rd * rs)[0] - d) * cp[0] / cm)
    return list(
        map(
            S.factor,
            [
                cm,
                x,
                y,
                S.cancel((1 + z) * x).subs(z, -1),
                S.cancel((1 + z) * y).subs(z, -1),
            ],
        )
    )


def main():
    assert S.factor(C.det(method="domain-ge")) == (z + 1) ** 3
    records = []
    for spec in product((-1, 0, 1), repeat=3):
        if spec.count(1) > 1 or spec.count(-1) > 1:
            continue
        for q in (-2, 2):
            cm, row, col, rx, ry = test(spec, q)
            delta = spec[0] == 1 if q == -2 else -1 in spec
            residue = h**2 if delta else h * (h + 1)
            assert (
                cm == d and S.factor(rx - residue) == 0 and S.factor(ry + residue) == 0
            )
            records.append(
                {
                    "secants": spec,
                    "phase": q,
                    "schur_complement": str(cm),
                    "extra_row_old_0": str(row),
                    "extra_column_old_0": str(col),
                    "row_residue": str(rx),
                    "column_residue": str(ry),
                }
            )
    return {
        "field": "Q",
        "symbolic_height": "h >= 2",
        "old_labels": "old 0,1,2; k, L0.1, L0.2, L1.1, L1.2, L2.1, L2.2, Y, W; shifted pair on L0",
        "sympy": S.__version__,
        "examples": records,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    dest = parser.add_mutually_exclusive_group(required=True)
    dest.add_argument("--output", type=Path)
    dest.add_argument("--verify", type=Path)
    args = parser.parse_args()
    data = json.dumps(main(), indent=2) + "\n"
    if args.output:
        args.output.write_text(data)
    elif json.loads(data) != json.loads(args.verify.read_text()):
        raise ValueError("The symbolic residues differ from the certificate.")

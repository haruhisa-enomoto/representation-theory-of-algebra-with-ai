"""Exact binomial coefficients for the decreasing-length transfer, n=2,3."""

from itertools import product
from json import dumps
from math import comb
from pathlib import Path

Vector = dict[tuple[int, int], int]


def subsets(mask: int):
    part = mask
    while True:
        yield part
        if not part:
            return
        part = (part - 1) & mask


def step(v: Vector, n: int, j: int) -> Vector:
    """Sum over possible previous states at fixed destination (C,D)."""
    def shift(mask: int, amount: int) -> int:
        return ((mask << amount) | (mask >> (n - amount))) & ((1 << n) - 1)

    result = {}
    for c, d in product(range(1 << n), repeat=2):
        edges = c & shift(d, n - j)
        result[c, d] = sum(
            v.get((c ^ r, d ^ shift(s, j)), 0)
            for r in subsets(edges)
            for s in subsets(edges)
        )
    return result


def coefficients(n: int, r: int) -> list[int]:
    v = {(0, 0): 1}
    for j in range(r, 0, -1):
        v = step(v, n, j)
    row = []
    for _ in range(2 * n):
        row.append(sum(v.values()))
        w = v
        for j in range(n, 0, -1):
            w = step(w, n, j)
        v = {p: value - v.get(p, 0) for p, value in w.items()}
    if any(v.values()):
        raise ValueError("degree bound failed")
    return row


def check(n: int, r: int, row: list[int]) -> None:
    # Equality at 2n arguments suffices by the two degree bounds.
    for m in range(2 * n):
        k = m * n + r
        value = sum(comb(m, i) * c for i, c in enumerate(row))
        if n == 2:
            residual = 6 * value - (2*k**3 + 9*k**2 + 10*k + (6, 3)[r])
        else:
            a, b, c = [(360, 279, 135), (340, 259, 55), (320, 119, 5)][r]
            residual = 135 * value - (11*k**5 + 110*k**4 + 305*k**3 + a*k**2 + b*k + c)
        if residual:
            raise ValueError((n, r, m, residual))


if __name__ == "__main__":
    rows = []
    for n in (2, 3):
        for r in range(n):
            row = coefficients(n, r)
            check(n, r, row)
            rows.append(dict(n=n, residue=r, coefficients=row))
    path = Path("data/enumeration/cyclic_image_coefficients.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dumps(rows, indent=2) + "\n")
    print(rows)

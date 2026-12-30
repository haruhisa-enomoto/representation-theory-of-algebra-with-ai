"""Check the quadratic scalar multiplication rows of the ordered five-site model."""

import json
import sys
from itertools import product

import sympy as sp


INCREMENTS = (1, 2, 3, 4)
RELATIONS = (
    (((1, 4), 1),),
    (((2, 3), 1),),
    (((2, 4), 9), ((3, 3), 1), ((4, 2), 1)),
    (((1, 1), 1), ((3, 4), 1), ((4, 3), 10)),
    (((1, 2), 1), ((2, 1), 9), ((4, 4), 1)),
    (((1, 3), 9), ((2, 2), 1), ((3, 1), 1)),
)


def ranks(length: int) -> dict:
    blocks = [[] for _ in range(5)]
    for word in product(INCREMENTS, repeat=length):
        blocks[sum(word) % 5].append(word)
    indices = [{word: i for i, word in enumerate(block)} for block in blocks]
    pivots = [{} for _ in blocks]
    rational_rows = [[] for _ in blocks]
    for cut in range(length - 1):
        for prefix in product(INCREMENTS, repeat=cut):
            for suffix in product(INCREMENTS, repeat=length - cut - 2):
                for relation in RELATIONS:
                    displacement = (sum(prefix) + sum(relation[0][0]) + sum(suffix)) % 5
                    entries = {
                        indices[displacement][prefix + pair + suffix]: scalar
                        for pair, scalar in relation
                    }
                    row = sum(1 << i for i, value in entries.items() if value % 2)
                    basis = pivots[displacement]
                    while row:
                        leading = row.bit_length() - 1
                        if leading not in basis:
                            basis[leading] = row
                            break
                        row ^= basis[leading]
                    if length == 4:
                        rational_rows[displacement].append(
                            [entries.get(i, 0) for i in range(len(blocks[displacement]))]
                        )
    dimensions = list(map(len, blocks))
    binary_ranks = list(map(len, pivots))
    record = {"length": length, "columns": dimensions, "binary_ranks": binary_ranks}
    if length == 4:
        nullities = [
            size - sp.Matrix(rows).to_DM().rank()
            for size, rows in zip(dimensions, rational_rows, strict=True)
        ]
        assert nullities == [1] * 5
        record["rational_nullities"] = nullities
    if length == 5:
        assert binary_ranks == dimensions == [204, 205, 205, 205, 205]
    return record


if __name__ == "__main__":
    print(json.dumps({
        "python": sys.version.split()[0],
        "sympy": sp.__version__,
        "relations": RELATIONS,
        "comparisons": [ranks(length) for length in range(2, 6)],
    }, indent=2))

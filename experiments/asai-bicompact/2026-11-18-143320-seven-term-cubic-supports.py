"""Classify seven distinct paths when each of the three arrow sets has three repeats."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import lcm
from pathlib import Path
import json

from sympy import Matrix, Symbol


OUTPUT = (
    Path(__file__).resolve().parents[2]
    / "data/asai-bicompact/2026-11-18-143320-seven-term-cubic-supports.json"
)
POSITIONS = range(7)


def partition(*blocks):
    return tuple(sorted(sum(1 << position for position in block) for block in blocks))


STANDARD = (
    partition((0, 1, 2), (3, 4), (5, 6)),
    partition((0, 1), (2, 3), (4, 5), (6,)),
)


def permuted_masks(order):
    return tuple(
        sum(1 << order[position] for position in POSITIONS if mask & (1 << position))
        for mask in range(128)
    )


def move(part, table):
    return tuple(sorted(table[mask] for mask in part))


def word(part):
    return tuple(
        next(label for label, mask in enumerate(part) if mask & (1 << position))
        for position in POSITIONS
    )


def orbit_representatives():
    tables = [permuted_masks(order) for order in permutations(POSITIONS)]
    parts = sorted({move(part, table) for table in tables for part in STANDARD})
    index = {part: i for i, part in enumerate(parts)}
    standard_ids = tuple(index[part] for part in STANDARD)
    assert len(parts) == 210

    # For each possible first partition, keep all position permutations that
    # send it to the chosen standard partition with the same block sizes.
    to_standard = [[] for part in parts]
    for table in tables:
        image = tuple(index[move(part, table)] for part in parts)
        for standard in standard_ids:
            to_standard[image.index(standard)].append(image)

    words = [word(part) for part in parts]
    seen = set()
    representatives = []
    valid_anchored = 0
    for first in standard_ids:
        for second, third in combinations_with_replacement(range(len(parts)), 2):
            anchored = (first, second, third)
            if anchored in seen:
                continue
            orbit = set()
            for i, j, k in (anchored, (second, first, third), (third, first, second)):
                for image in to_standard[i]:
                    left, right = sorted((image[j], image[k]))
                    orbit.add((image[i], left, right))
            assert not orbit.intersection(seen)
            seen.update(orbit)
            i, j, k = min(orbit)
            triples = tuple(zip(words[i], words[j], words[k]))
            if len(set(triples)) == 7:
                representatives.append((triples, len(orbit)))
                valid_anchored += len(orbit)
    anchored_count = len(standard_ids) * len(parts) * (len(parts) + 1) // 2
    assert len(seen) == anchored_count
    direct_count = sum(
        len(set(zip(words[i], words[j], words[k]))) == 7
        for i in standard_ids
        for j, k in combinations_with_replacement(range(len(parts)), 2)
    )
    assert direct_count == valid_anchored
    return representatives, anchored_count, valid_anchored


def incidence_matrix(terms, sizes):
    return Matrix(
        [
            [int(term[axis] == arrow) for axis in range(3) for arrow in range(sizes[axis])]
            for term in terms
        ]
    )


def integer_grading(matrix, sizes):
    columns = []
    for vector in matrix.nullspace():
        denominator = lcm(*(int(entry.q) for entry in vector))
        columns.append(tuple(int(denominator * entry) for entry in vector))
    # A single integer grading separates every pair separated by any rational
    # solution. Positional encoding is injective on these finite row vectors.
    base = 1 + 2 * max(abs(entry) for column in columns for entry in column)
    weights = [
        sum(column[row] * base**j for j, column in enumerate(columns))
        for row in range(matrix.cols)
    ]
    assert matrix * Matrix(weights) == Matrix.zeros(7, 1)
    first, second, _ = sizes
    return [weights[:first], weights[first:first + second], weights[first + second:]]


def common_row_or_column(terms, sizes):
    for middle in range(3):
        first, last = (middle + 1) % 3, (middle + 2) % 3
        slices = []
        for arrow in range(sizes[middle]):
            entries = [term for term in terms if term[middle] == arrow]
            if len({term[first] for term in entries}) == 1 or len({term[last] for term in entries}) == 1:
                slices.append(arrow)
        if len(slices) >= sizes[middle] - 2:
            return {"case": "rank-one slices", "middle": middle, "free": slices[:sizes[middle] - 2]}


def two_cut_cover(terms, sizes, weights):
    for first, second in combinations(range(3), 2):
        for a_count in range(3):
            for a in combinations(range(sizes[first]), a_count):
                for b_count in range(3):
                    for b in combinations(range(sizes[second]), b_count):
                        if any(term[first] not in a and term[second] not in b for term in terms):
                            continue
                        first_finite = len(a) < 2 or weights[first][a[0]] != weights[first][a[1]]
                        second_finite = len(b) < 2 or weights[second][b[0]] != weights[second][b[1]]
                        if first_finite or second_finite:
                            return {
                                "case": "two unmarked cuts",
                                "axes": [first, second],
                                "unmarked": [a, b],
                                "degrees": weights,
                            }


REGRADINGS = {
    "0221012": (
        [[0, 1, 0], [0, 0, -2], [0, 2, 0]],
        [[0, -2, 0], [2, 0, 0], [1, 0, 0]],
        [[0, 0, -2], [-1, 0, 0], [2, 0, 0]],
    ),
    "0211012": (
        [[0, 0, 0], [0, 0, -2], [0, 2, 0]],
        [[0, -2, 0], [2, 0, 0], [0, 0, 0]],
        [[0, 0, -2], [0, 0, 0], [2, 0, 0]],
    ),
}


def check_regrading(terms, matrices):
    coefficients = Counter()
    t = Symbol("t")
    for axis, operator in enumerate(matrices):
        assert Matrix(operator).charpoly(t).as_expr().expand() == t**3 + 4*t
        for term in terms:
            for row in range(3):
                target = list(term)
                target[axis] = row
                coefficients[tuple(target)] += operator[row][term[axis]]
    assert not any(coefficients.values())


def disposition(terms):
    sizes = [1 + max(term[axis] for term in terms) for axis in range(3)]
    words = tuple("".join(str(term[axis]) for term in terms) for axis in range(3))
    matrix = incidence_matrix(terms, sizes)
    result = common_row_or_column(terms, sizes)
    if result is None:
        degrees = integer_grading(matrix, sizes)
        result = two_cut_cover(terms, sizes, degrees)
    if result is None:
        counts = [Counter(term[axis] for term in terms) for axis in range(3)]
        for term in terms:
            if all(counts[axis][term[axis]] == 1 for axis in range(3)):
                result = {"case": "isolated triple", "triple": term}
                break
    if result is None:
        _, columns = matrix.rref()
        assert len(columns) == 7
        determinant = int(matrix[:, columns].det())
        assert determinant
        result = {"case": "normalized tensor", "incidence_columns": columns, "determinant": determinant}
        if words[:2] == ("0001122", "0120212") and words[2] in REGRADINGS:
            operators = REGRADINGS[words[2]]
            check_regrading(terms, operators)
            result.update(case="eigenbasis grading", operators=operators)
    return {"words": words, "sizes": sizes, **result}


def main():
    representatives, anchored_count, valid_anchored = orbit_representatives()
    records = sorted(
        ({"anchored_orbit_size": size, **disposition(terms)} for terms, size in representatives),
        key=lambda record: record["words"],
    )
    counts = dict(sorted(Counter(record["case"] for record in records).items()))
    summary = {
        "anchored_count": anchored_count,
        "valid_anchored": valid_anchored,
        "orbits": len(records),
        "counts": counts,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"summary": summary, "records": records}, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()

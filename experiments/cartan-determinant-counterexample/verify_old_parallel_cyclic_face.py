"""An exact GF(256) specialization of the orbit-normalized old cyclic first face.

The input is every old bottom necklace of total degree seven on five sites.
The output retains the old P, left-leaf and right-leaf uppers only. A unique
upper roots each output, so different contributions to the same row can be
added directly. All Koszul signs reduce to +1 in characteristic two.

For the ten scalar length-four words ijij the two identical periods contribute
equal signed faces over characteristic zero. We divide those columns by two
BEFORE reduction, by using one rotation for each distinct rooted source.
Thus the modular rank is for the normalized matrix, not the unmodified face
in characteristic two.
"""

import argparse
import json
from collections import Counter
from functools import cache
from itertools import permutations, product
from platform import python_version


SITES = range(5)
MODULUS = 0x11B  # x^8 + x^4 + x^3 + x + 1
LEAVES = (4, 5, 6)
SCALAR = "1"
FIRST = ("q4", "q5")
SECOND = ("y4", "y5", "y6", "z4", "z5", "z6")
THIRD = ("d4", "d5", "d6")
CUTS = (SCALAR,) + FIRST + SECOND + THIRD
DEGREE = {
    cut: degree
    for degree, basis in enumerate(((SCALAR,), FIRST, SECOND, THIRD))
    for cut in basis
}
TOTAL_CUT_DEGREE = {2: 4, 3: 2, 4: 0}
EXPECTED_COLUMNS = {2: 480, 3: 600, 4: 70}


def field_product(left, right):
    """Multiply two polynomials in the power basis, reducing modulo MODULUS."""
    result = 0
    while right:
        if right & 1:
            result ^= left
        left <<= 1
        if left & 0x100:
            left ^= MODULUS
        right >>= 1
    return result


MULTIPLY = tuple(bytes(field_product(a, b) for b in range(256)) for a in range(256))
INVERSE = (0,) + tuple(MULTIPLY[a].index(1) for a in range(1, 256))


def parallel_count(i, j):
    if i == j:
        return 2
    return 4 if i < j else 3


def left_copies(i, j):
    # The counts (3,4,3) occur as a common lower bound across the swaps.
    counts = (2, 2, 2) if i < j else (3, 4, 3)
    for label, count in zip(LEAVES, counts, strict=True):
        for copy in range(count):
            yield ("L", label, copy)


def reads_q(cut, label):
    # q6 = -q4-q5; its values on the two dual basis vectors reduce to 1,1.
    return cut in FIRST and (label == 6 or cut == f"q{label}")


def leaf_quotient(cut, label):
    """The left ordinary quotient p_l reads q_l=a_l p_l or z_l=c_l p_l."""
    if reads_q(cut, label):
        return "a"
    if cut == f"z{label}":
        return "c"
    return None


def left_first_extension(cut, label):
    """The left first extension b_l reads y_l=a_l b_l or d_l=c_l b_l."""
    if cut == f"y{label}":
        return "a"
    if cut == f"d{label}":
        return "c"
    return None


class Operations:
    """The same coefficient is reused at each occurrence of its operation."""

    def __init__(self, seed):
        self.state = seed
        self.values = {}

    def coefficient(self, *key):
        if key not in self.values:
            self.state = 48271 * self.state % 2147483647
            self.values[key] = 1 + self.state % 255
        return self.values[key]

    @cache
    def merge(self, i, middle, j, left, right):
        """Evaluate the middle and apply the two ordinary outside maps."""
        result = []
        for copy in range(parallel_count(i, j)):
            upper = ("P", copy)
            value = self.coefficient("product", i, middle, j, upper)
            result.append((upper, left, right, value))

        if i != j:
            for upper in left_copies(i, j):
                image = leaf_quotient(left, upper[1])
                if image is not None:
                    value = self.coefficient("product", i, middle, j, upper)
                    result.append((upper, image, right, value))
        return result

    @cache
    def extension(self, i, j, left, right):
        """Replace a single lower by an upper, consuming two cut degrees."""
        result = []
        for copy in range(parallel_count(i, j)):
            upper = ("P", copy)
            if left in SECOND:
                value = self.coefficient("P left", i, j, copy, left)
                result.append((upper, SCALAR, right, value))
            if right in SECOND:
                value = self.coefficient("P right", i, j, copy, right)
                result.append((upper, left, SCALAR, value))
            if left in FIRST and right in FIRST:
                value = self.coefficient("P mixed", i, j, copy, left, right)
                result.append((upper, SCALAR, SCALAR, value))

        for label in LEAVES if i < j else (4,):
            upper = ("R", label)
            # The pure c_l term reads z_l=c_l p_l and d_l=c_l b_l.
            if right in (f"z{label}", f"d{label}"):
                image = "p" if right in SECOND else "b"
                value = self.coefficient("R pure", i, j, label)
                result.append((upper, left, image, value))
            # The right factor of the mixed u_l x a_l reads q_l or y_l.
            if left in FIRST and (reads_q(right, label) or right == f"y{label}"):
                image = "p" if right in FIRST else "b"
                value = self.coefficient("R mixed", i, j, label, left)
                result.append((upper, SCALAR, image, value))

        for upper in left_copies(i, j):
            label = upper[1]
            if right in SECOND:
                image = leaf_quotient(left, label)
                if image is not None:
                    value = self.coefficient("L pure", i, j, upper, right)
                    result.append((upper, image, SCALAR, value))
            if right in FIRST:
                image = left_first_extension(left, label)
                if image is not None:
                    value = self.coefficient("L mixed", i, j, upper, right)
                    result.append((upper, image, SCALAR, value))
        return result


def rotate(word, offset):
    return word[offset:] + word[:offset]


def site_necklaces(length):
    if length == 4:
        words = (
            word
            for word in product(SITES, repeat=4)
            if all(word[i - 1] != word[i] for i in range(4))
        )
    else:
        words = permutations(SITES, length)
    # Sorted representatives make the coefficient-generation order reproducible.
    return sorted(
        {min(rotate(word, offset) for offset in range(length)) for word in words}
    )


@cache
def decorations(length):
    degree = TOTAL_CUT_DEGREE[length]
    basis = (SCALAR,) if degree == 0 else CUTS
    return [
        cuts
        for cuts in product(basis, repeat=length)
        if sum(DEGREE[cut] for cut in cuts) == degree
    ]


def normalized_column(word, cuts, operations, row_ids):
    column = {}
    rootings = set()

    def accumulate(sites, upper, marked_cuts, value):
        row = row_ids.setdefault((sites, upper, marked_cuts), len(row_ids))
        column[row] = column.get(row, 0) ^ value

    for offset in range(len(word)):
        sites = rotate(word, offset)
        marks = rotate(cuts, offset)
        if (sites, marks) in rootings:
            continue
        rootings.add((sites, marks))

        i, j = sites[:2]
        left, right = marks[:2]
        for upper, new_left, new_right, value in operations.extension(
            i, j, left, right
        ):
            accumulate(sites, upper, (new_left, new_right) + marks[2:], value)

        if len(word) >= 3 and right == SCALAR:
            for upper, new_left, new_right, value in operations.merge(
                i, j, sites[2], left, marks[2]
            ):
                accumulate(
                    (i,) + sites[2:], upper, (new_left, new_right) + marks[3:], value
                )

    return {row: value for row, value in column.items() if value}, len(rootings)


def insert_column(column, pivot_columns):
    """Reduce a sparse column and retain a normalized pivot if it is independent."""
    while column:
        row = min(column)
        leading = column[row]
        if row not in pivot_columns:
            scale = MULTIPLY[INVERSE[leading]]
            pivot_columns[row] = {r: scale[value] for r, value in column.items()}
            return True
        scale = MULTIPLY[leading]
        for r, value in pivot_columns[row].items():
            difference = column.get(r, 0) ^ scale[value]
            if difference:
                column[r] = difference
            else:
                column.pop(r, None)
    return False


def verify(seed):
    operations = Operations(seed)
    row_ids = {}
    pivots = {}
    columns = Counter()
    independent = Counter()
    divided_by_two = 0

    for length in (2, 3, 4):
        for word in site_necklaces(length):
            for cuts in decorations(length):
                column, rooting_count = normalized_column(
                    word, cuts, operations, row_ids
                )
                if rooting_count != length:
                    assert length == 4 and rooting_count == 2 and cuts == (SCALAR,) * 4
                    divided_by_two += 1
                columns[length] += 1
                independent[length] += insert_column(column, pivots)

    assert dict(columns) == EXPECTED_COLUMNS and divided_by_two == 10
    return {
        "field": "GF(256)",
        "field_modulus_hex": hex(MODULUS),
        "seed": seed,
        "python": python_version(),
        "source_dimensions_by_length": dict(columns),
        "source_dimension": sum(columns.values()),
        "periodic_columns_divided_by_two_before_reduction": divided_by_two,
        "generated_target_rows": len(row_ids),
        "rank_increments_by_length": dict(independent),
        "rank": len(pivots),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=1)
    arguments = parser.parse_args()
    if not 1 <= arguments.seed < 2147483647:
        parser.error("seed must be between 1 and 2147483646")
    result = verify(arguments.seed)
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))
    raise SystemExit(0 if result["rank"] == result["source_dimension"] else 1)

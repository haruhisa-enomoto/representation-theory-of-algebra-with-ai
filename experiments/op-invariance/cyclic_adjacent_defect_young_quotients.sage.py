"""Stable Young-quotient certificate for adjacent two-edge defects.

The canonical transport form is specialized at ``q=1``.  Nondegeneracy at
that specialization proves nondegeneracy over ``Q(q)``.  Its nonzero-entry
support bounds are six ordinary labels for ``A``, four for ``C``, and two
for ``D``.  After applying a Young symmetrizer with tail ``lambda``, every
Gram entry therefore has degree at most

    support_bound - |lambda|

in the number ``s=n-3`` of ordinary labels.  Exact samples interpolate every
entry, and sign-definite shifted determinants prove nonvanishing for all
integer ``s>=5``.
"""

from __future__ import annotations

import argparse
from itertools import permutations, product
import json
import math
import pickle
from pathlib import Path
import sys

from sage.all import PolynomialRing, QQ, matrix


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import cyclic_exterior_transport as transport  # noqa: E402
from subcat import op_adjacent_defect as adjacent  # noqa: E402


SUPPORT_BOUNDS = {"A": 6, "C": 4, "D": 2}
STABLE_EXPECTED = {
    "A": {
        ((), -1): (26, 20),
        ((), 1): (40, 29),
        ((1,), -1): (26, 16),
        ((1,), 1): (41, 23),
        ((2,), -1): (4, 0),
        ((2,), 1): (10, 2),
        ((1, 1), -1): (2, 0),
        ((1, 1), 1): (5, 1),
    },
    "C": {
        ((), -1): (47, 33),
        ((), 1): (57, 40),
        ((1,), -1): (51, 27),
        ((1,), 1): (66, 35),
        ((2,), -1): (7, 0),
        ((2,), 1): (14, 2),
        ((1, 1), -1): (7, 0),
        ((1, 1), 1): (14, 2),
    },
    "D": {
        ((), -1): (9, 7),
        ((), 1): (9, 7),
        ((1,), -1): (9, 5),
        ((1,), 1): (9, 5),
        ((2,), -1): (1, 0),
        ((2,), 1): (1, 0),
        ((1, 1), -1): (1, 0),
        ((1, 1), 1): (1, 0),
    },
}


def stable_shapes(ordinary):
    """Return the four partitions with tails of size at most two."""

    return {
        (): (ordinary,),
        (1,): (ordinary - 1, 1),
        (2,): (ordinary - 2, 2),
        (1, 1): (ordinary - 2, 1, 1),
    }


def specht_dimension(shape):
    """Evaluate the hook-length formula."""

    size = sum(shape)
    hooks = 1
    for row, width in enumerate(shape):
        for column in range(width):
            below = sum(
                int(other_width > column)
                for other_width in shape[row + 1 :]
            )
            hooks *= width - column + below
    return math.factorial(size) // hooks


class YoungModule:
    """One adjacent-defect block with its ``q=1`` transport form."""

    def __init__(self, ordinary, requested):
        self.data = adjacent.block_data(ordinary + 3, requested)
        local_block = list(range(len(self.data.objects)))
        self.form, _ = transport.formal_symmetric_top(
            local_block,
            self.data.action,
            self.data.rank,
            QQ,
            QQ.one(),
        )
        self.object_position = {
            object_value: index
            for index, object_value in enumerate(self.data.objects)
        }
        self.mapping_cache = {}

    def transform_index(self, index, vertex_map):
        """Transform one basis object, with caching."""

        key = (index, tuple(sorted(vertex_map.items())))
        if key not in self.mapping_cache:
            image = adjacent.transform_object(
                self.data,
                self.data.objects[index],
                vertex_map,
            )
            self.mapping_cache[key] = self.object_position[image]
        return self.mapping_cache[key]

    def used_ordinary(self, index):
        return adjacent.ordinary_support(
            self.data, self.data.objects[index]
        )


def tableau(shape):
    """Return the row and nontrivial-column sets of a standard tableau."""

    labels = iter(range(3, 3 + sum(shape)))
    rows = [
        tuple(next(labels) for _ in range(width)) for width in shape
    ]
    columns = []
    for column in range(shape[0]):
        values = tuple(
            row[column] for row in rows if len(row) > column
        )
        if len(values) > 1:
            columns.append(values)
    return rows, columns


def permutation_sign(values, image):
    """Return the sign of a permutation written as an image tuple."""

    position = {value: index for index, value in enumerate(values)}
    word = [position[value] for value in image]
    inversions = sum(
        word[left] > word[right]
        for left in range(len(word))
        for right in range(left + 1, len(word))
    )
    return -1 if inversions % 2 else 1


def column_group(columns):
    """Enumerate column antisymmetrizer maps and signs."""

    factors = [
        [
            (
                dict(zip(column, image)),
                permutation_sign(column, image),
            )
            for image in permutations(column)
        ]
        for column in columns
    ]
    if not factors:
        return [({}, 1)]
    result = []
    for choices in product(*factors):
        mapping = {}
        sign = 1
        for local_mapping, local_sign in choices:
            mapping.update(local_mapping)
            sign *= local_sign
        result.append((mapping, sign))
    return result


def row_orbit_key(module, index, rows):
    """Canonicalize one object under the tableau row group."""

    used_by_row = [
        sorted(module.used_ordinary(index) & set(row)) for row in rows
    ]
    choices = [
        list(permutations(range(len(selected))))
        for selected in used_by_row
    ]
    canonical = None
    for images in product(*choices):
        relabel = {
            label: (row_index, image)
            for row_index, (selected, local_images) in enumerate(
                zip(used_by_row, images)
            )
            for label, image in zip(selected, local_images)
        }
        encoded_states = []
        for state in module.data.objects[index]:
            encoded_roots = []
            for root in module.data.states[state]:
                vector = module.data.roots[root]
                ordinary = tuple(
                    sorted(
                        (*relabel[coordinate], value)
                        for coordinate, value in enumerate(vector)
                        if coordinate >= 3 and value
                    )
                )
                encoded_roots.append(
                    (vector[0], vector[1], vector[2], ordinary)
                )
            encoded_states.append(tuple(sorted(encoded_roots)))
        encoded = tuple(sorted(encoded_states))
        if canonical is None or encoded < canonical:
            canonical = encoded
    return canonical


def young_image(module, shape, parity):
    """Construct a basis for one Young/parity multiplicity space."""

    rows, columns = tableau(shape)
    column_elements = column_group(columns)
    row_orbits = {}
    for index in range(len(module.data.objects)):
        key = row_orbit_key(module, index, rows)
        row_orbits.setdefault(key, []).append(index)
    vectors = []
    leaf_swap = {1: 2, 2: 1}
    for orbit in row_orbits.values():
        entries = {}
        for column_map, sign in column_elements:
            for index in orbit:
                target = module.transform_index(index, column_map)
                entries[target] = entries.get(target, 0) + sign
        swapped = {
            module.transform_index(index, leaf_swap): value
            for index, value in entries.items()
        }
        for index, value in swapped.items():
            entries[index] = entries.get(index, 0) + parity * value
        vector = [0] * len(module.data.objects)
        for index, value in entries.items():
            vector[index] = value
        if any(vector):
            vectors.append(vector)
    return matrix(QQ, vectors, sparse=True).row_space().basis_matrix()


def grams(ordinary, requested, cache_directory):
    """Build or load the four stable Young Gram pairs."""

    cache_directory.mkdir(parents=True, exist_ok=True)
    cache = cache_directory / f"{requested.lower()}-{ordinary}.pickle"
    if cache.exists():
        with cache.open("rb") as stream:
            return pickle.load(stream)
    module = YoungModule(ordinary, requested)
    result = {}
    for tail, shape in stable_shapes(ordinary).items():
        for parity in (-1, 1):
            image = young_image(module, shape, parity)
            gram = image * module.form * image.transpose()
            result[(tail, parity)] = {
                "multiplicity": image.nrows(),
                "rank": gram.rank(),
                "gram": gram,
            }
    with cache.open("wb") as stream:
        pickle.dump(result, stream)
    return result


def lagrange(values, variable, ring):
    """Interpolate exact scalar values."""

    result = ring.zero()
    for point, value in values:
        term = ring(value)
        for other, _ in values:
            if other != point:
                term *= (variable - other) / (point - other)
        result += term
    return result


def expected_top_rank(requested, ordinary):
    """Return the top-form rank proved by the radical certificate."""

    if requested == "A":
        return (
            3 * ordinary**2 + 69 * ordinary + 22
        ) // 2
    if requested == "C":
        return 2 * ordinary**2 + 56 * ordinary + 13
    return 10 * ordinary + 4


def interpolate(requested, cache_directory):
    """Interpolate all stable Gram entries and quotient determinants."""

    support_bound = SUPPORT_BOUNDS[requested]
    samples = {
        ordinary: grams(ordinary, requested, cache_directory)
        for ordinary in range(5, 6 + support_bound)
    }
    expected_profile = STABLE_EXPECTED[requested]
    polynomial_ring = PolynomialRing(QQ, "s")
    s = polynomial_ring.gen()
    records = []
    for key in sorted(samples[5], key=str):
        profiles = {
            (
                samples[ordinary][key]["multiplicity"],
                samples[ordinary][key]["rank"],
            )
            for ordinary in samples
        }
        if profiles != {expected_profile[key]}:
            raise AssertionError(
                ("unstable Young block", key, profiles)
            )
        size, rank = expected_profile[key]
        entry_degree_bound = max(
            0, support_bound - sum(key[0])
        )
        sample_points = range(5, 6 + entry_degree_bound)
        entries = {}
        observed_degree = -1
        for row in range(size):
            for column in range(size):
                polynomial = lagrange(
                    [
                        (
                            ordinary,
                            samples[ordinary][key]["gram"][row, column],
                        )
                        for ordinary in sample_points
                    ],
                    s,
                    polynomial_ring,
                )
                if polynomial:
                    entries[(row, column)] = polynomial
                    observed_degree = max(
                        observed_degree, polynomial.degree()
                    )
        symbolic = matrix(
            polynomial_ring, size, size, entries, sparse=True
        )
        sample_gram = samples[5][key]["gram"]
        kernel = sample_gram.right_kernel_matrix()
        kernel_pivots = set(kernel.pivots())
        quotient_indices = [
            index
            for index in range(size)
            if index not in kernel_pivots
        ]
        determinant = symbolic.matrix_from_rows_and_columns(
            quotient_indices, quotient_indices
        ).det()
        if not determinant:
            raise AssertionError(("zero stable determinant", key))
        shifted_ring = PolynomialRing(QQ, "t")
        t = shifted_ring.gen()
        shifted = shifted_ring(determinant(t + 5))
        coefficients = list(shifted)
        sign_definite = (
            bool(coefficients)
            and coefficients[0] != 0
            and (
                all(value >= 0 for value in coefficients)
                or all(value <= 0 for value in coefficients)
            )
        )
        if not sign_definite:
            raise AssertionError(
                ("determinant is not sign-definite after s=5", key)
            )
        records.append(
            {
                "tail": list(key[0]),
                "parity": key[1],
                "multiplicity": size,
                "rank": rank,
                "entry_degree_bound": entry_degree_bound,
                "observed_entry_degree": int(observed_degree),
                "quotient_determinant": str(determinant.factor()),
                "shifted_coefficient_sign_definite": True,
            }
        )

    for ordinary, sample in samples.items():
        weighted_rank = sum(
            specht_dimension(stable_shapes(ordinary)[key[0]])
            * sample[key]["rank"]
            for key in sample
        )
        if weighted_rank != expected_top_rank(requested, ordinary):
            raise AssertionError(
                (
                    "stable Young ranks do not exhaust top rank",
                    ordinary,
                    weighted_rank,
                    expected_top_rank(requested, ordinary),
                )
            )
    return {
        "block": requested,
        "ordinary_samples": list(samples),
        "nonzero_form_entry_support_bound": support_bound,
        "records": records,
        "stable_young_ranks_exhaust_top_form_rank": True,
    }


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("block", choices=("A", "C", "D"))
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=(
            ROOT
            / ".research-scratch/op-invariance"
            / "cyclic-adjacent-defect-young-cache"
        ),
    )
    return parser.parse_args()


def main():
    args = parse_args()
    result = interpolate(args.block, args.cache_dir)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Complete GF(2) verifier for the short two-point G43/A42 cell.

A structural tightness lemma forces universal small cubic dimension qX=2.
The grading stage therefore enumerates all 578 labeled coefficient tensors
for the fixed quadratic representative and classifies their reduced QPA
presentations.  The cycle stage reads that census and certifies
syzygy-summand cycles for the 122 nonremovable rows having neither a positive
weight nor a recursive Saorin guard.

Bit-vector conventions are left-major:

* ``XY``: ``ac,ad,ae,bc,bd,be``;
* ``YX``: ``ca,cb,da,db,ea,eb``;
* longer alternating words: lexicographic in the same ordered arrow bases.

QPA multiplies paths in left-to-right traversal order and its module
computations use right modules.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass
from importlib.metadata import version
from itertools import product
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

import qpa

from lib.cartan_rank_two import (
    GF2Basis,
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_intersection_basis,
    gf2_nullspace,
    gf2_one_dimensional_extensions,
    gf2_span,
    gf2_subspaces,
    gf2_subspaces_intersect,
    gf2_tensor,
    gf2_tensor_endomorphism_columns,
    grading_certificate,
)
from lib.syzygy_cycles_qpa import find_syzygy_summand_cycle


GRADING_SCHEMA = "cartan-two-point-g43-a42-gf2-grading-census-v1"
CYCLE_SCHEMA = "cartan-two-point-g43-a42-gf2-cycle-census-v1"
COMBINED_SCHEMA = "cartan-two-point-g43-a42-complete-gf2-v1"
ARROW_NAMES = tuple("abcde")
XY_BIT_ORDER = ("ac", "ad", "ae", "bc", "bd", "be")
YX_BIT_ORDER = ("ca", "cb", "da", "db", "ea", "eb")

# The symbolic proof uses <ad,ae,bc,ac+bd>, whose canonical bit basis is
# (17,8,4,2).  The finite computation uses the GL-equivalent representative
# below.  Identity on X and columns (2,3,4) on Y mean
# c |-> d, d |-> c+d, e |-> e and send CANONICAL_R to ENCODED_R.
CANONICAL_R: GF2Basis = (17, 8, 4, 2)
ENCODED_R: GF2Basis = (16, 9, 4, 3)
X_BASIS_CHANGE = (1, 2)
Y_BASIS_CHANGE = (2, 3, 4)
Y_BASIS_CHANGE_INVERSE = (3, 1, 4)

EXPECTED_GRADING_COUNTS = {
    (1, False, "neither"): 20,
    (1, False, "positive_weight"): 6,
    (1, False, "saorin_guard_only"): 2,
    (2, False, "neither"): 25,
    (2, False, "positive_weight"): 84,
    (2, False, "saorin_guard_only"): 18,
    (2, True, "neither"): 56,
    (2, True, "positive_weight"): 150,
    (2, True, "saorin_guard_only"): 6,
    (3, False, "neither"): 21,
    (3, False, "positive_weight"): 15,
    (3, False, "saorin_guard_only"): 22,
    (3, True, "neither"): 66,
    (3, True, "positive_weight"): 42,
    (3, True, "saorin_guard_only"): 45,
}
EXPECTED_CYCLE_LENGTHS = {
    (2, 1): 2,
    (2, 2): 46,
    (2, 4): 8,
    (3, 1): 30,
    (3, 3): 36,
}
EXPECTED_DIMENSION_CYCLES = {
    (3, ((1, 0), (2, 4), (1, 2), (1, 0))): 36,
    (3, ((1, 1), (1, 1))): 30,
    (2, ((1, 2), (1, 1), (1, 2))): 14,
    (2, ((1, 2), (3, 3), (1, 2))): 14,
    (2, ((4, 6), (7, 8), (4, 6))): 8,
    (2, ((3, 3), (1, 2), (3, 3))): 6,
    (2, ((3, 3), (2, 3), (2, 2), (1, 2), (3, 3))): 4,
    (2, ((3, 3), (2, 3), (1, 1), (1, 2), (3, 3))): 4,
    (2, ((3, 3), (3, 5), (3, 3))): 2,
    (2, ((2, 3), (2, 3))): 2,
    (2, ((4, 4), (3, 5), (4, 4))): 2,
}


@dataclass(frozen=True)
class G43Candidate:
    """One exact labeled tensor and its selected actual cubic quotients."""

    r0: GF2Basis
    s: GF2Basis
    t: GF2Basis
    cubic_y_functional: int
    quartic_x_functional: int
    cubic_x_dual: GF2Basis
    qy: int
    nonremovable: bool

    def stable_key(self) -> tuple[object, ...]:
        return (
            self.r0,
            self.s,
            self.t,
            self.cubic_y_functional,
            self.quartic_x_functional,
            self.cubic_x_dual,
        )

    def key_record(self) -> dict[str, object]:
        return {
            "R": list(self.r0),
            "S": list(self.s),
            "T": list(self.t),
            "F": self.cubic_y_functional,
            "ell": self.quartic_x_functional,
            "QX_dual": list(self.cubic_x_dual),
        }

    def tensor_record(self) -> list[object]:
        return [
            list(self.r0),
            list(self.s),
            list(self.t),
            self.cubic_y_functional,
            self.quartic_x_functional,
            list(self.cubic_x_dual),
        ]

    @classmethod
    def from_row(cls, row: Mapping[str, Any]) -> G43Candidate:
        record = row["candidate"]
        if not isinstance(record, list) or len(record) != 6:
            raise ValueError("invalid G43 candidate record")
        return cls(
            r0=tuple(int(value) for value in record[0]),
            s=tuple(int(value) for value in record[1]),
            t=tuple(int(value) for value in record[2]),
            cubic_y_functional=int(record[3]),
            quartic_x_functional=int(record[4]),
            cubic_x_dual=tuple(int(value) for value in record[5]),
            qy=int(row["qy"]),
            nonremovable=bool(row["nonremovable"]),
        )


def validate_quadratic_basis_change() -> None:
    tensor_columns = gf2_tensor_endomorphism_columns(
        X_BASIS_CHANGE,
        Y_BASIS_CHANGE,
    )
    assert gf2_image_basis(tensor_columns, CANONICAL_R) == ENCODED_R
    inverse_columns = gf2_tensor_endomorphism_columns(
        X_BASIS_CHANGE,
        Y_BASIS_CHANGE_INVERSE,
    )
    assert gf2_image_basis(inverse_columns, ENCODED_R) == CANONICAL_R


def encoded_R_stabilizer_actions() -> tuple[tuple[int, ...], ...]:
    actions = []
    for gx in gf2_invertible_column_matrices(2):
        for gy in gf2_invertible_column_matrices(3):
            xy_action = gf2_tensor_endomorphism_columns(gx, gy)
            if gf2_image_basis(xy_action, ENCODED_R) != ENCODED_R:
                continue
            actions.append(gf2_tensor_endomorphism_columns(gy, gx))
    answer = tuple(actions)
    assert len(answer) == 4
    return answer


def T_orbit_count(t_spaces: Iterable[GF2Basis]) -> int:
    universe = set(t_spaces)
    unseen = set(universe)
    count = 0
    actions = encoded_R_stabilizer_actions()
    for action in actions:
        assert all(gf2_image_basis(action, t) in universe for t in universe)
    while unseen:
        representative = min(unseen)
        orbit = {gf2_image_basis(action, representative) for action in actions}
        unseen -= orbit
        count += 1
    return count


def x_tensor_yspace(yspace: Iterable[int]) -> list[int]:
    return [gf2_tensor(1 << x, y, 3) for x in range(2) for y in yspace]


def xspace_tensor_y(xspace: Iterable[int]) -> list[int]:
    return [gf2_tensor(x, 1 << y, 3) for x in xspace for y in range(3)]


def y_tensor_xspace(xspace: Iterable[int]) -> list[int]:
    return [gf2_tensor(1 << y, x, 2) for y in range(3) for x in xspace]


def yspace_tensor_x(yspace: Iterable[int]) -> list[int]:
    return [gf2_tensor(y, 1 << x, 2) for y in yspace for x in range(2)]


def append_x_to_xy(relation: int) -> tuple[int, int]:
    return tuple(
        sum(
            1 << (2 * position + x)
            for position in range(6)
            if relation & (1 << position)
        )
        for x in range(2)
    )


def prepend_x_to_yx(relation: int) -> tuple[int, int]:
    answer = []
    for first_x in range(2):
        value = 0
        for position in range(6):
            if relation & (1 << position):
                y, final_x = divmod(position, 2)
                value ^= 1 << ((3 * first_x + y) * 2 + final_x)
        answer.append(value)
    return tuple(answer)


def prepend_y_to_xy(relation: int) -> tuple[int, int, int]:
    answer = []
    for first_y in range(3):
        value = 0
        for position in range(6):
            if relation & (1 << position):
                x, final_y = divmod(position, 3)
                value ^= 1 << ((2 * first_y + x) * 3 + final_y)
        answer.append(value)
    return tuple(answer)


def append_y_to_yx(relation: int) -> tuple[int, int, int]:
    return tuple(
        sum(
            1 << (3 * position + final_y)
            for position in range(6)
            if relation & (1 << position)
        )
        for final_y in range(3)
    )


def cubic_ideal_bases(
    r0: GF2Basis,
    t: GF2Basis,
) -> tuple[GF2Basis, GF2Basis]:
    xyx = gf2_canonical_basis(
        [row for relation in r0 for row in append_x_to_xy(relation)]
        + [row for relation in t for row in prepend_x_to_yx(relation)]
    )
    yxy = gf2_canonical_basis(
        [row for relation in r0 for row in prepend_y_to_xy(relation)]
        + [row for relation in t for row in append_y_to_yx(relation)]
    )
    return xyx, yxy


def quotient_dimensions(r0: GF2Basis, t: GF2Basis) -> tuple[int, int]:
    xyx, yxy = cubic_ideal_bases(r0, t)
    return 12 - len(xyx), 18 - len(yxy)


def left_slices(functional: int) -> tuple[int, int, int]:
    answer = []
    for first_y in range(3):
        value = 0
        for x in range(2):
            for final_y in range(3):
                old = (first_y * 2 + x) * 3 + final_y
                if functional >> old & 1:
                    value |= 1 << (x * 3 + final_y)
        answer.append(value)
    return tuple(answer)


def append_functional(slice_xy: int, ell: int) -> int:
    answer = 0
    for xy_position in range(6):
        if not slice_xy >> xy_position & 1:
            continue
        for x in range(2):
            if ell >> x & 1:
                answer |= 1 << (2 * xy_position + x)
    return answer


def kernel_of_slices(slices: Sequence[int]) -> GF2Basis:
    kernel = []
    for y in range(1, 8):
        value = 0
        for index, row in enumerate(slices):
            if y >> index & 1:
                value ^= row
        if value == 0:
            kernel.append(y)
    return gf2_canonical_basis(kernel)


def kernel_of_functional(functional: int, dimension: int) -> GF2Basis:
    return gf2_canonical_basis(
        value
        for value in range(1, 1 << dimension)
        if (value & functional).bit_count() % 2 == 0
    )


def passes_exact_kernel_tests(r0: GF2Basis, s: GF2Basis) -> bool:
    r0_space = gf2_span(r0)
    s_space = gf2_span(s)
    left_x = gf2_full_left_factor_space(r0_space, 2, 3)
    right_y = gf2_full_right_factor_space(r0_space, 2, 3)
    left_y = gf2_full_left_factor_space(s_space, 3, 2)
    right_x = gf2_full_right_factor_space(s_space, 3, 2)
    return not any(
        (
            gf2_subspaces_intersect(r0, x_tensor_yspace(left_y)),
            gf2_subspaces_intersect(s, y_tensor_xspace(left_x)),
            gf2_subspaces_intersect(r0, xspace_tensor_y(right_x)),
            gf2_subspaces_intersect(s, yspace_tensor_x(right_y)),
        )
    )


def passes_tail_tests(r0: GF2Basis, t: GF2Basis) -> bool:
    r0_space = gf2_span(r0)
    left_x = gf2_full_left_factor_space(r0_space, 2, 3)
    right_y = gf2_full_right_factor_space(r0_space, 2, 3)
    return not any(
        (
            gf2_subspaces_intersect(t, y_tensor_xspace(left_x)),
            gf2_subspaces_intersect(t, yspace_tensor_x(right_y)),
        )
    )


def enumerate_candidates() -> tuple[G43Candidate, ...]:
    candidates = []
    for s in gf2_subspaces(6, 2):
        if not passes_exact_kernel_tests(ENCODED_R, s):
            continue
        for t in gf2_one_dimensional_extensions(s, 6):
            if not passes_tail_tests(ENCODED_R, t):
                continue
            qx, qy = quotient_dimensions(ENCODED_R, t)
            if qx < 2 or qy < 1:
                continue
            xyx_ideal, yxy_ideal = cubic_ideal_bases(ENCODED_R, t)
            cubic_x_dual = gf2_nullspace(xyx_ideal, 12)
            cubic_x_space = gf2_span(cubic_x_dual)
            cubic_y_dual = gf2_nullspace(yxy_ideal, 18)
            for functional in sorted(gf2_span(cubic_y_dual) - {0}):
                slices = left_slices(functional)
                left_rank = len(gf2_canonical_basis(slices))
                if left_rank > 2:
                    continue
                y_kernel = kernel_of_slices(slices)
                for ell in (1, 2, 3):
                    quartic_slices = gf2_canonical_basis(
                        append_functional(row, ell) for row in slices
                    )
                    if any(value not in cubic_x_space for value in quartic_slices):
                        continue
                    if qx != 2 or len(cubic_x_dual) != 2:
                        raise RuntimeError(
                            "a viable tensor violates G43 cubic tightness"
                        )
                    if left_rank != 1:
                        raise RuntimeError(
                            "a viable tensor has unexpected cubic tensor rank"
                        )
                    if gf2_canonical_basis(slices) != (32,):
                        raise RuntimeError("the viable cubic factor is not the be line")
                    if len(quartic_slices) != 1:
                        raise RuntimeError(
                            "the large quartic functional has wrong rank"
                        )
                    x_kernel = kernel_of_functional(ell, 2)
                    obstruction_space = gf2_canonical_basis(
                        gf2_tensor(y, x, 2) for y in y_kernel for x in x_kernel
                    )
                    obstruction = gf2_intersection_basis(
                        t,
                        obstruction_space,
                    )
                    nonremovable = bool(gf2_span(obstruction) - gf2_span(s))
                    candidates.append(
                        G43Candidate(
                            r0=ENCODED_R,
                            s=s,
                            t=t,
                            cubic_y_functional=functional,
                            quartic_x_functional=ell,
                            cubic_x_dual=cubic_x_dual,
                            qy=qy,
                            nonremovable=nonremovable,
                        )
                    )
    answer = tuple(candidates)
    if (
        len(answer) != 578
        or len({candidate.stable_key() for candidate in answer}) != 578
    ):
        raise RuntimeError("the exact G43 tensor census is not 578 unique rows")
    if sum(candidate.nonremovable for candidate in answer) != 365:
        raise RuntimeError("the removable/nonremovable partition changed")
    t_spaces = {candidate.t for candidate in answer}
    triples = {
        (
            candidate.t,
            candidate.cubic_y_functional,
            candidate.quartic_x_functional,
        )
        for candidate in answer
    }
    if len(t_spaces) != 25 or len(triples) != 89:
        raise RuntimeError("the T-space or (T,F,ell) count changed")
    if T_orbit_count(t_spaces) != 13:
        raise RuntimeError("the stabilizer orbit count of T changed")
    return answer


def alternating_words(start_vertex: int, length: int) -> tuple[str, ...]:
    pools = tuple(
        "ab" if (start_vertex + place) % 2 == 0 else "cde" for place in range(length)
    )
    return tuple("".join(row) for row in product(*pools))


def polynomial(
    generators: Mapping[str, Any],
    basis_words: Sequence[str],
    vector: int,
):
    terms = []
    for index, word in enumerate(basis_words):
        if not vector >> index & 1:
            continue
        value = generators[word[0]]
        for letter in word[1:]:
            value = value * generators[letter]
        terms.append(value)
    if not terms:
        raise ValueError("a defining relation vector must be nonzero")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def build_quotient(candidate: G43Candidate) -> qpa.QuotientAlgebra:
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v0", "v1"],
        [
            ("v0", "v1", "a"),
            ("v0", "v1", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
            ("v1", "v0", "e"),
        ],
    )
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for name in ARROW_NAMES}
    xy_words = alternating_words(0, 2)
    yx_words = alternating_words(1, 2)
    xyx_words = alternating_words(0, 3)
    yxy_words = alternating_words(1, 3)
    xyxy_words = alternating_words(0, 4)
    yxyx_words = alternating_words(1, 4)

    relations = [polynomial(generators, xy_words, row) for row in candidate.r0]
    relations.extend(polynomial(generators, yx_words, row) for row in candidate.s)

    slices = left_slices(candidate.cubic_y_functional)
    omega = 0
    for first_y, slice_xy in enumerate(slices):
        quartic_slice = append_functional(
            slice_xy,
            candidate.quartic_x_functional,
        )
        for position in range(12):
            if quartic_slice >> position & 1:
                omega |= 1 << (12 * first_y + position)
    tail = min(gf2_span(candidate.t) - gf2_span(candidate.s))
    omega_word = (omega & -omega).bit_length() - 1
    relations.append(
        polynomial(generators, yx_words, tail)
        + polynomial(generators, yxyx_words, 1 << omega_word)
    )

    relations.extend(
        polynomial(generators, xyx_words, row)
        for row in gf2_nullspace(candidate.cubic_x_dual, 12)
    )
    relations.extend(
        polynomial(generators, yxy_words, row)
        for row in gf2_nullspace(
            (candidate.cubic_y_functional,),
            18,
        )
    )
    relations.extend(
        polynomial(generators, xyxy_words, 1 << position) for position in range(36)
    )
    relations.extend(
        polynomial(generators, yxyx_words, row) for row in gf2_nullspace((omega,), 36)
    )
    for start_vertex in (0, 1):
        words = alternating_words(start_vertex, 5)
        relations.extend(
            polynomial(generators, words, 1 << position)
            for position in range(len(words))
        )
    return parent.quotient(relations)


def assert_target_algebra(quotient: qpa.QuotientAlgebra) -> None:
    assert quotient.is_admissible
    assert int(quotient.dimension()) == 16
    assert int(quotient.loewy_length) == 5
    cartan = qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
    assert cartan == [[3, 4], [4, 5]]


def common_metadata() -> dict[str, object]:
    return {
        "coefficient_field": "GF(2)",
        "qpa_python_distribution": "qpa-rust",
        "qpa_python_version": version("qpa-rust"),
        "path_products": "left-to-right traversal order",
        "quiver": "a,b:v0->v1; c,d,e:v1->v0",
        "bit_orders": {
            "XY": list(XY_BIT_ORDER),
            "YX": list(YX_BIT_ORDER),
            "longer_words": "left-major lexicographic alternating words",
        },
        "quadratic_relation_space": {
            "encoded_basis": list(ENCODED_R),
            "encoded_relations": [
                "bd",
                "ac+bc",
                "ae",
                "ac+ad",
            ],
            "canonical_basis": list(CANONICAL_R),
            "canonical_relations": [
                "ac+bd",
                "bc",
                "ae",
                "ad",
            ],
            "basis_change": {
                "X_columns": list(X_BASIS_CHANGE),
                "Y_columns": list(Y_BASIS_CHANGE),
                "Y_inverse_columns": list(Y_BASIS_CHANGE_INVERSE),
                "meaning": "a->a,b->b,c->d,d->c+d,e->e",
            },
        },
        "enumerated_tensor_properties": {
            "qX": 2,
            "qX_scope": (
                "universal small cubic quotient exactly two, forced by the "
                "G43 cubic-tightness lemma"
            ),
            "left_tensor_rank_F": 1,
            "right_factor_G": "be",
        },
        "asserted_structure_each_qpa_row": {
            "admissible": True,
            "dimension": 16,
            "loewy_length": 5,
            "cartan_matrix_qpa_row_projective": [[3, 4], [4, 5]],
        },
    }


def grading_count_rows(
    counts: Mapping[tuple[int, bool, str], int],
) -> list[dict[str, object]]:
    return [
        {
            "qy": key[0],
            "nonremovable": key[1],
            "category": key[2],
            "count": value,
        }
        for key, value in sorted(counts.items())
    ]


def run_grading_census() -> dict[str, object]:
    validate_quadratic_basis_change()
    candidates = enumerate_candidates()
    counts: Counter[tuple[int, bool, str]] = Counter()
    reduced_relation_bases = set()
    grading_support_patterns = set()
    rows = []
    for index, candidate in enumerate(candidates, start=1):
        quotient = build_quotient(candidate)
        assert_target_algebra(quotient)
        reduced = quotient.groebner_basis.completely_reduced_basis()
        certificate = grading_certificate(reduced, ARROW_NAMES)
        support_key = tuple(str(relation) for relation in reduced)
        counts[(candidate.qy, candidate.nonremovable, certificate.category)] += 1
        reduced_relation_bases.add(support_key)
        grading_support_patterns.add(certificate.support_pattern)
        rows.append(
            {
                "index": index,
                "candidate_key": candidate.key_record(),
                "qy": candidate.qy,
                "nonremovable": candidate.nonremovable,
                "category": certificate.category,
                "candidate": candidate.tensor_record(),
                "grading_certificate": certificate.to_dict(),
            }
        )
    if dict(counts) != EXPECTED_GRADING_COUNTS:
        raise RuntimeError("the G43 grading partition changed")
    removable = sum(
        count
        for (qy, nonremovable, category), count in counts.items()
        if not nonremovable
    )
    hard = sum(
        count
        for (qy, nonremovable, category), count in counts.items()
        if nonremovable and category == "neither"
    )
    assert removable == 213
    assert sum(candidate.nonremovable for candidate in candidates) == 365
    assert hard == 122
    metadata = common_metadata()
    metadata["module_side"] = (
        "none in this stage; quotient, Groebner-basis, and grading computations"
    )
    return {
        "schema": GRADING_SCHEMA,
        "metadata": metadata,
        "summary": {
            "labeled_tensor_count": len(rows),
            "distinct_T_space_count": 25,
            "distinct_T_F_ell_triple_count": 89,
            "T_orbit_count_under_encoded_R_stabilizer": 13,
            "encoded_R_stabilizer_order": 4,
            "gauge_removable_count": removable,
            "nonremovable_count": 578 - removable,
            "nonremovable_positive_or_guard_count": 578 - removable - hard,
            "hard_cycle_input_count": hard,
            "distinct_reduced_relation_basis_count": len(reduced_relation_bases),
            "distinct_grading_support_pattern_count": len(grading_support_patterns),
        },
        "counts": grading_count_rows(counts),
        "rows": rows,
    }


def cycle_dimension_vectors(
    certificate: Mapping[str, Any],
) -> tuple[tuple[int, ...], ...]:
    nodes = {
        int(row["node"]): tuple(int(value) for value in row["dimension_vector"])
        for row in certificate["nodes"]
    }
    return tuple(nodes[int(node)] for node in certificate["cycle"])


def run_cycle_census(
    grading_source: Mapping[str, Any],
    *,
    max_nodes: int,
    max_expansions: int,
) -> dict[str, object]:
    if grading_source.get("schema") != GRADING_SCHEMA:
        raise ValueError("unexpected G43 grading-census schema")
    hard_rows = [
        row
        for row in grading_source["rows"]
        if row["nonremovable"] and row["category"] == "neither"
    ]
    if len(hard_rows) != 122:
        raise RuntimeError("the G43 hard residual is not 122 rows")

    length_counts: Counter[tuple[int, int]] = Counter()
    dimension_cycle_counts: Counter[tuple[int, tuple[tuple[int, ...], ...]]] = Counter()
    rows = []
    for row in hard_rows:
        candidate = G43Candidate.from_row(row)
        quotient = build_quotient(candidate)
        assert_target_algebra(quotient)
        certificate = find_syzygy_summand_cycle(
            quotient,
            max_nodes=max_nodes,
            max_expansions=max_expansions,
            include_module_data=False,
        ).to_dict()
        assert certificate["status"] == "cycle_certified"
        assert certificate["access_and_cycle_edges_reverified_as_direct_summands"]
        cycle_dimensions = cycle_dimension_vectors(certificate)
        cycle_length = int(certificate["cycle_length"])
        length_counts[(candidate.qy, cycle_length)] += 1
        dimension_cycle_counts[(candidate.qy, cycle_dimensions)] += 1
        rows.append(
            {
                "source_index": int(row["index"]),
                "qy": candidate.qy,
                "candidate_key": candidate.key_record(),
                "candidate": candidate.tensor_record(),
                "cycle_dimension_vectors": cycle_dimensions,
                "certificate": certificate,
            }
        )
    if dict(length_counts) != EXPECTED_CYCLE_LENGTHS:
        raise RuntimeError("the G43 cycle-length partition changed")
    if dict(dimension_cycle_counts) != EXPECTED_DIMENSION_CYCLES:
        raise RuntimeError("the G43 dimension-vector cycles changed")

    metadata = common_metadata()
    metadata.update(
        {
            "module_side": "QPA right modules for the presented algebra",
            "search_bounds": {
                "max_nodes": max_nodes,
                "max_expansions": max_expansions,
            },
        }
    )
    return {
        "schema": CYCLE_SCHEMA,
        "metadata": metadata,
        "summary": {
            "case_count": len(rows),
            "status_counts": {"cycle_certified": len(rows)},
        },
        "cycle_length_distribution": [
            {
                "qy": qy,
                "cycle_length": length,
                "count": count,
            }
            for (qy, length), count in sorted(length_counts.items())
        ],
        "cycle_dimension_vector_distribution": [
            {
                "qy": key[0],
                "cycle_dimension_vectors": key[1],
                "count": count,
            }
            for key, count in sorted(
                dimension_cycle_counts.items(),
                key=lambda item: (-item[1], item[0]),
            )
        ],
        "rows": rows,
    }


def write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--stage",
        choices=("grading", "cycles", "all"),
        default="all",
    )
    parser.add_argument("--grading-input", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-nodes", type=int, default=128)
    parser.add_argument("--max-expansions", type=int, default=128)
    args = parser.parse_args()
    if args.stage == "cycles" and args.grading_input is None:
        parser.error("--grading-input is required for the cycles stage")
    return args


def main() -> None:
    args = parse_args()
    grading = None
    if args.stage in {"grading", "all"}:
        grading = run_grading_census()
        if args.stage == "grading":
            write_json(args.output, grading)
            print(json.dumps(grading["summary"], sort_keys=True), flush=True)
    if args.stage in {"cycles", "all"}:
        if grading is None:
            grading = json.loads(args.grading_input.read_text(encoding="utf-8"))
        cycles = run_cycle_census(
            grading,
            max_nodes=args.max_nodes,
            max_expansions=args.max_expansions,
        )
        if args.stage == "cycles":
            write_json(args.output, cycles)
            print(json.dumps(cycles["summary"], sort_keys=True), flush=True)
        else:
            combined = {
                "schema": COMBINED_SCHEMA,
                "run": {
                    "stage": "all",
                    "max_nodes": args.max_nodes,
                    "max_expansions": args.max_expansions,
                },
                "metadata": common_metadata(),
                "summary": {
                    "labeled_tensor_count": 578,
                    "gauge_removable_count": 213,
                    "nonremovable_positive_or_guard_count": 243,
                    "hard_cycle_certified_count": 122,
                },
                "grading_census": grading,
                "cycle_census": cycles,
            }
            write_json(args.output, combined)
            print(json.dumps(combined["summary"], sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

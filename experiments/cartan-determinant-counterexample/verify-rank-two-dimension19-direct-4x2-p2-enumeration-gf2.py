#!/usr/bin/env python3
"""Replay the compact direct-(4,2) P2 tail-cover certificate over GF(2)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import asdict
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-4x2-p2-enumeration-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_subspaces_inside,
    gf2_universal_bipartite_next,
    positive_integral_weight,
)
from lib.cartan_rank_two.cubic_lines import gf2_is_subspace  # noqa: E402


ARROWS = (4, 2)
ARROW_COUNT = sum(ARROWS)
GROUP_ORDER = 120_960
CANONICAL_H1 = ((1, 2, 4, 8), (1, 2))
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)
U_NONZERO = tuple(range(1, 1 << ARROWS[0]))


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def multiply_right(bits: int, start: int, degree: int, arrow: int) -> int:
    old_words = bipartite_words(ARROWS, start, degree)
    new_words = bipartite_words(ARROWS, start, degree + 1)
    lookup = {word: index for index, word in enumerate(new_words)}
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << lookup[word + (arrow,)]
    return answer


def multiply_left(bits: int, start: int, degree: int, arrow: int) -> int:
    new_start = 1 - start
    old_words = bipartite_words(ARROWS, start, degree)
    new_words = bipartite_words(ARROWS, new_start, degree + 1)
    lookup = {word: index for index, word in enumerate(new_words)}
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << lookup[(arrow,) + word]
    return answer


def transpose_kernel(columns, ambient_dimension: int):
    equations = tuple(
        sum(
            ((column >> coordinate) & 1) << index
            for index, column in enumerate(columns)
        )
        for coordinate in range(ambient_dimension)
    )
    return gf2_nullspace(equations, len(columns))


def product_tail_forms(
    slots,
    *,
    relation_start: int,
    relation_index: int,
    side: str,
    arrow: int,
    quotient_dual,
):
    forms = [0] * len(quotient_dual)
    for slot_index, slot in enumerate(slots):
        if (
            slot.degree != 2
            or slot.start != relation_start
            or slot.relation_index != relation_index
        ):
            continue
        if side == "right":
            product = multiply_right(
                slot.target_representative,
                relation_start,
                4,
                arrow,
            )
        else:
            product = multiply_left(
                slot.target_representative,
                relation_start,
                4,
                arrow,
            )
        for coordinate, covector in enumerate(quotient_dual):
            if dot(covector, product):
                forms[coordinate] ^= 1 << slot_index
    return tuple(forms)


def cubic_tail_forms(
    slots,
    *,
    relation_start: int,
    relation_index: int,
    quotient_dual,
):
    forms = [0] * len(quotient_dual)
    for slot_index, slot in enumerate(slots):
        if (
            slot.degree != 3
            or slot.start != relation_start
            or slot.relation_index != relation_index
        ):
            continue
        for coordinate, covector in enumerate(quotient_dual):
            if dot(covector, slot.target_representative):
                forms[coordinate] ^= 1 << slot_index
    return tuple(forms)


def obstruction_equations(full_signature, minimal, slots):
    equations = []
    for target_start in (0, 1):
        quotient_dual = full_signature[4][target_start]
        leading_columns = []
        tail_forms = []

        source_start = target_start
        for relation_index, relation in enumerate(minimal[1][source_start]):
            for arrow in range(ARROWS[source_start]):
                leading_columns.append(
                    multiply_right(relation, source_start, 2, arrow)
                )
                tail_forms.append(
                    product_tail_forms(
                        slots,
                        relation_start=source_start,
                        relation_index=relation_index,
                        side="right",
                        arrow=arrow,
                        quotient_dual=quotient_dual,
                    )
                )

        source_start = 1 - target_start
        for relation_index, relation in enumerate(minimal[1][source_start]):
            for arrow in range(ARROWS[target_start]):
                leading_columns.append(
                    multiply_left(relation, source_start, 2, arrow)
                )
                tail_forms.append(
                    product_tail_forms(
                        slots,
                        relation_start=source_start,
                        relation_index=relation_index,
                        side="left",
                        arrow=arrow,
                        quotient_dual=quotient_dual,
                    )
                )

        for relation_index, relation in enumerate(minimal[2][target_start]):
            leading_columns.append(relation)
            tail_forms.append(
                cubic_tail_forms(
                    slots,
                    relation_start=target_start,
                    relation_index=relation_index,
                    quotient_dual=quotient_dual,
                )
            )
        ambient_dimension = len(
            bipartite_words(ARROWS, target_start, 3)
        )
        if len(gf2_canonical_basis(leading_columns)) != (
            ambient_dimension - len(full_signature[2][target_start])
        ):
            raise RuntimeError("degree-three ideal span check failed")
        dependencies = transpose_kernel(
            tuple(leading_columns),
            ambient_dimension,
        )
        for dependency in dependencies:
            for quotient_coordinate in range(len(quotient_dual)):
                equation = 0
                for index, forms in enumerate(tail_forms):
                    if dependency >> index & 1:
                        equation ^= forms[quotient_coordinate]
                if equation:
                    equations.append(equation)
    return gf2_canonical_basis(equations)


def rational_rref(rows):
    matrix = [
        [Fraction(value) for value in row]
        for row in rows
        if any(value != 0 for value in row)
    ]
    pivot_row = 0
    for column in range(ARROW_COUNT):
        hit = next(
            (
                index
                for index in range(pivot_row, len(matrix))
                if matrix[index][column] != 0
            ),
            None,
        )
        if hit is None:
            continue
        matrix[pivot_row], matrix[hit] = matrix[hit], matrix[pivot_row]
        pivot = matrix[pivot_row][column]
        matrix[pivot_row] = [value / pivot for value in matrix[pivot_row]]
        for index in range(len(matrix)):
            if index == pivot_row:
                continue
            coefficient = matrix[index][column]
            if coefficient:
                matrix[index] = [
                    value - coefficient * pivot_value
                    for value, pivot_value in zip(
                        matrix[index],
                        matrix[pivot_row],
                        strict=True,
                    )
                ]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return tuple(
        tuple(row)
        for row in matrix[:pivot_row]
        if any(value != 0 for value in row)
    )


def arrow_count_vector(start: int, word):
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow in word:
        coordinate = arrow if vertex == 0 else ARROWS[0] + arrow
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


def path_support(start: int, degree: int, bits: int):
    return tuple(
        arrow_count_vector(start, word)
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    )


def equality_rows(support):
    if len(support) < 2:
        return ()
    base = support[0]
    return tuple(
        tuple(
            vector[index] - base[index]
            for index in range(ARROW_COUNT)
        )
        for vector in support[1:]
    )


class PositiveWeightAutomaton:
    def __init__(self, full_signature, minimal, slots):
        base_rows = []
        for degree in range(2, len(full_signature) + 1):
            for start in (0, 1):
                for relation in minimal[degree - 1][start]:
                    base_rows.extend(
                        equality_rows(path_support(start, degree, relation))
                    )
        self.base_state = rational_rref(base_rows)
        groups = {}
        for slot_index, slot in enumerate(slots):
            key = (slot.degree, slot.start, slot.relation_index)
            groups.setdefault(key, []).append((slot_index, slot))
        self.groups = []
        for key in sorted(groups):
            degree, start, relation_index = key
            local_slots = tuple(
                sorted(groups[key], key=lambda pair: pair[1].target_index)
            )
            leading = minimal[degree - 1][start][relation_index]
            leading_support = path_support(start, degree, leading)
            choices = {}
            for choice in range(1 << len(local_slots)):
                target = 0
                for local_index, (_slot_index, slot) in enumerate(local_slots):
                    if choice >> local_index & 1:
                        target ^= slot.target_representative
                target_support = (
                    path_support(start, degree + 2, target)
                    if target
                    else ()
                )
                base_vector = leading_support[0]
                choices[choice] = tuple(
                    tuple(
                        vector[index] - base_vector[index]
                        for index in range(ARROW_COUNT)
                    )
                    for vector in target_support
                )
            self.groups.append(
                (
                    tuple(slot_index for slot_index, _slot in local_slots),
                    choices,
                )
            )
        self.transition_cache = {}
        self.weight_cache = {}

    def state(self, tail_bits: int):
        state = self.base_state
        for group_index, (positions, choices) in enumerate(self.groups):
            choice = sum(
                ((tail_bits >> position) & 1) << local_index
                for local_index, position in enumerate(positions)
            )
            key = (state, group_index, choice)
            next_state = self.transition_cache.get(key)
            if next_state is None:
                next_state = rational_rref((*state, *choices[choice]))
                self.transition_cache[key] = next_state
            state = next_state
        return state

    def weight(self, tail_bits: int):
        state = self.state(tail_bits)
        if state not in self.weight_cache:
            self.weight_cache[state] = positive_integral_weight(
                state,
                ARROW_COUNT,
            )
        return self.weight_cache[state]


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def fixed_q_flags(q: int):
    """Enumerate every P2 homogeneous flag over one cubic representative."""

    e_q, f_q = CONTEXT.q_supports(q)
    if 2 * len(e_q) > 2:
        return ()
    flags = set()
    for a in U_NONZERO:
        w0, e_w0, p_w0 = CONTEXT.degree4_start0_data(q, a)
        w0_space = (w0,)
        for l_space in gf2_subspaces_inside(CONTEXT.h1[0], 2):
            w1_space, f_w1, p_w1 = CONTEXT.degree4_start1_data(
                q,
                l_space,
            )
            universal_z = gf2_universal_bipartite_next(
                (w0_space, w1_space),
                ARROWS,
                4,
            )[0]
            z_choices = tuple(
                (value,)
                for value in sorted(gf2_span(universal_z))
                if value
            )
            if not z_choices:
                continue
            e_forced = gf2_canonical_basis((*e_q, *e_w0))
            f_forced = gf2_canonical_basis((*f_q, *f_w1))
            p_forced = gf2_canonical_basis((*p_w0, *p_w1))
            if (
                len(e_forced) > 2
                or len(f_forced) > 2
                or len(p_forced) > 2
            ):
                continue
            for e_space in CONTEXT.quadratic_subspaces_containing(
                e_forced,
                2,
            ):
                for f_space in CONTEXT.quadratic_subspaces_containing(
                    f_forced,
                    2,
                ):
                    universal_p = CONTEXT.universal_start0_cubic_basis(
                        e_space,
                        f_space,
                    )
                    if not gf2_is_subspace(p_forced, universal_p):
                        continue
                    complement = gf2_complement_basis(
                        universal_p,
                        p_forced,
                    )
                    for extra in gf2_subspaces_inside(
                        complement,
                        2 - len(p_forced),
                    ):
                        p_space = gf2_canonical_basis(
                            (*p_forced, *extra)
                        )
                        for z_space in z_choices:
                            flags.add(
                                (
                                    (e_space, f_space),
                                    (p_space, (q,)),
                                    (w0_space, w1_space),
                                    (z_space, ()),
                                )
                            )
    return tuple(sorted(flags))


def verify_homogeneous_cover(source):
    """Recompute the cubic and homogeneous orbit covers in the certificate."""

    q_data = source["q_tensor_orbits"]
    q_slices = q_data["q_slices"]
    stored_q_orbits = tuple(
        (row["q_representative"], row["q_orbit_size"])
        for row in q_slices
    )
    if CONTEXT.q_orbits != stored_q_orbits:
        raise RuntimeError("cubic tensor orbit classification changed")

    flags_by_q = {}
    for row in q_slices:
        representative = row["q_representative"]
        e_support, _f_support = CONTEXT.q_supports(representative)
        if len(e_support) != row["contraction_rank"]:
            raise RuntimeError("stored cubic contraction rank changed")
        flags = fixed_q_flags(representative)
        if len(flags) != row["fixed_q_flag_count"]:
            raise RuntimeError(
                f"fixed-q flag count changed for q={representative}"
            )
        if flags:
            flags_by_q[representative] = set(flags)
    if set(flags_by_q) != {1}:
        raise RuntimeError("the realized cubic tensor orbit changed")

    fixed_flags = flags_by_q[1]
    stabilizer = CONTEXT.q_stabilizer(1, (2, 3, 4, 5))
    if len(stabilizer) != 2_688:
        raise RuntimeError("the realized cubic stabilizer changed")
    covered = set()
    for row in source["homogeneous_orbits"]:
        signature = deserialize_signature(row["signature"])
        orbit = {
            CONTEXT.transform_signature(signature, actions)
            for _gu, _gv, actions in stabilizer
        }
        if not orbit <= fixed_flags:
            raise RuntimeError("stored orbit leaves the valid fixed-q slice")
        if len(orbit) != row["fixed_q_orbit_size"]:
            raise RuntimeError("stored fixed-q orbit size changed")
        if 45 * len(orbit) != row["full_group_orbit_size"]:
            raise RuntimeError("stored full-group orbit size changed")
        if covered & orbit:
            raise RuntimeError("stored homogeneous orbits overlap")
        covered.update(orbit)
    if covered != fixed_flags:
        raise RuntimeError("stored homogeneous orbits do not cover the slice")


def classify_orbit(row):
    signature = deserialize_signature(row["signature"])
    full_signature = (CANONICAL_H1, *signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    stored_minimal = tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["minimal_relation_bases"]
    )
    if minimal != stored_minimal:
        raise RuntimeError("minimal relation reconstruction changed")
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    if [asdict(slot) for slot in slots] != row["tail_slots"]:
        raise RuntimeError("tail-slot reconstruction changed")
    equations = obstruction_equations(full_signature, minimal, slots)
    if list(equations) != row["obstruction_equations"]:
        raise RuntimeError("admissibility equations changed")
    admissible_basis = gf2_nullspace(equations, len(slots))
    if len(admissible_basis) != row["admissible_tail_dimension"]:
        raise RuntimeError("admissible tail dimension changed")
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    if list(gauge_basis) != row["arrow_gauge_basis"]:
        raise RuntimeError("arrow gauge reconstruction changed")
    if any(
        dot(equation, gauge)
        for equation in equations
        for gauge in gauge_basis
    ):
        raise RuntimeError("arrow gauge does not preserve admissibility")
    quotient_basis = gf2_complement_basis(
        admissible_basis,
        gauge_basis,
    )
    if list(quotient_basis) != row["admissible_mod_gauge_basis"]:
        raise RuntimeError("admissible quotient basis changed")

    automaton = PositiveWeightAutomaton(full_signature, minimal, slots)
    gauge_vectors = tuple(
        gf2_apply_linear_map(gauge_basis, coordinates)
        for coordinates in range(1 << len(gauge_basis))
    )
    category = Counter()
    category_raw = Counter()
    category_weighted = Counter()
    residuals = []
    for quotient_coordinates in range(1 << len(quotient_basis)):
        representative = gf2_apply_linear_map(
            quotient_basis,
            quotient_coordinates,
        )
        has_weight = False
        side_mask = 0
        for gauge in gauge_vectors:
            tail_bits = representative ^ gauge
            has_weight |= automaton.weight(tail_bits) is not None
            tests = gf2_quadratic_top_test_dimensions(
                minimal,
                slots,
                tail_bits,
                ARROWS,
            )
            side_mask |= sum(
                (dimension != 0) << index
                for index, dimension in enumerate(tests)
            )
        if quotient_coordinates == 0:
            label = "path_length_graded"
        elif has_weight:
            label = "positive_weight_beyond_path_length"
        elif side_mask:
            label = "quadratic_top_socle"
        else:
            label = "residual_after_top_and_positive_weight"
            residuals.append(
                {
                    "homogeneous_orbit_index": row[
                        "homogeneous_orbit_index"
                    ],
                    "gauge_coset_index": quotient_coordinates,
                    "canonical_tail_bits": representative,
                    "full_raw_flag_tail_weight": (
                        len(gauge_vectors) * row["full_group_orbit_size"]
                    ),
                }
            )
        category[label] += 1
        category_raw[label] += len(gauge_vectors)
        category_weighted[label] += (
            len(gauge_vectors) * row["full_group_orbit_size"]
        )
    actual = {
        "admissible_gauge_coset_count": sum(category.values()),
        "admissible_raw_tail_count": sum(category_raw.values()),
        "category_gauge_coset_counts": dict(category),
        "category_raw_admissible_tail_counts": dict(category_raw),
        "category_full_raw_flag_tail_counts": dict(category_weighted),
    }
    if actual != row["expected_screen_counts"]:
        raise RuntimeError(
            f"orbit {row['homogeneous_orbit_index']} screen counts changed"
        )
    if residuals != row["residual_gauge_cosets"]:
        raise RuntimeError("residual gauge-coset list changed")
    return actual, residuals


def run(certificate_path: Path):
    started = time.monotonic()
    source = json.loads(certificate_path.read_text(encoding="utf-8"))
    expected_scope_phrase = (
        "complete homogeneous-orbit and filtered-tail cover for P2 over "
        "GF(2); the 2,816 admissible gauge cosets retain homogeneous-"
        "stabilizer duplicates and are not an isomorphism-class count"
    )
    if source["scope"] != expected_scope_phrase:
        raise RuntimeError("coverage wording guard changed")
    if source["field"] != "GF(2)" or source["profile_index"] != 2:
        raise RuntimeError("certificate field/profile scope changed")
    verify_homogeneous_cover(source)
    q_data = source["q_tensor_orbits"]
    q_slices = q_data["q_slices"]
    if (
        q_data["orbit_count"] != 21
        or len(q_slices) != 21
        or sum(row["q_orbit_size"] for row in q_slices) != 65_535
        or any(GROUP_ORDER % row["q_orbit_size"] for row in q_slices)
    ):
        raise RuntimeError("cubic tensor orbit coverage failed")
    realized = [row for row in q_slices if row["fixed_q_flag_count"]]
    if len(realized) != 1 or realized[0] != {
        "contraction_rank": 1,
        "fixed_q_flag_count": 2667,
        "q_orbit_index": 1,
        "q_orbit_size": 45,
        "q_representative": 1,
        "q_stabilizer_order_by_orbit_stabilizer": 2688,
        "weighted_raw_flag_count": 120015,
    }:
        raise RuntimeError("realized cubic slice changed")

    orbit_rows = source["homogeneous_orbits"]
    if (
        len(orbit_rows) != 22
        or sum(row["fixed_q_orbit_size"] for row in orbit_rows) != 2667
        or sum(row["full_group_orbit_size"] for row in orbit_rows) != 120_015
        or any(
            row["full_group_orbit_size"]
            * row["homogeneous_stabilizer_order"]
            != GROUP_ORDER
            for row in orbit_rows
        )
    ):
        raise RuntimeError("homogeneous orbit coverage failed")

    aggregate_category = Counter()
    aggregate_raw = Counter()
    aggregate_weighted = Counter()
    residuals = []
    for row in orbit_rows:
        actual, local_residuals = classify_orbit(row)
        aggregate_category.update(actual["category_gauge_coset_counts"])
        aggregate_raw.update(
            actual["category_raw_admissible_tail_counts"]
        )
        aggregate_weighted.update(
            actual["category_full_raw_flag_tail_counts"]
        )
        residuals.extend(local_residuals)
    cover = source["admissible_tail_cover"]
    actual_cover = {
        "admissible_gauge_coset_count": sum(aggregate_category.values()),
        "admissible_raw_tail_count_on_representatives": sum(
            aggregate_raw.values()
        ),
        "full_raw_flag_weighted_admissible_tail_count": sum(
            aggregate_weighted.values()
        ),
        "category_gauge_coset_counts": dict(aggregate_category),
        "category_raw_admissible_tail_counts": dict(aggregate_raw),
        "category_full_raw_flag_tail_counts": dict(aggregate_weighted),
    }
    for key, value in actual_cover.items():
        if cover[key] != value:
            raise RuntimeError(f"aggregate cover field changed: {key}")
    if residuals != source["residual_gauge_cosets"]:
        raise RuntimeError("aggregate residual list changed")
    return {
        "artifact": (
            "rank-two-dimension19-direct-4x2-p2-enumeration-"
            "verification-gf2"
        ),
        "status": "compact_tail_cover_replayed",
        "field": "GF(2)",
        "cubic_tensor_orbit_count": len(q_slices),
        "fixed_q_flag_count": source["homogeneous_cover"][
            "fixed_q_flag_count"
        ],
        "homogeneous_orbit_count": len(orbit_rows),
        "admissible_gauge_coset_count": actual_cover[
            "admissible_gauge_coset_count"
        ],
        "coverage_note": (
            "complete gauge-coset cover with homogeneous-stabilizer "
            "duplicates; not an isomorphism-class count"
        ),
        "category_gauge_coset_counts": dict(aggregate_category),
        "residual_count": len(residuals),
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate",
        type=Path,
        default=DEFAULT_CERTIFICATE,
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.certificate)
    encoded = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(encoded + "\n", encoding="utf-8")
        print(
            json.dumps(
                {
                    "output": str(args.output),
                    "status": result["status"],
                    "admissible_gauge_coset_count": result[
                        "admissible_gauge_coset_count"
                    ],
                    "category_gauge_coset_counts": result[
                        "category_gauge_coset_counts"
                    ],
                    "residual_count": result["residual_count"],
                    "elapsed_seconds": result["elapsed_seconds"],
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(encoded)


if __name__ == "__main__":
    main()

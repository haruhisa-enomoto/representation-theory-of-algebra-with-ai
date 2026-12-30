#!/usr/bin/env python3
"""Verify the exact ``GF(2)`` closure of direct-(3,2) P1/aligned-P2.

The computation normalizes the outer flag, enumerates every homogeneous
orbit and every cubic-arrow tail-gauge coset, constructs the exact two-sided
ideal through degree five with ``J^6=0``, and applies the four same-simple
quadratic top-socle tests.  A small QPA sample independently checks the
filtered-ideal dimension calculation.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_filtered_tail_targets,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces,
    gf2_tensor,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
)


ARROWS = (3, 2)
FORWARD_NAMES = ("a", "b", "c")
BACKWARD_NAMES = ("d", "e")
U = gf2_standard_basis(3)
V = gf2_standard_basis(2)
B = 1
U0 = 1
L = gf2_canonical_basis((1, 2))
EXPECTED = {
    "P1": {
        "normalized_homogeneous_flags": 31,
        "raw_labeled_homogeneous_flags": 1953,
        "homogeneous_orbits": 9,
        "projected_cosets_on_orbit_representatives": 9984,
        "dimension_distribution_on_orbit_representatives": {
            "17": 8912,
            "18": 936,
            "19": 136,
        },
        "dimension19_cosets_on_orbit_representatives": 136,
        "normalized_dimension19_flag_tail_multiplicity": 208,
        "raw_labeled_dimension19_flag_tail_multiplicity": 13104,
        "dimension19_residual_count": 0,
    },
    "P2": {
        "normalized_homogeneous_flags": 27,
        "raw_labeled_homogeneous_flags": 1701,
        "homogeneous_orbits": 10,
        "projected_cosets_on_orbit_representatives": 6144,
        "dimension_distribution_on_orbit_representatives": {
            "18": 5952,
            "19": 192,
        },
        "dimension19_cosets_on_orbit_representatives": 192,
        "normalized_dimension19_flag_tail_multiplicity": 480,
        "raw_labeled_dimension19_flag_tail_multiplicity": 30240,
        "dimension19_residual_count": 0,
    },
}


def tensor_many(*factors: tuple[int, int]) -> int:
    answer, _ = factors[0]
    for value, dimension in factors[1:]:
        answer = gf2_tensor(answer, value, dimension)
    return answer


def nonzero_span(basis):
    return tuple(sorted(gf2_span(basis) - {0}))


def planes_containing(vector: int, ambient_dimension: int):
    return tuple(
        plane
        for plane in gf2_subspaces(ambient_dimension, 2)
        if vector in gf2_span(plane)
    )


def p1_signature(e_plane):
    ub = tensor_many((U0, 3), (B, 2))
    q = tensor_many((B, 2), (U0, 3), (B, 2))
    f = gf2_tensor_subspace((B,), L, 3)
    p = gf2_tensor_subspace((ub,), L, 3)
    w0 = (tensor_many((U0, 3), (B, 2), (U0, 3), (B, 2)),)
    w1 = gf2_tensor_subspace((q,), L, 3)
    z0 = gf2_tensor_subspace(w0, L, 3)
    return (
        (U, V),
        (e_plane, f),
        (p, (q,)),
        (w0, w1),
        (z0, ()),
        ((), ()),
    )


def p2_signature(record):
    e0, _s, n, p = record
    e = gf2_tensor_subspace(e0, (B,), 2)
    q = tensor_many((B, 2), (U0, 3), (B, 2))
    f = gf2_tensor_subspace((B,), L, 3)
    w0 = (tensor_many((U0, 3), (B, 2), (U0, 3), (B, 2)),)
    w1 = gf2_tensor_subspace((q,), L, 3)
    z0 = (tensor_many((U0, 3), (B, 2), (U0, 3), (B, 2), (n, 3)),)
    return (
        (U, V),
        (e, f),
        (p, (q,)),
        (w0, w1),
        (z0, ()),
        ((), ()),
    )


def p1_universe():
    ub = tensor_many((U0, 3), (B, 2))
    return tuple(planes_containing(ub, 6))


def p2_universe():
    rows = []
    ub = tensor_many((U0, 3), (B, 2))
    forced = gf2_tensor_subspace((ub,), L, 3)
    for e0 in planes_containing(U0, 3):
        outside = next(
            value
            for value in nonzero_span(e0)
            if value not in gf2_span((U0,))
        )
        for s in nonzero_span(L):
            p = gf2_canonical_basis(
                (
                    *forced,
                    tensor_many((outside, 3), (B, 2), (s, 3)),
                )
            )
            for n in nonzero_span(L):
                rows.append((e0, s, n, p))
    return tuple(rows)


@lru_cache(maxsize=None)
def tensor_columns(left, right):
    return gf2_tensor_endomorphism_columns(left, right)


def triple_columns(first, second, third):
    return tensor_columns(tensor_columns(first, second), third)


def outer_stabilizer():
    return tuple(
        (gu, gv)
        for gu in gf2_invertible_column_matrices(3)
        for gv in gf2_invertible_column_matrices(2)
        if gf2_apply_linear_map(gu, U0) == U0
        and gf2_image_basis(gu, L) == L
        and gf2_apply_linear_map(gv, B) == B
    )


def p1_transform(record, gu, gv):
    return gf2_image_basis(tensor_columns(gu, gv), record)


def p2_transform(record, gu, gv):
    e0, s, n, p = record
    return (
        gf2_image_basis(gu, e0),
        gf2_apply_linear_map(gu, s),
        gf2_apply_linear_map(gu, n),
        gf2_image_basis(triple_columns(gu, gv, gu), p),
    )


def homogeneous_orbits(profile, group):
    universe = p1_universe() if profile == "P1" else p2_universe()
    transform = p1_transform if profile == "P1" else p2_transform
    universe_set = set(universe)
    remaining = set(universe)
    rows = []
    while remaining:
        seed = min(remaining)
        orbit = {transform(seed, gu, gv) for gu, gv in group}
        if not orbit <= universe_set:
            raise RuntimeError("the outer action left its normalized slice")
        stabilizer_order = sum(
            transform(seed, gu, gv) == seed for gu, gv in group
        )
        if len(orbit) * stabilizer_order != len(group):
            raise RuntimeError("homogeneous orbit-stabilizer check failed")
        rows.append((seed, len(orbit), stabilizer_order))
        remaining.difference_update(orbit)
    if sum(orbit_size for _, orbit_size, _ in rows) != len(universe):
        raise RuntimeError("homogeneous orbits do not exhaust the slice")
    return universe, tuple(rows)


def serializable(value):
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    return value


def classify_homogeneous_row(profile, index, record):
    started = time.monotonic()
    representative, orbit_size, stabilizer_order = record
    signature = (
        p1_signature(representative)
        if profile == "P1"
        else p2_signature(representative)
    )
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_bipartite_tail_slots(signature, minimal, ARROWS)
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        slots,
    )
    translations = tuple(sorted(gf2_span(gauge_basis)))
    complement = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge_basis,
    )
    cosets = tuple(sorted(gf2_span(complement)))
    if len(cosets) * len(translations) != 1 << len(slots):
        raise RuntimeError("the arrow gauge does not partition the tail box")
    quadratic_mask = sum(
        1 << slot_index
        for slot_index, slot in enumerate(slots)
        if slot.degree == 2
    )

    @lru_cache(maxsize=None)
    def top_dimensions(quadratic_tail):
        return gf2_quadratic_top_test_dimensions(
            minimal,
            slots,
            quadratic_tail,
            ARROWS,
        )

    dimensions = Counter()
    valid_count = 0
    residuals = []
    top_examples = []
    for tail in cosets:
        ideal = gf2_filtered_ideal_basis(
            minimal,
            slots,
            tail,
            ARROWS,
            max_degree=5,
        )
        dimension = gf2_filtered_quotient_dimension(
            ideal,
            ARROWS,
            max_degree=5,
        )
        dimensions[dimension] += 1
        if dimension != 19:
            continue
        valid_count += 1
        witness = next(
            (
                tail ^ translation
                for translation in translations
                if any(
                    top_dimensions(
                        (tail ^ translation) & quadratic_mask
                    )
                )
            ),
            None,
        )
        if witness is None:
            residuals.append(tail)
        elif not top_examples:
            top_examples.append(
                {
                    "coset_representative": tail,
                    "gauge_witness": witness,
                    "test_dimensions": list(
                        top_dimensions(witness & quadratic_mask)
                    ),
                }
            )
    return {
        "homogeneous_orbit_index": index,
        "homogeneous_representative": serializable(representative),
        "homogeneous_orbit_size": orbit_size,
        "homogeneous_stabilizer_order": stabilizer_order,
        "tail_dimension": len(slots),
        "gauge_rank": len(gauge_basis),
        "projected_gauge_cosets": len(cosets),
        "quotient_dimension_distribution": {
            str(dimension): count
            for dimension, count in sorted(dimensions.items())
        },
        "dimension19_gauge_cosets": valid_count,
        "dimension19_residual_count": len(residuals),
        "dimension19_residual_examples": residuals[:10],
        "exact_top_example": top_examples[0] if top_examples else None,
        "seconds": time.monotonic() - started,
    }


def verify_profile(profile, group):
    started = time.monotonic()
    universe, homogeneous = homogeneous_orbits(profile, group)
    rows = [
        classify_homogeneous_row(profile, index, record)
        for index, record in enumerate(homogeneous, start=1)
    ]
    dimensions = Counter()
    for row in rows:
        dimensions.update(
            {
                int(dimension): count
                for dimension, count in row[
                    "quotient_dimension_distribution"
                ].items()
            }
        )
    normalized_valid = sum(
        row["homogeneous_orbit_size"] * row["dimension19_gauge_cosets"]
        for row in rows
    )
    summary = {
        "normalized_homogeneous_flags": len(universe),
        "raw_labeled_homogeneous_flags": 63 * len(universe),
        "homogeneous_orbits": len(homogeneous),
        "projected_cosets_on_orbit_representatives": sum(
            row["projected_gauge_cosets"] for row in rows
        ),
        "dimension_distribution_on_orbit_representatives": {
            str(dimension): count
            for dimension, count in sorted(dimensions.items())
        },
        "dimension19_cosets_on_orbit_representatives": sum(
            row["dimension19_gauge_cosets"] for row in rows
        ),
        "normalized_dimension19_flag_tail_multiplicity": normalized_valid,
        "raw_labeled_dimension19_flag_tail_multiplicity": (
            63 * normalized_valid
        ),
        "dimension19_residual_count": sum(
            row["dimension19_residual_count"] for row in rows
        ),
    }
    if summary != EXPECTED[profile]:
        raise RuntimeError(
            f"{profile} exact summary changed: "
            f"{summary!r} != {EXPECTED[profile]!r}"
        )
    return {
        **summary,
        "rows": rows,
        "seconds": time.monotonic() - started,
    }


def word_names(start, word):
    names = []
    vertex = start
    for index in word:
        names.append(
            FORWARD_NAMES[index] if vertex == 0 else BACKWARD_NAMES[index]
        )
        vertex = 1 - vertex
    return names


def path_element(generators, names):
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def path_vector(generators, start, degree, bits):
    terms = [
        path_element(generators, word_names(start, word))
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    ]
    if not terms:
        raise ValueError("a zero path vector cannot generate a relation")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def qpa_quotient(minimal, slots, tail):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [("v0", "v1", name) for name in FORWARD_NAMES]
            + [("v1", "v0", name) for name in BACKWARD_NAMES],
        ),
    )
    generators = {
        name: parent.generator(name)
        for name in (*FORWARD_NAMES, *BACKWARD_NAMES)
    }
    targets = gf2_filtered_tail_targets(slots, tail)
    relations = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                relation = path_vector(
                    generators,
                    start,
                    degree,
                    leading,
                )
                target = targets.get((degree, start, relation_index), 0)
                if target:
                    relation = relation + path_vector(
                        generators,
                        start,
                        degree + 2,
                        target,
                    )
                relations.append(relation)
    return parent.quotient(relations), len(relations)


def qpa_crosscheck():
    started = time.monotonic()
    samples = {
        "P1": (
            (p1_universe()[0], "valid_zero_tail", 0, 19),
            (p1_universe()[0], "valid_nonzero_tail", 16, 19),
            (p1_universe()[0], "collapsed_projected_tail", 2101, 17),
        ),
        "P2": (
            (p2_universe()[0], "valid_zero_tail", 0, 19),
            (p2_universe()[0], "valid_nonzero_tail", 16, 19),
            (p2_universe()[0], "collapsed_projected_tail", 2069, 18),
        ),
    }
    rows = []
    for profile, profile_samples in samples.items():
        for representative, label, tail, expected_dimension in profile_samples:
            signature = (
                p1_signature(representative)
                if profile == "P1"
                else p2_signature(representative)
            )
            minimal = gf2_minimal_bipartite_relation_layers(
                signature,
                ARROWS,
            )
            slots = gf2_bipartite_tail_slots(signature, minimal, ARROWS)
            ideal = gf2_filtered_ideal_basis(
                minimal,
                slots,
                tail,
                ARROWS,
                max_degree=5,
            )
            host_dimension = gf2_filtered_quotient_dimension(
                ideal,
                ARROWS,
                max_degree=5,
            )
            quotient, relation_count = qpa_quotient(minimal, slots, tail)
            qpa_dimension = int(quotient.dimension())
            if (
                host_dimension != expected_dimension
                or qpa_dimension != expected_dimension
            ):
                raise RuntimeError("QPA and filtered-ideal dimensions disagree")
            rows.append(
                {
                    "profile": profile,
                    "sample": label,
                    "tail": tail,
                    "expected_dimension": expected_dimension,
                    "host_dimension": host_dimension,
                    "qpa_dimension": qpa_dimension,
                    "relation_count": relation_count,
                    "is_admissible": quotient.is_admissible,
                    "loewy_length": quotient.loewy_length,
                    "cartan_qpa_rows": (
                        qpa.QuiverAlgebra.from_quotient_algebra(
                            quotient
                        ).cartan_matrix()
                        if quotient.is_admissible
                        else None
                    ),
                }
            )
    try:
        distribution = "qpa-rust"
        version = importlib.metadata.version(distribution)
    except importlib.metadata.PackageNotFoundError:
        distribution = "qpa"
        version = importlib.metadata.version(distribution)
    return {
        "engine": {
            "python_import": "qpa",
            "distribution": distribution,
            "version": version,
            "field": "GF(2)",
            "module_side": "right",
            "path_product_convention": "left to right",
        },
        "all_dimensions_agree": True,
        "rows": rows,
        "seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    gl3 = gf2_invertible_column_matrices(3)
    gl2 = gf2_invertible_column_matrices(2)
    group = outer_stabilizer()
    if (len(gl3), len(gl2), len(group)) != (168, 6, 16):
        raise RuntimeError("unexpected finite linear-group order")
    if len(gl3) * len(gl2) // len(group) != 63:
        raise RuntimeError("the outer normalization factor changed")
    profiles = {
        profile: verify_profile(profile, group)
        for profile in ("P1", "P2")
    }
    answer = {
        "schema": (
            "cartan-determinant-dim19-direct32-p1-p2-aligned-"
            "gf2-closure-v1"
        ),
        "verdict": "pass",
        "scope": (
            "GF(2), direct-(3,2), P1 and aligned P2 (a=u), every "
            "normalized homogeneous flag and every cubic-arrow tail-gauge "
            "coset; exact two-sided filtered ideals through degree five "
            "with J^6=0"
        ),
        "conventions": {
            "cartan_repository_rows": [[4, 3], [7, 5]],
            "arrow_counts": [3, 2],
            "path_product": "left to right",
            "quotient_dual_flag_coordinates": True,
        },
        "outer_normalization": {
            "GL3_order": len(gl3),
            "GL2_order": len(gl2),
            "fixed_slice_stabilizer_order": len(group),
            "raw_to_normalized_orbit_factor": 63,
        },
        "profiles": profiles,
        "zero_dimension19_residuals": all(
            row["dimension19_residual_count"] == 0
            for row in profiles.values()
        ),
        "qpa_crosscheck": qpa_crosscheck(),
        "seconds": time.monotonic() - started,
    }
    text = json.dumps(answer, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()

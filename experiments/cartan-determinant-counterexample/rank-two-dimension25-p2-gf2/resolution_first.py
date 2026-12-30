#!/usr/bin/env python3
"""Run the complete resolution-first P2 pilot and QPA comparison."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
SCRATCH = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(SCRATCH))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.d24_multitail import MultiTailSlot  # noqa: E402
from lib.cartan_rank_two.d25_filtered_cover import (  # noqa: E402
    P2_PROFILE,
    _activate_profile,
    deserialize_signature,
    filtered_relation_components,
)
from lib.cartan_search.finite_pd import (  # noqa: E402
    BettiUpperBound,
    couple_ext_transpose_filtration_systems,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
    with_betti_upper_bounds,
)
from _resolution_profile import build_system  # noqa: E402
from _resolution_templates import enumerate_tables  # noqa: E402


CLOSURE = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-p2-gf2-closure.json"
)
COST = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-p2-gf2-cover-cost.json"
)
TERMINAL_DEGREES = {
    ("left", 0): 5,
    ("left", 1): 4,
    ("right", 0): 5,
    ("right", 1): 4,
}


def freeze(value):
    if isinstance(value, (list, tuple)):
        return tuple(freeze(item) for item in value)
    return value


def thaw(value):
    if isinstance(value, tuple):
        return [thaw(item) for item in value]
    return value


def distribution_rows(counter, key):
    return [
        {key: thaw(value), "count": count}
        for value, count in sorted(counter.items())
    ]


def betti_prefix(quotient, bound):
    """Return projective multiplicities from tops of QPA resolution terms."""

    answer = []
    for simple in quotient.simple_modules():
        resolution = simple.projective_resolution()
        answer.append(
            tuple(
                tuple(
                    map(
                        int,
                        resolution.object(degree).top().dimension_vector,
                    )
                )
                for degree in range(bound + 1)
            )
        )
    return tuple(answer)


def source_data():
    _activate_profile(P2_PROFILE)
    cost = json.loads(COST.read_text())
    profile = next(
        row for row in cost["profiles"] if row["label"] == P2_PROFILE.label
    )
    orbit = profile["orbits"][0]
    signature = (*deserialize_signature(orbit["signature"]), ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(
        signature,
        P2_PROFILE.arrows,
    )
    slots = tuple(
        MultiTailSlot(**row)
        for row in orbit["full_multi_jump"]["tail_slots"]
    )
    closure = json.loads(CLOSURE.read_text())
    tails = tuple(
        map(int, closure["staged_validity"]["terminal_flat_tails"])
    )
    if (
        len(tails) != 256
        or len(set(tails)) != 256
        or set(tails) != set(map(int, closure["exact_target_raw_tails"]))
    ):
        raise RuntimeError("the exact terminal-flat P2 tail set changed")
    return minimal, slots, tails


def uniform_relation_corner(relation):
    corners = {
        (int(start), (int(start) + int(degree)) % 2)
        for start, degree, _bits in relation
    }
    if len(corners) != 1:
        raise RuntimeError("a filtered relation is not vertex-uniform")
    return next(iter(corners))


def validate_templates(payload):
    if (
        payload["schema"]
        != "p2-resolution-first-projected-betti-tables-v1"
        or payload["complete"] is not True
        or payload["scope"]["betti_two_mode"] != "relation_capacity_only"
    ):
        raise RuntimeError("incomplete or incompatible template enumeration")
    tables = {
        freeze(tuple(row[str(degree)] for degree in range(2, 6)))
        for row in payload["tables"]
    }
    if len(tables) != int(payload["projected_table_count"]):
        raise RuntimeError("template output contains duplicate projections")
    return tables


def early_bound_solver():
    """Add the actual start-1/end-0 generator bound to the Claim-171 system."""

    systems = {
        key: build_system(
            key[0],
            key[1],
            degree,
            fix_betti_two=False,
            claim171_overlap=True,
        )
        for key, degree in TERMINAL_DEGREES.items()
    }
    if any(system is None for system in systems.values()):
        raise RuntimeError("the Claim-171 P2 system stopped building")
    concrete = {
        key: system for key, system in systems.items() if system is not None
    }
    concrete["left", 1] = with_betti_upper_bounds(
        concrete["left", 1],
        (
            BettiUpperBound(
                name="actual_p2_start1_end0_generator_upper",
                degree=2,
                vertex=0,
                upper=1,
            ),
        ),
    )
    coupled = couple_ext_transpose_filtration_systems(concrete)
    glpk = solve_filtration_system_glpk(coupled)
    cbc = solve_filtration_system_cbc(coupled)
    if glpk.status != "infeasible" or cbc.status != "infeasible":
        raise RuntimeError("the sharp P2 degree-two bound did not close Route 1")
    return {
        "added_bound": "beta_2(profile-left/QPA-right S1,P0) <= 1",
        "variable_count": len(coupled.variables),
        "constraint_count": len(coupled.constraints),
        "glpk": {"status": glpk.status, "seconds": glpk.seconds},
        "cbc": {"status": cbc.status, "seconds": cbc.seconds},
    }


def positive_control():
    """Check a two-vertex finite-global-dimension convention control."""

    field = qpa.Field.prime(2)
    quiver = qpa.Quiver.indexed(
        2,
        [(1, 2, "a"), (2, 1, "b")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    algebra = parent.quotient(
        [parent.generator("a") * parent.generator("b")]
    )
    cartan = [
        list(map(int, projective.dimension_vector))
        for projective in algebra.indecomposable_projectives()
    ]
    determinant = (
        cartan[0][0] * cartan[1][1]
        - cartan[0][1] * cartan[1][0]
    )
    right_pds = [
        simple.projective_dimension(3)
        for simple in algebra.simple_modules()
    ]
    opposite_pds = [
        simple.projective_dimension(3)
        for simple in algebra.opposite().simple_modules()
    ]
    if (
        int(algebra.dimension()) != 5
        or determinant != 1
        or max(map(int, right_pds)) != 2
        or max(map(int, opposite_pds)) != 2
    ):
        raise RuntimeError("the finite-global-dimension control changed")
    return {
        "field": "GF(2)",
        "quiver": "1 -a-> 2 -b-> 1",
        "relation": "a*b=0 under left-to-right path multiplication",
        "dimension": int(algebra.dimension()),
        "qpa_row_projective_cartan": cartan,
        "cartan_determinant": determinant,
        "right_simple_projective_dimensions": list(map(int, right_pds)),
        "left_via_opposite_simple_projective_dimensions": list(
            map(int, opposite_pds)
        ),
        "global_dimension": 2,
    }


def run(
    *,
    prefix_bound: int,
):
    if prefix_bound < 2:
        raise ValueError("the comparison needs the degree-two Betti term")
    claim_payload = enumerate_tables(
        fix_betti_two=False,
        claim171_overlap=True,
        maximum=None,
    )
    claim_tables = validate_templates(claim_payload)
    if claim_payload["scope"]["overlap_capacity_mode"] != "claim171":
        raise RuntimeError("the Claim-171 template model changed")

    minimal, slots, tails = source_data()
    right_prefixes = collections.Counter()
    opposite_prefixes = collections.Counter()
    joint_prefixes = collections.Counter()
    right_b2 = collections.Counter()
    opposite_b2 = collections.Counter()
    relation_corners = collections.Counter()
    census_started = time.perf_counter()
    for tail in tails:
        relations = filtered_relation_components(minimal, slots, tail)
        corner_counts = collections.Counter(
            uniform_relation_corner(relation) for relation in relations
        )
        relation_corners[tuple(sorted(corner_counts.items()))] += 1
        quotient = gf2_bipartite_qpa_quotient(
            relations,
            P2_PROFILE.arrows,
            names_by_start=P2_PROFILE.arrow_names,
        )
        right = betti_prefix(quotient, prefix_bound)
        opposite = betti_prefix(quotient.opposite(), prefix_bound)
        right_matrix = tuple(right[simple][2] for simple in range(2))
        opposite_matrix = tuple(
            opposite[simple][2] for simple in range(2)
        )
        right_prefixes[right] += 1
        opposite_prefixes[opposite] += 1
        joint_prefixes[right, opposite] += 1
        right_b2[right_matrix] += 1
        opposite_b2[opposite_matrix] += 1
    census_seconds = time.perf_counter() - census_started

    template_b2 = collections.Counter(
        table[0] for table in claim_tables
    )
    actual_right_set = set(right_b2)
    actual_opposite_set = set(opposite_b2)
    template_b2_set = set(template_b2)
    if (
        len(tails) != 256
        or sum(right_b2.values()) != 256
        or sum(opposite_b2.values()) != 256
        or actual_right_set & template_b2_set
        or actual_opposite_set & template_b2_set
    ):
        raise RuntimeError("the complete Route-1 comparison changed")
    minimum_template_s1_p0 = min(matrix[1][0] for matrix in template_b2)
    maximum_actual_s1_p0 = max(matrix[1][0] for matrix in actual_right_set)
    if minimum_template_s1_p0 != 2 or maximum_actual_s1_p0 != 1:
        raise RuntimeError("the expected sharp degree-two gap changed")
    corner_signatures = [
        {
            "corner_counts": [
                {"start": start, "end": end, "count": count}
                for (start, end), count in signature
            ],
            "tail_count": count,
        }
        for signature, count in sorted(relation_corners.items())
    ]
    if (
        len(corner_signatures) != 1
        or next(
            row["count"]
            for row in corner_signatures[0]["corner_counts"]
            if row["start"] == 1 and row["end"] == 0
        )
        != 1
    ):
        raise RuntimeError("the universal one-generator corner changed")

    return {
        "schema": "p2-resolution-first-complete-comparison-v1",
        "scope": {
            "profile": P2_PROFILE.label,
            "field": "GF(2)",
            "terminal_degrees": {
                f"{side}_simple_{simple}": degree
                for (side, simple), degree in TERMINAL_DEGREES.items()
            },
            "actual_qpa_prefix_degrees": list(range(prefix_bound + 1)),
            "actual_tail_set": (
                "all 256 exact terminal-flat tails from the complete "
                "131,072-tail P2 cover"
            ),
        },
        "template_models": {
            "claim171_enriched": {
                "variable_count": claim_payload["coupled_variable_count"],
                "constraint_count": claim_payload[
                    "coupled_constraint_count"
                ],
                "projected_table_count": len(claim_tables),
                "complete": claim_payload["complete"],
                "seconds": claim_payload["seconds"],
                "projection_solver": claim_payload["projection_solver"],
                "projection_coordinate_order": claim_payload["projection"],
                "tables": claim_payload["tables"],
            },
        },
        "template_betti_2_distribution": distribution_rows(
            template_b2,
            "betti_2_matrix_rows_by_simple",
        ),
        "actual_qpa": {
            "tail_count": len(tails),
            "seconds": census_seconds,
            "right_prefix_distribution": distribution_rows(
                right_prefixes,
                "betti_prefix_by_simple",
            ),
            "opposite_prefix_distribution": distribution_rows(
                opposite_prefixes,
                "betti_prefix_by_simple",
            ),
            "joint_prefix_distribution": [
                {
                    "right_betti_prefix_by_simple": thaw(right),
                    "opposite_betti_prefix_by_simple": thaw(opposite),
                    "count": count,
                }
                for (right, opposite), count in sorted(
                    joint_prefixes.items()
                )
            ],
            "right_betti_2_distribution": distribution_rows(
                right_b2,
                "betti_2_matrix_rows_by_simple",
            ),
            "opposite_betti_2_distribution": distribution_rows(
                opposite_b2,
                "betti_2_matrix_rows_by_simple",
            ),
            "supplied_relation_corner_signatures": corner_signatures,
        },
        "comparison": {
            "template_betti_2_type_count": len(template_b2_set),
            "actual_right_betti_2_type_count": len(actual_right_set),
            "actual_opposite_betti_2_type_count": len(actual_opposite_set),
            "right_template_betti_2_intersection_count": len(
                actual_right_set & template_b2_set
            ),
            "opposite_template_betti_2_intersection_count": len(
                actual_opposite_set & template_b2_set
            ),
            "minimum_template_beta_2_S1_P0": minimum_template_s1_p0,
            "maximum_actual_right_beta_2_S1_P0": maximum_actual_s1_p0,
            "generator_bound_reason": (
                "for an admissible bound quiver algebra, beta_2(S_i,P_j) "
                "is dim e_i I/(JI+IJ)e_j. Every P2 tail is generated in "
                "the start-1/end-0 corner by the single filtered cubic "
                "relation (possibly with its quintic tail), hence this "
                "dimension is at most one"
            ),
            "result": (
                "disjoint already in degree two: no actual terminal-flat "
                "P2 quotient can realize a finite-pd coupled template with "
                "terminal tuple (5,4;5,4)"
            ),
        },
        "sharp_bound_solver": early_bound_solver(),
        "positive_control": positive_control(),
        "completeness_boundary": {
            "templates": (
                "all nonnegative integral solutions of the Claim-171 "
                "necessary coupled filtration system, projected only to "
                "the 16 Betti coordinates in degrees 2 through 5"
            ),
            "actual_qpa": (
                f"minimal right and opposite QPA Betti terms through degree "
                f"{prefix_bound}, for all 256 exact terminal-flat tails"
            ),
            "algebra_scope": (
                "only the fixed D25-S12-(2,2)-P2 normal-form cover over "
                "GF(2); no claim for other profiles or fields"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_package": version("qpa-rust"),
            "qpa_api": "Python binding import qpa",
            "integer_projection_solver": f"z3-solver {version('z3-solver')}",
            "preflight": "uv run python tools/research_preflight.py --profile qpa",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix-bound", type=int, default=2)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    payload = run(
        prefix_bound=args.prefix_bound,
    )
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        json.dumps(
            {
                "template_count": payload["template_models"][
                    "claim171_enriched"
                ]["projected_table_count"],
                "actual_tail_count": payload["actual_qpa"]["tail_count"],
                "actual_seconds": payload["actual_qpa"]["seconds"],
                "betti_2_intersection": payload["comparison"][
                    "right_template_betti_2_intersection_count"
                ],
                "glpk": payload["sharp_bound_solver"]["glpk"],
                "cbc": payload["sharp_bound_solver"]["cbc"],
                "output": str(args.output),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

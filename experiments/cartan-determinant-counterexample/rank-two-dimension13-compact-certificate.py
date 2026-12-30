#!/usr/bin/env python3
"""Build the compact arbitrary-field dimension-13 closure certificate."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import itertools
import json
import platform
from collections import Counter
from pathlib import Path

import sympy
from sympy import Matrix


CANONICAL_PROGRAM = (
    "experiments/cartan-determinant-counterexample/"
    "rank-two-dimension13-compact-certificate.py"
)
CANONICAL_DISCOVERY = (
    "experiments/cartan-determinant-counterexample/"
    "rank-two-dimension13-arbitrary-field-closure.py"
)
CANONICAL_FULL_INTERMEDIATE = (
    ".research-scratch/cartan-determinant-counterexample/"
    "rank-two-dimension13-full.json"
)
CANONICAL_CERTIFICATE = (
    "data/cartan-determinant-counterexample/"
    "rank-two-dimension13-arbitrary-field-closure.json"
)
CANONICAL_VERIFIER = (
    "experiments/cartan-determinant-counterexample/"
    "verify-rank-two-dimension13-arbitrary-field-closure.py"
)


def m4_quadratic_tip_distribution(frontier):
    distribution = Counter()
    cells = [cell for cell in frontier["cells"] if cell["quiver"] == [4, 1]]
    for cell in cells:
        count = sum(
            len(tip.split("*")) == 2 and tip.startswith("b0*")
            for tip in cell["minimal_tips"]
        )
        assert count >= 2
        distribution[count] += 1
    assert len(cells) == 172
    assert distribution == Counter({2: 156, 3: 16})
    return distribution


def path_length(path):
    return len(path.split("*"))


def self_vertex(path):
    assert path_length(path) % 2 == 0
    return 0 if path.startswith("a") else 1


def degree_two_self_relation_matrix(cell, mask, vertex):
    coordinates = cell["coordinates"]
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    arrow_count = cell["quiver"][0]
    quadratic_words = tuple(
        f"a{index}*b0" if vertex == 0 else f"b0*a{index}"
        for index in range(arrow_count)
    )
    self_tips = tuple(
        tip
        for tip in cell["minimal_tips"]
        if path_length(tip) % 2 == 0 and self_vertex(tip) == vertex
    )
    matrix = Matrix(
        [
            [
                int(path_length(tip) == 2 and tip == word)
                - sum(
                    variables[index]
                    for index, coordinate in enumerate(coordinates)
                    if coordinate["tip"] == tip
                    and path_length(coordinate["tail"]) == 2
                    and coordinate["tail"] == word
                    and mask & (1 << index)
                )
                for tip in self_tips
            ]
            for word in quadratic_words
        ]
    )
    return variables, matrix


def unit_minor(matrix, variables, mask):
    substitutions = {
        variable: variable if mask & (1 << index) else 0
        for index, variable in enumerate(variables)
    }
    for rows in itertools.combinations(range(matrix.rows), 2):
        for columns in itertools.combinations(range(matrix.cols), 2):
            value = sympy.expand(matrix.extract(rows, columns).det().subs(substitutions))
            if value == 0:
                continue
            terms = sympy.Poly(value, *variables, domain=sympy.ZZ).terms()
            if len(terms) != 1 or abs(int(terms[0][1])) != 1:
                continue
            support = tuple(
                index
                for index, exponent in enumerate(terms[0][0])
                if exponent
            )
            if all(mask & (1 << index) for index in support):
                return str(value)
    return None


def reconstruct_m3_witnesses(frontier):
    cells = {
        cell["fixed_label_cell"]: cell
        for cell in frontier["cells"]
        if cell["quiver"] == [3, 1]
    }
    rows = []
    flags = Counter()
    for residual in frontier["residuals"]:
        if residual["quiver"] != [3, 1]:
            continue
        cell_index = residual["fixed_label_cell"]
        witnesses = []
        for vertex in (0, 1):
            variables, matrix = degree_two_self_relation_matrix(
                cells[cell_index], residual["mask"], vertex
            )
            witnesses.append(unit_minor(matrix, variables, residual["mask"]))
        assert any(witnesses)
        flags[tuple(value is not None for value in witnesses)] += 1
        rows.append(
            {
                "fixed_label_cell": cell_index,
                "mask": residual["mask"],
                "vertex_0_unit_minor": witnesses[0],
                "vertex_1_unit_minor": witnesses[1],
            }
        )
    assert len(rows) == 227
    assert flags == Counter(
        {(False, True): 35, (True, False): 35, (True, True): 157}
    )
    return rows, flags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", required=True, type=Path)
    parser.add_argument("--minor-witnesses", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    frontier_bytes = args.frontier.read_bytes()
    frontier = json.loads(frontier_bytes)
    frontier_hash = hashlib.sha256(frontier_bytes).hexdigest()
    assert frontier["universe"] == {
        "fixed_label_languages": 267,
        "arrow_permutation_language_orbits": 30,
        "normalized_opposite_seed_orbits": 21,
        "fixed_label_support_masks": 348544,
    }
    assert frontier["global_support_categories"] == {
        "positive_weight": 34623,
        "recursive_guard_only": 4268,
        "unit_monomial_overlap_impossible": 300712,
        "radical_sixth_unit_monomial_impossible": 6623,
        "residual": 2318,
    }
    witness_rows, witness_flags = reconstruct_m3_witnesses(frontier)
    witness_flag_counts = {
        "vertex0_false_vertex1_true": 35,
        "vertex0_true_vertex1_false": 35,
        "vertex0_true_vertex1_true": 157,
    }
    assert witness_flag_counts == {
        "vertex0_false_vertex1_true": witness_flags[(False, True)],
        "vertex0_true_vertex1_false": witness_flags[(True, False)],
        "vertex0_true_vertex1_true": witness_flags[(True, True)],
    }
    audit_hash = None
    if args.minor_witnesses is not None:
        witness_bytes = args.minor_witnesses.read_bytes()
        audit = json.loads(witness_bytes)
        assert audit["source_frontier_sha256"] == frontier_hash
        assert audit["witness_flag_counts"] == witness_flag_counts
        assert {
            (row["fixed_label_cell"], row["mask"])
            for row in audit["witnesses"]
        } == {
            (row["fixed_label_cell"], row["mask"]) for row in witness_rows
        }
        audit_hash = hashlib.sha256(witness_bytes).hexdigest()
    m4_distribution = m4_quadratic_tip_distribution(frontier)

    quiver_rows = []
    for row in frontier["quivers"]:
        quiver_rows.append(
            {
                key: row[key]
                for key in (
                    "arrows_0_to_1_and_1_to_0",
                    "higher_corner_capacities_source_major",
                    "higher_path_budget",
                    "factorial_cutoff",
                    "fixed_label_languages",
                    "arrow_permutation_language_orbits",
                    "normalized_opposite_seed_orbits",
                    "fixed_label_coordinate_distribution",
                    "maximum_normal_path_length_distribution",
                    "fixed_label_support_masks",
                    "support_categories",
                    "residual_supports",
                    "minimum_coordinate_distribution_on_opposite_seed_orbits",
                )
            }
        )

    result = {
        "schema": "rank-two-dimension13-arbitrary-field-closure-v1",
        "status": (
            "exact finite certificate and proved/agent syzygy-summand exclusion; "
            "no surviving candidate"
        ),
        "scope": frontier["scope"],
        "universe": frontier["universe"],
        "global_support_categories": frontier["global_support_categories"],
        "quivers": quiver_rows,
        "m3_residual_quadratic_minor_certificate": {
            "residual_supports": 227,
            "witness_flag_counts": witness_flag_counts,
            "witnesses": witness_rows,
            "interpretation": (
                "For each residual support, every nonnull vertex field records "
                "the unit-coefficient monomial returned by a 2x2 minor of the "
                "degree-two self-relation coefficient matrix at that vertex. "
                "The compact-only verifier reconstructs the matrices, searches "
                "the minors in a fixed order, and checks the recorded monomials. "
                "They are nonzero over every field at every point of the support "
                "torus, so two self-relation classes have independent degree-two "
                "images."
            ),
        },
        "m4_universal_quadratic_relation_certificate": {
            "fixed_label_languages": 172,
            "quadratic_self_tip_count_distribution_at_unique_outgoing_vertex": {
                str(key): value for key, value in sorted(m4_distribution.items())
            },
            "presentation_independent_argument": (
                "At vertex 1 there are four quadratic self paths b*a_i, while "
                "dim(e_1 J e_1)=C_11-1=2. Their images therefore have a kernel "
                "of dimension at least two. These homogeneous quadratic relations "
                "give independent classes in I/(rI+Ir), since I is contained in "
                "r^2 and rI+Ir is contained in r^3. The language audit corroborates "
                "this directly: every fixed-label language has two or three "
                "quadratic self tips at vertex 1."
            ),
        },
        "syzygy_summand_criterion": {
            "module_side": "right modules",
            "statement_and_proof": (
                "Normalize arrows a_i:0->1 and the unique arrow b:1->0, and let "
                "T be the right simple at vertex 1. Normal paths from source j "
                "give column j, so dim P_0=(3,5), dim P_1=(2,3), and the projective "
                "cover P_0->rad P_1 gives dim Omega^2(T)=(1,3). Two independent "
                "self-relation classes give a 2-space U in Omega^2(T)e_1 that "
                "injects into its top. Right multiplication by the only outgoing "
                "arrow b maps U to the 1-space Omega^2(T)e_0, so some nonzero z in "
                "U has zb=0 and hence zJ=0. Its top class is nonzero, so zA is T "
                "and splits via a projection from the semisimple top. Therefore "
                "T is a summand of Omega^2(T) and pd(T) is infinite. A witness at "
                "vertex 0 is reduced to this case by A^op followed by swapping "
                "vertices; P*C^T*P=C and finite global dimension is left-right "
                "symmetric."
            ),
        },
        "conclusion": (
            "No split basic two-simple algebra over any field with Cartan matrix "
            "[[3,2],[5,3]] and arrow multiplicities (2,1), (3,1), or (4,1) has "
            "finite global dimension. Hence the entire rank-two dimension-13 "
            "determinant-minus-one frontier is impossible."
        ),
        "provenance": {
            "discovery_frontier_sha256": frontier_hash,
            "optional_independent_minor_witness_audit_sha256": audit_hash,
            "discovery_generator": CANONICAL_DISCOVERY,
            "discovery_generator_sha256": hashlib.sha256(
                (
                    Path(__file__).parent
                    / "rank-two-dimension13-arbitrary-field-closure.py"
                ).read_bytes()
            ).hexdigest(),
            "generic_engine": "self-contained in the discovery generator",
            "python": platform.python_version(),
            "sympy": importlib.metadata.version("sympy"),
        },
        "reproduction": {
            "command": (
                f"uv run python {CANONICAL_PROGRAM} "
                f"--frontier {CANONICAL_FULL_INTERMEDIATE} "
                f"--output {CANONICAL_CERTIFICATE}"
                + (
                    f" --minor-witnesses {args.minor_witnesses}"
                    if args.minor_witnesses is not None
                    else ""
                )
            ),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
        "verification": {
            "command": (
                f"uv run python {CANONICAL_VERIFIER} {CANONICAL_CERTIFICATE}"
            ),
            "verifier_sha256": hashlib.sha256(
                (
                    Path(__file__).parent
                    / "verify-rank-two-dimension13-arbitrary-field-closure.py"
                ).read_bytes()
            ).hexdigest(),
        },
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "languages": result["universe"]["fixed_label_languages"],
                "supports": result["universe"]["fixed_label_support_masks"],
                "m3_witnesses": len(
                    result["m3_residual_quadratic_minor_certificate"]["witnesses"]
                ),
                "m4_tip_distribution": result[
                    "m4_universal_quadratic_relation_certificate"
                ]["quadratic_self_tip_count_distribution_at_unique_outgoing_vertex"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

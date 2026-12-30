#!/usr/bin/env python3
"""Test source-hammock current positivity on genuinely chiral controls.

This is a bounded mechanism discriminator, not a census.  It uses the exact
Hom-matrix complementary-basis criterion and inspects every simple injective
in the fixed acyclic algebraic AR corpus.  The purpose is to distinguish

    every simple injective has a nonnegative hammock current

from the weaker existential possibility needed by a source-deletion proof.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import networkx as nx
import numpy as np
import sympy as sp


ROOT = Path(
    os.environ.get("SUBCAT_RESEARCH_ROOT", Path(__file__).absolute().parents[2])
)
MESH_PATH = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
SOURCE_CURRENT_PATH = ROOT / "data/op-invariance/source_hammock_bigraded_current.json"
DATA_PATH = ROOT / "data/op-invariance/source_hammock_chiral_current_discriminator.json"
RESULT_PATH = ROOT / "results/op-invariance/source_hammock_chiral_current_discriminator.md"


def mesh_matrix(row: dict[str, object]) -> np.ndarray:
    """Return the integral mesh matrix in the permanent Hom convention."""

    n = int(row["n"])
    matrix = np.eye(n, dtype=np.int64)
    tau = {int(target): source for target, source in row["tau"].items()}
    for target in range(n):
        incoming = (
            row["radp"][str(target)]
            if row["proj"][str(target)]
            else row["mid"][str(target)]
        )
        for source in incoming:
            matrix[source, target] -= 1
        if target in tau:
            matrix[tau[target], target] += 1
    # The stored mesh is inverse to the outward Hom matrix.  The permanent
    # source-current verifier transposes Hom, so its inverse is this transpose.
    return matrix.T


def hom_matrix(mesh: np.ndarray) -> list[list[int]]:
    inverse = sp.Matrix(mesh.tolist()).inv()
    assert all(entry.q == 1 for entry in inverse)
    return [[int(inverse[row, column]) for column in range(inverse.cols)]
            for row in range(inverse.rows)]


def dependency_order(matrix: np.ndarray) -> list[int]:
    graph = nx.DiGraph()
    graph.add_nodes_from(range(len(matrix)))
    for row in range(len(matrix)):
        for column in range(len(matrix)):
            if row != column and matrix[row, column]:
                graph.add_edge(column, row)
    assert nx.is_directed_acyclic_graph(graph)
    return list(nx.topological_sort(graph))


def inverse_positive_masks(matrix: np.ndarray) -> tuple[np.ndarray, list[int]]:
    """All complementary-basis masks with nonnegative inverse.

    A set bit means that the corresponding identity column has been replaced
    by the mesh column.  The computation is exact integer triangular
    substitution, vectorized over all masks.
    """

    n = len(matrix)
    order = dependency_order(matrix)
    ordered = matrix[np.ix_(order, order)]
    count = 1 << n
    masks = np.arange(count, dtype=np.uint32)
    bits = [((masks >> index) & 1).astype(np.int64) for index in range(n)]
    good = np.ones(count, dtype=bool)
    for basis_column in range(n):
        inverse_column = np.zeros((count, n), dtype=np.int64)
        for row in range(n):
            value = np.full(count, int(row == basis_column), dtype=np.int64)
            for column in range(row):
                coefficient = int(ordered[row, column])
                if coefficient:
                    value -= coefficient * bits[column] * inverse_column[:, column]
            inverse_column[:, row] = value
            good &= value >= 0
    return good, order


def kept_profile(
    good: np.ndarray,
    order: list[int],
    old: set[int],
    hammock: set[int],
) -> sp.Expr:
    """Bivariate kept-set profile from complementary deleted masks."""

    x, z = sp.symbols("x z")
    count = len(good)
    masks = np.arange(count, dtype=np.uint32)
    deleted_old = np.zeros(count, dtype=np.int64)
    deleted_hammock = np.zeros(count, dtype=np.int64)
    for index, vertex in enumerate(order):
        bit = ((masks >> index) & 1).astype(np.int64)
        if vertex in old:
            deleted_old += bit
        else:
            assert vertex in hammock
            deleted_hammock += bit
    coefficients: dict[tuple[int, int], int] = {}
    for old_degree, hammock_degree in zip(
        len(old) - deleted_old[good], len(hammock) - deleted_hammock[good]
    ):
        key = (int(old_degree), int(hammock_degree))
        coefficients[key] = coefficients.get(key, 0) + 1
    return sp.expand(
        sum(value * x**a * z**b for (a, b), value in coefficients.items())
    )


def current_record(
    q_profile: sp.Expr,
    s_profile: sp.Expr,
) -> dict[str, object]:
    x, z = sp.symbols("x z")
    difference = sp.expand(q_profile - s_profile)
    quotient, remainder = sp.div(
        sp.Poly(difference, x, z), sp.Poly(z - x, x, z)
    )
    assert not remainder
    coefficients = [int(value) for value in quotient.coeffs()]
    negative_terms = []
    for (old_degree, hammock_degree), coefficient in quotient.terms():
        coefficient = int(coefficient)
        if coefficient >= 0:
            continue
        negative_terms.append(
            {
                "old_degree": old_degree,
                "hammock_degree": hammock_degree,
                "coefficient": coefficient,
                "total_kept_rank": old_degree + hammock_degree + 1,
                "hammock_tail_threshold": hammock_degree + 1,
            }
        )
    return {
        "q_total": int(q_profile.subs({x: 1, z: 1})),
        "s_total": int(s_profile.subs({x: 1, z: 1})),
        "diagonal_equal": sp.expand(difference.subs(z, x)) == 0,
        "current": str(sp.factor(quotient.as_expr())),
        "current_minimum_coefficient": min(coefficients, default=0),
        "current_maximum_coefficient": max(coefficients, default=0),
        "current_term_count": len(coefficients),
        "negative_terms": negative_terms,
    }


def tq_is_acyclic(row: dict[str, object]) -> bool:
    graph = nx.DiGraph()
    graph.add_nodes_from(range(int(row["n"])))
    for target, sources in row["mid"].items():
        graph.add_edges_from((source, int(target)) for source in sources)
    for target, sources in row["radp"].items():
        graph.add_edges_from((source, int(target)) for source in sources)
    return nx.is_directed_acyclic_graph(graph)


def main() -> None:
    payload = json.loads(MESH_PATH.read_text())
    source_payload = json.loads(SOURCE_CURRENT_PATH.read_text())
    expected_d4 = next(
        sp.sympify(control["current"])
        for control in source_payload["controls"]
        if control["name"] == "inward_D4_source_deletion"
    )
    x, z = sp.symbols("x z")
    cases = []
    for name, row in payload["mesh_data"].items():
        if not tq_is_acyclic(row):
            continue
        mesh = mesh_matrix(row)
        hom = hom_matrix(mesh)
        q_good, q_order = inverse_positive_masks(mesh)
        s_good, s_order = inverse_positive_masks(mesh.T)
        simple_injectives = [
            vertex
            for vertex in range(len(hom))
            if all(hom[vertex][target] == int(vertex == target)
                   for target in range(len(hom)))
        ]
        source_rows = []
        for simple in simple_injectives:
            hammock = {vertex for vertex in range(len(hom)) if hom[vertex][simple] > 0}
            old = set(range(len(hom))) - hammock
            q_profile = kept_profile(q_good, q_order, old, hammock)
            s_profile = kept_profile(s_good, s_order, old, hammock)
            record = current_record(q_profile, s_profile)
            record.update(
                {
                    "simple_injective": simple,
                    "old": sorted(old),
                    "hammock": sorted(hammock),
                    "hammock_size": len(hammock),
                }
            )
            if name == "D4_star" and simple == 1:
                assert sp.expand(sp.sympify(record["current"]) - expected_d4) == 0
                record["matches_permanent_D4_current"] = True
            source_rows.append(record)
        assert source_rows
        cases.append(
            {
                "case": name,
                "n": len(hom),
                "simple_injectives": source_rows,
                "all_sources_nonnegative": all(
                    row["current_minimum_coefficient"] >= 0 for row in source_rows
                ),
                "some_source_nonnegative": any(
                    row["current_minimum_coefficient"] >= 0 for row in source_rows
                ),
            }
        )

    bad = [
        (case["case"], row["simple_injective"])
        for case in cases
        for row in case["simple_injectives"]
        if row["current_minimum_coefficient"] < 0
    ]
    assert bad == [("poset_n5_a", 4)]
    assert all(case["some_source_nonnegative"] for case in cases)
    output = {
        "date": "2026-07-17",
        "scope": "every simple injective in the 11 acyclic algebraic AR controls of the fixed 16-case corpus; bounded mechanism discriminator, not a census",
        "conventions": {
            "x": "number of kept old indecomposables",
            "z": "number of kept indecomposables in the simple-composition hammock",
            "current": "F_Q-F_S=(z-x)C",
            "negative_coefficient": "failure of quotient-over-submodule hammock-tail dominance at the recorded total rank and threshold",
            "closure_test": "exact integer complementary-basis inverse positivity",
        },
        "cases": cases,
        "summary": {
            "acyclic_cases": len(cases),
            "source_deletions": sum(len(case["simple_injectives"]) for case in cases),
            "negative_source_deletions": bad,
            "universal_source_current_positivity": False,
            "existential_source_current_positivity_on_scope": True,
        },
    }
    DATA_PATH.write_text(json.dumps(output, indent=2) + "\n")

    lines = [
        "# Chiral source-hammock current discriminator",
        "",
        "Script: `experiments/op-invariance/source_hammock_chiral_current_discriminator.py`",
        "",
        "Date: `2026-07-17`",
        "",
        "Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/source_hammock_chiral_current_discriminator.py`",
        "",
        f"Scope: {output['scope']}",
        "",
        "Conventions: `x` counts kept old indecomposables; `z` counts kept indecomposables in the simple-composition hammock; `F_Q-F_S=(z-x)C`; closure is tested by exact integer complementary-basis inverse positivity.",
        "",
        "| case | n | simple injective | hammock size | min current coefficient | negative terms |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for case in cases:
        for row in case["simple_injectives"]:
            lines.append(
                f"| `{case['case']}` | {case['n']} | {row['simple_injective']} | "
                f"{row['hammock_size']} | {row['current_minimum_coefficient']} | "
                f"{len(row['negative_terms'])} |"
            )
    bad_row = next(
        row
        for case in cases if case["case"] == "poset_n5_a"
        for row in case["simple_injectives"] if row["simple_injective"] == 4
    )
    lines.extend(
        [
            "",
            "## Verdict",
            "",
            "Universal source-hammock current positivity is refuted. The 18-object chiral poset algebra `poset_n5_a`, at simple injective `4`, has five negative current coefficients:",
            "",
            "```text",
            *[
                f"x^{term['old_degree']} z^{term['hammock_degree']}: {term['coefficient']} "
                f"(rank {term['total_kept_rank']}, tail >= {term['hammock_tail_threshold']})"
                for term in bad_row["negative_terms"]
            ],
            "```",
            "",
            "The same algebra has a second simple injective (`3`) with a nonnegative current, and every one of the eleven acyclic controls has at least one nonnegative source. This leaves an existential good-source theorem as a falsifiable proof target; it does not prove that theorem or OP.",
            "",
            "The D4 row at simple injective `1` is asserted equal to the independently stored exact current in `source_hammock_bigraded_current.json`, fixing the Hom/mesh handedness of this verifier.",
        ]
    )
    RESULT_PATH.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

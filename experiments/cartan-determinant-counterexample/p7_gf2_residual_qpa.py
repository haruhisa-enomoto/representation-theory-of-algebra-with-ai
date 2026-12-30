#!/usr/bin/env python3
"""QPA screen of the 28 compressed pure-q P7 GF(2) residual orbits."""

from __future__ import annotations

import argparse
import json
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    grading_certificate,
)
from lib.syzygy_cycles_qpa import find_syzygy_summand_cycle  # noqa: E402

import p7_gf2_normalized_orbits as O  # noqa: E402
import p7_gf2_positive_screen as G  # noqa: E402
import p7_pure_incidence as I  # noqa: E402


ARROWS = (3, 2)
FORWARD = ("A", "U", "Z")
BACKWARD = ("B", "C")
NAMES = (*FORWARD, *BACKWARD)


def word_names(start, word):
    names = []
    vertex = start
    for index in word:
        names.append(FORWARD[index] if vertex == 0 else BACKWARD[index])
        vertex = 1 - vertex
    return names


def path(generators, names):
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def vector(generators, start, degree, bits):
    terms = [
        path(generators, word_names(start, word))
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    ]
    if not terms:
        raise ValueError("zero relation")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def residual_representatives():
    branches = (
        ("a_ne_u_b_ne_c", 1, 2, 1, 2, 42 * 6),
        ("a_ne_u_b_eq_c", 1, 2, 1, 1, 42 * 3),
        ("a_eq_u_b_ne_c", 1, 1, 1, 2, 7 * 6),
        ("a_eq_u_b_eq_c", 1, 1, 1, 1, 7 * 3),
    )
    rows = []
    for label, a, u, b, c, outer_tuple_count in branches:
        universe = O.enumerate_slice(a, u, b, c)
        group = O.stabilizer(a, u, b, c)
        remaining = set(universe)
        q = I.tensor((b, 2), (u, 3), (c, 2))
        w0 = I.tensor((a, 3), (b, 2), (u, 3), (c, 2))
        while remaining:
            seed = min(remaining)
            orbit = {
                O.transform(seed, gu, gv, a, c) for gu, gv in group
            }
            e, f, p, tail = seed
            s, residual_dimension = I.tail_gauge_space(a, c, e)
            top = O.fires_in_gauge_coset(e, f, s, tail)
            weight = (
                None
                if top or tail == 0
                else G.some_gauge_positive(e, f, p, q, w0, s, tail)
            )
            if not top and tail != 0 and weight is None:
                rows.append(
                    {
                        "branch": label,
                        "outer_tuple_count": outer_tuple_count,
                        "orbit_size": len(orbit),
                        "normalized_record_multiplicity": len(orbit),
                        "expanded_record_multiplicity": (
                            outer_tuple_count * len(orbit)
                        ),
                        "tail_quotient_dimension": residual_dimension,
                        "a": a,
                        "u": u,
                        "b": b,
                        "c": c,
                        "e": e,
                        "f": f,
                        "p": p,
                        "q": q,
                        "w0": w0,
                        "tail": tail,
                    }
                )
            remaining.difference_update(orbit)
    if len(rows) != 28:
        raise RuntimeError("compressed positive screen no longer has 28 residuals")
    if sum(row["normalized_record_multiplicity"] for row in rows) != 272:
        raise RuntimeError("normalized residual multiplicity changed")
    if sum(row["expanded_record_multiplicity"] for row in rows) != 22_050:
        raise RuntimeError("expanded residual multiplicity changed")
    return rows


def inspect(row, index, max_nodes, max_expansions):
    signature = (
        (I.U, I.V),
        (row["e"], row["f"]),
        (row["p"], (row["q"],)),
        ((row["w0"],), ()),
        ((), ()),
    )
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [("v0", "v1", name) for name in FORWARD]
            + [("v1", "v0", name) for name in BACKWARD],
        ),
    )
    generators = {name: parent.generator(name) for name in NAMES}
    relations = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for leading in minimal[degree - 1][start]:
                relation = vector(generators, start, degree, leading)
                if (
                    degree == 2
                    and start == 0
                    and (leading & row["tail"]).bit_count() % 2
                ):
                    relation = relation + vector(
                        generators, 0, 4, row["w0"]
                    )
                relations.append(relation)
    quotient = parent.quotient(relations)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    reduced = quotient.groebner_basis.completely_reduced_basis()
    grading = grading_certificate(reduced.as_list, NAMES)
    direct = find_syzygy_summand_cycle(
        algebra,
        max_nodes=max_nodes,
        max_expansions=max_expansions,
        include_module_data=False,
    )
    opposite = None
    if direct.status != "cycle_certified":
        opposite = find_syzygy_summand_cycle(
            quotient.opposite(),
            max_nodes=max_nodes,
            max_expansions=max_expansions,
            include_module_data=False,
        )
    return {
        **row,
        "residual_index": index,
        "dimension": quotient.dimension(),
        "loewy_length": quotient.loewy_length,
        "cartan_qpa_rows": algebra.cartan_matrix(),
        "is_admissible": quotient.is_admissible,
        "completely_reduced_relation_count": len(reduced.as_list),
        "completely_reduced_relations": [
            str(relation) for relation in reduced.as_list
        ],
        "reduced_support_grading": grading.to_dict(),
        "direct_cycle": direct.to_dict(),
        "opposite_cycle": opposite.to_dict() if opposite is not None else None,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", type=int)
    parser.add_argument("--max-nodes", type=int, default=64)
    parser.add_argument("--max-expansions", type=int, default=64)
    args = parser.parse_args()
    residuals = residual_representatives()
    indexed = list(enumerate(residuals, start=1))
    if args.index is not None:
        indexed = [item for item in indexed if item[0] == args.index]
        if not indexed:
            raise ValueError("index is outside 1..28")
    started = time.monotonic()
    rows = [
        inspect(row, index, args.max_nodes, args.max_expansions)
        for index, row in indexed
    ]
    outcomes = {
        "positive_weight": sum(
            row["reduced_support_grading"]["category"] == "positive_weight"
            for row in rows
        ),
        "saorin_guard_only": sum(
            row["reduced_support_grading"]["category"]
            == "saorin_guard_only"
            for row in rows
        ),
        "direct_cycle": sum(
            row["direct_cycle"]["status"] == "cycle_certified"
            for row in rows
        ),
        "opposite_cycle_only": sum(
            row["direct_cycle"]["status"] != "cycle_certified"
            and row["opposite_cycle"] is not None
            and row["opposite_cycle"]["status"] == "cycle_certified"
            for row in rows
        ),
        "bounded_residual": sum(
            row["reduced_support_grading"]["category"] == "neither"
            and row["direct_cycle"]["status"] != "cycle_certified"
            and (
                row["opposite_cycle"] is None
                or row["opposite_cycle"]["status"] != "cycle_certified"
            )
            for row in rows
        ),
    }
    if args.index is None:
        if len(rows) != 28:
            raise RuntimeError("full residual run must contain 28 rows")
        if any(int(row["dimension"]) != 19 for row in rows):
            raise RuntimeError("a residual presentation has the wrong dimension")
        if any(
            row["cartan_qpa_rows"] != [[4, 7], [3, 5]]
            for row in rows
        ):
            raise RuntimeError("a residual presentation has the wrong Cartan matrix")
        if not all(row["is_admissible"] for row in rows):
            raise RuntimeError("a residual presentation is not admissible")
        if outcomes["direct_cycle"] != 28 or outcomes["bounded_residual"] != 0:
            raise RuntimeError("the 28 direct cycle certificates are incomplete")
        if not all(
            row["direct_cycle"][
                "access_and_cycle_edges_reverified_as_direct_summands"
            ]
            for row in rows
        ):
            raise RuntimeError("a direct cycle witness failed re-verification")
    print(
        json.dumps(
            {
                "scope": (
                    "compressed pure-q P7 GF(2) residual stabilizer orbits "
                    "after exact top tests and sufficient generator-basis "
                    "positive weights"
                ),
                "requested_index": args.index,
                "row_count": len(rows),
                "search_bounds": {
                    "max_nodes": args.max_nodes,
                    "max_expansions": args.max_expansions,
                },
                "engine": {
                    "python_import": "qpa",
                    "distribution": "qpa-rust",
                    "version": version("qpa-rust"),
                    "coefficient_field": "GF(2)",
                    "module_side": "right",
                    "path_product_convention": "left to right",
                },
                "outcomes": outcomes,
                "seconds": time.monotonic() - started,
                "rows": rows,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

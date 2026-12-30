#!/usr/bin/env python3
"""QPA closure for stabilizer-reduced nonrepeated direct-(4,2) P6."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    find_directed_cycle,
    find_syzygy_summand_cycle,
)


ARROWS = (4, 2)
NAMES = (("a", "b", "c", "d"), ("x", "y"))
H1 = ((1, 2, 4, 8), (1, 2))
EXPECTED_REPRESENTATIVES = 7


def resolve(path: Path) -> Path:
    return (path if path.is_absolute() else ROOT / path).resolve()


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def check_structure(quotient):
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    actual = {
        "dimension": int(quotient.dimension()),
        "admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_cartan": qpa_cartan,
    }
    expected = {
        "dimension": 19,
        "admissible": True,
        "loewy_length": 5,
        "qpa_cartan": [[4, 7], [3, 5]],
    }
    if actual != expected:
        raise RuntimeError(f"P6 QPA structural check failed: {actual}")
    return {
        **actual,
        "repository_cartan": [[4, 3], [7, 5]],
        "radical_layer_profile": [
            [4, 2],
            [2, 3],
            [3, 1],
            [1, 1],
            [0, 0],
        ],
    }


def replay_simple_edge(
    algebra,
    source: int,
    target: int,
    depth: int,
):
    simples = algebra.simple_modules()
    current = simples[source]
    for _step in range(depth):
        current = current.first_syzygy()
    return bool(simples[target].is_direct_summand_of(current))


def simple_cycle_screen(algebra, depth_bound: int):
    started = time.monotonic()
    simples = algebra.simple_modules()
    adjacency = [set() for _simple in simples]
    occurrences = {}
    traces = []
    for source_index, simple in enumerate(simples):
        current = simple
        rows = []
        for depth in range(1, depth_bound + 1):
            current = current.first_syzygy()
            summands = []
            if not current.is_zero and not current.is_projective:
                for target_index, target in enumerate(simples):
                    if target.is_direct_summand_of(current):
                        adjacency[source_index].add(target_index)
                        summands.append(target_index)
                        occurrences.setdefault(
                            (source_index, target_index),
                            [],
                        ).append(depth)
            rows.append(
                {
                    "depth": depth,
                    "dimension_vector": [
                        int(value) for value in current.dimension_vector
                    ],
                    "is_zero": bool(current.is_zero),
                    "is_projective": bool(current.is_projective),
                    "simple_direct_summands": summands,
                }
            )
            if current.is_zero or current.is_projective:
                break
        traces.append(
            {
                "source_simple_index": source_index,
                "rows": rows,
            }
        )
    cycle = find_directed_cycle(adjacency)
    witness_edges = []
    if cycle is not None:
        for source, target in zip(cycle[:-1], cycle[1:], strict=True):
            depth = min(occurrences[(source, target)])
            if not replay_simple_edge(algebra, source, target, depth):
                raise RuntimeError("simple-cycle edge replay failed")
            witness_edges.append(
                {
                    "source_simple_index": source,
                    "target_simple_index": target,
                    "syzygy_depth": depth,
                    "direct_summand_edge_reverified": True,
                }
            )
    return {
        "status": (
            "simple_cycle_certified"
            if cycle is not None
            else "acyclic_at_bound"
        ),
        "depth_bound": depth_bound,
        "adjacency": [sorted(targets) for targets in adjacency],
        "cycle": list(cycle) if cycle is not None else None,
        "witness_edges": witness_edges,
        "traces": traces,
        "elapsed_seconds": time.monotonic() - started,
    }


def generic_cycle_screen(algebra, max_nodes: int, max_expansions: int):
    started = time.monotonic()
    certificate = find_syzygy_summand_cycle(
        algebra,
        max_nodes=max_nodes,
        max_expansions=max_expansions,
        include_module_data=False,
    )
    if (
        certificate.status == "cycle_certified"
        and not certificate.witness_edges_reverified_as_direct_summands
    ):
        raise RuntimeError("generic cycle edges failed replay")
    return {
        **certificate.to_dict(),
        "elapsed_seconds": time.monotonic() - started,
    }


def build_cases(stabilizer: dict):
    cases = []
    for stabilizer_row in stabilizer["rows"]:
        signature = deserialize_signature(
            stabilizer_row["homogeneous_signature"]
        )
        full_signature = (H1, *signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            full_signature,
            ARROWS,
        )
        slots = gf2_bipartite_tail_slots(
            full_signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        for orbit in stabilizer_row["residual_orbit_intersections"]:
            if (
                orbit["saturation_status"]
                != "wholly_residual_stabilizer_orbit"
            ):
                continue
            tail_bits = orbit["canonical_full_orbit_tail_bits"]
            cases.append(
                {
                    "homogeneous_orbit_index": stabilizer_row[
                        "homogeneous_orbit_index"
                    ],
                    "fixed_q_orbit_index": stabilizer_row[
                        "fixed_q_orbit_index"
                    ],
                    "homogeneous_signature": stabilizer_row[
                        "homogeneous_signature"
                    ],
                    "gauge_coset_index": orbit[
                        "canonical_full_orbit_gauge_coset_index"
                    ],
                    "tail_bits": tail_bits,
                    "stabilizer_orbit": orbit,
                    "minimal": minimal,
                    "slots": slots,
                    "relation_components": (
                        gf2_filtered_relation_components(
                            minimal,
                            slots,
                            tail_bits,
                        )
                    ),
                }
            )
    expected = stabilizer["aggregate"][
        "wholly_residual_stabilizer_orbit_count"
    ]
    if len(cases) != expected or expected != EXPECTED_REPRESENTATIVES:
        raise RuntimeError(
            "stabilizer survivor count mismatch: "
            f"built {len(cases)}, artifact says {expected}"
        )
    return cases


def screen_case(
    case,
    *,
    simple_depth: int,
    max_nodes: int,
    max_expansions: int,
):
    started = time.monotonic()
    quotient = gf2_filtered_bipartite_qpa_quotient(
        case["minimal"],
        case["slots"],
        case["tail_bits"],
        ARROWS,
        names_by_start=NAMES,
    )
    structural = check_structure(quotient)
    direct_simple = simple_cycle_screen(quotient, simple_depth)
    opposite = quotient.opposite()
    opposite_simple = simple_cycle_screen(opposite, simple_depth)
    direct_generic = None
    opposite_generic = None
    witness_side = None
    witness_kind = None
    if direct_simple["status"] == "simple_cycle_certified":
        witness_side = "direct"
        witness_kind = "simple_syzygy_cycle"
    elif opposite_simple["status"] == "simple_cycle_certified":
        witness_side = "opposite"
        witness_kind = "simple_syzygy_cycle"
    else:
        direct_generic = generic_cycle_screen(
            quotient,
            max_nodes,
            max_expansions,
        )
        if direct_generic["status"] == "cycle_certified":
            witness_side = "direct"
            witness_kind = "indecomposable_syzygy_summand_cycle"
        else:
            opposite_generic = generic_cycle_screen(
                opposite,
                max_nodes,
                max_expansions,
            )
            if opposite_generic["status"] == "cycle_certified":
                witness_side = "opposite"
                witness_kind = "indecomposable_syzygy_summand_cycle"
    return {
        "homogeneous_orbit_index": case["homogeneous_orbit_index"],
        "fixed_q_orbit_index": case["fixed_q_orbit_index"],
        "homogeneous_signature": case["homogeneous_signature"],
        "gauge_coset_index": case["gauge_coset_index"],
        "canonical_tail_bits": case["tail_bits"],
        "relation_components": [
            [list(component) for component in relation]
            for relation in case["relation_components"]
        ],
        "stabilizer_orbit": case["stabilizer_orbit"],
        "structure": structural,
        "status": (
            "infinite_global_dimension_certified"
            if witness_kind is not None
            else "bounded_cycle_search_residual"
        ),
        "witness_side": witness_side,
        "witness_kind": witness_kind,
        "direct_simple": direct_simple,
        "opposite_simple": opposite_simple,
        "direct_generic": direct_generic,
        "opposite_generic": opposite_generic,
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--simple-depth", type=int, default=4)
    parser.add_argument("--max-nodes", type=int, default=64)
    parser.add_argument("--max-expansions", type=int, default=64)
    args = parser.parse_args()
    stabilizer_path = resolve(args.stabilizer)
    output_path = resolve(args.output)
    stabilizer = json.loads(
        stabilizer_path.read_text(encoding="utf-8")
    )
    cases = build_cases(stabilizer)

    started = time.monotonic()
    rows = []
    for ordinal, case in enumerate(cases, start=1):
        print(
            "P6 QPA "
            f"{ordinal}/{len(cases)}, homogeneous orbit "
            f"{case['homogeneous_orbit_index']}, coset "
            f"{case['gauge_coset_index']}...",
            file=sys.stderr,
            flush=True,
        )
        rows.append(
            screen_case(
                case,
                simple_depth=args.simple_depth,
                max_nodes=args.max_nodes,
                max_expansions=args.max_expansions,
            )
        )
    elapsed = time.monotonic() - started
    all_certified = all(
        row["status"] == "infinite_global_dimension_certified"
        for row in rows
    )
    result = {
        "artifact": (
            "dimension19-direct4x2-p6-five-nonrepeated-residual-qpa-gf2"
        ),
        "status": (
            "exact_qpa_closure_of_stabilizer_representatives"
            if all_certified
            else "bounded_qpa_search_with_residuals"
        ),
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left to right",
        "engine": {
            "interface": "qpa Python binding",
            "package": f"qpa-rust {version('qpa-rust')}",
            "python": platform.python_version(),
        },
        "source_stabilizer_artifact": str(
            stabilizer_path.relative_to(ROOT)
        ),
        "scope": {
            "mode": "all_wholly_residual_stabilizer_orbits",
            "source_residual_gauge_coset_count": stabilizer["aggregate"][
                "input_residual_cosets_in_wholly_residual_orbits"
            ],
            "selected_representative_count": len(rows),
            "simple_depth_bound": args.simple_depth,
            "generic_max_nodes": args.max_nodes,
            "generic_max_expansions": args.max_expansions,
            "both_algebra_orientations_checked": True,
        },
        "status_counts": dict(Counter(row["status"] for row in rows)),
        "witness_distribution": [
            {"side": side, "kind": kind, "count": count}
            for (side, kind), count in sorted(
                Counter(
                    (row["witness_side"], row["witness_kind"])
                    for row in rows
                    if row["witness_kind"] is not None
                ).items()
            )
        ],
        "simple_cycle_counts": {
            "direct": sum(
                row["direct_simple"]["status"] == "simple_cycle_certified"
                for row in rows
            ),
            "opposite": sum(
                row["opposite_simple"]["status"]
                == "simple_cycle_certified"
                for row in rows
            ),
            "both": sum(
                row["direct_simple"]["status"] == "simple_cycle_certified"
                and row["opposite_simple"]["status"]
                == "simple_cycle_certified"
                for row in rows
            ),
        },
        "generic_searches_invoked": sum(
            row["direct_generic"] is not None
            or row["opposite_generic"] is not None
            for row in rows
        ),
        "records": rows,
        "elapsed_seconds": elapsed,
        "mean_selected_seconds": elapsed / len(rows),
        "program": str(Path(__file__).resolve().relative_to(ROOT)),
    }
    output_path.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "status": result["status"],
                "status_counts": result["status_counts"],
                "witness_distribution": result["witness_distribution"],
                "simple_cycle_counts": result["simple_cycle_counts"],
                "generic_searches_invoked": result[
                    "generic_searches_invoked"
                ],
                "elapsed_seconds": elapsed,
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()

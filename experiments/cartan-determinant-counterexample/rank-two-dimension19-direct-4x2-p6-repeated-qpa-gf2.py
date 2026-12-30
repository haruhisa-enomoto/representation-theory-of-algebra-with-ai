#!/usr/bin/env python3
"""Stratified or exact QPA closure of repeated-pure direct-(4,2) P6 residuals."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter, defaultdict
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
EXPECTED_REPRESENTATIVES = 435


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


def replay_simple_edge(algebra, source: int, target: int, depth: int):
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
    result = certificate.to_dict()
    if certificate.status == "cycle_certified":
        if (
            certificate.access_path_from_simple is None
            or not certificate.witness_edges_reverified_as_direct_summands
            or not result[
                "access_and_cycle_edges_reverified_as_direct_summands"
            ]
        ):
            raise RuntimeError("generic cycle lacks direct-summand edge replay")
    return {
        **result,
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
        gauge_rank = len(stabilizer_row["arrow_gauge_basis"])
        quotient_dimension = len(
            stabilizer_row["tail_quotient_basis"]
        )
        for orbit in stabilizer_row["residual_orbit_intersections"]:
            if (
                orbit["saturation_status"]
                != "wholly_residual_stabilizer_orbit"
            ):
                continue
            tail_bits = orbit["canonical_full_orbit_tail_bits"]
            stratum = (
                stabilizer_row["anchor_name"],
                gauge_rank,
                quotient_dimension,
                orbit["gauge_coset_orbit_size"],
            )
            cases.append(
                {
                    "anchor_name": stabilizer_row["anchor_name"],
                    "homogeneous_orbit_index": stabilizer_row[
                        "homogeneous_orbit_index_within_anchor"
                    ],
                    "homogeneous_signature": stabilizer_row[
                        "homogeneous_signature"
                    ],
                    "gauge_coset_index": orbit[
                        "canonical_full_orbit_gauge_coset_index"
                    ],
                    "tail_bits": tail_bits,
                    "stabilizer_orbit": orbit,
                    "gauge_rank": gauge_rank,
                    "tail_quotient_dimension": quotient_dimension,
                    "stratum": stratum,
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
    keys = {
        (
            row["anchor_name"],
            row["homogeneous_orbit_index"],
            row["gauge_coset_index"],
            row["tail_bits"],
        )
        for row in cases
    }
    if len(keys) != len(cases):
        raise RuntimeError("stabilizer survivor keys are not unique")
    return cases


def select_stratified(cases, per_stratum: int | None):
    if per_stratum is None:
        return cases
    groups = defaultdict(list)
    for case in cases:
        groups[case["stratum"]].append(case)
    selected = []
    for stratum in sorted(groups):
        group = sorted(
            groups[stratum],
            key=lambda row: (
                row["homogeneous_orbit_index"],
                row["gauge_coset_index"],
                row["tail_bits"],
            ),
        )
        count = min(per_stratum, len(group))
        if count == 1:
            positions = (len(group) // 2,)
        else:
            positions = tuple(
                round(index * (len(group) - 1) / (count - 1))
                for index in range(count)
            )
        selected.extend(group[position] for position in positions)
    return selected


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
        "anchor_name": case["anchor_name"],
        "homogeneous_orbit_index": case["homogeneous_orbit_index"],
        "homogeneous_signature": case["homogeneous_signature"],
        "gauge_coset_index": case["gauge_coset_index"],
        "canonical_tail_bits": case["tail_bits"],
        "gauge_rank": case["gauge_rank"],
        "tail_quotient_dimension": case["tail_quotient_dimension"],
        "stratum": list(case["stratum"]),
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


def stratum_key_string(stratum) -> str:
    return (
        f"anchor={stratum[0]},gauge={stratum[1]},"
        f"quotient={stratum[2]},coset_orbit={stratum[3]}"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--per-stratum", type=int, default=1)
    parser.add_argument(
        "--all",
        action="store_true",
        help="process all exact stabilizer survivors",
    )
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
    selected = cases if args.all else select_stratified(
        cases,
        args.per_stratum,
    )
    full_strata = Counter(case["stratum"] for case in cases)

    started = time.monotonic()
    rows = []
    for ordinal, case in enumerate(selected, start=1):
        print(
            "P6 repeated QPA pilot "
            f"{ordinal}/{len(selected)}, stratum "
            f"{stratum_key_string(case['stratum'])}, homogeneous "
            f"{case['homogeneous_orbit_index']}, coset "
            f"{case['gauge_coset_index']}...",
            file=sys.stderr,
            flush=True,
        )
        row = screen_case(
            case,
            simple_depth=args.simple_depth,
            max_nodes=args.max_nodes,
            max_expansions=args.max_expansions,
        )
        rows.append(row)
        if row["status"] == "bounded_cycle_search_residual":
            print(
                "bounded residual encountered; stopping exact pass",
                file=sys.stderr,
                flush=True,
            )
            break
    elapsed = time.monotonic() - started

    rows_by_stratum = defaultdict(list)
    for row in rows:
        rows_by_stratum[tuple(row["stratum"])].append(row)
    projections = []
    for stratum in sorted(full_strata):
        sampled = rows_by_stratum[stratum]
        if not sampled:
            if args.all and len(rows) < len(selected):
                continue
            raise RuntimeError("stratified pilot omitted a nonempty stratum")
        mean_seconds = sum(
            row["elapsed_seconds"] for row in sampled
        ) / len(sampled)
        projections.append(
            {
                "stratum": list(stratum),
                "stratum_label": stratum_key_string(stratum),
                "full_representative_count": full_strata[stratum],
                "sample_representative_count": len(sampled),
                "sample_status_counts": dict(
                    Counter(row["status"] for row in sampled)
                ),
                "sample_witness_distribution": [
                    {"side": side, "kind": kind, "count": count}
                    for (side, kind), count in sorted(
                        Counter(
                            (row["witness_side"], row["witness_kind"])
                            for row in sampled
                        ).items()
                    )
                ],
                "mean_sample_seconds": mean_seconds,
                "projected_full_stratum_seconds": (
                    mean_seconds * full_strata[stratum]
                ),
            }
        )
    projected_seconds = sum(
        row["projected_full_stratum_seconds"] for row in projections
    )
    all_certified = all(
        row["status"] == "infinite_global_dimension_certified"
        for row in rows
    )
    completed_selected_scope = len(rows) == len(selected)
    exact_closure = args.all and completed_selected_scope and all_certified
    result = {
        "artifact": (
            (
                "dimension19-direct4x2-P6-repeated-pure-exact-"
                "residual-qpa-gf2"
            )
            if args.all
            else (
                "dimension19-direct4x2-P6-repeated-pure-stratified-"
                "residual-qpa-pilot-gf2"
            )
        ),
        "status": (
            "exact_qpa_closure_of_all_stabilizer_representatives"
            if exact_closure
            else (
                "exact_qpa_pass_stopped_at_bounded_residual"
                if args.all
                else (
                    "stratified_pilot_all_certified"
                    if all_certified
                    else "stratified_pilot_with_bounded_residuals"
                )
            )
        ),
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left to right",
        "engine": {
            "interface": "qpa Python binding",
            "package": f"qpa-rust {version('qpa-rust')}",
            "python": platform.python_version(),
            "preflight": (
                "uv run python tools/research_preflight.py --profile qpa"
            ),
        },
        "source_stabilizer_artifact": str(
            stabilizer_path.relative_to(ROOT)
        ),
        "scope": {
            "mode": (
                "all_wholly_residual_stabilizer_orbits"
                if args.all
                else "one evenly selected representative per exact stratum"
            ),
            "full_surviving_stabilizer_orbit_count": len(cases),
            "stratum_count": len(full_strata),
            "per_stratum": None if args.all else args.per_stratum,
            "selected_representative_count": len(selected),
            "processed_representative_count": len(rows),
            "completed_selected_scope": completed_selected_scope,
            "stop_at_first_bounded_residual": True,
            "simple_depth_bound": args.simple_depth,
            "generic_max_nodes": args.max_nodes,
            "generic_max_expansions": args.max_expansions,
            "both_algebra_orientations_simple_checked": True,
            "generic_search_only_after_both_simple_screens_miss": True,
        },
        "status_counts": dict(Counter(row["status"] for row in rows)),
        "witness_distribution": [
            {"side": side, "kind": kind, "count": count}
            for (side, kind), count in sorted(
                Counter(
                    (row["witness_side"], row["witness_kind"])
                    for row in rows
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
        "stratum_projections": projections,
        "records": rows,
        "elapsed_seconds": elapsed,
        "mean_selected_seconds": elapsed / len(rows),
        "empirical_projected_full_seconds": projected_seconds,
        "passes_10_minute_gate": projected_seconds < 600,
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
                "scope": result["scope"],
                "status_counts": result["status_counts"],
                "witness_distribution": result["witness_distribution"],
                "simple_cycle_counts": result["simple_cycle_counts"],
                "generic_searches_invoked": result[
                    "generic_searches_invoked"
                ],
                "elapsed_seconds": elapsed,
                "empirical_projected_full_seconds": projected_seconds,
                "passes_10_minute_gate": result["passes_10_minute_gate"],
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()

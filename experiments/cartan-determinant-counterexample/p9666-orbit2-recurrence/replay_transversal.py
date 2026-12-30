#!/usr/bin/env python3
"""Replay QPA on the exact 4,096-point orbit-2 over-transversal."""

from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import importlib.metadata
from pathlib import Path
import platform
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _reduced_binary_span,
)
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)

from _shared import (  # noqa: E402
    add_output_dir_argument,
    linear_combination,
    project,
    read_json,
    write_json,
)
from fixture import (  # noqa: E402
    ARROWS,
    MINIMAL_RELATION_LAYERS,
    source_block,
    slots,
)


def evaluate_anf(monomial_masks: list[int], assignment: int) -> int:
    value = 0
    for monomial in monomial_masks:
        value ^= (assignment & monomial) == monomial
    return int(value)


def construct_transversal(output_dir: Path) -> dict[str, object]:
    """Derive the representative tails only from preceding phase artifacts."""

    degree7 = read_json(output_dir, "degree7_active_enum.json")
    graph = read_json(output_dir, "degree7_graph.json")
    degree8 = read_json(output_dir, "degree8_symbolic_core.json")
    lower = read_json(output_dir, "lower_action.json")
    top = read_json(output_dir, "top_action.json")
    active_basis = tuple(degree7["active_tail_basis"])
    inactive_basis = tuple(degree7["inactive_tail_basis"])
    active_states = tuple(degree7["flat_active_states"])
    graph_inputs = tuple(graph["input_coordinates"])
    parameterization = degree8["flat_parameterization"]
    lower_complement = tuple(
        lower["degree5_action_on_degree8_flat_fiber"][
            "complement_basis"
        ]
    )
    top_complement = tuple(top["complement_basis"])
    degree8_tail_basis = tuple(
        1 << index
        for index, slot in enumerate(slots())
        if slot.target_degree == 8
    )
    constrained = tuple(
        parameter
        for parameter in parameterization[
            "graph_output_original_parameters"
        ]
        if parameter < len(inactive_basis)
    )
    formulas = parameterization["graph_output_formulas"]
    tails = []
    coordinates = []
    for active_state in active_states:
        graph_state = project(active_state, graph_inputs)
        forced_inactive = 0
        for parameter in constrained:
            bit = evaluate_anf(
                formulas[str(parameter)]["monomial_masks"],
                graph_state,
            )
            forced_inactive |= bit << parameter
        active_tail = linear_combination(active_basis, active_state)
        for lower_state in range(1 << len(lower_complement)):
            inactive_state = forced_inactive ^ linear_combination(
                lower_complement,
                lower_state,
            )
            lower_tail = linear_combination(
                inactive_basis,
                inactive_state,
            )
            for top_state in range(1 << len(top_complement)):
                top_coordinates = linear_combination(
                    top_complement,
                    top_state,
                )
                top_tail = linear_combination(
                    degree8_tail_basis,
                    top_coordinates,
                )
                tail = active_tail ^ lower_tail ^ top_tail
                tails.append(tail)
                coordinates.append(
                    [active_state, lower_state, top_state, tail]
                )
    if len(tails) != 4096 or len(set(tails)) != len(tails):
        raise RuntimeError("the derived over-transversal is not 4,096 points")
    return {
        "schema": "p9666-orbit2-over-transversal-manifest-v1",
        "source": source_block(),
        "active_state_count": len(active_states),
        "lower_complement_basis": list(lower_complement),
        "lower_complement_dimension": len(lower_complement),
        "top_complement_basis": list(top_complement),
        "top_complement_dimension": len(top_complement),
        "constrained_inactive_coordinates": list(constrained),
        "representative_count": len(tails),
        "representative_tails": tails,
        "coordinates": coordinates,
        "coverage": {
            "flat_tail_count": 1 << 22,
            "uniform_cell_weight": 1 << 10,
            "covered_flat_tail_count": len(tails) << 10,
            "minimal_full_action_orbit_census_claimed": False,
        },
    }


def replay_one(tail: int) -> tuple[int, int, int, int, int, int]:
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        MINIMAL_RELATION_LAYERS,
        slots(),
        tail,
        ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[0]]),
            ("x1", [[1]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    omega2 = module.first_syzygy().first_syzygy()
    forward = module.hom_basis_to(omega2)
    backward = omega2.hom_basis_to(module)
    endomorphisms = module.hom_basis_to(module)
    if forward is None or backward is None or endomorphisms is None:
        raise RuntimeError("QPA rejected a Hom calculation")
    pairing_rows = []
    for inclusion in forward:
        row = 0
        for index, retraction in enumerate(backward):
            if not inclusion.compose(retraction).is_zero:
                row |= 1 << index
        pairing_rows.append(row)
    return (
        int(quotient.dimension()),
        len(endomorphisms),
        len(forward),
        len(backward),
        len(_reduced_binary_span(pairing_rows)),
        int(module.is_direct_summand_of(omega2)),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--construct-only",
        action="store_true",
        help="write the exact representative manifest without running QPA",
    )
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")
    started = time.perf_counter()
    manifest = construct_transversal(args.output_dir)
    manifest_path = write_json(
        args.output_dir,
        "transversal_manifest.json",
        manifest,
    )
    if args.construct_only:
        print(manifest_path)
        return

    tails = tuple(manifest["representative_tails"])
    distribution: Counter[tuple[int, ...]] = Counter()
    failure_records = []
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        for index, row in enumerate(
            executor.map(replay_one, tails, chunksize=8),
            start=1,
        ):
            distribution[row] += 1
            if row[0] != 36 or row[1] != 1 or row[4] == 0 or not row[5]:
                failure_records.append(
                    {"tail": tails[index - 1], "result": list(row)}
                )
            if index % 512 == 0:
                print(
                    f"{index}/{len(tails)}; "
                    f"{time.perf_counter() - started:.2f}s",
                    flush=True,
                )
    if failure_records:
        raise RuntimeError(
            f"{len(failure_records)} over-transversal points failed"
        )
    output = {
        "schema": "p9666-orbit2-qpa-over-transversal-v1",
        "source": source_block(),
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "coordinate_module": {
            "dimension_vector": [1, 1],
            "arrow_scalars": {
                "x0": 0,
                "x1": 1,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
        },
        "transversal_count": len(tails),
        "distribution_columns": [
            "quotient_dimension",
            "endomorphism_dimension",
            "hom_M_to_omega2",
            "hom_omega2_to_M",
            "composition_pairing_rank",
            "is_direct_summand",
        ],
        "distribution": {
            ",".join(map(str, key)): count
            for key, count in sorted(distribution.items())
        },
        "zero_pairing_count": 0,
        "direct_summand_failure_count": 0,
        "failures": failure_records,
        "manifest": manifest_path.name,
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
        },
        "seconds": time.perf_counter() - started,
        "command": (
            "PYTHONPATH=. uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit2-recurrence/replay_transversal.py "
            f"--workers {args.workers}"
        ),
    }
    path = write_json(args.output_dir, "qpa_replay.json", output)
    print(path)


if __name__ == "__main__":
    main()

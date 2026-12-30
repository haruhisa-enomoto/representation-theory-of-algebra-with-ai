#!/usr/bin/env python3
"""Audit P96 filtered residuals through QPA minimal GSZ resolutions."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import d25_filtered_cover as cover  # noqa: E402


P96 = cover.D25FilteredProfile(
    label="D25-S15-(3,2)-P96",
    arrows=(3, 2),
    arrow_names=(("x0", "x1", "x2"), ("y0", "y1")),
    layers=((3, 2), (2, 5), (5, 1), (1, 1), (1, 1), (1, 0)),
    radical_zero_degree=7,
    lift_degrees=(3, 5),
    raw_flags=19_047,
    homogeneous_orbits=62,
    stabilizer_order=1,
    tail_bits=0,
    raw_tails=0,
    schema="rank-two-dimension25-p96-gf2-gsz-v1",
    candidate_schema="rank-two-dimension25-p96-gf2-candidate-v1",
    scope="all P96 filtered-action residual classes over GF(2)",
)


def freeze_minimal(rows):
    return tuple((tuple(layer[0]), tuple(layer[1])) for layer in rows)


def projective_multiplicity_vector(projective):
    vertices = tuple(projective.vertex_indices)
    return [vertices.count(1), vertices.count(2)]


def simple_resolution(quotient, arrows, *, simple: int, term: int):
    started = time.perf_counter()
    resolution = quotient.projective_resolution_fp_path_algebra_module(
        quotient.ideal,
        [[arrow] for arrow in arrows],
        term,
    )
    projectives = tuple(resolution.projectives)
    multiplicities = [
        projective_multiplicity_vector(projective)
        for projective in projectives
    ]
    finite_at = resolution.finite_at_projective
    if finite_at is None:
        if len(projectives) != term + 1 or not any(multiplicities[-1]):
            raise RuntimeError(
                "GSZ did not return the required nonzero terminal projective"
            )
        return {
            "simple_index": simple,
            "status": "projective_dimension_at_least_term",
            "projective_dimension_lower_bound": term,
            "finite_at_projective": None,
            "projective_term_multiplicity_vectors": multiplicities,
            "terminal_projective_multiplicity_vector": multiplicities[-1],
            "seconds": time.perf_counter() - started,
        }
    finite_at = int(finite_at)
    if not 1 <= finite_at <= term or len(projectives) != finite_at:
        raise RuntimeError("GSZ finite-resolution boundary changed")
    return {
        "simple_index": simple,
        "status": "finite_projective_dimension",
        "projective_dimension": finite_at - 1,
        "finite_at_projective": finite_at,
        "projective_term_multiplicity_vectors": multiplicities,
        "terminal_projective_multiplicity_vector": None,
        "seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--action-directory", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--progress", type=Path)
    parser.add_argument("--candidate-output", type=Path)
    parser.add_argument("--stop-file", type=Path)
    parser.add_argument("--start-index", type=int, default=0)
    parser.add_argument("--stop-index", type=int)
    parser.add_argument("--bound", type=int, default=5)
    args = parser.parse_args()
    if args.bound != 5:
        raise ValueError("P96 is scoped to the Claim-171 bound five")
    cover._activate_profile(P96)
    started = time.perf_counter()

    cost = json.loads(args.cost.read_text())
    profile = next(
        row for row in cost["profiles"] if row["label"] == P96.label
    )
    if (
        not profile["completed"]
        or profile["arrow_change_orbit_count"] != 62
        or len(profile["orbits"]) != 62
    ):
        raise RuntimeError("cost artifact has incompatible P96 scope")
    sources = {
        orbit: profile["orbits"][orbit - 1] for orbit in range(1, 63)
    }

    actions = []
    for orbit in range(1, 63):
        path = args.action_directory / f"action-orbit-{orbit:03d}.json"
        action = json.loads(path.read_text())
        if (
            action["complete"] is not True
            or int(action["scope"]["homogeneous_orbit"]) != orbit
        ):
            raise RuntimeError(f"incompatible action shard: {path}")
        actions.append((path, action))
    work = [
        (orbit, row)
        for orbit, (_path, action) in enumerate(actions, start=1)
        for row in action["qpa_residual_filtered_orbits"]
    ]
    total_work = len(work)
    stop_index = total_work if args.stop_index is None else args.stop_index
    if not 0 <= args.start_index <= stop_index <= total_work:
        raise ValueError("the requested work interval is invalid")
    selected = work[args.start_index:stop_index]
    term = args.bound + 1
    closures = collections.Counter()
    closure_weights = collections.Counter()
    rows = []
    orbit_data = {}

    def make_output(*, complete: bool, candidate_found: bool):
        return {
            "schema": "rank-two-dimension25-p96-gf2-gsz-v1",
            "status": (
                "verified-computationally"
                if complete or candidate_found
                else "pilot"
            ),
            "complete": complete,
            "candidate_found": candidate_found,
            "scope": {
                "label": P96.label,
                "field": "GF(2)",
                "global_dimension_bound": args.bound,
            },
            "sources": {
                "cost": str(args.cost),
                "actions": [str(path) for path, _action in actions],
            },
            "work": {
                "total_classes": total_work,
                "start_index": args.start_index,
                "stop_index": stop_index,
                "selected_classes": len(selected),
                "checked_classes": len(rows),
                "selected_raw_tail_weight": sum(
                    int(row["raw_tail_weight"]) for _orbit, row in selected
                ),
                "checked_raw_tail_weight": sum(
                    int(row["raw_tail_weight"]) for row in rows
                ),
            },
            "counts": {
                "closure_class_distribution": dict(sorted(closures.items())),
                "closure_raw_tail_weight_distribution": dict(
                    sorted(closure_weights.items())
                ),
            },
            "rows": rows,
            "software": {
                "python": platform.python_version(),
                "qpa_python_binding": str(Path(qpa.__file__).resolve()),
                "qpa_engine": f"qpa-rust {version('qpa-rust')}",
            },
            "conventions": {
                "field": "GF(2)",
                "arrow_counts_by_source": list(P96.arrows),
                "path_multiplication": "left-to-right",
                "qpa_module_side": "right",
                "resolution_algorithm": (
                    "QPA ProjectiveResolutionFpPathAlgebraModule / "
                    "minimal GSZ resolution"
                ),
                "global_dimension_bound": args.bound,
                "terminal_projective_degree": term,
                "vertex_indices": "QPA one-based",
            },
            "seconds": time.perf_counter() - started,
            "command": "uv run python " + shlex.join(sys.argv),
        }

    for local_index, (orbit, filtered) in enumerate(selected):
        if args.stop_file is not None and args.stop_file.exists():
            output = make_output(complete=False, candidate_found=False)
            output["externally_stopped"] = True
            args.output.write_text(json.dumps(output, indent=2) + "\n")
            return
        class_started = time.perf_counter()
        if orbit not in orbit_data:
            source = sources[orbit]
            minimal = freeze_minimal(source["minimal_relation_layers"])
            slots = tuple(
                cover.MultiTailSlot(**row)
                for row in source["full_multi_jump"]["tail_slots"]
            )
            orbit_data[orbit] = (minimal, slots)
        minimal, slots = orbit_data[orbit]
        tail = int(filtered["representative_tail"])
        relations = cover.filtered_relation_components(minimal, slots, tail)
        quotient = cover.gf2_bipartite_qpa_quotient(
            relations,
            P96.arrows,
            names_by_start=P96.arrow_names,
        )
        structure, _signature = cover.validate_flat_target_structure(
            quotient,
            relations,
            P96.layers,
        )
        if not cover.is_exact_target(structure, P96.layers):
            raise RuntimeError("filtered representative lost P96 structure")
        generators = tuple(quotient.generators)
        if len(generators) != 7:
            raise RuntimeError("P96 QPA generator count changed")
        expected_names = ("x0", "x1", "x2", "y0", "y1")
        if not all(
            str(generator).endswith(f"*{name}]")
            for generator, name in zip(generators[2:], expected_names)
        ):
            raise RuntimeError(f"unexpected QPA arrow order: {generators}")

        simple_rows = [
            simple_resolution(
                quotient,
                generators[5:7],
                simple=1,
                term=term,
            )
        ]
        if simple_rows[0]["status"] == "finite_projective_dimension":
            simple_rows.append(
                simple_resolution(
                    quotient,
                    generators[2:5],
                    simple=0,
                    term=term,
                )
            )
        finite = (
            len(simple_rows) == 2
            and all(
                row["status"] == "finite_projective_dimension"
                for row in simple_rows
            )
        )
        closure = (
            "candidate_global_dimension_"
            + str(max(row["projective_dimension"] for row in simple_rows))
            if finite
            else "global_dimension_greater_than_5"
        )
        weight = int(filtered["raw_tail_weight"])
        closures[closure] += 1
        closure_weights[closure] += weight
        rows.append(
            {
                "work_index": args.start_index + local_index,
                "homogeneous_orbit": orbit,
                "filtered_orbit": int(filtered["filtered_orbit"]),
                "representative_tail": tail,
                "raw_tail_weight": weight,
                "relation_components": cover.serialize_relations(relations),
                "structure": structure,
                "simple_resolutions": simple_rows,
                "closure": closure,
                "seconds": time.perf_counter() - class_started,
            }
        )
        candidate_found = closure.startswith("candidate_global_dimension_")
        progress = make_output(
            complete=False,
            candidate_found=candidate_found,
        )
        if args.progress is not None:
            args.progress.write_text(json.dumps(progress, indent=2) + "\n")
        print(
            json.dumps(
                {
                    "work": args.start_index + local_index + 1,
                    "total": total_work,
                    "orbit": orbit,
                    "filtered_orbit": filtered["filtered_orbit"],
                    "closure": closure,
                    "seconds": rows[-1]["seconds"],
                }
            ),
            flush=True,
        )
        if candidate_found:
            args.output.write_text(json.dumps(progress, indent=2) + "\n")
            if args.candidate_output is not None:
                args.candidate_output.write_text(
                    json.dumps(
                        {
                            "schema": P96.candidate_schema,
                            "status": "verified-computationally",
                            "candidate": rows[-1],
                            "stopped_immediately": True,
                        },
                        indent=2,
                    )
                    + "\n"
                )
            if args.stop_file is not None:
                args.stop_file.write_text(
                    json.dumps(
                        {
                            "candidate_work_index": (
                                args.start_index + local_index
                            ),
                            "artifact": str(args.output),
                        },
                        indent=2,
                    )
                    + "\n"
                )
            return

    output = make_output(complete=True, candidate_found=False)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2), flush=True)


if __name__ == "__main__":
    main()

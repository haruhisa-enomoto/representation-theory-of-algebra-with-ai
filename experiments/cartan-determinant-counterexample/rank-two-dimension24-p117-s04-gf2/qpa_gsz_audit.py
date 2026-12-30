#!/usr/bin/env python3
"""Audit P117 residuals through QPA's minimal GSZ resolutions.

For a bound `b`, a nonzero degree-`b+1` projective in the minimal resolution
of a simple proves projective dimension greater than `b`.  This avoids
materializing the usually much larger syzygy module while staying inside
QPA's source-faithful projective-resolution algorithm.
"""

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


ROOT = next(
    parent
    for parent in Path(__file__).resolve().parents
    if (parent / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROWS,
    all_same_parity_tail_slots,
    assert_target_structure,
    build_qpa_quotient,
    deserialize_signature,
    filtered_relation_components,
    qpa_structure,
)


LABEL = "D24-S04-(2,2)-P117"
EXPECTED_ORBITS = set(range(1, 130))


def projective_multiplicity_vector(projective):
    vertices = tuple(projective.vertex_indices)
    return [vertices.count(1), vertices.count(2)]


def simple_resolution(quotient, arrows, *, simple, term):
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--action-directory", required=True, type=Path)
    parser.add_argument("--action-prefix", default="filtered-orbit")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--progress", type=Path)
    parser.add_argument("--resume-from", type=Path)
    parser.add_argument("--stop-file", type=Path)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--start-index", type=int, default=0)
    parser.add_argument("--stop-index", type=int)
    args = parser.parse_args()
    if args.bound < 0:
        raise ValueError("--bound must be nonnegative")

    started = time.perf_counter()
    census = json.loads(args.census.read_text())
    if census["label"] != LABEL or not census["complete"]:
        raise RuntimeError("census has incompatible S04 P117 scope")
    census_by_orbit = {
        int(row["homogeneous_orbit"]): row for row in census["orbits"]
    }
    action_rows = []
    for orbit in range(1, 130):
        path = args.action_directory / f"{args.action_prefix}{orbit}.json"
        action = json.loads(path.read_text())
        if (
            not action["complete"]
            or int(action["homogeneous_orbit"]) != orbit
            or Path(action["sources"]["census"]).resolve()
            != args.census.resolve()
        ):
            raise RuntimeError(
                f"filtered action orbit {orbit} has incompatible scope"
            )
        action_rows.append((path, action))
    if {int(row[1]["homogeneous_orbit"]) for row in action_rows} != (
        EXPECTED_ORBITS
    ):
        raise RuntimeError("the filtered action set is incomplete")

    work = [
        (int(action["homogeneous_orbit"]), filtered)
        for _path, action in action_rows
        for filtered in action["qpa_residual_filtered_orbits"]
    ]
    total_work = len(work)
    stop_index = total_work if args.stop_index is None else args.stop_index
    if not 0 <= args.start_index <= stop_index <= total_work:
        raise ValueError("the requested work-index interval is invalid")
    selected = work[args.start_index:stop_index]
    term = args.bound + 1
    orbit_data = {}

    rows = []
    closures = collections.Counter()
    closure_weights = collections.Counter()
    if args.resume_from is not None:
        resume = json.loads(args.resume_from.read_text())
        if (
            resume["schema"] != "d24-p117-s04-gf2-gsz-qpa-v1"
            or resume["candidate_found"]
            or int(resume["work"]["total_classes"]) != total_work
            or int(resume["work"]["start_index"]) != args.start_index
            or int(resume["work"]["stop_index"]) != stop_index
            or int(resume["conventions"]["global_dimension_bound"])
            != args.bound
        ):
            raise RuntimeError("resume artifact has incompatible GSZ scope")
        rows = list(resume["rows"])
        if len(rows) > len(selected):
            raise RuntimeError("resume prefix exceeds the selected shard")
        for local_index, row in enumerate(rows):
            orbit, filtered = selected[local_index]
            if (
                int(row["work_index"]) != args.start_index + local_index
                or int(row["homogeneous_orbit"]) != orbit
                or int(row["filtered_orbit"])
                != int(filtered["filtered_orbit"])
                or int(row["representative_tail"])
                != int(filtered["representative_tail"])
                or int(row["raw_tail_weight"])
                != int(filtered["raw_tail_weight"])
                or row["closure"]
                != f"global_dimension_greater_than_{args.bound}"
            ):
                raise RuntimeError(
                    f"resume row {local_index + 1} is not the exact prefix"
                )
            closures[row["closure"]] += 1
            closure_weights[row["closure"]] += int(row["raw_tail_weight"])

    def make_output(*, complete, candidate_found, externally_stopped=False):
        return {
            "schema": "d24-p117-s04-gf2-gsz-qpa-v1",
            "status": (
                "verified-computationally"
                if complete or candidate_found
                else "pilot"
            ),
            "complete": complete,
            "candidate_found": candidate_found,
            "externally_stopped": externally_stopped,
            "outcome": (
                "candidate_found"
                if candidate_found
                else (
                    f"exact_shard_exclusion_for_global_dimension_at_most_{args.bound}"
                    if complete
                    else "incomplete_or_peer_candidate_stop"
                )
            ),
            "scope": (
                f"QPA minimal GSZ degree-{term} audit on {len(rows)} of "
                f"{len(selected)} selected S04 P117 classes"
            ),
            "sources": {
                "census": str(args.census),
                "actions": [str(path) for path, _row in action_rows],
            },
            "work": {
                "total_classes": total_work,
                "start_index": args.start_index,
                "stop_index": stop_index,
                "selected_classes": len(selected),
                "checked_classes": len(rows),
                "selected_raw_tail_weight": sum(
                    int(filtered["raw_tail_weight"])
                    for _orbit, filtered in selected
                ),
                "checked_raw_tail_weight": sum(
                    int(row["raw_tail_weight"]) for row in rows
                ),
            },
            "software": {
                "python": platform.python_version(),
                "qpa_python_binding": str(Path(qpa.__file__).resolve()),
                "qpa_engine": f"qpa-rust {version('qpa-rust')}",
            },
            "conventions": {
                "field": "GF(2)",
                "arrow_counts": list(ARROWS),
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
            "counts": {
                "closure_class_distribution": dict(sorted(closures.items())),
                "closure_raw_tail_weight_distribution": dict(
                    sorted(closure_weights.items())
                ),
            },
            "rows": rows,
            "seconds": time.perf_counter() - started,
            "command": "uv run python " + shlex.join(sys.argv),
        }

    for local_index, (orbit, filtered) in enumerate(
        selected[len(rows):],
        start=len(rows),
    ):
        if args.stop_file is not None and args.stop_file.exists():
            output = make_output(
                complete=False,
                candidate_found=False,
                externally_stopped=True,
            )
            args.output.write_text(json.dumps(output, indent=2) + "\n")
            if args.progress is not None:
                args.progress.write_text(json.dumps(output, indent=2) + "\n")
            return

        class_started = time.perf_counter()
        if orbit not in orbit_data:
            source = census_by_orbit[orbit]
            signature = (
                *deserialize_signature(source["signature"]),
                ((), ()),
            )
            minimal = gf2_minimal_bipartite_relation_layers(
                signature,
                ARROWS,
            )
            slots = all_same_parity_tail_slots(signature, minimal)
            orbit_data[orbit] = (minimal, slots)
        minimal, slots = orbit_data[orbit]
        tail = int(filtered["representative_tail"])
        quotient = build_qpa_quotient(minimal, slots, tail)
        structure = qpa_structure(quotient)
        assert_target_structure(structure, expected_loewy_length=7)
        generators = tuple(quotient.generators)
        if len(generators) != 6:
            raise RuntimeError("the expected two vertices and four arrows changed")
        if not all(
            str(value).endswith(f"*{name}]")
            for value, name in zip(
                generators[2:],
                ("a", "b", "c", "d"),
            )
        ):
            raise RuntimeError(
                f"unexpected arrow-generator order: {generators}"
            )

        simple_rows = [
            simple_resolution(
                quotient,
                generators[2:4],
                simple=0,
                term=term,
            )
        ]
        if simple_rows[0]["status"] == "finite_projective_dimension":
            simple_rows.append(
                simple_resolution(
                    quotient,
                    generators[4:6],
                    simple=1,
                    term=term,
                )
            )
        finite = all(
            row["status"] == "finite_projective_dimension"
            for row in simple_rows
        ) and len(simple_rows) == 2
        closure = (
            f"candidate_global_dimension_{max(row['projective_dimension'] for row in simple_rows)}"
            if finite
            else f"global_dimension_greater_than_{args.bound}"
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
                "structural_residual_raw_tails": filtered[
                    "structural_residual_raw_tails"
                ],
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in filtered_relation_components(
                        minimal,
                        slots,
                        tail,
                    )
                ],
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
            f"GSZ {args.start_index + local_index + 1}/{total_work} "
            f"orbit={orbit} class={filtered['filtered_orbit']} {closure}",
            file=sys.stderr,
            flush=True,
        )
        if candidate_found:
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
            args.output.write_text(json.dumps(progress, indent=2) + "\n")
            print(json.dumps(progress["counts"], indent=2))
            return

    output = make_output(complete=True, candidate_found=False)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    if args.progress is not None:
        args.progress.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()

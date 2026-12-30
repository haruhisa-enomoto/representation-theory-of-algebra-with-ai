#!/usr/bin/env python3
"""Escalation E-1: rerun undecided GS-1 rows at deeper bound and cap.

Reads a merged stratum data file, rebuilds each undecided presentation from
its recorded key, and reruns the two-sided verdict with the requested bound
and dimension cap.  Emits an escalation record with the reclassification.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    gorenstein_symmetry_verdict,
    recheck_candidate,
)

_SPEC = importlib.util.spec_from_file_location(
    "stratum1",
    Path(__file__).with_name("stratum1-two-vertex-three-arrow-loewy4-gf2.py"),
)
stratum1 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(stratum1)


def rebuild_choices(key, spaces):
    choice2 = {
        tuple(component): frozenset(members)
        for (component, members) in key[0]
    }
    choice3 = {
        tuple(component): frozenset(members)
        for (component, members) in key[1]
    }
    if set(choice2) != set(spaces[2]) or set(choice3) != set(spaces[3]):
        raise ValueError("key components do not match the quiver spaces")
    return choice2, choice3


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--bound", type=int, default=16)
    parser.add_argument("--cap", type=int, default=1500)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--exclude-double-capped", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()

    source = json.loads(arguments.data.read_text())
    quiver_name = source["quiver"]
    configuration = stratum1.QUIVERS[quiver_name]
    arrows = configuration["arrows"]
    stratum1._OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
    spaces = stratum1.build_spaces(arrows)
    quiver = qpa.Quiver.indexed(
        2, [(s, t, n) for n, s, t in arrows]
    )
    parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}

    undecided = [
        row for row in source["rows"] if row["status"] == "undecided"
    ]
    if arguments.exclude_double_capped:
        undecided = [
            row
            for row in undecided
            if not (
                row["left_stop_reason"] == "dimension_cap"
                and row["right_stop_reason"] == "dimension_cap"
            )
        ]
    undecided = undecided[arguments.shard_index :: arguments.shard_count]
    counters = Counter()
    rows = []
    candidates = []
    started = time.time()
    for row in undecided:
        choice2, choice3 = rebuild_choices(row["key"], spaces)
        algebra = stratum1.build_algebra(
            parent, generators, spaces, choice2, choice3
        )
        verdict = gorenstein_symmetry_verdict(
            algebra, bound=arguments.bound, dimension_cap=arguments.cap
        )
        counters[f"escalated_{verdict.status}"] += 1
        record = {
            "key": row["key"],
            "algebra_dimension": row["algebra_dimension"],
            "status": verdict.status,
            "left_selfinjective_dimension": verdict.left_id,
            "right_selfinjective_dimension": verdict.right_id,
            "left_stop_reason": verdict.left_run.stop_reason,
            "right_stop_reason": verdict.right_run.stop_reason,
            "left_final_syzygy_dimension": (
                sum(verdict.left_run.steps[-1]) if verdict.left_run.steps else 0
            ),
            "right_final_syzygy_dimension": (
                sum(verdict.right_run.steps[-1])
                if verdict.right_run.steps
                else 0
            ),
        }
        if verdict.status == "counterexample_candidate":
            recheck = recheck_candidate(algebra, verdict, extra_depth=24)
            record["recheck"] = recheck.to_dict()
            record["verdict_detail"] = verdict.to_dict()
            candidates.append(record)
            print("CANDIDATE:", json.dumps(record), flush=True)
        rows.append(record)
        if len(rows) % 25 == 0:
            print(
                f"[{quiver_name} E1 shard {arguments.shard_index}] "
                f"{len(rows)}/{len(undecided)} "
                f"{dict(counters)}",
                flush=True,
            )
    summary = {
        "schema": "gorenstein-symmetry-escalation1-gf2-v1",
        "source_data": str(arguments.data),
        "quiver": quiver_name,
        "field": "GF(2)",
        "engine": source["engine"],
        "syzygy_bound": arguments.bound,
        "syzygy_dimension_cap": arguments.cap,
        "shard": {
            "index": arguments.shard_index,
            "count": arguments.shard_count,
        },
        "counters": dict(sorted(counters.items())),
        "candidates": candidates,
        "elapsed_seconds": round(time.time() - started, 2),
        "rows": rows,
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary["counters"], indent=1))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Resolve only the surviving presentations in the graded-Euler output."""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform
import sys
import time

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import gorenstein_symmetry_verdict

QUIVERS = {
    "C2L": [(1, 2, "a"), (2, 1, "b"), (1, 1, "x")],
    "K2R": [(1, 2, "a"), (1, 2, "c"), (2, 1, "b")],
}


def build(row):
    arrows = QUIVERS[row["quiver"]]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver.indexed(2, arrows))
    generators = {label: parent.generator(label) for _, _, label in arrows}

    def word(labels):
        result = generators[labels[0]]
        for label in labels[1:]:
            result = result * generators[label]
        return result

    relations = []
    for degree in (2, 3):
        for block in row[f"relations_degree_{'two' if degree == 2 else 'three'}"]:
            for terms in block["basis"]:
                assert terms and all(len(term) == degree for term in terms)
                relation = word(terms[0])
                for term in terms[1:]:
                    relation = relation + word(term)
                relations.append(relation)
    paths = [(vertex, ()) for vertex in (1, 2)]
    for _ in range(4):
        paths = [(target, labels + (label,)) for vertex, labels in paths
                 for source, target, label in arrows if source == vertex]
    relations.extend(word(labels) for _, labels in paths)
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == row["dimension"]
    actual_cartan = [list(module.dimension_vector) for module in algebra.indecomposable_projectives()]
    assert actual_cartan == row["cartan"]
    return algebra


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--bound", type=int, default=6)
    parser.add_argument("--dimension-cap", type=int, default=120)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    assert source["scope"]["field"] == "GF(2)"
    assert source["scope"]["graded_euler_only"]
    rows = []
    started = time.monotonic()
    payload = {
        "schema_version": 1,
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": {"package": "qpa-rust", "version": version("qpa-rust"), "python": platform.python_version()},
        "scope": {"field": "GF(2)", "input": str(args.input), "bound": args.bound,
                  "dimension_cap": args.dimension_cap, "module_side": "right modules on A and its opposite"},
        "invocation": ["uv", "run", "python", *sys.argv],
        "rows": rows,
        "complete": False,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    for index, row in enumerate(source["rows"]):
        if row["graded_euler_profile"] != "unobstructed":
            continue
        algebra = build(row)
        verdict = gorenstein_symmetry_verdict(algebra, bound=args.bound, dimension_cap=args.dimension_cap)
        rows.append({"source_index": index, "presentation": row, "verdict": verdict.to_dict()})
        args.out.write_text(json.dumps(payload, indent=2) + "\n")
        print(index, row["quiver"], row["dimension"], verdict.status, verdict.left_id, verdict.right_id, flush=True)
        if verdict.status == "counterexample_candidate":
            raise RuntimeError("candidate asymmetry: stop for independent verification")
    payload["complete"] = True
    payload["elapsed_seconds"] = round(time.monotonic() - started, 3)
    args.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"completed {len(rows)} surviving presentations", flush=True)


if __name__ == "__main__":
    main()

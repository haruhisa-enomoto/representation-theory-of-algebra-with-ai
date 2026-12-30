"""Scan exact tensor-square capacity across amalgamated RS symmetry classes."""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
RELATIONS_PATH = HERE / "rs_exact_relations.py"
EXPORT_PATH = HERE / "export_tensor_graph.py"


def load(name, path):
    specification = importlib.util.spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(specification)
    sys.modules[name] = module
    specification.loader.exec_module(module)
    return module


relations = load("rs_tensor_scan_relations", RELATIONS_PATH)
exporter = load("rs_tensor_scan_exporter", EXPORT_PATH)


def write_dimacs(path, vertex_count, edges):
    with path.open("w", encoding="utf-8") as stream:
        stream.write(f"p edge {vertex_count} {len(edges)}\n")
        for left, right in edges:
            stream.write(f"e {left} {right}\n")


def solve(path, target, threads, split_depth, solver):
    completed = subprocess.run(
        [str(solver), str(path), str(target), str(threads), str(split_depth)],
        check=True,
        capture_output=True,
        text=True,
    )
    result_line = next(
        line for line in completed.stdout.splitlines() if line.startswith("found=")
    )
    fields = dict(field.split("=", 1) for field in result_line.split())
    clique_line = next(
        (line for line in completed.stdout.splitlines() if line.startswith("clique=")),
        None,
    )
    return {
        "candidate": fields["found"] == "true",
        "nodes": int(fields["nodes"]),
        "seconds": float(fields["seconds"]),
        "clique": clique_line,
        "solver_stderr": completed.stderr.strip(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arms", type=int, choices=(2, 3, 4), required=True)
    parser.add_argument("--bound", type=int)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--split-depth", type=int, default=2)
    parser.add_argument("--solver", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    bound = args.bound if args.bound is not None else (4 if args.arms == 4 else 5)
    parameter_sets = relations.source.parameters_probe.orbit_representatives(args.arms)
    rows = []
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="rs-tensor-") as temporary:
        graph_path = Path(temporary) / "graph.clq"
        for position, parameters in enumerate(parameter_sets, start=1):
            row_started = time.monotonic()
            relation = relations.analyze(args.arms, parameters, bound)
            graphs = {}
            for separation in ("dimension", "none"):
                words, edges = exporter.build_graph(relation, separation)
                if separation == "none" and len(edges) == graphs["dimension"]["edges"]:
                    graphs[separation] = {
                        **graphs["dimension"],
                        "same_as_dimension_graph": True,
                    }
                    continue
                write_dimacs(graph_path, len(words), edges)
                decision = solve(
                    graph_path,
                    relation["threshold"],
                    args.threads,
                    args.split_depth,
                    args.solver.resolve(),
                )
                graphs[separation] = {
                    "vertices": len(words),
                    "edges": len(edges),
                    "same_as_dimension_graph": False,
                    **decision,
                }
            row = {
                key: relation[key]
                for key in (
                    "parameters",
                    "algebra_dimension",
                    "target_rank",
                    "threshold",
                    "raw_indec",
                    "candidate_types",
                    "certified_elementary_types",
                    "unresolved",
                    "positive_edges_including_diagonal",
                    "strong_edges",
                )
            }
            row["graphs"] = graphs
            row["seconds"] = round(time.monotonic() - row_started, 6)
            rows.append(row)
            print(json.dumps({
                "case": f"{position}/{len(parameter_sets)}",
                "parameters": row["parameters"],
                "elementary": row["certified_elementary_types"],
                "positive": row["positive_edges_including_diagonal"],
                "strong": row["strong_edges"],
                "dimension_edges": graphs["dimension"]["edges"],
                "dimension_candidate": graphs["dimension"]["candidate"],
                "unrestricted_edges": graphs["none"]["edges"],
                "unrestricted_candidate": graphs["none"]["candidate"],
                "seconds": row["seconds"],
            }, sort_keys=True), flush=True)
            if graphs["dimension"]["candidate"]:
                print("CERTIFIABLE-RS-TENSOR-CANDIDATE", flush=True)
                break
    result = {
        "field": "GF(2)",
        "arms": args.arms,
        "rank": args.arms + 2,
        "module_dimension_bound": bound,
        "symmetry_classes": len(parameter_sets),
        "completed_classes": len(rows),
        "dimension_candidates": sum(row["graphs"]["dimension"]["candidate"] for row in rows),
        "unrestricted_candidates": sum(row["graphs"]["none"]["candidate"] for row in rows),
        "seconds": round(time.monotonic() - started, 6),
        "rows": rows,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({key: value for key, value in result.items() if key != "rows"}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Substitute the degree-eight flat graph and audit degree-nine flatness."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from _shared import (  # noqa: E402
    add_output_dir_argument,
    degree7_tail_expressions,
    read_json,
    substitute_tail_expressions,
    symbolic_residual_core,
    write_json,
)
from fixture import source_block  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    args = parser.parse_args()
    started = time.perf_counter()
    degree7 = read_json(args.output_dir, "degree7_active_enum.json")
    graph = read_json(args.output_dir, "degree7_graph.json")
    degree8 = read_json(args.output_dir, "degree8_symbolic_core.json")
    tail_expressions, parameter_count, layout = degree7_tail_expressions(
        degree7,
        graph,
    )
    if parameter_count != degree8["core"]["parameter_count"]:
        raise RuntimeError("the degree-eight parameter layout changed")
    parameterization = degree8["flat_parameterization"]
    parameter_expressions = tuple(
        tuple(row)
        for row in parameterization["original_parameter_expressions"]
    )
    substituted = substitute_tail_expressions(
        tail_expressions,
        parameter_expressions,
    )
    core = symbolic_residual_core(
        degree=9,
        tail_expressions=substituted,
        parameter_count=parameterization["final_parameter_count"],
    )
    output = {
        "schema": "p9666-orbit2-degree9-symbolic-core-v1",
        "source": source_block(),
        "source_degree8_schema": degree8["schema"],
        "source_layout": layout,
        "substituted_parameter_count": (
            parameterization["final_parameter_count"]
        ),
        "core": core,
        "seconds": time.perf_counter() - started,
    }
    path = write_json(args.output_dir, "degree9_symbolic_core.json", output)
    print(path)


if __name__ == "__main__":
    main()

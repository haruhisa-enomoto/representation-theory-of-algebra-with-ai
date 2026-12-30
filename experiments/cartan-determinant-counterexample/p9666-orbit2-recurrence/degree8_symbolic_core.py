#!/usr/bin/env python3
"""Compute the exact orbit-2 degree-eight symbolic residual rank core."""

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
    flat_parameterization,
    read_json,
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
    tail_expressions, parameter_count, layout = degree7_tail_expressions(
        degree7,
        graph,
    )
    core = symbolic_residual_core(
        degree=8,
        tail_expressions=tail_expressions,
        parameter_count=parameter_count,
    )
    parameterization = flat_parameterization(core)
    output = {
        "schema": "p9666-orbit2-degree8-symbolic-core-v1",
        "source": source_block(),
        "layout": layout,
        "core": core,
        "flat_parameterization": parameterization,
        "seconds": time.perf_counter() - started,
    }
    path = write_json(args.output_dir, "degree8_symbolic_core.json", output)
    print(path)


if __name__ == "__main__":
    main()

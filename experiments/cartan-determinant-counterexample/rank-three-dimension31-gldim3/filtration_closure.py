#!/usr/bin/env python3
"""Run the maintained fixed-Betti closure on the D31 terminal audit."""

from __future__ import annotations

import argparse
import importlib.util
import json
import shlex
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
D30_PATH = (
    ROOT
    / "experiments/cartan-determinant-counterexample"
    / "rank-three-dimension30-gldim3"
    / "filtration_closure.py"
)


def load_closure_implementation():
    spec = importlib.util.spec_from_file_location(
        "canonical_d30_filtration_closure_for_d31",
        D30_PATH,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load the maintained filtration closure")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args, _unknown = parser.parse_known_args()

    canonical = load_closure_implementation()
    canonical.main()

    output = json.loads(args.output.read_text())
    output["schema"] = "rank-three-dimension31-gldim3-filtration-closure-v1"
    output["scope"] = output["scope"].replace(
        "dimension-30",
        "dimension-31",
    )
    output["conclusion"] = output["conclusion"].replace(
        "dimension-30",
        "dimension-31",
    )
    output["versions"]["d31_reused_implementation"] = str(D30_PATH)
    output["command"] = "uv run python " + shlex.join(sys.argv)
    args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()

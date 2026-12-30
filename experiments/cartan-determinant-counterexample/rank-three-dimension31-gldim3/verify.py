#!/usr/bin/env python3
"""Replay the maintained D30 cross-artifact verifier on the D31 chain."""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
D30_PATH = (
    ROOT
    / "experiments/cartan-determinant-counterexample"
    / "rank-three-dimension30-gldim3"
    / "verify.py"
)


def load_verifier():
    spec = importlib.util.spec_from_file_location(
        "canonical_d30_verifier_for_d31",
        D30_PATH,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load the maintained D30 verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.DIMENSION = 31
    return module


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args, _unknown = parser.parse_known_args()

    canonical = load_verifier()
    with contextlib.redirect_stdout(io.StringIO()):
        canonical.main()

    output = json.loads(args.output.read_text())
    output["schema"] = "rank-three-dimension31-gldim3-verification-v1"
    output["scope"] = output["scope"].replace(
        "dimension-30",
        "dimension-31",
    )
    output["conclusion"] = output["conclusion"].replace(
        "dimension-30",
        "dimension-31",
    )
    output["software"]["d31_reused_verifier"] = str(D30_PATH)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()

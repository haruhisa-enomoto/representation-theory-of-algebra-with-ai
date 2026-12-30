#!/usr/bin/env python3
"""Check one closed boundedness fixture through the Python QPA boundary.

The fixture is the rank-two Kronecker-return algebra with two arrows
``a,b: 1 -> 2``, one arrow ``c: 2 -> 1``, and every quadratic path zero.
It is mask ``f`` in the durable Rust-QPA stratum through module dimension six.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import asdict, dataclass
from importlib.metadata import version
from pathlib import Path

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    SyzygyClosureCheck,
    mutually_orthogonal,
    self_orthogonal_closure,
)


DEFAULT_REFERENCE = (
    REPOSITORY_ROOT
    / "data/boundedness-counterexample/rank2-kronecker-return-rad3-through-dimension-6.tsv"
)


@dataclass(frozen=True)
class FixtureResult:
    mask: str
    quadratic_dimension: int
    algebra_dimension: int
    indecomposables: int
    self_orthogonal: int
    unresolved: int
    compatible_pairs: int
    compatible_triples: int


def build_algebra() -> qpa.QuiverAlgebra:
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [
            ("v1", "v2", "a"),
            ("v1", "v2", "b"),
            ("v2", "v1", "c"),
        ],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a = parent.generator("a")
    b = parent.generator("b")
    c = parent.generator("c")
    quotient = parent.quotient([a * c, b * c, c * a, c * b])
    if quotient.dimension() != "5":
        raise RuntimeError(f"expected algebra dimension 5, got {quotient.dimension()}")
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def run_fixture(maximum_module_dimension: int, type_bound: int) -> FixtureResult:
    algebra = build_algebra()
    modules = algebra.all_indec_modules_of_length_at_most(maximum_module_dimension)
    closures: dict[int, SyzygyClosureCheck] = {}
    unresolved = 0

    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1

    compatible: set[tuple[int, int]] = set()
    certified = list(closures)
    for position, left in enumerate(certified):
        for right in certified[position + 1 :]:
            if mutually_orthogonal(
                modules[left], closures[left], modules[right], closures[right]
            ):
                compatible.add((left, right))

    compatible_triples = 0
    for left_position, left in enumerate(certified):
        for middle_position, middle in enumerate(certified[left_position + 1 :]):
            if (left, middle) not in compatible:
                continue
            for right in certified[left_position + middle_position + 2 :]:
                if (left, right) in compatible and (middle, right) in compatible:
                    compatible_triples += 1

    return FixtureResult(
        mask="f",
        quadratic_dimension=0,
        algebra_dimension=5,
        indecomposables=len(modules),
        self_orthogonal=len(certified),
        unresolved=unresolved,
        compatible_pairs=len(compatible),
        compatible_triples=compatible_triples,
    )


def load_reference(path: Path) -> FixtureResult:
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row["mask"] == "f":
                return FixtureResult(
                    mask=row["mask"],
                    quadratic_dimension=int(row["quadratic_dimension"]),
                    algebra_dimension=int(row["algebra_dimension"]),
                    indecomposables=int(row["indecomposables"]),
                    self_orthogonal=int(row["self_orthogonal"]),
                    unresolved=int(row["unresolved"]),
                    compatible_pairs=int(row["compatible_pairs"]),
                    compatible_triples=int(row["compatible_triples"]),
                )
    raise RuntimeError(f"reference mask f is missing from {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-module-dimension", type=int, default=6)
    parser.add_argument("--syzygy-type-bound", type=int, default=128)
    parser.add_argument("--reference", type=Path, default=DEFAULT_REFERENCE)
    args = parser.parse_args()

    started = time.perf_counter()
    actual = run_fixture(args.max_module_dimension, args.syzygy_type_bound)
    elapsed = time.perf_counter() - started
    reference = load_reference(args.reference)
    matches = actual == reference

    print(
        json.dumps(
            {
                "engine": "qpa-rust Python binding",
                "engine_version": version("qpa-rust"),
                "field": "GF(2)",
                "side": "right",
                "family": "rank2_kronecker_return_monomial_radical_square_zero",
                "max_module_dimension": args.max_module_dimension,
                "syzygy_type_bound": args.syzygy_type_bound,
                "actual": asdict(actual),
                "reference": asdict(reference),
                "reference_matches": matches,
                "elapsed_seconds": round(elapsed, 3),
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if matches else 1


if __name__ == "__main__":
    raise SystemExit(main())

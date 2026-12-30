#!/usr/bin/env python3
"""Restrict closed Kronecker-return modules to the local algebra k.1 + J.

For each of the 16 monomial rank-two algebras in boundedness-counterexample:6,
the experiment reconstructs all indecomposable right modules through the
requested dimension, certifies the self-orthogonal ones, and restricts those
modules along the unital inclusion ``B = k.1 + J(A) -> A``.  Restrictions that
remain indecomposable are deduplicated over B before testing all positive
self- and cross-Ext groups.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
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
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


DEFAULT_REFERENCE = (
    REPOSITORY_ROOT
    / "data/boundedness-counterexample/rank2-kronecker-return-rad3-through-dimension-6.tsv"
)
QUADRATIC_LABELS = ("ac", "bc", "ca", "cb")


@dataclass(frozen=True)
class Arrow:
    label: str
    source: str
    target: str
    element: qpa.AlgebraElement


@dataclass(frozen=True)
class ReferenceRow:
    indecomposables: int
    self_orthogonal: int
    unresolved: int


@dataclass(frozen=True)
class RestrictionRow:
    mask: str
    original_algebra_dimension: int
    local_algebra_dimension: int
    original_indecomposables: int
    original_self_orthogonal: int
    original_unresolved: int
    restricted_occurrences: int
    restricted_indecomposable_occurrences: int
    restricted_decomposable_occurrences: int
    restricted_isomorphism_types: int
    restricted_self_orthogonal_types: int
    restricted_unresolved_types: int
    compatible_pairs: int


def monomial_paths(arrows: list[Arrow], length: int) -> list[tuple[str, qpa.AlgebraElement]]:
    paths = [(arrow.label, arrow.target, arrow.element) for arrow in arrows]
    for _ in range(1, length):
        extended: list[tuple[str, str, qpa.AlgebraElement]] = []
        for label, target, element in paths:
            for arrow in arrows:
                if target == arrow.source:
                    extended.append(
                        (label + arrow.label, arrow.target, element * arrow.element)
                    )
        paths = extended
    return [(label, element) for label, _, element in paths]


def build_original_algebra(mask: int) -> qpa.QuotientAlgebra:
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v1", "v2"],
            [
                ("v1", "v2", "a"),
                ("v1", "v2", "b"),
                ("v2", "v1", "c"),
            ],
        ),
    )
    arrows = [
        Arrow("a", "v1", "v2", parent.generator("a")),
        Arrow("b", "v1", "v2", parent.generator("b")),
        Arrow("c", "v2", "v1", parent.generator("c")),
    ]
    quadratics = monomial_paths(arrows, 2)
    if tuple(label for label, _ in quadratics) != QUADRATIC_LABELS:
        raise RuntimeError("unexpected Kronecker-return quadratic path order")
    relations = [
        element for index, (_, element) in enumerate(quadratics) if mask & (1 << index)
    ]
    relations.extend(element for _, element in monomial_paths(arrows, 3))
    quotient = parent.quotient(relations)
    expected_dimension = 9 - mask.bit_count()
    if quotient.dimension() != str(expected_dimension):
        raise RuntimeError(
            f"mask {mask:x}: expected original dimension {expected_dimension}, "
            f"got {quotient.dimension()}"
        )
    return quotient


def build_local_algebra(mask: int) -> qpa.QuotientAlgebra:
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v"],
            [("v", "v", label) for label in ("a", "b", "c")],
        ),
    )
    arrows = [
        Arrow(label, "v", "v", parent.generator(label)) for label in ("a", "b", "c")
    ]
    relations = []
    for label, element in monomial_paths(arrows, 2):
        inherited_index = QUADRATIC_LABELS.index(label) if label in QUADRATIC_LABELS else None
        if inherited_index is None or mask & (1 << inherited_index):
            relations.append(element)
    relations.extend(element for _, element in monomial_paths(arrows, 3))
    quotient = parent.quotient(relations)
    expected_dimension = 8 - mask.bit_count()
    if quotient.dimension() != str(expected_dimension):
        raise RuntimeError(
            f"mask {mask:x}: expected local dimension {expected_dimension}, "
            f"got {quotient.dimension()}"
        )
    return quotient


def local_inclusion(
    local: qpa.QuotientAlgebra,
    original: qpa.QuotientAlgebra,
) -> qpa.AlgebraHomomorphism:
    return qpa.AlgebraHomomorphism.quotient_to_quotient(
        local,
        original,
        [
            original.one(),
            original.generator("a"),
            original.generator("b"),
            original.generator("c"),
        ],
        generators_with_one=True,
    )


def module_signature(module: qpa.MatrixModule) -> dict[str, object]:
    matrices = []
    for matrix in module.arrow_matrices:
        matrices.append(
            [
                [entry.representative for entry in row]
                for row in matrix
            ]
        )
    return {"dimension_vector": module.dimension_vector, "arrow_matrices": matrices}


def load_reference(path: Path) -> dict[int, ReferenceRow]:
    rows: dict[int, ReferenceRow] = {}
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            rows[int(row["mask"], 16)] = ReferenceRow(
                indecomposables=int(row["indecomposables"]),
                self_orthogonal=int(row["self_orthogonal"]),
                unresolved=int(row["unresolved"]),
            )
    if set(rows) != set(range(16)):
        raise RuntimeError(f"reference does not contain exactly masks 0 through f: {path}")
    return rows


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPOSITORY_ROOT))
    except ValueError:
        return str(path)


def run_mask(
    mask: int,
    reference: ReferenceRow,
    maximum_module_dimension: int,
    type_bound: int,
    dimension_bound: int,
) -> tuple[RestrictionRow, list[dict[str, object]]]:
    original = build_original_algebra(mask)
    local = build_local_algebra(mask)
    inclusion = local_inclusion(local, original)
    original_as_quiver = qpa.QuiverAlgebra.from_quotient_algebra(original)
    modules = original_as_quiver.all_indec_modules_of_length_at_most(
        maximum_module_dimension
    )

    source_closures: dict[int, SyzygyClosureCheck] = {}
    original_unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            source_closures[index] = closure
        elif closure.status == "unresolved":
            original_unresolved += 1

    actual_reference = ReferenceRow(
        indecomposables=len(modules),
        self_orthogonal=len(source_closures),
        unresolved=original_unresolved,
    )
    if actual_reference != reference:
        raise RuntimeError(
            f"mask {mask:x}: Python source counts {actual_reference} do not match "
            f"the durable Rust row {reference}"
        )

    restricted_types: list[qpa.MatrixModule] = []
    restricted_sources: list[list[int]] = []
    indecomposable_occurrences = 0
    decomposable_occurrences = 0
    for source_index in source_closures:
        restricted = modules[source_index].restrict_scalars(inclusion)
        summands = restricted.decompose()
        if len(summands) != 1:
            decomposable_occurrences += 1
            continue
        indecomposable_occurrences += 1
        restricted = summands[0]
        existing = isomorphism_type_index(restricted_types, restricted)
        if existing is None:
            restricted_types.append(restricted)
            restricted_sources.append([source_index])
        else:
            restricted_sources[existing].append(source_index)

    local_closures: dict[int, SyzygyClosureCheck] = {}
    local_unresolved = 0
    for index, module in enumerate(restricted_types):
        closure = self_orthogonal_closure(module, type_bound, dimension_bound)
        if closure.status == "certified":
            local_closures[index] = closure
        elif closure.status == "unresolved":
            local_unresolved += 1

    candidates: list[dict[str, object]] = []
    certified = list(local_closures)
    for position, left in enumerate(certified):
        for right in certified[position + 1 :]:
            if mutually_orthogonal(
                restricted_types[left],
                local_closures[left],
                restricted_types[right],
                local_closures[right],
            ):
                candidates.append(
                    {
                        "mask": f"{mask:x}",
                        "left_type": left,
                        "right_type": right,
                        "left_source_modules": restricted_sources[left],
                        "right_source_modules": restricted_sources[right],
                        "left_syzygy_types": len(local_closures[left].types),
                        "right_syzygy_types": len(local_closures[right].types),
                        "left_module": module_signature(restricted_types[left]),
                        "right_module": module_signature(restricted_types[right]),
                    }
                )

    return (
        RestrictionRow(
            mask=f"{mask:x}",
            original_algebra_dimension=int(original.dimension() or "-1"),
            local_algebra_dimension=int(local.dimension() or "-1"),
            original_indecomposables=len(modules),
            original_self_orthogonal=len(source_closures),
            original_unresolved=original_unresolved,
            restricted_occurrences=len(source_closures),
            restricted_indecomposable_occurrences=indecomposable_occurrences,
            restricted_decomposable_occurrences=decomposable_occurrences,
            restricted_isomorphism_types=len(restricted_types),
            restricted_self_orthogonal_types=len(local_closures),
            restricted_unresolved_types=local_unresolved,
            compatible_pairs=len(candidates),
        ),
        candidates,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only-mask", type=lambda value: int(value, 16))
    parser.add_argument("--max-module-dimension", type=int, default=6)
    parser.add_argument("--syzygy-type-bound", type=int, default=128)
    parser.add_argument("--syzygy-dimension-bound", type=int, default=256)
    parser.add_argument("--reference", type=Path, default=DEFAULT_REFERENCE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.only_mask is not None and args.only_mask not in range(16):
        parser.error("--only-mask must lie between 0 and f")

    reference = load_reference(args.reference)
    masks = [args.only_mask] if args.only_mask is not None else list(range(16))
    rows = []
    candidates = []
    started = time.perf_counter()
    for mask in masks:
        mask_started = time.perf_counter()
        row, mask_candidates = run_mask(
            mask,
            reference[mask],
            args.max_module_dimension,
            args.syzygy_type_bound,
            args.syzygy_dimension_bound,
        )
        rows.append(row)
        candidates.extend(mask_candidates)
        print(
            "MASK "
            + json.dumps(asdict(row), sort_keys=True)
            + f" elapsed_seconds={time.perf_counter() - mask_started:.3f}",
            flush=True,
        )
        for candidate in mask_candidates:
            print("CANDIDATE " + json.dumps(candidate, sort_keys=True), flush=True)

    certificate = {
        "schema": "boundedness-kronecker-local-restrictions-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "side": "right",
        "source_family": "rank2_kronecker_return_monomial_radical_cube_zero",
        "local_algebra": "B = GF(2).1 + J(A)",
        "scope": {
            "masks": [f"{mask:x}" for mask in masks],
            "max_module_dimension": args.max_module_dimension,
            "source_modules": "all self-orthogonal indecomposable A-modules in the bound",
            "restricted_modules": "restrictions remaining indecomposable, deduplicated over B",
            "syzygy_type_bound": args.syzygy_type_bound,
            "syzygy_dimension_bound": args.syzygy_dimension_bound,
        },
        "reference": {
            "path": display_path(args.reference),
            "sha256": sha256(args.reference),
        },
        "rows": [asdict(row) for row in rows],
        "candidates": candidates,
    }
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(certificate, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(f"OUTPUT path={args.output}", flush=True)

    print(
        "SUMMARY "
        + json.dumps(
            {
                "processed_masks": len(rows),
                "restricted_occurrences": sum(row.restricted_occurrences for row in rows),
                "restricted_isomorphism_types": sum(
                    row.restricted_isomorphism_types for row in rows
                ),
                "restricted_self_orthogonal_types": sum(
                    row.restricted_self_orthogonal_types for row in rows
                ),
                "restricted_unresolved_types": sum(
                    row.restricted_unresolved_types for row in rows
                ),
                "compatible_pairs": len(candidates),
                "elapsed_seconds": round(time.perf_counter() - started, 3),
            },
            sort_keys=True,
        ),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

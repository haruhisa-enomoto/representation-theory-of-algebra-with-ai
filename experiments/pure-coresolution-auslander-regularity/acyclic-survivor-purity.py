#!/usr/bin/env python3
"""Test regular-coresolution purity on recorded acyclic AR survivors.

The input rows are the compact survivors from the earlier exact GF(2)
acyclic-relation census.  This script reconstructs each bound quiver in QPA,
computes the minimal injective coresolution of the regular right module, and
tests every submodule of every nonzero injective term when the term is within
the requested dimension cap.  Before enumerating mixed submodules it tests
the indecomposable injective summands separately.

This is a discovery gate, not a durable certificate generator.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import sys
from pathlib import Path

import qpa


def parse_arrows(raw: str) -> list[tuple[int, int]]:
    return [tuple(map(int, item.split("-"))) for item in raw.split(",")]


def parse_path(raw: str) -> list[int] | None:
    if raw == "-":
        return None
    return [int(item) for item in raw.split(",")]


def build_algebra(row: dict[str, str]):
    arrow_ends = parse_arrows(row["arrows"])
    vertex_count = 1 + max(max(pair) for pair in arrow_ends)
    vertices = [f"v{i}" for i in range(vertex_count)]
    arrows = [
        (f"v{source}", f"v{target}", f"a{index}")
        for index, (source, target) in enumerate(arrow_ends)
    ]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, arrows))

    def word(indices: list[int]):
        value = parent.generator(f"a{indices[0]}")
        for index in indices[1:]:
            value = value * parent.generator(f"a{index}")
        return value

    pairs = [
        ("first_path", "second_path"),
        ("third_path", "fourth_path"),
        ("fifth_path", "sixth_path"),
    ]
    relations = []
    for left_name, right_name in pairs:
        left = parse_path(row[left_name])
        right = parse_path(row[right_name])
        if left is not None:
            assert right is not None
            relations.append(word(left) + word(right))
    monomial = parse_path(row["monomial_path"])
    if monomial is not None:
        relations.append(word(monomial))
    return parent.quotient(relations)


def grade(module, regular, global_dimension: int) -> int | None:
    hom = module.hom_basis_to(regular)
    if hom is None:
        raise RuntimeError("QPA did not return a Hom basis")
    if hom:
        return 0
    for degree in range(1, global_dimension + 1):
        syzygy = module.nth_syzygy(degree - 1)
        if syzygy.ext1(regular).dimension:
            return degree
    return None


def simple_projective_dimensions(algebra, bound: int) -> list[int]:
    answer = []
    for simple in algebra.simple_modules():
        value = simple.projective_dimension(bound)
        if value is None:
            raise RuntimeError(f"simple projective dimension exceeds {bound}")
        answer.append(value)
    return answer


def test_row(row: dict[str, str], dimension_cap: int) -> str:
    algebra = build_algebra(row)
    vertex_count = len(algebra.simple_modules())
    pds = simple_projective_dimensions(algebra, vertex_count - 1)
    global_dimension = max(pds)
    regular = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
    assert regular is not None
    coresolution = regular.injective_resolution()

    terms = []
    for degree in range(global_dimension + 1):
        # QPA places the module in degree 0 and I^degree in degree -degree-1.
        term = coresolution.object(-degree - 1)
        if term.is_zero:
            break
        terms.append(term)

    unenumerated = []
    for degree, term in enumerate(terms):
        decomposition = term.decompose_with_multiplicities()
        if decomposition is None:
            summands = [term]
        else:
            summands = [
                summand
                for summand, multiplicity in zip(
                    decomposition.basic_summands,
                    decomposition.multiplicities,
                    strict=True,
                )
                for _ in range(multiplicity)
            ]
        for summand in summands:
            actual = grade(summand, regular, global_dimension)
            if actual != degree:
                return (
                    f"FAIL_SUMMAND degree={degree} expected={degree} "
                    f"actual={actual} dv={list(summand.dimension_vector)} "
                    f"simple_pd={pds}"
                )
            if summand.dimension <= dimension_cap:
                inclusions = summand.all_submodules().flattened
                for inclusion in inclusions:
                    submodule = inclusion.source
                    if submodule.is_zero:
                        continue
                    actual = grade(submodule, regular, global_dimension)
                    if actual != degree:
                        return (
                            f"FAIL_SUMMAND_SUBMODULE degree={degree} "
                            f"expected={degree} actual={actual} "
                            f"dv={list(submodule.dimension_vector)} "
                            f"host_dim={summand.dimension} "
                            f"host_submodules={len(inclusions)} simple_pd={pds}"
                        )

        # A failure of purity can be genuinely mixed.  Search every pair of
        # indecomposable occurrences before attempting the usually much
        # larger full term.
        for left, right in itertools.combinations(summands, 2):
            pair = qpa.MatrixModule.direct_sum([left, right])
            assert pair is not None
            if pair.dimension > dimension_cap:
                continue
            inclusions = pair.all_submodules().flattened
            for inclusion in inclusions:
                submodule = inclusion.source
                if submodule.is_zero:
                    continue
                actual = grade(submodule, regular, global_dimension)
                if actual != degree:
                    return (
                        f"FAIL_PAIR_SUBMODULE degree={degree} expected={degree} "
                        f"actual={actual} dv={list(submodule.dimension_vector)} "
                        f"pair_dims=({left.dimension},{right.dimension}) "
                        f"pair_submodules={len(inclusions)} simple_pd={pds}"
                    )

        if term.dimension > dimension_cap:
            unenumerated.append((degree, term.dimension))
            continue
        inclusions = term.all_submodules().flattened
        for inclusion in inclusions:
            submodule = inclusion.source
            if submodule.is_zero:
                continue
            actual = grade(submodule, regular, global_dimension)
            if actual != degree:
                return (
                    f"FAIL_SUBMODULE degree={degree} expected={degree} "
                    f"actual={actual} dv={list(submodule.dimension_vector)} "
                    f"term_dim={term.dimension} submodules={len(inclusions)} "
                    f"simple_pd={pds}"
                )
    if unenumerated:
        return (
            f"UNENUMERATED terms={unenumerated} cap={dimension_cap} "
            f"simple_pd={pds}"
        )
    return (
        f"PURE terms={[term.dimension for term in terms]} "
        f"simple_pd={pds} status={row['status']}"
    )


def rows(paths: list[Path]):
    for path in paths:
        with path.open(newline="", encoding="utf-8") as handle:
            filtered = (line for line in handle if not line.startswith("#"))
            for row in csv.DictReader(filtered, delimiter="\t"):
                if row["status"] != "NOT_ONE_GORENSTEIN":
                    yield path, row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--dimension-cap", type=int, default=18)
    parser.add_argument("--include-ag", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    counts: dict[str, int] = {}
    records = []
    for path, row in rows(args.paths):
        if row["status"] == "AUSLANDER_GORENSTEIN" and not args.include_ag:
            continue
        try:
            result = test_row(row, args.dimension_cap)
        except Exception as error:
            result = f"ERROR {type(error).__name__}: {error}"
        category = result.split()[0]
        counts[category] = counts.get(category, 0) + 1
        records.append(
            {
                "input": str(path),
                "id": int(row["id"]),
                "prior_status": row["status"],
                "purity_status": category,
                "detail": result,
            }
        )
        print(f"{path.name}:{row['id']} {row['status']} {result}", flush=True)
    print(f"COUNTS {counts}", flush=True)
    if args.output is not None:
        payload = {
            "schema_version": 1,
            "engine": "qpa-rust Python binding",
            "engine_commit": qpa.PORT_GIT_COMMIT,
            "field": "GF(2)",
            "module_side": "right",
            "dimension_cap": args.dimension_cap,
            "include_auslander_gorenstein": args.include_ag,
            "inputs": [str(path) for path in args.paths],
            "command": sys.argv,
            "counts": counts,
            "records": records,
        }
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"WROTE {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

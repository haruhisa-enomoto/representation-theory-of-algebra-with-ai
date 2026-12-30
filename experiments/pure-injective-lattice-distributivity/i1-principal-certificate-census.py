#!/usr/bin/env python3
"""Exact fixed-size census for principal certificates of I^1 impurity."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CENSUS_SOURCE = ROOT / (
    "experiments/pure-injective-lattice-distributivity/poset-purity-census.py"
)
SPEC = importlib.util.spec_from_file_location("poset_purity_census", CENSUS_SOURCE)
assert SPEC is not None and SPEC.loader is not None
census = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(census)


def i1_multiplicities(leq):
    multiplicities = [0] * len(leq)
    for b in range(len(leq)):
        outside_filter = [y for y in range(len(leq)) if not leq[b][y]]
        maxima = [
            x
            for x in outside_filter
            if not any(y != x and leq[x][y] for y in outside_filter)
        ]
        for x in maxima:
            multiplicities[x] += 1
    return multiplicities


def classify_certificate_free(up, prime):
    leq = census.leq_matrix(up)
    if census.theorem4_certificate(leq) is not None:
        raise ValueError("classification requires a certificate-free poset")
    algebra = census.build_algebra(leq, p=prime)
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    minimum = next(
        x for x in range(len(leq)) if all(leq[x][y] for y in range(len(leq)))
    )
    cosyzygies = []
    for b, projective in enumerate(projectives):
        if b == minimum:
            continue
        inclusions = projective.hom_basis_to(projectives[minimum])
        if inclusions is None or len(inclusions) != 1:
            raise AssertionError(f"expected a unique inclusion P({b}) -> P({minimum})")
        cosyzygies.append(inclusions[0].cokernel())

    multiplicities = i1_multiplicities(leq)
    pieces = []
    bad_submodules = []
    for x, multiplicity in enumerate(multiplicities):
        if not multiplicity:
            continue
        injective = injectives[x]
        nonzero_submodules = 0
        hom_detected_submodules = 0
        for inclusion in injective.all_submodules().flattened:
            module = inclusion.source
            if module.is_zero:
                continue
            nonzero_submodules += 1
            hom_dimensions = [
                len(module.hom_basis_to(cosyzygy) or [])
                for cosyzygy in cosyzygies
            ]
            if any(hom_dimensions):
                hom_detected_submodules += 1
            else:
                bad_submodules.append(
                    {
                        "summand_vertex": x,
                        "summand_multiplicity": multiplicity,
                        "dimension_vector": list(module.dimension_vector),
                        "cosyzygy_hom_dimensions": hom_dimensions,
                    }
                )
        pieces.append(
            {
                "vertex": x,
                "multiplicity": multiplicity,
                "dimension": injective.dimension,
                "nonzero_submodules": nonzero_submodules,
                "hom_detected_submodules": hom_detected_submodules,
            }
        )
    return {
        "canonical_order": str(census.canonical(up)),
        "covers": census.covers_of(leq),
        "i1_dimension": sum(
            multiplicity * injectives[x].dimension
            for x, multiplicity in enumerate(multiplicities)
        ),
        "pieces": pieces,
        "bad_submodules": bad_submodules,
        "i1_pure": not bad_submodules,
    }


def run(size, prime):
    posets = census.bounded_posets(size)[size]
    rows = []
    certificate_count = 0
    for index, up in enumerate(posets):
        leq = census.leq_matrix(up)
        if census.theorem4_certificate(leq) is not None:
            certificate_count += 1
            continue
        row = classify_certificate_free(up, prime)
        row["index_within_size"] = index
        rows.append(row)
    impure_without_certificate = [row for row in rows if not row["i1_pure"]]
    return {
        "schema_version": 1,
        "engine": {
            "name": "qpa-rust Python binding",
            "version": importlib.metadata.version("qpa-rust"),
        },
        "field": f"GF({prime})",
        "module_side": "right",
        "presentation": "Hasse quiver with all parallel-path commutativity relations",
        "poset_size": size,
        "bounded_posets": len(posets),
        "with_principal_exit_certificate": certificate_count,
        "without_principal_exit_certificate": len(rows),
        "certificate_free_i1_pure": sum(row["i1_pure"] for row in rows),
        "certificate_free_i1_impure": len(impure_without_certificate),
        "certificate_free_rows": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.size, args.prime)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    summary = {key: value for key, value in result.items() if key != "certificate_free_rows"}
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

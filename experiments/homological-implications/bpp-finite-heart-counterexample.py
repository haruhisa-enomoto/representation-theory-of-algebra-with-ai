#!/usr/bin/env python3
"""Author's fixed GF(2) certificate for the BPP finite-heart counterexample.

All algebra and module operations use the source-faithful QPA engine.
Python supplies the fixed presentations, expected invariants, and JSON record.
Run from the repository root; no search is performed.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import platform
import sys
from pathlib import Path

import qpa

sys.path.insert(0, str(Path.cwd()))
from lib.ar_knitting_qpa import knit_indecomposables


def certify() -> dict:
    field = qpa.Field.prime(2)
    arrows = [(1, 2, "a"), (1, 3, "b"), (2, 4, "c"), (3, 4, "d")]
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver.indexed(4, arrows))
    a, b, c, d = [path_algebra.generator(name) for name in "abcd"]
    algebra = path_algebra.quotient([a * c, b * d])
    simples = algebra.simple_modules()
    dimension = int(algebra.dimension())
    assert dimension == 8

    pd = [module.projective_dimension(3) for module in simples]
    assert pd == [2, 1, 1, 0]
    resolutions = [
        [module.projective_resolution().object(degree).dimension_vector
         for degree in range(4)]
        for module in simples
    ]
    assert resolutions == [
        [[1, 1, 1, 0], [0, 1, 1, 2], [0, 0, 0, 2], [0, 0, 0, 0]],
        [[0, 1, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
    ]
    ext = {
        "0": [[len(x.hom_basis_to(y) or []) for y in simples] for x in simples],
        "1": [[x.ext1(y).dimension for y in simples] for x in simples],
        "2": [[x.first_syzygy().ext1(y).dimension for y in simples]
              for x in simples],
    }
    assert ext == {
        "0": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        "1": [[0, 1, 1, 0], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0]],
        "2": [[0, 0, 0, 2], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
    }
    census = knit_indecomposables(algebra, expected_count=10)
    assert census.complete and census.expected_count_matches
    indecomposable_vectors = sorted(module.dimension_vector for module in census.modules)
    assert indecomposable_vectors == sorted([
        [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1],
        [1, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 1],
        [1, 1, 1, 0], [0, 1, 1, 1],
    ])

    opposite_arrows = [(2, 1, "ao"), (3, 1, "bo"), (4, 2, "co"), (4, 3, "do")]
    hereditary = qpa.PathAlgebra(field, qpa.Quiver.indexed(4, opposite_arrows)).quotient([])
    hereditary_dimension = int(hereditary.dimension())
    assert hereditary_dimension == 10
    hereditary_pd = [module.projective_dimension(2) for module in hereditary.simple_modules()]
    assert hereditary_pd == [0, 1, 1, 1]
    family = []
    for rank in range(1, 5):
        identity = [[int(i == j) for j in range(rank)] for i in range(rank)]
        jordan = [[int(j == i + 1) for j in range(rank)] for i in range(rank)]
        module = hereditary.module_from_integer_matrices(
            [rank] * 4,
            [("ao", identity), ("bo", identity), ("co", identity), ("do", jordan)],
        )
        indecomposable = module.is_indecomposable
        end_dimension = len(module.hom_basis_to(module) or [])
        assert indecomposable and end_dimension == rank
        family.append({
            "rank": rank,
            "dimension_vector": module.dimension_vector,
            "arrow_matrices": {"ao": identity, "bo": identity, "co": identity, "do": jordan},
            "indecomposable": indecomposable,
            "endomorphism_space_dimension": end_dimension,
        })

    return {
        "field": "GF(2)",
        "conventions": "finite-dimensional right modules; paths and row actions left-to-right",
        "A": {
            "vertices": [1, 2, 3, 4], "arrows": arrows, "relations": ["a*c", "b*d"],
            "dimension": dimension, "simple_projective_dimensions": pd,
            "simple_projective_resolution_dimension_vectors_degrees_0_to_3": resolutions,
            "Ext_dimensions_rows_source_columns_target": ext,
            "AR_knitting_exhausted": census.exhausted,
            "AR_knitting_cap": census.cap,
            "indecomposable_count": census.module_count,
            "indecomposable_dimension_vectors": indecomposable_vectors,
        },
        "tilting_shifts": [0, 1, 1, 2],
        "B": {
            "vertices": [1, 2, 3, 4], "arrows": opposite_arrows, "relations": [],
            "dimension": hereditary_dimension,
            "simple_projective_dimensions": hereditary_pd,
            "fixed_infinite_family_instances": family,
        },
        "scope": "Fixed GF(2) algebra, complete 10-module census, simple resolutions/Ext, and N_r for 1<=r<=4. Symbolic proof establishes derived equivalence, discreteness, and infinitude for every finite field.",
        "status": "PASS",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    if args.output is None and args.check is None:
        parser.error("specify --output or --check")
    mathematical_record = certify()
    # JSON normalization keeps tuples in inputs comparable to stored arrays.
    mathematical_record = json.loads(json.dumps(mathematical_record))
    record = {
        "schema_version": 1,
        "author": "/root/homological_candidates",
        "engine": "source-faithful QPA Rust port, Python binding",
        "qpa_rust_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(),
        "certificate": mathematical_record,
    }
    if args.check is not None:
        previous = json.loads(args.check.read_text())
        assert previous["certificate"] == mathematical_record
        print(f"PASS: certificate matches {args.check}")
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
        print(f"PASS: wrote {args.output}")
    print("GF(2): dim A=8, gldim A=2, 10 indecomposables; dim B=10, gldim B=1; N_1,...,N_4 indecomposable.")


if __name__ == "__main__":
    main()

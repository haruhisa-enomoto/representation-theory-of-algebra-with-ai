from __future__ import annotations

import argparse
from collections import Counter
import importlib.metadata
import json
from pathlib import Path
import time

import qpa


FIELD = qpa.Field.prime(2)
ARROWS = [("v1", "v2", f"a{i}") for i in range(2)] + [
    ("v2", "v1", f"b{j}") for j in range(3)
]
R1_PIVOTS = (0, 1, 2, 5)
R1_COMPLEMENT = (3, 4)
R2_PIVOTS = (1, 3)
R2_COMPLEMENT = (0, 2, 4, 5)


def qpa_package_version():
    try:
        return importlib.metadata.version("qpa-rust")
    except importlib.metadata.PackageNotFoundError:
        return "unpackaged-local-binding"


def relation(base, complement, mask: int, row: int):
    value = base
    width = len(complement)
    for column, path in enumerate(complement):
        if (mask >> (row * width + column)) & 1:
            value = value + path
    return value


def relation_vanishes(vector, pivot, complement, mask, row):
    value = vector[pivot]
    for column, index in enumerate(complement):
        value ^= ((mask >> (row * len(complement) + column)) & 1) * vector[index]
    return value == 0


def unrestricted_two_cycle_quotient(r1_mask: int, r2_mask: int):
    """Return an arrow-collapse witness, if one exists.

    A witness sends a_i to alpha_i*a and b_j to beta_j*b in the path algebra
    of the unrestricted two-cycle.  It proves that the presented algebra is
    infinite-dimensional.
    """
    for a_mask in range(1, 4):
        alpha = [(a_mask >> index) & 1 for index in range(2)]
        for b_mask in range(1, 8):
            beta = [(b_mask >> index) & 1 for index in range(3)]
            alpha_beta = [alpha[i] * beta[j] for i in range(2) for j in range(3)]
            beta_alpha = [beta[j] * alpha[i] for j in range(3) for i in range(2)]
            if all(
                relation_vanishes(alpha_beta, pivot, R1_COMPLEMENT, r1_mask, row)
                for row, pivot in enumerate(R1_PIVOTS)
            ) and all(
                relation_vanishes(beta_alpha, pivot, R2_COMPLEMENT, r2_mask, row)
                for row, pivot in enumerate(R2_PIVOTS)
            ):
                return {"alpha": alpha, "beta": beta}
    return None


def build(r1_mask: int, r2_mask: int):
    parent = qpa.PathAlgebra(FIELD, qpa.Quiver(["v1", "v2"], ARROWS))
    r1_paths = [
        parent.generator(f"a{i}") * parent.generator(f"b{j}")
        for i in range(2)
        for j in range(3)
    ]
    r2_paths = [
        parent.generator(f"b{j}") * parent.generator(f"a{i}")
        for j in range(3)
        for i in range(2)
    ]
    relations = [
        relation(
            r1_paths[pivot],
            [r1_paths[index] for index in R1_COMPLEMENT],
            r1_mask,
            row,
        )
        for row, pivot in enumerate(R1_PIVOTS)
    ]
    relations.extend(
        relation(
            r2_paths[pivot],
            [r2_paths[index] for index in R2_COMPLEMENT],
            r2_mask,
            row,
        )
        for row, pivot in enumerate(R2_PIVOTS)
    )
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--stop", type=int, default=65536)
    parser.add_argument("--progress-every", type=int, default=4096)
    args = parser.parse_args()
    if not 0 <= args.start <= args.stop <= 65536:
        parser.error("require 0 <= start <= stop <= 65536")

    started = time.perf_counter()
    counts = Counter()
    hits = []
    two_cycle_examples = []
    for case_index in range(args.start, args.stop):
        r1_mask, r2_mask = divmod(case_index, 256)
        infinite_witness = unrestricted_two_cycle_quotient(r1_mask, r2_mask)
        if infinite_witness is not None:
            counts["infinite_two_cycle_quotient"] += 1
            if len(two_cycle_examples) < 10:
                two_cycle_examples.append(
                    {
                        "case_index": case_index,
                        "r1_mask": hex(r1_mask),
                        "r2_mask": hex(r2_mask),
                        **infinite_witness,
                    }
                )
        else:
            wrapped = build(r1_mask, r2_mask)
            algebra = wrapped.quotient_algebra
            raw_cartan = wrapped.cartan_matrix()
            if raw_cartan is None:
                # Finite homogeneous quadratic quotients are admissible.
                assert not algebra.is_finite_dimensional
                counts["qpa_nonfinite_or_no_cartan"] += 1
            else:
                cartan = [[int(value) for value in row] for row in raw_cartan]
                determinant = cartan[0][0] * cartan[1][1] - cartan[0][1] * cartan[1][0]
                difference = cartan[0][1] - cartan[1][0]
                if determinant != 1 or abs(difference) != 1:
                    counts["cartan_blocked"] += 1
                else:
                    counts["cartan_survivor"] += 1
                    projectives = algebra.indecomposable_projectives()
                    injectives = algebra.indecomposable_injectives()
                    hom_matrix = [
                        [
                            len(injective.hom_basis_to(projective) or [])
                            for projective in projectives
                        ]
                        for injective in injectives
                    ]
                    if any(value for row in hom_matrix for value in row):
                        counts["hom_blocked"] += 1
                    else:
                        counts["hom_clear"] += 1
                        hit = {
                            "case_index": case_index,
                            "r1_mask": hex(r1_mask),
                            "r2_mask": hex(r2_mask),
                            "dimension": int(algebra.dimension()),
                            "cartan": cartan,
                            "hom_DA_A": hom_matrix,
                            "global_dimension_through_4": str(
                                algebra.global_dimension_bounded(4)
                            ),
                        }
                        hits.append(hit)
                        print(json.dumps({"HIT": hit}, sort_keys=True), flush=True)
        if case_index % args.progress_every == 0:
            print(
                json.dumps(
                    {
                        "phase": "progress",
                        "case_index": case_index,
                        "counts": dict(counts),
                        "elapsed_seconds": round(time.perf_counter() - started, 3),
                    },
                    sort_keys=True,
                ),
                flush=True,
            )

    summary = {
        "engine": "qpa Python binding",
        "qpa_package_version": qpa_package_version(),
        "field": "GF(2)",
        "module_side": "right",
        "scope": {
            "description": "R1 x R2 graph chart of quadratic relation spaces",
            "range": [args.start, args.stop],
            "cases": args.stop - args.start,
        },
        "counts": dict(counts),
        "hits": hits,
        "two_cycle_examples": two_cycle_examples,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }
    if args.output is not None:
        args.output.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"summary": summary}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

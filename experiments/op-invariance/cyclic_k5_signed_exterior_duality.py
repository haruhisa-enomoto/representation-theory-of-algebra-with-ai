"""Exact signed-exterior reversal certificate for the K5 Coxeter graph.

Run with Sage from repository root:

    sage -python experiments/op-invariance/cyclic_k5_signed_exterior_duality.py
"""

from __future__ import annotations

import argparse
from itertools import combinations
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BASE_SOURCE = (
    ROOT / "experiments/op-invariance/cyclic_bull_signed_exterior_duality.py"
)
CERTIFICATE = (
    ROOT / "data/op-invariance/cyclic_k5_signed_exterior_duality.json"
)
SPEC = importlib.util.spec_from_file_location("bull_exterior_base", BASE_SOURCE)
BASE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(BASE)

RANK = 5
EDGES = tuple(combinations(range(RANK), 2))


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, action="append")
    return parser.parse_args()


def main():
    args = parse_args()
    states, table = BASE.RECURRENT.BASE.canonical_automaton(RANK, EDGES)
    semigroup, masks_by_degree = BASE.RECURRENT.recurrent_masks(table)
    expected = json.loads(CERTIFICATE.read_text())
    requested = (
        sorted(set(args.degree))
        if args.degree
        else sorted(masks_by_degree)
    )
    observed_degrees = {}
    for degree in requested:
        direct, action, blocks, residual = BASE.direct_block_analysis(
            degree, masks_by_degree[degree], table
        )
        chains = [
            BASE.exact_kernel_chain(blocks[index], action, degree, index)
            for index in residual
        ]
        observed = {**direct, "kernel_chains": chains}
        if observed != expected["degrees"][str(degree)]:
            raise AssertionError(
                (degree, observed, expected["degrees"][str(degree)])
            )
        observed_degrees[str(degree)] = observed
        print(json.dumps({"verified_degree": degree, **observed}), flush=True)

    summary = {
        "automaton_states": len(states),
        "transition_semigroup_size": len(semigroup),
        "maximum_recurrent_points": max(masks_by_degree),
    }
    for key, value in summary.items():
        if value != expected[key]:
            raise AssertionError((key, value, expected[key]))
    print(
        json.dumps(
            {
                "verified": True,
                **summary,
                "degrees": observed_degrees,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

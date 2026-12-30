"""Exact signed-exterior reversal on K_5-e and K_6-e.

The graph has vertices ``0,...,n-1`` and every edge except ``{0,1}``.
For each recurrent exterior block, direct Laurent transport pairs it with
its reverse-transpose block, or an exact symmetric kernel chain over Q(q)
closes the residual self-block.

Run from repository root:

    sage -python experiments/op-invariance/cyclic_one_edge_defect_signed_exterior.py

Use ``--rank 5`` or ``--rank 6`` to replay one graph.
"""

from __future__ import annotations

import argparse
from itertools import combinations
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    ROOT / "experiments/op-invariance/cyclic_bull_signed_exterior_duality.py"
)
CERTIFICATE = (
    ROOT / "data/op-invariance/cyclic_one_edge_defect_signed_exterior.json"
)
SPEC = importlib.util.spec_from_file_location("bull_certificate", SOURCE)
BULL = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(BULL)


def analyze(rank):
    edges = tuple(
        edge for edge in combinations(range(rank), 2) if edge != (0, 1)
    )
    BULL.RANK = rank
    BULL.RECURRENT.RANK = rank
    states, table = BULL.RECURRENT.BASE.canonical_automaton(rank, edges)
    semigroup, masks_by_degree = BULL.RECURRENT.recurrent_masks(table)
    degrees = {}
    for degree in sorted(masks_by_degree):
        direct, action, blocks, residual = BULL.direct_block_analysis(
            degree, masks_by_degree[degree], table
        )
        chains = [
            BULL.exact_kernel_chain(blocks[index], action, degree, index)
            for index in residual
        ]
        degrees[str(degree)] = {**direct, "kernel_chains": chains}
        print(
            json.dumps(
                {
                    "rank": rank,
                    "verified_degree": degree,
                    **degrees[str(degree)],
                },
                sort_keys=True,
            ),
            flush=True,
        )
    return {
        "automaton_states": len(states),
        "transition_semigroup_size": len(semigroup),
        "maximum_recurrent_points": max(masks_by_degree),
        "degrees": degrees,
    }


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--rank",
        type=int,
        action="append",
        choices=(5, 6),
        help="verify only this rank; repeat to request both",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    expected = json.loads(CERTIFICATE.read_text())
    ranks = sorted(set(args.rank or (5, 6)))
    observed = {}
    for rank in ranks:
        result = analyze(rank)
        if result != expected["ranks"][str(rank)]:
            raise AssertionError(
                ("certificate mismatch", rank, result, expected["ranks"][str(rank)])
            )
        observed[str(rank)] = result
    print(
        json.dumps(
            {"verified": True, "ranks": observed},
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

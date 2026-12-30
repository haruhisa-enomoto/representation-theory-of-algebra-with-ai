"""Classify the residual kernels by forced leaves and square-zero corners."""

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path


def table(kernel):
    return [
        [
            int((kernel >> (5 * i + j)) & 1)
            + (3 if (i, j) == (0, 0) else int(i == j or i == 0 or j == 0))
            for j in range(5)
        ]
        for i in range(5)
    ]


def square_zero_witness(matrix):
    for center in range(len(matrix)):
        leaves = [x for x in range(len(matrix)) if x != center]
        if not all(matrix[x][x] == 1 for x in leaves):
            continue
        if all(
            not (matrix[x][y] and matrix[y][z] and matrix[x][z])
            for x, y, z in itertools.permutations(leaves, 3)
        ):
            return center
    return None


def single_loop_witness(matrix, labels, removed):
    for center in range(len(matrix)):
        sites = [i for i in range(len(matrix)) if i != center]
        loops = [i for i in sites if matrix[i][i] == 2]
        if len(loops) != 1 or any(matrix[i][i] != 1 for i in sites if i not in loops):
            continue
        loop = loops[0]
        if any(max(matrix[loop][i], matrix[i][loop]) > 1 for i in sites if i != loop):
            continue
        if any(
            matrix[i][j] and matrix[j][k] and matrix[i][k]
            for i, j, k in itertools.permutations(sites, 3)
        ):
            continue
        arrows = [(i, j) for i, j in itertools.permutations(sites, 2) if matrix[i][j]]
        for order in itertools.permutations(sites):
            if all(order.index(i) < order.index(j) for i, j in arrows):
                return {
                    "removed": removed,
                    "labels": labels,
                    "matrix": matrix,
                    "omitted_from_corner": labels[center],
                    "loop_vertex": labels[loop],
                    "order_off_the_loop": [labels[i] for i in order],
                }
    return None


def forced_leaves(matrix):
    for i, row in enumerate(matrix):
        if row[i] != 1:
            continue
        neighbors = [
            j for j in range(len(matrix)) if j != i and (row[j] or matrix[j][i])
        ]
        if len(neighbors) == 1:
            j = neighbors[0]
            if row[j] == matrix[j][i] == 1:
                yield i


def certificates(matrix, labels, removed, single_loop=False):
    if any(matrix[i][i] <= 0 for i in range(len(matrix))):
        yield {
            "criterion": "nonpositive_diagonal",
            "removed": removed,
            "labels": labels,
            "matrix": matrix,
        }
        return
    if single_loop:
        witness = single_loop_witness(matrix, labels, removed)
        if witness is not None:
            yield witness
            return
    center = None if single_loop else square_zero_witness(matrix)
    if center is not None:
        yield {
            "criterion": "loopless_square_zero",
            "removed": removed,
            "labels": labels,
            "omitted_from_corner": labels[center],
            "matrix": matrix,
        }
        return
    for i in forced_leaves(matrix):
        remaining = [j for j in range(len(matrix)) if j != i]
        # At finite global dimension this scalar leaf is a heredity pivot.
        reduced = [
            [matrix[a][b] - matrix[a][i] * matrix[i][b] for b in remaining]
            for a in remaining
        ]
        yield from certificates(
            reduced, [labels[a] for a in remaining], [*removed, labels[i]], single_loop
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("census", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--after-loopless",
        type=Path,
        help="Apply the single-loop criterion to the survivors of this loopless certificate.",
    )
    args = parser.parse_args()
    records = json.loads(args.census.read_text())["representatives"]
    previous_kernels = set()
    if args.after_loopless:
        previous = json.loads(args.after_loopless.read_text())
        previous_kernels.update(previous["summary"]["known_symmetric_small_or_2402"])
        previous_kernels.update(r["kernel"] for r in previous["certificates"])
    found = []
    for record in records:
        if record["kernel"] in previous_kernels:
            continue
        proofs = list(
            certificates(
                table(record["kernel"]), list(range(5)), [], bool(args.after_loopless)
            )
        )
        if proofs:
            proof = min(
                proofs, key=lambda proof: (len(proof["removed"]), proof["removed"])
            )
            found.append(
                {
                    "kernel": record["kernel"],
                    "orbit_size": record["orbit_size"],
                    **proof,
                }
            )
    if args.after_loopless:
        excluded = previous_kernels | {r["kernel"] for r in found}
        summary = {
            "additional_orbits": len(found),
            "additional_masks": sum(r["orbit_size"] for r in found),
            "remaining_orbits": len(records) - len(excluded),
            "remaining_masks": sum(
                r["orbit_size"] for r in records if r["kernel"] not in excluded
            ),
        }
    else:
        known = {r["kernel"] for r in records if r["symmetric"] or r["weight"] < 5} | {
            2402
        }
        new = {r["kernel"] for r in found}
        summary = {
            "input_orbits": len(records),
            "direct_orbits": sum(not r["removed"] for r in found),
            "after_forced_pivots_only_orbits": sum(bool(r["removed"]) for r in found),
            "counts_by_pivot_number": dict(
                sorted(Counter(len(r["removed"]) for r in found).items())
            ),
            "corner_excluded_orbits": len(found),
            "corner_excluded_masks": sum(r["orbit_size"] for r in found),
            "known_symmetric_small_or_2402": sorted(known),
            "all_excluded_orbits": len(known | new),
            "all_excluded_masks": sum(
                r["orbit_size"] for r in records if r["kernel"] in known | new
            ),
            "remaining_orbits": len(records) - len(known | new),
            "remaining_masks": sum(
                r["orbit_size"] for r in records if r["kernel"] not in known | new
            ),
        }
    args.output.write_text(
        json.dumps({"summary": summary, "certificates": found}, indent=2) + "\n"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

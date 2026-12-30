"""Check the sharp summand bound for factorizable indicators on the rank-five Boolean lattice."""

import argparse
import json
import re
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess


def connected_convex(rank):
    size = 1 << rank
    down = [sum(1 << y for y in range(size) if x & y == y) for x in range(size)]
    up = [sum(1 << y for y in range(size) if x & y == x) for x in range(size)]
    neighbors = [sum(1 << (x ^ (1 << j)) for j in range(rank)) for x in range(size)]
    result = []
    for mask in range(1, 1 << size):
        lower = upper = 0
        for x in range(size):
            if mask >> x & 1:
                lower |= down[x]
                upper |= up[x]
        if lower & upper != mask:
            continue
        seen = 0
        todo = mask & -mask
        while todo:
            bit = todo & -todo
            seen |= bit
            todo = (todo ^ bit) | (neighbors[bit.bit_length() - 1] & mask & ~seen)
        if seen == mask:
            result.append(mask)
    return result


def masks_on_block(block, local):
    vertices = [
        sum((v >> j & 1) << coord for j, coord in enumerate(block))
        for v in range(1 << len(block))
    ]
    return [
        [vertices[x] for x in range(len(vertices)) if mask >> x & 1]
        for mask in local[len(block)]
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="write the finite census and pruning counts as JSON"
    )
    args = parser.parse_args()
    local = {r: connected_convex(r) for r in range(1, 5)}
    assert [len(local[r]) for r in range(1, 5)] == [3, 11, 68, 1792]
    supports = set()
    for size in (1, 2):
        for left in combinations(range(5), size):
            right = sorted(set(range(5)) - set(left))
            first = masks_on_block(left, local)
            second = masks_on_block(right, local)
            for a, b in product(first, second):
                supports.add(sum(1 << (x | y) for x, y in product(a, b)))
    assert len(supports) == 23218
    sources = Path(__file__).resolve().parent
    with TemporaryDirectory() as work:
        work = Path(work)
        base = work / "masks"
        base.with_suffix(".txt").write_text(
            "".join(str(z) + "\n" for z in sorted(supports))
        )
        for name in ("compatibility", "cycles"):
            subprocess.run(
                [
                    "g++",
                    "-O3",
                    "-std=c++17",
                    str(sources / f"boolean_five_product_{name}.cpp"),
                    "-o",
                    str(work / name),
                ],
                check=True,
            )
        first = subprocess.check_output(
            [
                work / "compatibility",
                base.with_suffix(".txt"),
                base.with_suffix(".bin"),
            ],
            text=True,
        )
        print(first, end="", flush=True)
        assert (
            "types 23218 self Euler1 19763 possible compatible edges 48907757 bidirectional 0"
            in first
        )
        last = subprocess.check_output([work / "cycles", base], text=True)
        print(last, end="", flush=True)
        assert "stage 4 SCCs 23218 sizes " in last

        counts = [
            list(map(int, row))
            for row in re.findall(r"tested ordered pair orbits (\d+) kept (\d+)", last)
        ]
        assert counts == [[112777, 10651], [7654, 600], [191, 6], [2, 0]]
        components = []
        for line in last.splitlines():
            if line.startswith("stage"):
                components.append(
                    {size: int(n) for size, n in re.findall(r"(\d+):(\d+)", line)}
                )
        assert len(components) == 5 and components[-1] == {}
        if args.output:
            record = {
                "rank": 5,
                "class": "connected convex indicators factoring over a coordinate partition",
                "supports": len(supports),
                "self_euler_one": 19763,
                "possible_unordered_pairs": 48907757,
                "possible_pairs_with_maps_both_ways": 0,
                "component_size_counts": components,
                "tested_and_retained_orbits": counts,
            }
            args.output.write_text(json.dumps(record, indent=2) + "\n")


if __name__ == "__main__":
    main()

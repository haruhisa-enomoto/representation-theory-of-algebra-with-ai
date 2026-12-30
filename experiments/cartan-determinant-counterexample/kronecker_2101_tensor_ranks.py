"""Enumerate the necessary degree-two and degree-three rank inequalities on the 2101 table."""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

RIGHT = (18, 26)
LEFT = (17, 16)
PROFILES = (range(4), range(5), range(9), range(4))


def summarize(records):
    return {
        "profile_count": len({tuple(row["profile"]) for row in records}),
        "triple_count": len(records),
        "minimum_sum": min(sum(row["kernel"]) for row in records),
        "records": records,
    }


def enumerate_orientation(reverse):
    image = ((324, 471 if reverse else 468), (465 if reverse else 468, 676))
    row, col = (0, 1) if reverse else (1, 0)
    degree_two, degree_three = [], []
    for profile in product(*PROFILES):
        s, t = profile[:2], profile[2:]
        kernel = {}
        for i, j in product(range(2), repeat=2):
            a, b = RIGHT[i] - s[i], LEFT[j] - t[j]
            lower = max((image[i][j] + 1) // 2, a * b)
            upper = min(a * LEFT[j], RIGHT[i] * b, a * b + s[i] * t[j])
            kernel[i, j] = range(2 * lower - image[i][j], 2 * upper - image[i][j] + 1, 2)
        if not all(kernel.values()):
            continue

        def tor_one(i, j, kernel_dim):
            a, b = RIGHT[i] - s[i], LEFT[j] - t[j]
            return 2 * a * (2 * b - t[j]) - 2 * RIGHT[i] * b + image[i][j] + kernel_dim

        for x, e, z in product(kernel[0, 0], kernel[row, col], kernel[1, 1]):
            if not 0 <= 3 * e - x - z <= 4:
                continue
            record = {"profile": profile, "kernel": (x, e, z)}
            degree_two.append(record)
            excess = 3 * tor_one(row, col, e) - tor_one(0, 0, x) - tor_one(1, 1, z)
            square_bound = min(e * min(x, z), 3 * e * (e - 1) // 2)
            if excess - 3 * square_bound > 4:
                continue
            # At this profile multiplication is injective in all four entries.
            # The degree-two commutator on first Tor has an extra cokernel of dimension four.
            if not reverse and profile == (0, 0, 8, 3):
                continue
            degree_three.append(record)
    return {"degree_two": summarize(degree_two), "degree_three": summarize(degree_three)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    result = {name: enumerate_orientation(name == "reverse") for name in ("forward", "reverse")}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n")

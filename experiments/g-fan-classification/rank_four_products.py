"""Reconstruct published rank-three fans and classify rank-four product fans.

Only exact lattice/fan operations are performed. Algebraic realization and
exhaustiveness use the product theorems in arXiv:2203.15213v4.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations, product
import json
from pathlib import Path
import platform
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.g_fan_geometry import block_sizes, canonical, check_geometry, direct_product, normalize


def read_rank_three(source):
    fans = []
    for path in (source / "Tables/Figures_61alg_poly").glob("poly*.tex"):
        number, expected = map(int, re.search(r"poly(\d+)v(\d+)", path.name).groups())
        text = "\n".join(line.split("%", 1)[0] for line in path.read_text().splitlines())
        picture = text.split(r"\end{tikzpicture}", 1)[0]
        matches = re.findall(
            r"\\coordinate\((\d+)\) at \(\$(-?\d+)\*\(x\) \+ (-?\d+)\*\(y\) \+ (-?\d+)\*\(z\)\$\)",
            picture,
        )
        rays = {int(i): tuple(map(int, v)) for i, *v in matches}
        edges = {tuple(sorted(map(int, e))) for e in re.findall(r"\((\d+)\)/\((\d+)\)", picture)}
        # g-simplicial complexes are flag (Paper I, lines 1330–1341).
        faces = [c for c in combinations(sorted(rays), 3) if all(e in edges for e in combinations(c, 2))]
        if len(faces) != expected or len(rays) - len(edges) + len(faces) != 2:
            raise AssertionError(f"Diagram incidence mismatch: {path}")
        fan = normalize(rays.values(), [[rays[i] for i in c] for c in faces])
        checks = check_geometry(fan)
        fans.append({"source_table_number": number, "fan": fan, "mutation_coefficients": checks})
    if {f["source_table_number"] for f in fans} != set(range(1, 62)):
        raise AssertionError("Incomplete source table")
    if len({canonical(f["fan"]) for f in fans}) != 61:
        raise AssertionError("Published fans not pairwise distinct")
    return sorted(fans, key=lambda row: row["source_table_number"])


def rank_two(lr12, lr21):
    """Paper III, 3_Subfan.tex coordinate-plane lists, with ordered vertices."""
    def quadrant(code, transpose):
        middle = {"00": [], "11": [(1, -1)], "12": [(1, -1), (1, -2)], "21": [(2, -1), (1, -1)]}[code]
        chain = [(1, 0), *middle, (0, -1)]
        return [(y, x) for x, y in chain] if transpose else chain
    a, b = quadrant(lr12, False), quadrant(lr21, True)
    cones = [a[i:i+2] for i in range(len(a)-1)] + [b[i:i+2] for i in range(len(b)-1)]
    cones += [[(1, 0), (0, 1)], [(-1, 0), (0, -1)]]
    return normalize(set(a + b), cones)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("references/items/arxiv/2508.18678v1/source"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    threes = read_rank_three(args.source)
    twos = {(a, b): rank_two(a, b) for a, b in product(("00", "11", "12", "21"), repeat=2)}
    for fan in twos.values():
        check_geometry(fan)
    if len({canonical(f) for f in twos.values()}) != 7:
        raise AssertionError("Rank-two equivalence count is not seven")
    one = normalize([(-1,), (1,)], [[(-1,)], [(1,)]])
    products = {}
    for row in threes:
        key = canonical(direct_product(row["fan"], one))
        products.setdefault(key, {"ranks": [3, 1], "rank_three_table_number": row["source_table_number"], "local_factor": "k"})
    for a, b in combinations(sorted(twos), 2):
        key = canonical(direct_product(twos[a], twos[b]))
        products.setdefault(key, {"ranks": [2, 2], "rank_two_lr_data": [a, b]})
    for a in sorted(twos):
        key = canonical(direct_product(twos[a], twos[a]))
        products.setdefault(key, {"ranks": [2, 2], "rank_two_lr_data": [a, a]})
    classes = [
        {"number": i, "rays": fan[0], "maximal_cones": fan[1], "block_sizes": block_sizes(fan), "realization_factors": factors}
        for i, (fan, factors) in enumerate(sorted(products.items()), 1)
    ]
    result = {
        "scope": "All decomposable convex rank-four g-fans, conditional on the cited rank-two and rank-three classifications and product theorem; exact geometric deduplication",
        "date": datetime.now().astimezone().isoformat(),
        "python": platform.python_version(),
        "command": [sys.executable, *sys.argv],
        "equivalence": "Coordinate permutations and simultaneous global sign reversal only",
        "rank_three_geometry_checks": len(threes),
        "rank_three_blocks": {str(k): v for k, v in sorted(Counter(block_sizes(row["fan"]) for row in threes).items())},
        "rank_four_classes": len(classes),
        "rank_four_blocks": {str(k): v for k, v in sorted(Counter(tuple(row["block_sizes"]) for row in classes).items())},
        "rank_three_fans": [{"source_table_number": row["source_table_number"], "rays": row["fan"][0], "maximal_cones": row["fan"][1], "mutation_coefficients": row["mutation_coefficients"]} for row in threes],
        "classes": classes,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("classes", "rank_three_fans")}, indent=2))


if __name__ == "__main__":
    main()

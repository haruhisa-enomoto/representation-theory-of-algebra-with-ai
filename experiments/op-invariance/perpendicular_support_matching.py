"""Perpendicular-support matching skeleton for the closure lattices.

For subsets of ind(mod A) define the right perpendicular complement
Eperp = { x notin E : Hom(w, x) = 0 for all w in E } and the left
perpendicular coPerp(F) = { x notin F : Hom(x, w) = 0 for all w in F }.
The dual-rotation experiments suggest that the universal correspondence
pairs a quotient-closed E with a submodule-closed F satisfying the
two-sided support-perpendicularity constraints

    |F| = |E|,   F subset of E union Eperp(E),   E subset of F union coPerp(F).

This experiment builds, for every control and every size layer, the
bipartite graph of such pairs and reports: existence of a perfect matching
(Hall condition), forced edges (vertices of degree one), and the exact
number of perfect matchings when the layer is small enough to count.

A layer without a perfect matching refutes the skeleton; perfect matchings
everywhere make the two-sided perpendicular law a Hall-type route to weak
OP.

Run at repository root:

    uv run python experiments/op-invariance/perpendicular_support_matching.py
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

OUT_JSON = ROOT / "data/op-invariance/perpendicular_support_matching.json"
OUT_MD = ROOT / "results/op-invariance/perpendicular_support_matching.md"
COMMAND = (
    "uv run python experiments/op-invariance/perpendicular_support_matching.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based QPA indecomposable indices; "
    "Eperp(E) = complement objects receiving no nonzero hom from add E; "
    "coPerp(F) = complement objects admitting no nonzero hom to add F; "
    "edges pair quotient-closed E with submodule-closed F of equal size "
    "with F inside E+Eperp(E) and E inside F+coPerp(F); matching counts "
    "computed exactly for layers of width at most COUNT_CAP; scope is "
    "exactly the listed fixed algebras over GF(2)"
)

COUNT_CAP = 22

EXTRA_CASES: dict[str, dict] = {
    "A2_linear": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2")],
        "mono": [],
        "bi": [],
    },
    "A3_linear": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3")],
        "mono": [],
        "bi": [],
    },
    "kx2_selfinj": {
        "vertices": ["1"],
        "arrows": [("x", "1", "1")],
        "mono": [["x", "x"]],
        "bi": [],
    },
    "C3_nakayama_rad2": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "1")],
        "mono": [["a", "b"], ["b", "c"], ["c", "a"]],
        "bi": [],
    },
}

CASE_NAMES = [
    "A2_linear",
    "A3_linear",
    "A3_zigzag",
    "kx2_selfinj",
    "C3_nakayama_rad2",
    "nak_A4_rad2",
    "res7_k2",
    "lollipop_r3",
    "loop_two_exits",
    "string_cycle_beta_delta",
    "bowtie",
    "comm_square",
    "D4_hereditary",
    "crossing",
    "star_tail",
]


def get_case(name: str) -> dict:
    return EXTRA_CASES.get(name) or FL1_CASES[name]


def max_matching(adj: list[list[int]], n_right: int) -> int:
    """Hopcroft-Karp-lite: augmenting paths."""
    match_l = [-1] * len(adj)
    match_r = [-1] * n_right

    def try_kuhn(v: int, seen: list[bool]) -> bool:
        for u in adj[v]:
            if not seen[u]:
                seen[u] = True
                if match_r[u] == -1 or try_kuhn(match_r[u], seen):
                    match_l[v] = u
                    match_r[u] = v
                    return True
        return False

    size = 0
    for v in range(len(adj)):
        seen = [False] * n_right
        if try_kuhn(v, seen):
            size += 1
    return size


def count_matchings(adj: list[list[int]], n_right: int) -> int:
    """Exact permanent of the biadjacency 0-1 matrix via DP over right
    subsets; only called when n_right <= COUNT_CAP."""
    masks = [sum(1 << u for u in row) for row in adj]
    memo = {0: 1}
    # process left vertices in order; dp over used-right-mask
    dp = {0: 1}
    for m in masks:
        ndp: dict[int, int] = defaultdict(int)
        for used, ways in dp.items():
            avail = m & ~used
            while avail:
                low = avail & -avail
                ndp[used | low] += ways
                avail ^= low
        dp = dict(ndp)
        if not dp:
            return 0
    return sum(dp.values())


def analyze_case(name: str) -> dict:
    config = get_case(name)
    status, output = run_gap_program(oracle_program(config), 600)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-2000:]))
    parsed = parse_oracle(output)
    n = len(parsed["dimensions"])
    images = parsed["images"]
    has_hom = {
        (x, y)
        for (x, y), rows in images.items()
        if rows and any(any(r) for r in rows)
    }
    lq, ls = closure_families(n, parsed["dimensions"], parsed["images"])
    fam_q = {frozenset(c) for c in lq}
    fam_s = {frozenset(c) for c in ls}

    def eperp(e: frozenset) -> frozenset:
        return frozenset(
            x
            for x in range(n)
            if x not in e and all((w, x) not in has_hom for w in e)
        )

    def coperp(f: frozenset) -> frozenset:
        return frozenset(
            x
            for x in range(n)
            if x not in f and all((x, w) not in has_hom for w in f)
        )

    layers = {}
    for k in range(n + 1):
        left = sorted((e for e in fam_q if len(e) == k), key=sorted)
        right = sorted((f for f in fam_s if len(f) == k), key=sorted)
        if len(left) != len(right):
            raise AssertionError("graded OP violated on a control?!")
        if not left:
            continue
        right_perp = [coperp(f) for f in right]
        adj: list[list[int]] = []
        for e in left:
            ep = e | eperp(e)
            row = []
            for j, f in enumerate(right):
                if f <= ep and e <= (f | right_perp[j]):
                    row.append(j)
            adj.append(row)
        mm = max_matching(adj, len(right))
        perfect = mm == len(left)
        n_match = (
            count_matchings(adj, len(right))
            if len(right) <= COUNT_CAP
            else None
        )
        forced = sum(1 for row in adj if len(row) == 1)
        empty = sum(1 for row in adj if len(row) == 0)
        layers[k] = {
            "width": len(left),
            "perfect": perfect,
            "matchings": n_match,
            "forced_rows": forced,
            "empty_rows": empty,
        }
    all_perfect = all(v["perfect"] for v in layers.values())
    unique_all = all(
        v["matchings"] == 1
        for v in layers.values()
        if v["matchings"] is not None
    )
    return {
        "n": n,
        "all_layers_perfect": all_perfect,
        "all_counted_layers_unique": unique_all,
        "layers": {str(k): v for k, v in layers.items()},
    }


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze_case(name)
        r = results[name]
        counts = [
            v["matchings"]
            for v in r["layers"].values()
            if v["matchings"] is not None
        ]
        print(
            f"{name}: n={r['n']} perfect={r['all_layers_perfect']} "
            f"unique={r['all_counted_layers_unique']} "
            f"matching-counts={counts}"
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/perpendicular_support_matching.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "count_cap": COUNT_CAP,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Perpendicular-support matching skeleton",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| case | n | every layer has a perfect matching | all counted "
        "layers unique | per-layer matching counts |",
        "|---|---:|---|---|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        counts = [
            v["matchings"]
            for v in r["layers"].values()
            if v["matchings"] is not None
        ]
        lines.append(
            f"| {name} | {r['n']} | {r['all_layers_perfect']} | "
            f"{r['all_counted_layers_unique']} | {counts} |"
        )
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

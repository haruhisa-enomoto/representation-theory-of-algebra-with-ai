"""Maximal-chain (basic word) counts of the two closure lattices.

A maximal chain of the graded lattice `L_Q` (respectively `L_S`) is an
ordering of `ind A` in which every prefix is quotient-closed (respectively
submodule-closed) — equivalently a complete right (left) rejective chain,
each of which induces a quasi-hereditary structure on the endomorphism
algebra tower by Iyama's rejective-chain theory.  This experiment compares
`#maxchains(L_Q)` with `#maxchains(L_S)` on the control battery.

Run at repository root:

    uv run python experiments/op-invariance/maximal_chain_count_comparison.py
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

OUT_JSON = ROOT / "data/op-invariance/maximal_chain_count_comparison.json"
OUT_MD = ROOT / "results/op-invariance/maximal_chain_count_comparison.md"
COMMAND = (
    "uv run python experiments/op-invariance/maximal_chain_count_comparison.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based QPA indecomposable indices; "
    "quotient closure = ind Fac(add C) on direct sums, submodule closure "
    "dual; a maximal chain adds one indecomposable per step with every "
    "prefix closed; scope is exactly the listed fixed algebras over GF(2)"
)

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
    "D5_hereditary",
]


def get_case(name: str) -> dict:
    return EXTRA_CASES.get(name) or FL1_CASES[name]


def chain_count(fam: set[frozenset[int]], n: int) -> int:
    full = frozenset(range(n))
    memo: dict[frozenset[int], int] = {}

    def count(c: frozenset[int]) -> int:
        if c == full:
            return 1
        if c in memo:
            return memo[c]
        total = 0
        for x in range(n):
            if x not in c:
                d = frozenset(c | {x})
                if d in fam:
                    total += count(d)
        memo[c] = total
        return total

    if frozenset() not in fam:
        raise AssertionError("empty set must be closed")
    return count(frozenset())


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        cfg = get_case(name)
        status, out = run_gap_program(oracle_program(cfg), 600)
        if status != "ok":
            raise RuntimeError((name, out[-2000:]))
        parsed = parse_oracle(out)
        n = len(parsed["dimensions"])
        lq, ls = closure_families(n, parsed["dimensions"], parsed["images"])
        fam_q = {frozenset(c) for c in lq}
        fam_s = {frozenset(c) for c in ls}
        cq = chain_count(fam_q, n)
        cs = chain_count(fam_s, n)
        results[name] = {
            "n": n,
            "chains_q": cq,
            "chains_s": cs,
            "equal": cq == cs,
        }
        print(f"{name}: n={n} Q={cq} S={cs} equal={cq == cs}")
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/maximal_chain_count_comparison.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Maximal-chain (rejective-chain) count comparison",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| case | n | #maxchains L_Q | #maxchains L_S | equal |",
        "|---|---:|---:|---:|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        lines.append(
            f"| {name} | {r['n']} | {r['chains_q']} | {r['chains_s']} | "
            f"{r['equal']} |"
        )
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

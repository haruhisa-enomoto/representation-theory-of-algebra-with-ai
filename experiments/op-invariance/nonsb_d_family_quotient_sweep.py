"""Systematic D-family quotient sweep for Conjecture OP.

For D_n, orient the branch vertex outward:

    0 -> 1, 0 -> 2, 0 -> 3 -> 4 -> ... -> n-1.

For every nonempty subset of adjacent length-2 paths along the long arm, impose
those monomial relations.  These are non-hereditary quotients of Dynkin
hereditary algebras, hence representation-finite, and they are genuinely
non-special-biserial by the three arrows out of vertex 0.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from nonsb_op_sweep import run_case

REPO_ROOT = Path(__file__).resolve().parents[2]


def d_case(n: int, mask: int) -> tuple[str, dict]:
    if n < 5:
        raise ValueError("D_n branch quotient sweep starts at n=5")
    vertices = [str(i) for i in range(n)]
    arrows = [("a", "0", "1"), ("b", "0", "2"), ("c0", "0", "3")]
    long_names = ["c0"]
    for i, src in enumerate(range(3, n - 1), start=1):
        name = f"c{i}"
        arrows.append((name, str(src), str(src + 1)))
        long_names.append(name)

    pairs = [[long_names[i], long_names[i + 1]] for i in range(len(long_names) - 1)]
    mono = [pair for i, pair in enumerate(pairs) if mask & (1 << i)]
    tag = "_".join("".join(pair) for pair in mono)
    return f"D{n}_quot_{tag}", {"vertices": vertices, "arrows": arrows, "mono": mono, "bi": []}


def generated_cases(max_n: int, max_mask: int | None) -> list[tuple[str, dict]]:
    cases = []
    for n in range(5, max_n + 1):
        relation_slots = n - 4
        upper = (1 << relation_slots) - 1
        if max_mask is not None:
            upper = min(upper, max_mask)
        for mask in range(1, upper + 1):
            cases.append(d_case(n, mask))
    return cases


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--max-mask", type=int, default=None)
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    rows = []
    for name, cfg in generated_cases(args.max_n, args.max_mask):
        row = run_case(name, cfg, args.timeout)
        rows.append(row)
        print(
            name,
            row["status"],
            "n=" + str(row.get("n_indec")),
            "sum=" + str(row.get("profile_sum")),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            flush=True,
        )

    payload = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "family": f"D5..D{args.max_n} outward branch quotients",
        "max_mask": args.max_mask,
        "case_count": len(rows),
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "rows": rows,
    }
    out = Path(args.out) if args.out else REPO_ROOT / "data" / (
        "nonsb_d_family_quotients_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE", out)

    failures = [r for r in rows if r.get("status") != "done" or not r.get("op_ok") or not r.get("dual_ok")]
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

"""Systematic radical-square-zero oriented-cycle OP sweep.

Cases have an oriented n-cycle and extra exits from selected cycle vertices.
All length-2 paths are killed.  The quiver has an oriented cycle, so these are
not quotients of acyclic Dynkin path algebras.  They are non-special-biserial
whenever a cycle vertex has at least two extra exits.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from nondynkin_op_sweep import rad_power_relations, summarize
from nonsb_op_sweep import run_case

REPO_ROOT = Path(__file__).resolve().parents[2]


def cycle_case(n: int, exits: dict[int, int]) -> tuple[str, dict]:
    vertices = [str(i) for i in range(n)]
    arrows = [(f"c{i}", str(i), str((i + 1) % n)) for i in range(n)]
    parts = []
    for vertex, count in sorted(exits.items()):
        parts.append(f"v{vertex}e{count}")
        for j in range(count):
            leaf = f"u{vertex}_{j}"
            vertices.append(leaf)
            arrows.append((f"a{vertex}_{j}", str(vertex), leaf))
    mono = rad_power_relations(arrows, 2)
    return f"rad2_cycle{n}_{'_'.join(parts)}", {
        "vertices": vertices,
        "arrows": arrows,
        "mono": mono,
        "bi": [],
    }


def generated_cases(max_n: int, pattern_set: str) -> list[tuple[str, dict]]:
    cases = []
    for n in range(2, max_n + 1):
        if pattern_set == "single":
            patterns: list[dict[int, int]] = [{0: 2}]
        elif pattern_set == "light":
            patterns: list[dict[int, int]] = [{0: 2}]
            if n >= 4:
                patterns.append({0: 2, n // 2: 1})
        elif pattern_set == "full":
            patterns = [
                {0: 2},
                {0: 2, 1 % n: 1},
                {0: 2, 1 % n: 2},
            ]
            if n >= 4:
                mid = n // 2
                patterns.extend([{0: 2, mid: 1}, {0: 2, mid: 2}])
        else:
            raise ValueError(f"unknown pattern set: {pattern_set}")
        seen = set()
        for pattern in patterns:
            key = tuple(sorted(pattern.items()))
            if key in seen:
                continue
            seen.add(key)
            cases.append(cycle_case(n, pattern))
    return cases


def write_payload(out: Path, started_at: str, rows: list[dict], max_n: int) -> None:
    payload = {
        "created_at": started_at,
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "scope": f"radical-square-zero oriented cycles n<= {max_n}",
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "summary": summarize(rows),
        "rows": rows,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=8)
    parser.add_argument("--min-n", type=int, default=2)
    parser.add_argument("--pattern-set", choices=["full", "light", "single"], default="full")
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    started_at = datetime.now().isoformat(timespec="seconds")
    out = Path(args.out) if args.out else REPO_ROOT / "data" / (
        "nondynkin_rad2_cycle_sweep_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )
    rows = []
    all_cases = [(name, cfg) for name, cfg in generated_cases(args.max_n, args.pattern_set)
                 if int(name.split("_")[1][5:]) >= args.min_n]
    for idx, (name, cfg) in enumerate(all_cases):
        row = run_case(name, cfg, args.timeout)
        row["index"] = idx
        row["has_oriented_cycle_by_construction"] = True
        row["not_dynkin_quotient_reason"] = "oriented cycle"
        rows.append(row)
        write_payload(out, started_at, rows, args.max_n)
        print(
            idx,
            name,
            row["status"],
            "n=" + str(row.get("n_indec")),
            "sum=" + str(row.get("profile_sum")),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            flush=True,
        )
    print("SUMMARY", summarize(rows), flush=True)
    print("WROTE", out, flush=True)


if __name__ == "__main__":
    main()

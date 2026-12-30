"""Cyclic Nakayama OP sweep.

Algebras are oriented n-cycles with all paths of length L killed.  For L >= 3
these are non-radical-square-zero and non-Dynkin-quiver examples, while still
representation-finite for a clear reason: they are Nakayama algebras.

The run is checkpointed after every case.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from nondynkin_op_sweep import rad_power_relations, summarize
from nonsb_op_sweep import run_case

REPO_ROOT = Path(__file__).resolve().parents[2]


def cyclic_nakayama_cfg(n: int, loewy: int) -> dict:
    vertices = [str(i) for i in range(n)]
    arrows = [(f"c{i}", str(i), str((i + 1) % n)) for i in range(n)]
    return {
        "vertices": vertices,
        "arrows": arrows,
        "mono": rad_power_relations(arrows, loewy),
        "bi": [],
    }


def generated_cases(
    min_n: int,
    max_n: int,
    min_loewy: int,
    max_loewy: int,
    max_expected_sum: int,
) -> list[tuple[str, dict, int]]:
    cases = []
    for n in range(min_n, max_n + 1):
        for loewy in range(min_loewy, max_loewy + 1):
            expected_sum = (loewy + 1) ** n
            if expected_sum > max_expected_sum:
                continue
            cases.append((f"cyclic_nakayama_n{n}_L{loewy}", cyclic_nakayama_cfg(n, loewy), expected_sum))
    return cases


def write_payload(out: Path, started_at: str, rows: list[dict], args: argparse.Namespace) -> None:
    payload = {
        "created_at": started_at,
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "scope": "cyclic Nakayama, oriented cycle with rad^L=0, L>=3",
        "max_n": args.max_n,
        "max_loewy": args.max_loewy,
        "max_expected_sum": args.max_expected_sum,
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "summary": summarize(rows),
        "rows": rows,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-n", type=int, default=2)
    parser.add_argument("--max-n", type=int, default=10)
    parser.add_argument("--min-loewy", type=int, default=3)
    parser.add_argument("--max-loewy", type=int, default=10)
    parser.add_argument("--max-expected-sum", type=int, default=100000)
    parser.add_argument("--timeout", type=int, default=240)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    started_at = datetime.now().isoformat(timespec="seconds")
    out = Path(args.out) if args.out else REPO_ROOT / "data" / (
        "cyclic_nakayama_op_sweep_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )

    rows: list[dict] = []
    for idx, (name, cfg, expected_sum) in enumerate(
        generated_cases(args.min_n, args.max_n, args.min_loewy, args.max_loewy, args.max_expected_sum)
    ):
        row = run_case(name, cfg, args.timeout)
        row["index"] = idx
        row["nakayama"] = True
        row["rad2_zero"] = False
        row["not_dynkin_quotient_reason"] = "oriented cycle"
        row["expected_profile_sum"] = expected_sum
        row["expected_sum_ok"] = row.get("profile_sum") == expected_sum
        rows.append(row)
        write_payload(out, started_at, rows, args)
        print(
            idx,
            name,
            row["status"],
            "nind=" + str(row.get("n_indec")),
            "sum=" + str(row.get("profile_sum")),
            "exp=" + str(expected_sum),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            flush=True,
        )

    print("SUMMARY", summarize(rows), flush=True)
    print("WROTE", out, flush=True)


if __name__ == "__main__":
    main()

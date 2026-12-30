"""Curated QPA-only OP sweep beyond the FD-applet/string pipeline.

This intentionally reuses the small AR-knitting backend from nonsb_op_test.py
without changing that script.  Default cases are non-hereditary quotients of
Dynkin branch quivers, so the hereditary ORT theorem is not the explanation.
They remain representation-finite because modules over a quotient of a
representation-finite algebra are a full subcategory of the original module
category.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from subcat.nonsb_op_test import op_cfg, profiles

REPO_ROOT = Path(__file__).resolve().parents[2]


def valency_certificate(cfg: dict) -> dict:
    incoming = {v: 0 for v in cfg["vertices"]}
    outgoing = {v: 0 for v in cfg["vertices"]}
    for _label, src, tgt in cfg["arrows"]:
        outgoing[src] += 1
        incoming[tgt] += 1
    return {
        "max_in": max(incoming.values(), default=0),
        "max_out": max(outgoing.values(), default=0),
        "non_special_biserial_by_valency": (
            max(incoming.values(), default=0) > 2
            or max(outgoing.values(), default=0) > 2
        ),
        "incoming": incoming,
        "outgoing": outgoing,
    }


CASES = {
    "D5_branch_tail_cut": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "3"),
            ("d", "3", "4"),
        ],
        "mono": [["c", "d"]],
        "bi": [],
    },
    "D5_other_tail_cut": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "3"),
            ("d", "1", "4"),
        ],
        "mono": [["a", "d"]],
        "bi": [],
    },
    "D6_long_arm_first_cut": {
        "vertices": ["0", "1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "4"),
            ("d", "4", "5"),
            ("e", "5", "3"),
        ],
        "mono": [["c", "d"]],
        "bi": [],
    },
    "D6_long_arm_second_cut": {
        "vertices": ["0", "1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "4"),
            ("d", "4", "5"),
            ("e", "5", "3"),
        ],
        "mono": [["d", "e"]],
        "bi": [],
    },
    "E6_left_arm_cut": {
        "vertices": ["0", "1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("d", "2", "3"),
            ("c", "0", "4"),
            ("e", "4", "5"),
        ],
        "mono": [["b", "d"]],
        "bi": [],
    },
    "E6_right_arm_cut": {
        "vertices": ["0", "1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("d", "2", "3"),
            ("c", "0", "4"),
            ("e", "4", "5"),
        ],
        "mono": [["c", "e"]],
        "bi": [],
    },
    "E6_two_arm_cuts": {
        "vertices": ["0", "1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("d", "2", "3"),
            ("c", "0", "4"),
            ("e", "4", "5"),
        ],
        "mono": [["b", "d"], ["c", "e"]],
        "bi": [],
    },
}


def run_case(name: str, cfg: dict, timeout: int | None) -> dict:
    row = {
        "case": name,
        "vertices": cfg["vertices"],
        "arrows": cfg["arrows"],
        "mono": cfg.get("mono", []),
        "bi": cfg.get("bi", []),
        "valency": valency_certificate(cfg),
    }
    pq_a, ps_a, err_a = profiles(cfg, want_sub=True, timeout=timeout)
    if pq_a is None:
        row.update({"status": "A_error", "error": err_a})
        return row
    pq_op, _ps_op, err_op = profiles(op_cfg(cfg), want_sub=False, timeout=timeout)
    if pq_op is None:
        row.update({"status": "op_error", "error": err_op, "profile_Q_A": pq_a, "profile_S_A": ps_a})
        return row
    row.update(
        {
            "status": "done",
            "profile_Q_A": pq_a,
            "profile_S_A": ps_a,
            "profile_Q_op": pq_op,
            "n_indec": len(pq_a) - 1,
            "op_ok": pq_a == pq_op,
            "dual_ok": ps_a == pq_op,
            "profile_sum": sum(pq_a),
        }
    )
    return row


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None)
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument("--cases", nargs="*", default=list(CASES))
    args = parser.parse_args()

    rows = []
    for name in args.cases:
        row = run_case(name, CASES[name], args.timeout)
        rows.append(row)
        print(
            name,
            row["status"],
            "n=" + str(row.get("n_indec")),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            "nonSB=" + str(row["valency"]["non_special_biserial_by_valency"]),
            flush=True,
        )

    payload = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "rows": rows,
    }
    out = Path(args.out) if args.out else REPO_ROOT / "data" / (
        "nonsb_op_sweep_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE", out)


if __name__ == "__main__":
    main()

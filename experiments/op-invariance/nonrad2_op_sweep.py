"""QPA-only sweep for non-radical-square-zero examples.

Rows are generated so that at least one length-2 path survives.  The main
families use a loop with nilpotency >= 3 or a surviving tail path after an
exit, so the quiver is non-Dynkin and the algebra is genuinely non-special
biserial by valency.

The output JSON is checkpointed after every case.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from nondynkin_op_sweep import loop_exit_case, summarize
from nonsb_op_sweep import run_case

REPO_ROOT = Path(__file__).resolve().parents[2]


def length2_paths(cfg: dict) -> list[list[str]]:
    by_source: dict[str, list[tuple[str, str, str]]] = {}
    for arrow in cfg["arrows"]:
        by_source.setdefault(arrow[1], []).append(arrow)
    out = []
    for label1, _src1, tgt1 in cfg["arrows"]:
        for label2, _src2, _tgt2 in by_source.get(tgt1, []):
            out.append([label1, label2])
    return out


def is_rad2_zero(cfg: dict) -> bool:
    mono = {tuple(path) for path in cfg.get("mono", [])}
    # Binomial length-2 relations are not treated as zero relations here.
    return all(tuple(path) in mono for path in length2_paths(cfg))


def generated_cases() -> list[tuple[str, dict]]:
    cases: list[tuple[str, dict]] = []

    # Loop square survives: x^p=0 with p >= 3, and x*exit killed.
    for power in [3, 4, 5]:
        for exits in [2, 3]:
            cases.append(loop_exit_case(power, exits, tuple(0 for _ in range(exits)), ()))

    # Loop square survives, and one exit branch may continue.
    for power in [3, 4]:
        cases.append(loop_exit_case(power, 2, (1, 0), ()))
        cases.append(loop_exit_case(power, 2, (1, 0), (0,)))

    # x^2=0, but an exit-tail length-2 or length-3 path survives.
    for tail_len in [1, 2, 3]:
        cases.append(loop_exit_case(2, 2, (tail_len, 0), ()))
        cases.append(loop_exit_case(2, 2, (tail_len, 0), (0,)))

    # Three exits, one tail: out-degree 4 at the loop vertex.
    for power in [2, 3]:
        cases.append(loop_exit_case(power, 3, (1, 0, 0), ()))
        cases.append(loop_exit_case(power, 3, (1, 0, 0), (0,)))

    out = []
    seen = set()
    for name, cfg in cases:
        if name in seen:
            continue
        seen.add(name)
        if is_rad2_zero(cfg):
            continue
        out.append((name, cfg))
    return out


def write_payload(out: Path, started_at: str, rows: list[dict]) -> None:
    payload = {
        "created_at": started_at,
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "scope": "non-radical-square-zero loop/exit non-Dynkin examples",
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "summary": summarize(rows),
        "rows": rows,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--start", type=int, default=0)
    args = parser.parse_args()

    cases = generated_cases()
    if args.limit is not None:
        cases = cases[args.start : args.start + args.limit]
    elif args.start:
        cases = cases[args.start :]

    started_at = datetime.now().isoformat(timespec="seconds")
    out = Path(args.out) if args.out else REPO_ROOT / "data" / (
        "nonrad2_op_sweep_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )

    rows: list[dict] = []
    for idx, (name, cfg) in enumerate(cases, start=args.start):
        row = run_case(name, cfg, args.timeout)
        row["index"] = idx
        row["rad2_zero"] = is_rad2_zero(cfg)
        row["surviving_length2_paths"] = [
            path for path in length2_paths(cfg) if tuple(path) not in {tuple(r) for r in cfg.get("mono", [])}
        ]
        row["has_loop"] = True
        row["not_dynkin_quotient_reason"] = "loop"
        rows.append(row)
        write_payload(out, started_at, rows)
        print(
            idx,
            name,
            row["status"],
            "n=" + str(row.get("n_indec")),
            "sum=" + str(row.get("profile_sum")),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            "surv2=" + str(len(row["surviving_length2_paths"])),
            flush=True,
        )

    print("SUMMARY", summarize(rows), flush=True)
    print("WROTE", out, flush=True)


if __name__ == "__main__":
    main()

"""QPA-only OP sweep for non-Dynkin-quiver examples.

The earlier quotient sweeps used quotients of Dynkin hereditary algebras.  This
script instead generates small algebras whose quivers contain loops or oriented
cycles, so they are not quotients of acyclic Dynkin path algebras.  Successful
rows are still only experimental evidence: the backend is GF(2) QPA
AR-knitting, with cap/timeout guards for likely representation-infinite cases.

The script writes the JSON output after every case, so interrupted long runs
still leave machine-readable progress.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from nonsb_op_sweep import run_case

REPO_ROOT = Path(__file__).resolve().parents[2]


def composable_paths(arrows: list[tuple[str, str, str]], length: int) -> list[list[str]]:
    by_source: dict[str, list[tuple[str, str, str]]] = {}
    for arrow in arrows:
        by_source.setdefault(arrow[1], []).append(arrow)

    paths: list[tuple[list[str], str]] = [([label], target) for label, _source, target in arrows]
    for _ in range(1, length):
        new_paths = []
        for labels, target in paths:
            for label, _source, new_target in by_source.get(target, []):
                new_paths.append((labels + [label], new_target))
        paths = new_paths
    return [labels for labels, _target in paths]


def rad_power_relations(arrows: list[tuple[str, str, str]], length: int) -> list[list[str]]:
    seen = set()
    rels = []
    for path in composable_paths(arrows, length):
        key = tuple(path)
        if key not in seen:
            seen.add(key)
            rels.append(path)
    return rels


def loop_exit_case(power: int, exits: int, tail_lengths: tuple[int, ...], cuts: tuple[int, ...]) -> tuple[str, dict]:
    vertices = ["0"]
    arrows = [("x", "0", "0")]
    mono = [["x"] * power]

    for i in range(exits):
        last = "0"
        first = f"v{i}_0"
        vertices.append(first)
        arrows.append((f"a{i}", "0", first))
        mono.append(["x", f"a{i}"])
        last = first
        for t in range(1, tail_lengths[i] + 1):
            nxt = f"v{i}_{t}"
            vertices.append(nxt)
            arrows.append((f"d{i}_{t}", last, nxt))
            if t == 1 and i in cuts:
                mono.append([f"a{i}", f"d{i}_{t}"])
            last = nxt

    tag = "cuts" + "".join(str(i) for i in cuts) if cuts else "nocut"
    name = f"loop_p{power}_e{exits}_tails{''.join(map(str, tail_lengths))}_{tag}"
    return name, {"vertices": vertices, "arrows": arrows, "mono": mono, "bi": []}


def cycle_rad_case(cycle_len: int, exits0: int, exits1: int, radical_power: int) -> tuple[str, dict]:
    vertices = [str(i) for i in range(cycle_len)]
    arrows = []
    for i in range(cycle_len):
        arrows.append((f"c{i}", str(i), str((i + 1) % cycle_len)))
    for j in range(exits0):
        v = f"u{j}"
        vertices.append(v)
        arrows.append((f"a{j}", "0", v))
    for j in range(exits1):
        v = f"w{j}"
        vertices.append(v)
        arrows.append((f"b{j}", "1", v))
    mono = rad_power_relations(arrows, radical_power)
    name = f"cycle{cycle_len}_e0{exits0}_e1{exits1}_rad{radical_power}"
    return name, {"vertices": vertices, "arrows": arrows, "mono": mono, "bi": []}


def two_cycle_mixed_case(tail: bool, radical_power: int) -> tuple[str, dict]:
    vertices = ["0", "1", "2", "3"]
    arrows = [("p", "0", "1"), ("q", "1", "0"), ("a", "0", "2"), ("b", "0", "3")]
    if tail:
        vertices.append("4")
        arrows.append(("d", "2", "4"))
    mono = rad_power_relations(arrows, radical_power)
    name = f"twocycle_twoexits_{'tail' if tail else 'leaf'}_rad{radical_power}"
    return name, {"vertices": vertices, "arrows": arrows, "mono": mono, "bi": []}


def generated_cases() -> list[tuple[str, dict]]:
    cases: list[tuple[str, dict]] = []

    for power in [2, 3]:
        for tails in [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]:
            cases.append(loop_exit_case(power, 2, tails, ()))
            if any(tails):
                cases.append(loop_exit_case(power, 2, tails, (0,)))
    for tails in [(0, 0, 0), (1, 0, 0), (1, 1, 0)]:
        cases.append(loop_exit_case(2, 3, tails, ()))

    for n in [2, 3, 4, 5]:
        cases.append(cycle_rad_case(n, exits0=2, exits1=0, radical_power=2))
        cases.append(cycle_rad_case(n, exits0=2, exits1=0, radical_power=3))
    for n in [2, 3, 4]:
        cases.append(cycle_rad_case(n, exits0=2, exits1=1, radical_power=2))

    for tail in [False, True]:
        cases.append(two_cycle_mixed_case(tail, radical_power=2))
        cases.append(two_cycle_mixed_case(tail, radical_power=3))

    # Stable order and no duplicate names.
    seen = set()
    out = []
    for name, cfg in cases:
        if name in seen:
            raise ValueError(f"duplicate case name: {name}")
        seen.add(name)
        out.append((name, cfg))
    return out


def summarize(rows: list[dict]) -> dict:
    done = [r for r in rows if r.get("status") == "done"]
    matched = [r for r in done if r.get("op_ok") and r.get("dual_ok")]
    failed = [r for r in rows if r.get("status") != "done" or not r.get("op_ok") or not r.get("dual_ok")]
    return {
        "total": len(rows),
        "done": len(done),
        "matched": len(matched),
        "failed_or_skipped": len(failed),
        "max_indec_matched": max((r.get("n_indec", 0) for r in matched), default=0),
        "max_profile_sum_matched": max((r.get("profile_sum", 0) for r in matched), default=0),
    }


def write_payload(out: Path, started_at: str, rows: list[dict]) -> None:
    payload = {
        "created_at": started_at,
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "scope": "loop/oriented-cycle non-Dynkin quivers",
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "summary": summarize(rows),
        "rows": rows,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None)
    parser.add_argument("--timeout", type=int, default=240)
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
        "nondynkin_op_sweep_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )

    rows: list[dict] = []
    for idx, (name, cfg) in enumerate(cases, start=args.start):
        row = run_case(name, cfg, args.timeout)
        row["index"] = idx
        row["has_loop"] = any(src == tgt for _label, src, tgt in cfg["arrows"])
        row["has_oriented_cycle_by_construction"] = name.startswith("cycle") or name.startswith("twocycle")
        row["not_dynkin_quotient_reason"] = "loop" if row["has_loop"] else "oriented cycle"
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
            flush=True,
        )

    write_payload(out, started_at, rows)
    print("SUMMARY", summarize(rows), flush=True)
    print("WROTE", out, flush=True)


if __name__ == "__main__":
    main()

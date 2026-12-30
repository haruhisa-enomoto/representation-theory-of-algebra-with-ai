"""Faithful rank-five controls for the v=3, m=4 loop residuals.

The four fixed algebras are right-module bound-quiver algebras over GF(2).
For every algebra and its opposite, QPA enumerates all indecomposables.  The
faithful Q core is computed by traces from all injectives, and the faithful S
core by the joint kernels of all maps to all projectives.  Thus the singleton
test uses maps from/to the whole selected direct sum, not single-module
factor/submodule tests.

Run at repository root:

    bash tools/uv-run python \
      experiments/op-invariance/bottom_rank5_v3m4_loop_residual_control.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import oracle_program, parse_oracle
from subcat.nonsb_op_test import op_cfg, pack_row, packed_basis
from subcat.qpa_pipeline_lib import run_gap_program

OUT_JSON = ROOT / "data/op-invariance/bottom_rank5_v3m4_loop_residual_control.json"
OUT_MD = ROOT / "results/op-invariance/bottom_rank5_v3m4_loop_residual_control.md"


CASES = {
    "loop_two_exits_dead": {
        "vertices": ["0", "1", "2"],
        "arrows": [("x", "0", "0"), ("a", "0", "1"), ("b", "0", "2")],
        "mono": [["x", "x"], ["x", "a"], ["x", "b"]],
        "bi": [],
    },
    "loop_two_exits_one_live": {
        "vertices": ["0", "1", "2"],
        "arrows": [("x", "0", "0"), ("a", "0", "1"), ("b", "0", "2")],
        "mono": [["x", "x"], ["x", "b"]],
        "bi": [],
    },
    "loop_through_projective_tail": {
        "vertices": ["0", "1", "2"],
        "arrows": [("x", "0", "0"), ("a", "0", "1"), ("b", "2", "0")],
        "mono": [["x", "x"], ["x", "a"]],
        "bi": [],
    },
    "loop_merge_one_live": {
        "vertices": ["0", "1", "2"],
        "arrows": [("x", "0", "0"), ("a", "0", "1"), ("c", "2", "1")],
        "mono": [["x", "x"]],
        "bi": [],
    },
}

EXPECTED = {
    "loop_two_exits_dead": (11, 4, 6),
    "loop_two_exits_one_live": (17, 4, 4),
    "loop_through_projective_tail": (17, 4, 4),
    "loop_merge_one_live": (15, 4, 5),
}


def rank(rows: list[int]) -> int:
    return len(packed_basis(rows))


def packed_images(parsed: dict) -> dict[tuple[int, int], list[int]]:
    return {
        key: [pack_row(row) for row in rows]
        for key, rows in parsed["images"].items()
    }


def stacked_rows(
    packed: dict[tuple[int, int], list[int]],
    dims: list[int],
    source: int,
    targets: list[int],
) -> list[int]:
    rows = [0] * dims[source]
    offset = 0
    for target in targets:
        data = packed.get((source, target), [])
        if not data:
            continue
        if len(data) % dims[source]:
            raise AssertionError("IMG row count not divisible by source dimension")
        hom_count = len(data) // dims[source]
        for h in range(hom_count):
            for r in range(dims[source]):
                rows[r] |= data[h * dims[source] + r] << offset
            offset += dims[target]
    return rows


def run_one(config: dict) -> dict:
    status, output = run_gap_program(oracle_program(config), 300)
    if status != "ok":
        raise RuntimeError(f"QPA failed with status {status}: {output[-500:]}")
    parsed = parse_oracle(output)
    packed = packed_images(parsed)
    dims = parsed["dimensions"]
    n = len(dims)
    if len(parsed["metadata"]) != n:
        raise AssertionError("incomplete module metadata")
    if len(parsed["projectives"]) != len(config["vertices"]):
        raise AssertionError("unexpected number of indecomposable projectives")
    if len(parsed["injectives"]) != len(config["vertices"]):
        raise AssertionError("unexpected number of indecomposable injectives")

    def trace_rows(sources: list[int], target: int) -> list[int]:
        return sum((packed.get((source, target), []) for source in sources), [])

    def q_closure(seed: set[int]) -> set[int]:
        closed = set(seed)
        changed = True
        while changed:
            changed = False
            for target in range(n):
                if target in closed:
                    continue
                if rank(trace_rows(sorted(closed), target)) == dims[target]:
                    closed.add(target)
                    changed = True
        return closed

    def s_closure(seed: set[int]) -> set[int]:
        closed = set(seed)
        changed = True
        while changed:
            changed = False
            for source in range(n):
                if source in closed:
                    continue
                if rank(stacked_rows(packed, dims, source, sorted(closed))) == dims[source]:
                    closed.add(source)
                    changed = True
        return closed

    q_core = {
        y
        for y in range(n)
        if rank(trace_rows(parsed["injectives"], y)) == dims[y]
    }
    s_core = {
        y
        for y in range(n)
        if rank(stacked_rows(packed, dims, y, parsed["projectives"])) == dims[y]
    }
    if len(q_core) != len(s_core):
        raise AssertionError("Ringel core-size check failed")
    if q_closure(set(parsed["injectives"])) != q_core:
        raise AssertionError("injective trace core != full Q closure")
    if s_closure(set(parsed["projectives"])) != s_core:
        raise AssertionError("projective joint-kernel core != full S closure")

    q_out = set(range(n)) - q_core
    s_out = set(range(n)) - s_core
    q_addable = []
    for x in sorted(q_out):
        kills = any(
            y != x
            and rank(
                trace_rows(parsed["injectives"], y)
                + packed.get((x, y), [])
            )
            == dims[y]
            for y in q_out
        )
        if not kills:
            q_addable.append(x)

    s_addable = []
    for x in sorted(s_out):
        kills = any(
            y != x
            and rank(
                stacked_rows(
                    packed, dims, y, parsed["projectives"] + [x]
                )
            )
            == dims[y]
            for y in s_out
        )
        if not kills:
            s_addable.append(x)

    q_addable_by_closure = [
        x for x in sorted(q_out) if q_closure(q_core | {x}) == q_core | {x}
    ]
    s_addable_by_closure = [
        x for x in sorted(s_out) if s_closure(s_core | {x}) == s_core | {x}
    ]
    if q_addable_by_closure != q_addable:
        raise AssertionError("Q singleton trace test != full closure")
    if s_addable_by_closure != s_addable:
        raise AssertionError("S singleton joint-kernel test != full closure")

    torsionless = [
        {
            "index": i + 1,
            **parsed["metadata"][i],
            "projective": i in parsed["projectives"],
        }
        for i in sorted(s_core)
    ]
    return {
        "indecomposables": n,
        "core_size_q": len(q_core),
        "core_size_s": len(s_core),
        "faithful_rank5_q": len(q_addable),
        "faithful_rank5_s": len(s_addable),
        "q_core_indices": [i + 1 for i in sorted(q_core)],
        "s_core_indices": [i + 1 for i in sorted(s_core)],
        "q_addable_indices": [i + 1 for i in q_addable],
        "s_addable_indices": [i + 1 for i in s_addable],
        "torsionless_modules": torsionless,
    }


def main() -> None:
    rows = []
    for name, config in CASES.items():
        direct = run_one(config)
        opposite = run_one(op_cfg(config))
        expected_n, expected_core, expected_f5 = EXPECTED[name]
        expected = (
            expected_n,
            expected_core,
            expected_core,
            expected_f5,
            expected_f5,
        )
        for side_name, result in (("direct", direct), ("opposite", opposite)):
            observed = (
                result["indecomposables"],
                result["core_size_q"],
                result["core_size_s"],
                result["faithful_rank5_q"],
                result["faithful_rank5_s"],
            )
            if observed != expected:
                raise AssertionError(
                    f"{name} {side_name}: expected {expected}, observed {observed}"
                )
        if direct["faithful_rank5_q"] != direct["faithful_rank5_s"]:
            raise AssertionError(f"{name}: FL1 mismatch")
        if direct["faithful_rank5_q"] != opposite["faithful_rank5_s"]:
            raise AssertionError(f"{name}: Q(A) != S(Aop) at the faithful singleton")
        if direct["faithful_rank5_s"] != opposite["faithful_rank5_q"]:
            raise AssertionError(f"{name}: S(A) != Q(Aop) at the faithful singleton")
        rows.append(
            {
                "case": name,
                "config": config,
                "direct": direct,
                "opposite": opposite,
            }
        )

    payload = {
        "date": "2026-07-13",
        "field": "GF(2)",
        "conventions": (
            "right modules; Q core by full injective trace; S core by full "
            "projective joint-kernel test; singleton closures are direct-sum safe"
        ),
        "command": (
            "bash tools/uv-run python experiments/op-invariance/"
            "bottom_rank5_v3m4_loop_residual_control.py"
        ),
        "asserted_expected_tuples": {
            name: {
                "indecomposables": values[0],
                "core_size_q_and_s": values[1],
                "faithful_rank5_q_and_s": values[2],
                "scope": "direct and opposite",
            }
            for name, values in EXPECTED.items()
        },
        "rows": rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Bottom-rank-five v=3,m=4 loop residual control",
        "",
        "Date: 2026-07-13. Field: `GF(2)`. Conventions: right modules.",
        "The cores and singleton closures use full direct-sum trace/joint-kernel tests.",
        "The run asserts every displayed indecomposable/core/fringe tuple for both",
        "the direct algebra and its opposite before writing these artifacts.",
        "",
        "| case | indecs | core Q/S | faithful rank 5 Q/S | opposite check |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in rows:
        d = row["direct"]
        o = row["opposite"]
        lines.append(
            f"| `{row['case']}` | {d['indecomposables']} | "
            f"{d['core_size_q']} / {d['core_size_s']} | "
            f"{d['faithful_rank5_q']} / {d['faithful_rank5_s']} | "
            f"{o['faithful_rank5_q']} / {o['faithful_rank5_s']} |"
        )
    lines += [
        "",
        "Exact command:",
        "",
        "```bash",
        payload["command"],
        "```",
        "",
        "The JSON records the core/addable indices and all four torsionless module",
        "dimension/top/socle vectors for every direct case and opposite.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

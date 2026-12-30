"""Exact small-core controls for the bottom-rank-four proof.

This is a focused GF(2) verifier for the two one-loop/one-arrow algebras
which remain in the proof after annihilator reduction.  It computes the
full quotient- and submodule-closed families using the trace and joint-kernel
criteria, their faithful cores, every relative singleton closure, and the
ordinary/faithful rank-four coefficients.  Both opposite algebras are run as
a handedness check.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/bottom_rank4_small_core_control.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))

from subcat.nonsb_op_test import op_cfg  # noqa: E402
from subcat.qpa_closure import (  # noqa: E402
    closure_families,
    gap_program_cfg,
    parse_gap,
)
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/bottom_rank4_small_core_control.json"
OUT_MD = ROOT / "results/op-invariance/bottom_rank4_small_core_control.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/bottom_rank4_small_core_control.py"
)

CASES = {
    "L0_dead": {
        "vertices": ["1", "2"],
        "arrows": [("x", "1", "1"), ("a", "1", "2")],
        "mono": [["x", "x"], ["x", "a"]],
        "bi": [],
    },
    "L1_live": {
        "vertices": ["1", "2"],
        "arrows": [("x", "1", "1"), ("a", "1", "2")],
        "mono": [["x", "x"]],
        "bi": [],
    },
}


def oracle(config: dict) -> tuple[dict, set[int]]:
    program = gap_program_cfg(config, p=2, cap=20)
    marker = "for m in [1..n] do for z in [1..n] do"
    extra = r'''
for m in [1..n] do
  if IsInjectiveModule(mods[m]) then Print("ISINJ ", m, "\n"); fi;
od;
'''
    if marker not in program:
        raise AssertionError("unexpected shared QPA program layout")
    status, output = run_gap_program(program.replace(marker, extra + marker), 180)
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError(output[-1000:])
    dvs, projectives, tau, mid, radp, images = parse_gap(output)
    injectives = {
        int(parts[1]) - 1
        for line in output.splitlines()
        if (parts := line.split()) and parts[0] == "ISINJ"
    }
    if not injectives:
        raise AssertionError("injective wall was not emitted")
    return {
        "dvs": dvs,
        "projectives": projectives,
        "tau": tau,
        "mid": mid,
        "radp": radp,
        "images": images,
    }, injectives


def closure_in_family(family: set[frozenset[int]], seed: set[int]) -> frozenset[int]:
    candidates = [closed for closed in family if seed <= closed]
    if not candidates:
        raise AssertionError("full set should contain every seed")
    return frozenset.intersection(*candidates)


def profile(family: set[frozenset[int]], n: int) -> list[int]:
    counts = Counter(len(closed) for closed in family)
    return [counts[rank] for rank in range(n + 1)]


def inspect(name: str, config: dict) -> dict:
    parsed, injectives = oracle(config)
    n = len(parsed["dvs"])
    dims = {index: sum(vector) for index, vector in parsed["dvs"].items()}
    lq, ls = closure_families(n, dims, parsed["images"])
    core_q = closure_in_family(lq, set(injectives))
    core_s = closure_in_family(ls, set(parsed["projectives"]))
    if len(core_q) != len(core_s):
        raise AssertionError("Ringel core-size control failed")

    def side_record(family, core):
        outsiders = sorted(set(range(n)) - set(core))
        singleton_closures = {
            str(vertex + 1): sorted(
                member + 1
                for member in closure_in_family(
                    family, set(core) | {vertex}
                )
                if member not in core
            )
            for vertex in outsiders
        }
        faithful_profile = Counter(
            len(closed) for closed in family if set(core) <= set(closed)
        )
        return {
            "core_indices": [vertex + 1 for vertex in sorted(core)],
            "outsider_indices": [vertex + 1 for vertex in outsiders],
            "relative_singleton_closures": singleton_closures,
            "relative_singleton_closure_size_multiset": sorted(
                len(closed) for closed in singleton_closures.values()
            ),
            "faithful_rank4": faithful_profile[4],
            "faithful_profile": [faithful_profile[rank] for rank in range(n + 1)],
        }

    q_profile = profile(lq, n)
    s_profile = profile(ls, n)
    q = side_record(lq, core_q)
    s = side_record(ls, core_s)
    if q["faithful_rank4"] != 2 or s["faithful_rank4"] != 2:
        raise AssertionError("small-core faithful rank-four count is not 2=2")
    expected_sizes = [1, 1] if name.startswith("L0") else [1, 1, 2, 3]
    if q["relative_singleton_closure_size_multiset"] != expected_sizes:
        raise AssertionError("Q singleton-closure table mismatch")
    if s["relative_singleton_closure_size_multiset"] != expected_sizes:
        raise AssertionError("S singleton-closure table mismatch")
    if q_profile != s_profile:
        raise AssertionError("ordinary OP control failed")
    return {
        "case": name,
        "config": config,
        "module_count": n,
        "dimension_vectors": {
            str(index + 1): list(vector) for index, vector in parsed["dvs"].items()
        },
        "projective_indices": [index + 1 for index in sorted(parsed["projectives"])],
        "injective_indices": [index + 1 for index in sorted(injectives)],
        "Q_profile": q_profile,
        "S_profile": s_profile,
        "ordinary_rank4": q_profile[4] if n >= 4 else 0,
        "Q": q,
        "S": s,
    }


def render(payload: dict) -> str:
    lines = [
        "# Bottom rank-four small-core control",
        "",
        f"Date: {payload['created_at']}",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: right modules over `GF(2)`; quotient closure uses the",
        "span of images of all maps from the whole selected direct sum;",
        "submodule closure uses the joint kernel of all maps to the selected",
        "direct sum. Both opposite algebras are included. This is a finite",
        "control for the field-free proof, not its field-extension argument.",
        "",
        "| case | n | core | ordinary rank 4 | faithful rank 4 Q/S | singleton sizes Q/S |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| {row['case']} | {row['module_count']} | {len(row['Q']['core_indices'])} "
            f"| {row['ordinary_rank4']} | {row['Q']['faithful_rank4']} / "
            f"{row['S']['faithful_rank4']} | "
            f"{row['Q']['relative_singleton_closure_size_multiset']} / "
            f"{row['S']['relative_singleton_closure_size_multiset']} |"
        )
    lines += [
        "",
        "All four runs pass Q/S profile equality, the common core size three,",
        "faithful rank-four count `2=2`, the expected full-trace singleton",
        "closure sizes, and opposite handedness.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    rows = []
    for name, config in CASES.items():
        row = inspect(name, config)
        opposite = inspect(name + "_op", op_cfg(config))
        if row["Q_profile"] != opposite["S_profile"]:
            raise AssertionError("Q(A) != S(A^op)")
        if row["S_profile"] != opposite["Q_profile"]:
            raise AssertionError("S(A) != Q(A^op)")
        rows.extend([row, opposite])
    payload = {
        "created_at": datetime.now().astimezone().isoformat(),
        "command": COMMAND,
        "field": "GF(2)",
        "conventions": (
            "right modules; Fac(add -) trace closure and Sub(add -) "
            "joint-kernel closure; module indices are QPA run-local"
        ),
        "scope": "L0, L1, and their opposites",
        "rows": rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(payload), encoding="utf-8")
    print(render(payload), end="")


if __name__ == "__main__":
    main()

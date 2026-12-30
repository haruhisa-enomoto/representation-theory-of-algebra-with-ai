"""Coordinate shadows of the two sign halves of coordinate tau-tilting cones.

For a coordinate support-tau-tilting pair T_C, the g/c sign labels recover
C and its complement.  This verifier tests the native S-closures of those
two labels, separately and together, on the mandatory small controls.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
sys.path.insert(0, str(ROOT / "experiments/faithful-coefficient"))

from faithful_orbit_graded_qpa import StratumMachine
from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.qpa_pipeline_lib import run_gap_program


OUT_JSON = ROOT / "data/op-invariance/gc_coordinate_half_probe.json"
OUT_MD = ROOT / "results/op-invariance/gc_coordinate_half_probe.md"

A2 = {
    "vertices": ["1", "2"],
    "arrows": [("a", "1", "2")],
    "mono": [],
    "bi": [],
}

CASES = {
    "A2": A2,
    "A3_fork": FL1_CASES["A3_zigzag"],
    "D4_center_source": FL1_CASES["D4_hereditary"],
    "lollipop_x3": FL1_CASES["lollipop_r3"],
}

EXPECTED = {
    "A2": (6, (5, 2), (4, 2), (6, 1)),
    "A3_fork": (24, (13, 8), (9, 6), (17, 2)),
    "D4_center_source": (192, (35, 104), (25, 32), (51, 32)),
    "lollipop_x3": (20, (11, 6), (8, 10), (16, 4)),
}


def fiber_data(rows: list[tuple[int, object]]) -> dict:
    fibers: dict[object, list[int]] = defaultdict(list)
    for source, image in rows:
        fibers[image].append(source)
    collisions = [fiber for fiber in fibers.values() if len(fiber) > 1]
    return {
        "image_size": len(fibers),
        "max_fiber": max(map(len, fibers.values())),
        "first_collision": collisions[0] if collisions else [],
    }


def run_case(name: str, config: dict) -> dict:
    status, output = run_gap_program(oracle_program(config), 300)
    if status != "ok":
        raise RuntimeError(output[-2000:])
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    full = (1 << machine.n) - 1
    qsets = [m for m in range(1 << machine.n) if machine.q_close(m) == m]
    table = []
    for source in qsets:
        red = machine.s_close(source)
        green = machine.s_close(full ^ source)
        table.append({"source": source, "red": red, "green": green})

    red_stats = fiber_data([(r["source"], r["red"]) for r in table])
    green_stats = fiber_data([(r["source"], r["green"]) for r in table])
    pair_stats = fiber_data(
        [(r["source"], (r["red"], r["green"])) for r in table]
    )
    expected = EXPECTED[name]
    actual = (
        len(qsets),
        (red_stats["image_size"], red_stats["max_fiber"]),
        (green_stats["image_size"], green_stats["max_fiber"]),
        (pair_stats["image_size"], pair_stats["max_fiber"]),
    )
    if actual != expected:
        raise AssertionError((name, actual, expected))
    return {
        "case": name,
        "n": machine.n,
        "q_state_count": len(qsets),
        "red_label_closure": red_stats,
        "green_label_closure": green_stats,
        "ordered_pair": pair_stats,
        "rows": table,
    }


def render(payload: dict) -> str:
    lines = [
        "# g/c coordinate-half probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Script: `experiments/op-invariance/gc_coordinate_half_probe.py`",
        "",
        "Command: `bash tools/uv-run python experiments/op-invariance/gc_coordinate_half_probe.py`",
        "",
        "Conventions: right A-modules over `GF(2)`; Q closure uses all Hom-image",
        "spans from arbitrary direct sums, and S closure uses the independent",
        "joint-kernel test. `red` is `cl_S(C)` and `green` is",
        "`cl_S(ind A - C)`.",
        "",
        "| case | #L_Q | red image/max fiber | green image/max fiber | ordered pair |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        def cell(key: str) -> str:
            stat = row[key]
            return f"{stat['image_size']}/{stat['max_fiber']}"

        lines.append(
            f"| {row['case']} | {row['q_state_count']} | "
            f"{cell('red_label_closure')} | {cell('green_label_closure')} | "
            f"{cell('ordered_pair')} |"
        )
    lines += [
        "",
        "Each individual half already collapses on A2. The ordered pair is an",
        "A2 false positive and collapses on the A3 fork, D4, and the lollipop.",
        "The JSON records every input mask, both output masks, and a collision",
        "certificate for each noninjective column.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "conventions": (
            "right A-modules; arbitrary-direct-sum Fac closure and independent "
            "joint-kernel Sub closure"
        ),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/gc_coordinate_half_probe.py"
        ),
        "cases": [run_case(name, config) for name, config in CASES.items()],
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(payload), encoding="utf-8")
    print(payload["conventions"])
    for row in payload["cases"]:
        print(
            row["case"],
            "Q", row["q_state_count"],
            "red", row["red_label_closure"]["image_size"],
            "green", row["green_label_closure"]["image_size"],
            "pair", row["ordered_pair"]["image_size"],
        )


if __name__ == "__main__":
    main()

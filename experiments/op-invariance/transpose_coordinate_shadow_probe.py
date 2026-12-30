"""Coordinate shadows of the support-tau-tilting transpose.

For C in L_Q(A), the coordinate quotient of the Auslander algebra has two
canonical projective supports after the standard transpose duality:

* C itself, on the module side; its native S-closed shadow is cl_S(C);
* left_perp(C)={Y:Hom(Y,C)=0}, on the projective-pair side.

The second support is Q-closed, not generally S-closed.  This fixed probe
tests the native S-closed shadows cl_S(C) and cl_S(left_perp(C)), their
join/meet, and their ordered pair on A2, the hereditary A3 fork and D4 star,
and the x^3 lollipop.  Q closure uses all Hom-image spans and S closure uses
joint kernels.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "faithful-coefficient"))

from faithful_orbit_graded_qpa import StratumMachine
from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.qpa_pipeline_lib import run_gap_program


OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "transpose_coordinate_shadow_probe.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "transpose_coordinate_shadow_probe.md"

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
    "A2": (6, {"subclose": 5, "left_perp": 3, "join": 2, "meet": 2, "pair": 5}),
    "A3_fork": (24, {"subclose": 13, "left_perp": 5, "join": 5, "meet": 2, "pair": 13}),
    "D4_center_source": (192, {"subclose": 35, "left_perp": 9, "join": 8, "meet": 8, "pair": 35}),
    "lollipop_x3": (20, {"subclose": 11, "left_perp": 4, "join": 8, "meet": 2, "pair": 11}),
}


def fixed_points(close, n: int) -> list[int]:
    return [mask for mask in range(1 << n) if close(mask) == mask]


def mask_indices(mask: int, n: int) -> list[int]:
    return [i for i in range(n) if mask & (1 << i)]


def run_case(name: str, config: dict) -> dict:
    _status, output = run_gap_program(oracle_program(config), 300)
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    n = machine.n
    qsets = fixed_points(machine.q_close, n)
    hom_nonzero = set(parsed["images"])

    def left_perp(mask: int) -> int:
        answer = 0
        for source in range(n):
            if all(
                (source, target) not in hom_nonzero
                for target in range(n)
                if mask & (1 << target)
            ):
                answer |= 1 << source
        if machine.q_close(answer) != answer:
            raise AssertionError("Hom-left-orthogonal is not Q-closed")
        return answer

    def left_perp_shadow(mask: int) -> int:
        return machine.s_close(left_perp(mask))

    shadows = {
        "subclose": lambda c: machine.s_close(c),
        "left_perp": left_perp_shadow,
        "join": lambda c: machine.s_close(c | left_perp(c)),
        "meet": lambda c: machine.s_close(c) & left_perp_shadow(c),
        "pair": lambda c: (machine.s_close(c), left_perp_shadow(c)),
    }
    stats = {}
    for label, shadow in shadows.items():
        fibers: dict[object, list[int]] = defaultdict(list)
        for closed in qsets:
            fibers[shadow(closed)].append(closed)
        collisions = [fiber for fiber in fibers.values() if len(fiber) > 1]
        stats[label] = {
            "image_size": len(fibers),
            "max_fiber": max(map(len, fibers.values())),
            "first_collision": (
                [mask_indices(mask, n) for mask in collisions[0]] if collisions else []
            ),
        }

    expected_count, expected_images = EXPECTED[name]
    if len(qsets) != expected_count:
        raise AssertionError((name, len(qsets), expected_count))
    for label, expected in expected_images.items():
        if stats[label]["image_size"] != expected:
            raise AssertionError((name, label, stats[label]["image_size"], expected))

    return {
        "case": name,
        "n": n,
        "q_closed_count": len(qsets),
        "module_metadata": [
            {
                "index": i,
                **parsed["metadata"][i],
                "projective": i in parsed["projectives"],
                "injective": i in parsed["injectives"],
            }
            for i in range(n)
        ],
        "shadows": stats,
    }


def render_markdown(payload: dict) -> str:
    lines = [
        "# Transpose coordinate-shadow probe",
        "",
        f"Date: {payload['created_at']}",
        "",
        "Script: `experiments/op-invariance/transpose_coordinate_shadow_probe.py`",
        "",
        "Command: `bash tools/uv-run python experiments/op-invariance/transpose_coordinate_shadow_probe.py`",
        "",
        "Conventions: right modules over GF(2); Q closure uses the full trace",
        "of arbitrary direct sums; S closure uses the full joint-kernel test.",
        "`left_perp` is `cl_S({Y:Hom(Y,C)=0})`. `pair` is the ordered pair",
        "of `cl_S(C)` and that second shadow. Indices use the deterministic QPA ordering;",
        "dimension/top/socle metadata for collision checking are in the JSON.",
        "",
        "| case | n | #L_Q | cl_S image/max fiber | cl_S(left_perp) | join | meet | pair |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["rows"]:
        cells = []
        for key in ("subclose", "left_perp", "join", "meet", "pair"):
            stat = row["shadows"][key]
            cells.append(f"{stat['image_size']}/{stat['max_fiber']}")
        lines.append(
            f"| {row['case']} | {row['n']} | {row['q_closed_count']} | "
            + " | ".join(cells)
            + " |"
        )
    lines += [
        "",
        "The two individual coordinate shadows and their ordered pair already",
        "collapse in A2. Pair-image sizes are only 5/6 on A2, 13/24 on A3,",
        "35/192 on D4, and 11/20 on the lollipop. Thus the nonprojective transpose and its",
        "presentation differential carry essential information; neither projective",
        "support, nor both supports together after native S-closure, can define an",
        "injection into L_S.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    rows = [run_case(name, config) for name, config in CASES.items()]
    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "statement": "Coordinate shadows of the support-tau-tilting transpose fail to retain quotient-closed states.",
        "command": "bash tools/uv-run python experiments/op-invariance/transpose_coordinate_shadow_probe.py",
        "conventions": "right modules over GF(2); arbitrary-direct-sum trace and joint-kernel closures",
        "rows": rows,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(render_markdown(payload) + "\n")
    for row in rows:
        summary = " ".join(
            f"{key}={stat['image_size']}/{stat['max_fiber']}"
            for key, stat in row["shadows"].items()
        )
        print(row["case"], f"Q={row['q_closed_count']}", summary)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact MILP optimization of genuine half-cancellation recruits in type A.

For a fixed orientation and deleted interval X, binary variables choose Z.
The source/sink-cover theorem is encoded exactly by OR variables for each
requirement and AND variables for full q/s coverage.  Linear constraints force
both Z and D=Z-X to be image-closed.  The objective counts intervals which are
non-extreme in Z and extreme in D.  Every returned integral witness is checked
again by the direct combinatorial implementation.

The HiGHS MILP result is a computational optimality certificate, not a formal
proof artifact.  Positive witnesses themselves are exact and field-independent.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "mutation_bound_probe", HERE / "type_a_half_cancellation_census.py"
)
PROBE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(PROBE)


def flip(word: str) -> str:
    return word.translate(str.maketrans("RL", "LR"))


def orbit(word: str) -> set[str]:
    return {word, word[::-1], flip(word), flip(word)[::-1]}


def words(n: int, orbit_representatives: bool):
    all_words = map("".join, itertools.product("RL", repeat=n - 1))
    if orbit_representatives:
        yield from (word for word in all_words if word == min(orbit(word)))
    else:
        yield from all_words


class BinaryMILP:
    def __init__(self) -> None:
        self.names: list[str] = []
        self.row: list[int] = []
        self.col: list[int] = []
        self.data: list[float] = []
        self.lower: list[float] = []
        self.upper: list[float] = []

    def var(self, name: str) -> int:
        index = len(self.names)
        self.names.append(name)
        return index

    def constraint(
        self, coefficients: dict[int, float], lower: float = -math.inf, upper: float = math.inf
    ) -> None:
        r = len(self.lower)
        for variable, coefficient in coefficients.items():
            if coefficient:
                self.row.append(r)
                self.col.append(variable)
                self.data.append(coefficient)
        self.lower.append(lower)
        self.upper.append(upper)

    def or_var(self, name: str, variables: list[int]) -> int:
        answer = self.var(name)
        if not variables:
            self.constraint({answer: 1}, 0, 0)
            return answer
        for variable in variables:
            self.constraint({answer: 1, variable: -1}, 0, math.inf)
        coefficients = {variable: -1 for variable in variables}
        coefficients[answer] = coefficients.get(answer, 0) + 1
        self.constraint(coefficients, -math.inf, 0)
        return answer

    def and_var(self, name: str, variables: list[int]) -> int:
        assert variables
        answer = self.var(name)
        for variable in variables:
            self.constraint({answer: 1, variable: -1}, -math.inf, 0)
        coefficients = {variable: -1 for variable in variables}
        coefficients[answer] = coefficients.get(answer, 0) + 1
        self.constraint(coefficients, -(len(variables) - 1), math.inf)
        return answer

    def solve(self, objective: dict[int, float], time_limit: float | None):
        variable_count = len(self.names)
        matrix = coo_matrix(
            (self.data, (self.row, self.col)),
            shape=(len(self.lower), variable_count),
        ).tocsc()
        c = np.zeros(variable_count)
        for variable, coefficient in objective.items():
            c[variable] = coefficient
        options = {"presolve": True}
        if time_limit is not None:
            options["time_limit"] = time_limit
        return milp(
            c,
            integrality=np.ones(variable_count),
            bounds=Bounds(np.zeros(variable_count), np.ones(variable_count)),
            constraints=LinearConstraint(matrix, self.lower, self.upper),
            options=options,
        )


def direct_extremes(z: int, q_masks, s_masks) -> tuple[int, int]:
    sp = si = 0
    for i in range(len(q_masks)):
        bit = 1 << i
        if not z & bit:
            continue
        if not all(z & candidates for candidates in q_masks[i]):
            sp |= bit
        if not all(z & candidates for candidates in s_masks[i]):
            si |= bit
    return sp, si


def direct_closure(z: int, q_masks, s_masks) -> int:
    q = s = 0
    for i in range(len(q_masks)):
        bit = 1 << i
        if z & bit or all(z & candidates for candidates in q_masks[i]):
            q |= bit
        if z & bit or all(z & candidates for candidates in s_masks[i]):
            s |= bit
    return q & s


def optimize_deleted_interval(
    orientation: str, deleted_index: int, time_limit: float | None
) -> dict:
    modules, q_masks, s_masks = PROBE.coverage_masks(orientation)
    nind = len(modules)
    fullmask = (1 << nind) - 1
    model = BinaryMILP()
    z = [model.var(f"z_{i}") for i in range(nind)]
    model.constraint({z[deleted_index]: 1}, 1, 1)

    full: dict[tuple[str, str, int], int] = {}
    for endpoint in ("Z", "D"):
        for side, all_requirement_masks in (("q", q_masks), ("s", s_masks)):
            for root, requirement_masks in enumerate(all_requirement_masks):
                covered = []
                for r, candidate_mask in enumerate(requirement_masks):
                    candidates = [
                        z[i]
                        for i in range(nind)
                        if candidate_mask >> i & 1
                        and not (endpoint == "D" and i == deleted_index)
                    ]
                    covered.append(
                        model.or_var(f"cover_{endpoint}_{side}_{root}_{r}", candidates)
                    )
                full[(endpoint, side, root)] = model.and_var(
                    f"full_{endpoint}_{side}_{root}", covered
                )

    # Z and D=Z-X are image-closed.
    for root in range(nind):
        qz = full[("Z", "q", root)]
        sz = full[("Z", "s", root)]
        model.constraint({qz: 1, sz: 1, z[root]: -1}, -math.inf, 1)
        qd = full[("D", "q", root)]
        sd = full[("D", "s", root)]
        if root == deleted_index:
            model.constraint({qd: 1, sd: 1}, -math.inf, 1)
        else:
            model.constraint({qd: 1, sd: 1, z[root]: -1}, -math.inf, 1)

    genuine = []
    for root in range(nind):
        if root == deleted_index:
            continue
        qz = full[("Z", "q", root)]
        sz = full[("Z", "s", root)]
        qd = full[("D", "q", root)]
        sd = full[("D", "s", root)]
        newly_extreme = model.var(f"new_extreme_{root}")
        # newly_extreme = (not qd) OR (not sd).
        model.constraint({newly_extreme: 1, qd: 1}, 1, math.inf)
        model.constraint({newly_extreme: 1, sd: 1}, 1, math.inf)
        model.constraint({newly_extreme: 1, qd: 1, sd: 1}, -math.inf, 2)
        g = model.and_var(f"genuine_{root}", [z[root], qz, sz, newly_extreme])
        genuine.append(g)

    started = time.perf_counter()
    result = model.solve({g: -1 for g in genuine}, time_limit)
    seconds = time.perf_counter() - started
    row = {
        "deleted_interval": list(modules[deleted_index]),
        "status": int(result.status),
        "message": result.message,
        "success": bool(result.success),
        "mip_gap": None if getattr(result, "mip_gap", None) is None else float(result.mip_gap),
        "mip_node_count": None
        if getattr(result, "mip_node_count", None) is None
        else int(result.mip_node_count),
        "seconds": round(seconds, 6),
        "variable_count": len(model.names),
        "constraint_count": len(model.lower),
    }
    if result.x is None:
        return row
    chosen = [int(value >= 0.5) for value in result.x]
    zmask = sum(chosen[z[i]] << i for i in range(nind))
    xb = 1 << deleted_index
    dmask = zmask ^ xb
    assert direct_closure(zmask, q_masks, s_masks) == zmask
    assert direct_closure(dmask, q_masks, s_masks) == dmask
    spz, siz = direct_extremes(zmask, q_masks, s_masks)
    spd, sid = direct_extremes(dmask, q_masks, s_masks)
    rq = spd & ~spz & fullmask
    rs = sid & ~siz & fullmask
    found = (spd | sid) & ~((spz | siz) & ~xb) & fullmask
    objective = found.bit_count()
    if result.status == 0:
        assert objective == round(-float(result.fun))
    row.update(
        {
            "objective_found": objective,
            "objective_bound": None
            if getattr(result, "mip_dual_bound", None) is None
            else -float(result.mip_dual_bound),
            "witness": {
                "Z": PROBE.fmt_set(zmask, modules),
                "X": PROBE.fmt_set(xb, modules)[0],
                "D": PROBE.fmt_set(dmask, modules),
                "sp_Z": PROBE.fmt_set(spz, modules),
                "si_Z": PROBE.fmt_set(siz, modules),
                "sp_D": PROBE.fmt_set(spd, modules),
                "si_D": PROBE.fmt_set(sid, modules),
                "Rq": PROBE.fmt_set(rq, modules),
                "Rs": PROBE.fmt_set(rs, modules),
                "genuine_uncoloured": PROBE.fmt_set(found, modules),
            },
        }
    )
    return row


def optimize_orientation(
    orientation: str, time_limit: float | None, deleted_interval: tuple[int, int] | None
) -> dict:
    modules = PROBE.interval_modules(len(orientation) + 1)
    indices = (
        [modules.index(deleted_interval)]
        if deleted_interval is not None
        else list(range(len(modules)))
    )
    rows = []
    started = time.perf_counter()
    for index in indices:
        row = optimize_deleted_interval(orientation, index, time_limit)
        rows.append(row)
        print(
            f"  X={row['deleted_interval']}: status={row['status']} "
            f"objective={row.get('objective_found')} bound={row.get('objective_bound')} "
            f"({row['seconds']}s)",
            flush=True,
        )
    optimal = all(row["status"] == 0 for row in rows)
    return {
        "n": len(orientation) + 1,
        "orientation": orientation,
        "orbit": sorted(orbit(orientation)),
        "all_deleted_intervals_solver_optimal": optimal,
        "maximum_found": max(row.get("objective_found", -1) for row in rows),
        "maximum_solver_certified": (
            max(row["objective_found"] for row in rows) if optimal else None
        ),
        "deleted_interval_rows": rows,
        "seconds": round(time.perf_counter() - started, 6),
    }


def parse_interval(value: str) -> tuple[int, int]:
    left, right = value.split(",")
    return int(left), int(right)


def compact_orientation_row(row: dict) -> dict:
    """Keep audit totals and maximizing witnesses, omitting repetitive rows."""
    deleted_rows = row["deleted_interval_rows"]
    maximum = row["maximum_found"]
    status_counts: dict[str, int] = {}
    for deleted in deleted_rows:
        key = str(deleted["status"])
        status_counts[key] = status_counts.get(key, 0) + 1
    maximizers = [
        deleted for deleted in deleted_rows if deleted.get("objective_found") == maximum
    ]
    return {
        key: value for key, value in row.items() if key != "deleted_interval_rows"
    } | {
        "subproblem_count": len(deleted_rows),
        "status_counts": status_counts,
        "maximum_mip_gap": max(
            (deleted["mip_gap"] or 0.0) for deleted in deleted_rows
        ),
        "variable_count_range": [
            min(deleted["variable_count"] for deleted in deleted_rows),
            max(deleted["variable_count"] for deleted in deleted_rows),
        ],
        "constraint_count_range": [
            min(deleted["constraint_count"] for deleted in deleted_rows),
            max(deleted["constraint_count"] for deleted in deleted_rows),
        ],
        "maximizer_count": len(maximizers),
        "maximizer": maximizers[0],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("n", type=int)
    parser.add_argument("--orientation")
    parser.add_argument("--all-orientations", action="store_true")
    parser.add_argument("--deleted-interval", type=parse_interval)
    parser.add_argument("--time-limit", type=float)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--compact",
        action="store_true",
        help="retain audit aggregates and maximizing witnesses only",
    )
    args = parser.parse_args()
    if args.orientation is not None and len(args.orientation) != args.n - 1:
        parser.error("--orientation must have length n-1")
    orientations = (
        [args.orientation]
        if args.orientation
        else list(words(args.n, orbit_representatives=not args.all_orientations))
    )
    rows = []
    started = time.perf_counter()
    for orientation in orientations:
        print(f"A{args.n} {orientation}", flush=True)
        rows.append(
            optimize_orientation(orientation, args.time_limit, args.deleted_interval)
        )
    payload = {
        "schema": "type_a_mutation_milp_opt_v1",
        "command": " ".join(__import__("sys").argv),
        "method": "exact binary MILP encoding of field-independent source/sink covers",
        "solver": "scipy.optimize.milp / HiGHS",
        "scope": {
            "n": args.n,
            "orientation_count": len(rows),
            "orbit_representatives": not args.orientation and not args.all_orientations,
            "deleted_interval": args.deleted_interval,
            "time_limit_per_deleted_interval": args.time_limit,
        },
        "all_subproblems_solver_optimal": all(
            row["all_deleted_intervals_solver_optimal"] for row in rows
        ),
        "global_maximum_found": max(row["maximum_found"] for row in rows),
        "global_maximum_solver_certified": max(
            row["maximum_solver_certified"] for row in rows
        )
        if all(row["maximum_solver_certified"] is not None for row in rows)
        else None,
        "rows": rows,
        "seconds": round(time.perf_counter() - started, 6),
    }
    if args.compact:
        payload["rows"] = [compact_orientation_row(row) for row in rows]
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"wrote {args.output}")
    else:
        print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

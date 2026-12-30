"""Test semibrick-rowmotion organization of extension-closure fibers.

For fixed split GF(2) controls, this script computes the exact Fac/Sub
closure systems, all semibricks, their torsion/torsion-free classes, and the
extension-closure fiber rank polynomials.  If S_T is the unique semibrick
generating a torsion class T, define

    kappa(T) = Filt(Sub S_T),
    rho(T)   = left-perp(kappa(T)).

The candidate tested here is cancellation of the Q-minus-S fiber defects on
each rho orbit (and, more strongly, a fixed power of rho giving termwise
fiber equality).  This is a fixed theorem-killer probe, not a census.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))
sys.path.insert(0, str(ROOT / "experiments" / "faithful-coefficient"))

from faithful_orbit_graded_qpa import StratumMachine  # noqa: E402
from subcat.faithful_oracle import (  # noqa: E402
    FL1_CASES,
    oracle_program,
    parse_oracle,
)
from subcat.nonsb_op_test import iter_bits  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


DEFAULT_JSON = ROOT / "data/op-invariance/semibrick_rowmotion_fiber_probe.json"
DEFAULT_MD = ROOT / "results/op-invariance/semibrick_rowmotion_fiber_probe.md"

CASES = dict(FL1_CASES)
CASES["A2"] = {
    "vertices": ["1", "2"],
    "arrows": [("a", "1", "2")],
    "mono": [],
    "bi": [],
}
SELECT = ("A2", "A3_zigzag", "D4_hereditary", "lollipop_r3", "crossing", "bowtie")


def matrix_rank(rows: list[int]) -> int:
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def pack_rows(block: list[list[int]]) -> list[int]:
    packed = []
    for row in block:
        value = 0
        for entry in row:
            value = (value << 1) | entry
        packed.append(value)
    return packed


def brick_indices(parsed: dict) -> list[int]:
    """Bricks over GF(2): every nonzero endomorphism is invertible."""
    bricks = []
    for x, dimension in enumerate(parsed["dimensions"]):
        flat = parsed["images"].get((x, x), [])
        if len(flat) % dimension:
            raise AssertionError("endomorphism rows do not split into maps")
        maps = [
            pack_rows(flat[start : start + dimension])
            for start in range(0, len(flat), dimension)
        ]
        is_brick = True
        for mask in range(1, 1 << len(maps)):
            rows = [0] * dimension
            for index, matrix in enumerate(maps):
                if (mask >> index) & 1:
                    rows = [left ^ right for left, right in zip(rows, matrix)]
            if matrix_rank(rows) < dimension:
                is_brick = False
                break
        if is_brick:
            bricks.append(x)
    return bricks


def polynomial(counter: Counter[int]) -> list[int]:
    if not counter:
        return []
    return [counter.get(rank, 0) for rank in range(max(counter) + 1)]


def signed_difference(left: Counter[int], right: Counter[int]) -> list[int]:
    top = max([*left, *right], default=-1)
    return [left.get(rank, 0) - right.get(rank, 0) for rank in range(top + 1)]


def run_case(name: str) -> dict:
    status, output = run_gap_program(oracle_program(CASES[name]), 300)
    if status != "ok":
        raise RuntimeError(output[-1000:])
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    n = machine.n
    full = (1 << n) - 1

    hom = [0] * n
    for (source, target), rows in parsed["images"].items():
        if rows:
            hom[source] |= 1 << target

    def perp(mask: int) -> int:
        result = full
        for source in iter_bits(mask):
            result &= ~hom[source]
        return result & full

    def left_perp(mask: int) -> int:
        return sum(1 << source for source in range(n) if not (hom[source] & mask))

    bricks = brick_indices(parsed)
    semibricks: list[int] = []
    for choice in range(1 << len(bricks)):
        semibrick = 0
        valid = True
        for index, brick in enumerate(bricks):
            if not ((choice >> index) & 1):
                continue
            for old in iter_bits(semibrick):
                if ((hom[brick] >> old) & 1) or ((hom[old] >> brick) & 1):
                    valid = False
                    break
            if not valid:
                break
            semibrick |= 1 << brick
        if valid:
            semibricks.append(semibrick)

    # T(S)=^perp(S^perp), F(S)=(^perp S)^perp.
    torsion_to_pair: dict[int, tuple[int, int]] = {}
    torfree_to_pair: dict[int, tuple[int, int]] = {}
    for semibrick in semibricks:
        torsion = left_perp(perp(semibrick))
        torfree = perp(left_perp(semibrick))
        if torsion in torsion_to_pair and torsion_to_pair[torsion] != (
            torfree,
            semibrick,
        ):
            raise AssertionError("semibrick-to-torsion map is not injective")
        torsion_to_pair[torsion] = (torfree, semibrick)
        torfree_to_pair[torfree] = (torsion, semibrick)

    lq = machine.stratum(machine.q_close, machine.q_close(0))
    ls = machine.stratum(machine.s_close, machine.s_close(0))
    fibers_q: dict[int, Counter[int]] = defaultdict(Counter)
    fibers_s: dict[int, Counter[int]] = defaultdict(Counter)
    for state in lq:
        fibers_q[left_perp(perp(state))][state.bit_count()] += 1
    for state in ls:
        fibers_s[perp(left_perp(state))][state.bit_count()] += 1

    torsion_classes = set(fibers_q)
    torfree_classes = set(fibers_s)
    if set(torsion_to_pair) != torsion_classes:
        raise AssertionError("semibricks do not index all torsion classes")
    if set(torfree_to_pair) != torfree_classes:
        raise AssertionError("semibricks do not index all torsion-free classes")

    # The semibrick rotation rho(T)=^perp kappa(T).
    rowmotion = {
        torsion: left_perp(torsion_to_pair[torsion][0])
        for torsion in torsion_classes
    }
    if set(rowmotion.values()) != torsion_classes:
        raise AssertionError("semibrick rowmotion is not a permutation")

    seen: set[int] = set()
    orbits: list[list[int]] = []
    for torsion in sorted(torsion_classes):
        if torsion in seen:
            continue
        orbit = []
        current = torsion
        while current not in orbit:
            orbit.append(current)
            seen.add(current)
            current = rowmotion[current]
        if current != torsion:
            raise AssertionError("rowmotion orbit did not close at its start")
        orbits.append(orbit)

    same_semibrick_mismatches = sum(
        fibers_q[torsion] != fibers_s[torsion_to_pair[torsion][0]]
        for torsion in torsion_classes
    )

    orbit_rows = []
    for orbit in orbits:
        total_q: Counter[int] = Counter()
        total_s: Counter[int] = Counter()
        for torsion in orbit:
            total_q += fibers_q[torsion]
            total_s += fibers_s[torsion_to_pair[torsion][0]]
        orbit_rows.append(
            {
                "length": len(orbit),
                "Q_profile": polynomial(total_q),
                "S_profile": polynomial(total_s),
                "defect_Q_minus_S": signed_difference(total_q, total_s),
                "matches": total_q == total_s,
            }
        )

    rowmotion_order = 1
    for orbit in orbits:
        rowmotion_order = math.lcm(rowmotion_order, len(orbit))
    good_powers = []
    for power in range(rowmotion_order):
        works = True
        for torsion in torsion_classes:
            shifted = torsion
            for _ in range(power):
                shifted = rowmotion[shifted]
            if fibers_q[torsion] != fibers_s[torsion_to_pair[shifted][0]]:
                works = False
                break
        if works:
            good_powers.append(power)

    profile_q = Counter(state.bit_count() for state in lq)
    profile_s = Counter(state.bit_count() for state in ls)
    if profile_q != profile_s:
        raise AssertionError("fixed control unexpectedly violates OP")

    return {
        "module_count": n,
        "brick_count": len(bricks),
        "semibrick_count": len(semibricks),
        "torsion_class_count": len(torsion_classes),
        "torsion_free_class_count": len(torfree_classes),
        "closure_profile": polynomial(profile_q),
        "same_semibrick_fiber_mismatches": same_semibrick_mismatches,
        "rowmotion_order": rowmotion_order,
        "rowmotion_orbit_lengths": sorted(len(orbit) for orbit in orbits),
        "orbitwise_mismatches": sum(not row["matches"] for row in orbit_rows),
        "orbit_count": len(orbits),
        "orbit_rows": orbit_rows,
        "fixed_powers_with_termwise_fiber_equality": good_powers,
    }


def render_markdown(payload: dict) -> str:
    lines = [
        "# Semibrick-rowmotion extension-fiber probe",
        "",
        f"Date: {payload['date']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: right modules over GF(2); Fac uses all Hom-image spans",
        "and Sub uses joint kernels.  The rotation is",
        "`rho(T)=left-perp(Filt(Sub S_T))`, where `S_T` is the unique",
        "semibrick with `T=Filt(Fac S_T)`.",
        "",
        "| case | #ind | #semibricks | same-S mismatches | rho orbit lengths | orbitwise mismatches | good fixed powers |",
        "|---|---:|---:|---:|---|---:|---|",
    ]
    for name, row in payload["cases"].items():
        lines.append(
            f"| {name} | {row['module_count']} | {row['semibrick_count']} | "
            f"{row['same_semibrick_fiber_mismatches']} | "
            f"`{row['rowmotion_orbit_lengths']}` | "
            f"{row['orbitwise_mismatches']}/{row['orbit_count']} | "
            f"`{row['fixed_powers_with_termwise_fiber_equality']}` |"
        )
    lines += [
        "",
        "Hereditary A3 is decisive: all three rowmotion orbits have nonzero",
        "graded Q-minus-S fiber defect, and no fixed rowmotion power pairs the",
        "fibers termwise.  D4 and the lollipop fail as well.  Crossing and",
        "bowtie happen to cancel orbitwise, but the mandatory hereditary",
        "controls rule out a general rowmotion-orbit mechanism.",
        "",
        f"Scope: {payload['scope']}",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    rows = {name: run_case(name) for name in SELECT}
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/semibrick_rowmotion_fiber_probe.py"
        ),
        "field": "GF(2)",
        "module_convention": "right modules",
        "scope": (
            "six fixed controls A2, hereditary A3/D4, lollipop, crossing, "
            "and bowtie; exact semibrick/torsion/fiber enumeration, not a census"
        ),
        "cases": rows,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.out_md.write_text(render_markdown(payload), encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

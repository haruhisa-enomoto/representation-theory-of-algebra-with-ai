"""Diagnostics for the natural rectangular Q/S closure factorization.

On the Boolean subset space, let P and S be the deterministic pushforwards of
Fac and Sub closure.  Restricting P and S between their image spaces gives
canonical rectangular maps.  Their cyclic trace sees exactly the common
(bi-closed) fixed points, not all one-sided closed states.

This script records the one-sided and bi-closed profiles, together with the
fiber loss of the canonical cross-closure maps, on the mandatory campaign
tests.  It is a targeted diagnostic, not a census and not an OP computation
independent of the shared exact Horn oracle.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Iterator

import subcat.nonsb_op_test as oracle


REPO_ROOT = Path(__file__).resolve().parents[2]
CHIRAL_JSON = REPO_ROOT / "data/op-invariance/chiral_mesh_refutation_probe.json"
FLAG_JSON = REPO_ROOT / "data/op-invariance/projective_trace_flag_obstruction.json"
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/rectangular_closure_factor_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/rectangular_closure_factor_probe.md"


A3_FORK = {
    "vertices": ["1", "2", "3"],
    "arrows": [("a", "1", "2"), ("b", "3", "2")],
    "mono": [],
    "bi": [],
}

D4 = {
    "vertices": ["0", "1", "2", "3"],
    "arrows": [
        ("a", "0", "1"),
        ("b", "0", "2"),
        ("c", "0", "3"),
    ],
    "mono": [],
    "bi": [],
}

BOWTIE = {
    "vertices": ["1", "2", "3"],
    "arrows": [
        ("a1", "1", "2"),
        ("a2", "1", "3"),
        ("a3", "2", "1"),
        ("a4", "3", "1"),
    ],
    "mono": [
        ["a1", "a3"],
        ["a2", "a4"],
        ["a3", "a1"],
        ["a4", "a2"],
    ],
    "bi": [],
}

CROSSING = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
    ],
    "mono": [["a", "d"], ["b", "c"]],
    "bi": [],
}


GENERATED_CASES = {
    "A3_hereditary_fork": A3_FORK,
    "D4_hereditary": D4,
    "bowtie_cycle": BOWTIE,
    "crossing": CROSSING,
}


@contextmanager
def temporary_environment(**updates: str | None) -> Iterator[None]:
    old = {key: os.environ.get(key) for key in updates}
    try:
        for key, value in updates.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        yield
    finally:
        for key, value in old.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def parse_horn(raw: bytes) -> dict:
    lines = raw.decode("utf-8").splitlines()
    header = lines[0].split()
    rules = []
    for line in lines[1:]:
        target, premise = map(int, line.split())
        if not premise & (1 << target):
            rules.append((premise, target))
    return {
        "n": int(header[1]),
        "rules": rules,
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def horn_from_json(system: dict, raw: bytes) -> dict:
    rules = []
    for component in system["components"]:
        for rule in component["rules"]:
            premise = sum(1 << source for source in rule["premise"])
            target = rule["target"]
            if not premise & (1 << target):
                rules.append((premise, target))
    return {
        "n": system["n"],
        "rules": rules,
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def generated_horns(config: dict, timeout: int) -> tuple[list[int], list[int], dict, dict]:
    with tempfile.TemporaryDirectory(prefix="op-rectangular-closure-") as temporary:
        prefix = Path(temporary) / "case"
        with temporary_environment(
            OP_PROFILE_DUMP_PREFIX=str(prefix),
            OP_PROFILE_DUMP_ONLY=None,
            NONS_B_OP_HORN_WORKERS="1",
        ):
            quotient, submodule, error = oracle.profiles(config, want_sub=True, timeout=timeout)
        if quotient is None or submodule is None:
            raise RuntimeError(error or "Horn generation failed")
        n = len(quotient) - 1
        fac = parse_horn(Path(f"{prefix}_FAC_n{n}.horn").read_bytes())
        sub = parse_horn(Path(f"{prefix}_SUB_n{n}.horn").read_bytes())
        return quotient, submodule, fac, sub


def a4_horns() -> tuple[list[int], list[int], dict, dict]:
    raw = CHIRAL_JSON.read_bytes()
    payload = json.loads(raw)
    row = next(row for row in payload["rows"] if row["case"] == "auslander_A4_left_cut")
    return (
        row["profile_Q_A"],
        row["profile_S_A"],
        horn_from_json(row["fac_horn"], raw),
        horn_from_json(row["sub_horn"], raw),
    )


def dependency_components(n: int, rules: list[tuple[int, int]]) -> list[list[int]]:
    parent = list(range(n))

    def find(value: int) -> int:
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left: int, right: int) -> None:
        left = find(left)
        right = find(right)
        if left != right:
            parent[right] = left

    for premise, target in rules:
        remaining = premise
        while remaining:
            bit = remaining & -remaining
            union(bit.bit_length() - 1, target)
            remaining ^= bit
    groups: dict[int, list[int]] = {}
    for vertex in range(n):
        groups.setdefault(find(vertex), []).append(vertex)
    return list(groups.values())


def closed_family(horn: dict) -> set[int]:
    family = {0}
    for vertices in dependency_components(horn["n"], horn["rules"]):
        position = {vertex: index for index, vertex in enumerate(vertices)}
        local_rules = []
        for premise, target in horn["rules"]:
            if target not in position:
                continue
            local_premise = 0
            remaining = premise
            while remaining:
                bit = remaining & -remaining
                local_premise |= 1 << position[bit.bit_length() - 1]
                remaining ^= bit
            local_rules.append((local_premise, position[target]))
        embedded = []
        for mask in range(1 << len(vertices)):
            if not all(
                mask & premise != premise or mask & (1 << target)
                for premise, target in local_rules
            ):
                continue
            global_mask = 0
            for index, vertex in enumerate(vertices):
                if mask & (1 << index):
                    global_mask |= 1 << vertex
            embedded.append(global_mask)
        family = {left | right for left in family for right in embedded}
    return family


def close(mask: int, rules: list[tuple[int, int]]) -> int:
    changed = True
    while changed:
        changed = False
        for premise, target in rules:
            bit = 1 << target
            if mask & premise == premise and not mask & bit:
                mask |= bit
                changed = True
    return mask


def profile(family: set[int], n: int) -> list[int]:
    output = [0] * (n + 1)
    for mask in family:
        output[mask.bit_count()] += 1
    return output


def cross_closure_fibers(
    source: set[int],
    target_rules: list[tuple[int, int]],
    expected_image: set[int],
) -> dict:
    fibers: dict[int, int] = {}
    for mask in source:
        image = close(mask, target_rules)
        fibers[image] = fibers.get(image, 0) + 1
    sizes = sorted(fibers.values(), reverse=True)
    return {
        "source_state_count": len(source),
        "image_state_count": len(fibers),
        "injective": len(fibers) == len(source),
        "image_equals_bi_closed_family": set(fibers) == expected_image,
        "maximum_fiber_size": max(sizes, default=0),
        "nontrivial_fiber_count": sum(size > 1 for size in sizes),
    }


def flag_diagnostic(name: str) -> dict | None:
    if not FLAG_JSON.exists():
        return None
    payload = json.loads(FLAG_JSON.read_text(encoding="utf-8"))
    row = next((row for row in payload["rows"] if row["case"] == name), None)
    if row is None:
        return None
    return {
        "cover_edge_profile_match": row["cover_edge_profile_match"],
        "two_step_profile_match": row["two_step_profile_match"],
        "first_two_step_difference": row["first_two_step_difference"],
    }


def run_case(name: str, horns: tuple, raw_dimensions: dict | None = None) -> dict:
    quotient_profile, submodule_profile, fac_horn, sub_horn = horns
    quotient_family = closed_family(fac_horn)
    submodule_family = closed_family(sub_horn)
    n = fac_horn["n"]
    if profile(quotient_family, n) != quotient_profile:
        raise RuntimeError(f"quotient Horn/profile mismatch for {name}")
    if profile(submodule_family, n) != submodule_profile:
        raise RuntimeError(f"submodule Horn/profile mismatch for {name}")
    common = quotient_family & submodule_family
    quotient_to_submodule = cross_closure_fibers(
        quotient_family, sub_horn["rules"], common
    )
    submodule_to_quotient = cross_closure_fibers(
        submodule_family, fac_horn["rules"], common
    )
    if not quotient_to_submodule["image_equals_bi_closed_family"]:
        raise RuntimeError(f"Q-to-S closure image is not the bi-closed family for {name}")
    if not submodule_to_quotient["image_equals_bi_closed_family"]:
        raise RuntimeError(f"S-to-Q closure image is not the bi-closed family for {name}")
    return {
        "case": name,
        "n_indec": n,
        "Q_closed_state_count": len(quotient_family),
        "S_closed_state_count": len(submodule_family),
        "bi_closed_state_count": len(common),
        "Q_profile": quotient_profile,
        "S_profile": submodule_profile,
        "bi_closed_profile": profile(common, n),
        "Q_to_S_closure": quotient_to_submodule,
        "S_to_Q_closure": submodule_to_quotient,
        "raw_Holant_dimensions": raw_dimensions,
        "flag_diagnostic": flag_diagnostic(name),
        "fac_horn_sha256": fac_horn["sha256"],
        "sub_horn_sha256": sub_horn["sha256"],
    }


def markdown(payload: dict) -> str:
    lines = [
        "# Rectangular closure-factor diagnostics",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: right modules over `GF(2)`; exact Fac and independent Sub "
        "Horn closures, including direct sums.  The bi-closed profile is the "
        "trace produced by the canonical alternating closure factorization.",
        "",
        "| case | Q states | S states | bi states | Q->S injective | S->Q injective |",
        "|---|---:|---:|---:|---|---|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| `{row['case']}` | {row['Q_closed_state_count']} | "
            f"{row['S_closed_state_count']} | {row['bi_closed_state_count']} | "
            f"{row['Q_to_S_closure']['injective']} | "
            f"{row['S_to_Q_closure']['injective']} |"
        )
    for row in payload["rows"]:
        lines += [
            "",
            f"## {row['case']}",
            "",
            f"Bi-closed rank profile: `{row['bi_closed_profile']}`.",
            "",
            f"Q-to-S closure fibers: `{row['Q_to_S_closure']}`.",
            "",
            f"S-to-Q closure fibers: `{row['S_to_Q_closure']}`.",
        ]
        if row["raw_Holant_dimensions"]:
            lines += [
                "",
                f"Raw Holant dimensions: `{row['raw_Holant_dimensions']}`.",
            ]
        if row["flag_diagnostic"]:
            lines += [
                "",
                f"Flag diagnostic: `{row['flag_diagnostic']}`.",
            ]
    lines += [
        "",
        "## Interpretation",
        "",
        "The canonical cross-closure maps are never injective in these tests. "
        "Their alternating cyclic trace retains precisely the bi-closed states, "
        "which are far fewer than the one-sided closure states.  Thus the "
        "commuting-closure factorization is genuine and independently defined, "
        "but computes the already-known bi-closure polynomial rather than OP.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--markdown", type=Path, default=DEFAULT_MD)
    arguments = parser.parse_args()

    rows = []
    for name, config in GENERATED_CASES.items():
        raw_dimensions = None
        if name == "A3_hereditary_fork":
            raw_dimensions = {"Q": "2^7 = 128", "S": "2^6 = 64"}
        elif name == "D4_hereditary":
            raw_dimensions = {
                "unordered_pair": ["2^19 = 524288", "5*2^11 = 10240"],
                "orientation_note": (
                    "Holant-note orientation; reversing the quiver swaps the Q/S labels"
                ),
            }
        rows.append(
            run_case(
                name,
                generated_horns(config, arguments.timeout),
                raw_dimensions,
            )
        )
    rows.append(run_case("auslander_A4_left_cut", a4_horns()))

    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "scope": "four mandatory local tests plus the A4-left-cut flag diagnostic",
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/rectangular_closure_factor_probe.py"
        ),
        "rows": rows,
    }
    arguments.json.parent.mkdir(parents=True, exist_ok=True)
    arguments.markdown.parent.mkdir(parents=True, exist_ok=True)
    arguments.json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    arguments.markdown.write_text(markdown(payload), encoding="utf-8")
    print(
        json.dumps(
            {
                row["case"]: {
                    "Q": row["Q_closed_state_count"],
                    "S": row["S_closed_state_count"],
                    "bi": row["bi_closed_state_count"],
                    "Q_to_S_injective": row["Q_to_S_closure"]["injective"],
                    "S_to_Q_injective": row["S_to_Q_closure"]["injective"],
                }
                for row in rows
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

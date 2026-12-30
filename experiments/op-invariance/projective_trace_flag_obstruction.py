"""Flag-level obstruction to projective-coordinate-ideal duality.

For a representation-finite algebra A, quotient-closed subsets index the
right-projective coordinate ideals of Lambda=End_A(G), and submodule-closed
subsets index the left-projective coordinate ideals.  For the repo convention
Gamma=Lambda^op the words left and right reverse.  Hence an
inclusion-preserving duality of coordinate ideals would preserve saturated
flag counts, not only the rank polynomial.

This targeted experiment computes four exact invariants of the Fac/Sub Horn
closure systems:

* rank profile;
* cover-edge profile by lower rank;
* saturated two-step path profile by lower rank;
* number of full saturated flags (basic words).

The mandatory small controls are hereditary A2, the hereditary A3 fork, D4,
the x^3 lollipop, and the bowtie and crossing algebras.  Two nonhereditary
Auslander-algebra targets then isolate the obstruction: Aus(k(1 -> 2 <- 3))
already has different edge profiles, while the A4-left-cut Auslander target
has equal edge profiles but different two-step and full-flag counts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Iterator

import subcat.nonsb_op_test as oracle


REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCE_JSON = REPO_ROOT / "data/op-invariance/chiral_mesh_refutation_probe.json"
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/projective_trace_flag_obstruction.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/projective_trace_flag_obstruction.md"


A2 = {
    "vertices": ["1", "2"],
    "arrows": [("a", "1", "2")],
    "mono": [],
    "bi": [],
}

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

LOLLIPOP_X3 = {
    "vertices": ["1", "2"],
    "arrows": [("a", "1", "2"), ("x", "2", "2")],
    "mono": [["a", "x"], ["x", "x", "x"]],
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
    "A2_grade_defect_control": A2,
    "A3_hereditary_fork": A3_FORK,
    "D4_hereditary": D4,
    "lollipop_x3": LOLLIPOP_X3,
    "bowtie_cycle": BOWTIE,
    "crossing": CROSSING,
}

CERTIFIED_CASES = ["auslander_A3_fork", "auslander_A4_left_cut"]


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


def parse_horn_bytes(raw: bytes) -> dict:
    lines = raw.decode("utf-8").splitlines()
    header = lines[0].split()
    n = int(header[1])
    rules = []
    for line in lines[1:]:
        target, premise = map(int, line.split())
        if premise & (1 << target):
            continue
        rules.append((premise, target))
    return {
        "n": n,
        "rules": rules,
        "raw_rule_count": int(header[2]),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def horn_from_json(system: dict, raw_source: bytes) -> dict:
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
        "raw_rule_count": system["nontrivial_rule_count"],
        "sha256": hashlib.sha256(raw_source).hexdigest(),
    }


def generated_horns(config: dict, timeout: int) -> tuple[list[int], list[int], dict, dict]:
    with tempfile.TemporaryDirectory(prefix="op-projective-flag-") as temporary:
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
        fac_raw = Path(f"{prefix}_FAC_n{n}.horn").read_bytes()
        sub_raw = Path(f"{prefix}_SUB_n{n}.horn").read_bytes()
        return quotient, submodule, parse_horn_bytes(fac_raw), parse_horn_bytes(sub_raw)


def certified_horns() -> dict[str, tuple[list[int], list[int], dict, dict]]:
    raw = SOURCE_JSON.read_bytes()
    payload = json.loads(raw)
    output = {}
    for name in CERTIFIED_CASES:
        row = next(row for row in payload["rows"] if row["case"] == name)
        output[name] = (
            row["profile_Q_A"],
            row["profile_S_A"],
            horn_from_json(row["fac_horn"], raw),
            horn_from_json(row["sub_horn"], raw),
        )
    return output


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
    return sorted((sorted(vertices) for vertices in groups.values()), key=lambda x: (len(x), x))


def local_closed_masks(
    vertices: list[int], rules: list[tuple[int, int]]
) -> tuple[list[int], list[tuple[int, int]]]:
    position = {vertex: index for index, vertex in enumerate(vertices)}
    local_rules = []
    for premise, target in rules:
        if target not in position:
            continue
        local_premise = 0
        remaining = premise
        while remaining:
            bit = remaining & -remaining
            local_premise |= 1 << position[bit.bit_length() - 1]
            remaining ^= bit
        local_rules.append((local_premise, position[target]))
    closed = []
    for mask in range(1 << len(vertices)):
        if all(
            mask & premise != premise or mask & (1 << target)
            for premise, target in local_rules
        ):
            closed.append(mask)
    return closed, local_rules


def basic_word_count(closed: set[int], n: int) -> int:
    ways = {0: 1}
    for rank in range(1, n + 1):
        for mask in (mask for mask in closed if mask.bit_count() == rank):
            ways[mask] = sum(
                ways.get(mask ^ (1 << vertex), 0)
                for vertex in range(n)
                if mask & (1 << vertex)
            )
    return ways[(1 << n) - 1]


def component_signature(vertices: list[int], rules: list[tuple[int, int]]) -> dict:
    masks, _local_rules = local_closed_masks(vertices, rules)
    local_closed = set(masks)
    n = len(vertices)
    profile = [0] * (n + 1)
    for mask in masks:
        profile[mask.bit_count()] += 1
    return {
        "vertices": vertices,
        "size": n,
        "closed_set_count": len(masks),
        "rank_profile": profile,
        "basic_word_count": basic_word_count(local_closed, n),
    }


def global_closed_family(horn: dict) -> tuple[set[int], list[dict]]:
    components = dependency_components(horn["n"], horn["rules"])
    signatures = []
    family = {0}
    for vertices in components:
        local_masks, _local_rules = local_closed_masks(vertices, horn["rules"])
        embedded = []
        for local_mask in local_masks:
            global_mask = 0
            for position, vertex in enumerate(vertices):
                if local_mask & (1 << position):
                    global_mask |= 1 << vertex
            embedded.append(global_mask)
        family = {left | right for left in family for right in embedded}
        signatures.append(component_signature(vertices, horn["rules"]))
    return family, signatures


def flag_invariants(horn: dict) -> dict:
    n = horn["n"]
    family, components = global_closed_family(horn)
    adjacency = {
        mask: [
            mask | (1 << vertex)
            for vertex in range(n)
            if not mask & (1 << vertex) and mask | (1 << vertex) in family
        ]
        for mask in family
    }
    rank_profile = [0] * (n + 1)
    edge_profile = [0] * n
    two_step_profile = [0] * (n - 1)
    for mask in family:
        rank = mask.bit_count()
        rank_profile[rank] += 1
        if rank < n:
            edge_profile[rank] += len(adjacency[mask])
        if rank < n - 1:
            two_step_profile[rank] += sum(
                len(adjacency[successor]) for successor in adjacency[mask]
            )
    component_word_product = math.prod(
        component["basic_word_count"] for component in components
    )
    component_interleavings = math.factorial(n)
    for component in components:
        component_interleavings //= math.factorial(component["size"])
    words_by_components = component_word_product * component_interleavings
    words_by_global_dp = basic_word_count(family, n)
    if words_by_components != words_by_global_dp:
        raise RuntimeError("component and global basic-word counts disagree")
    return {
        "n": n,
        "closed_set_count": len(family),
        "rank_profile": rank_profile,
        "cover_edge_profile_by_lower_rank": edge_profile,
        "saturated_two_step_profile_by_lower_rank": two_step_profile,
        "basic_word_count": words_by_global_dp,
        "component_interleaving_factor": component_interleavings,
        "components": components,
        "horn_rule_count_without_tautologies": len(horn["rules"]),
        "horn_raw_rule_count": horn["raw_rule_count"],
        "horn_source_sha256": horn["sha256"],
    }


def first_difference(left: list[int], right: list[int]) -> dict | None:
    for rank, (left_value, right_value) in enumerate(zip(left, right)):
        if left_value != right_value:
            return {"lower_rank": rank, "Q": left_value, "S": right_value}
    return None


def run_case(name: str, source: str, horns: tuple) -> dict:
    ordinary_q, ordinary_s, fac_horn, sub_horn = horns
    quotient = flag_invariants(fac_horn)
    submodule = flag_invariants(sub_horn)
    if quotient["rank_profile"] != ordinary_q or submodule["rank_profile"] != ordinary_s:
        raise RuntimeError(f"Horn/rank-profile mismatch for {name}")
    return {
        "case": name,
        "source": source,
        "n_indec": quotient["n"],
        "Q": quotient,
        "S": submodule,
        "rank_profile_match": quotient["rank_profile"] == submodule["rank_profile"],
        "cover_edge_profile_match": (
            quotient["cover_edge_profile_by_lower_rank"]
            == submodule["cover_edge_profile_by_lower_rank"]
        ),
        "first_cover_edge_difference": first_difference(
            quotient["cover_edge_profile_by_lower_rank"],
            submodule["cover_edge_profile_by_lower_rank"],
        ),
        "two_step_profile_match": (
            quotient["saturated_two_step_profile_by_lower_rank"]
            == submodule["saturated_two_step_profile_by_lower_rank"]
        ),
        "first_two_step_difference": first_difference(
            quotient["saturated_two_step_profile_by_lower_rank"],
            submodule["saturated_two_step_profile_by_lower_rank"],
        ),
        "basic_word_count_match": (
            quotient["basic_word_count"] == submodule["basic_word_count"]
        ),
    }


def markdown(payload: dict) -> str:
    lines = [
        "# Projective trace-ideal flag obstruction",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: right modules over `GF(2)`.  Fac closure uses quotients of "
        "finite direct sums; Sub closure uses the independent joint-kernel criterion. "
        "A basic word is a full saturated chain of closed coordinate subsets.",
        "",
        "This is a targeted flag test, not a census.",
        "",
        "| case | n | rank | cover edges | two-step flags | Q basic words | S basic words |",
        "|---|---:|---|---|---|---:|---:|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| `{row['case']}` | {row['n_indec']} | "
            f"{'MATCH' if row['rank_profile_match'] else 'DIFF'} | "
            f"{'MATCH' if row['cover_edge_profile_match'] else 'DIFF'} | "
            f"{'MATCH' if row['two_step_profile_match'] else 'DIFF'} | "
            f"{row['Q']['basic_word_count']} | {row['S']['basic_word_count']} |"
        )
    lines += [
        "",
        "## Exact first failures",
        "",
    ]
    for row in payload["rows"]:
        if row["first_cover_edge_difference"] or row["first_two_step_difference"]:
            lines += [
                f"### {row['case']}",
                "",
                f"First cover-edge difference: `{row['first_cover_edge_difference']}`.",
                "",
                f"First saturated two-step difference: `{row['first_two_step_difference']}`.",
                "",
                f"Q component signatures `(size, closed, words)`: "
                f"`{[(c['size'], c['closed_set_count'], c['basic_word_count']) for c in row['Q']['components']]}`.",
                "",
                f"S component signatures `(size, closed, words)`: "
                f"`{[(c['size'], c['closed_set_count'], c['basic_word_count']) for c in row['S']['components']]}`.",
                "",
            ]
    lines += [
        "## Interpretation",
        "",
        "A full flag of quotient-closed coordinates is exactly a nested full flag "
        "of right-projective coordinate ideals in Lambda=End_A(G), while Sub flags "
        "are left-projective; for Gamma=Lambda^op the side names reverse.  Therefore the "
        "displayed differences rule out an inclusion-preserving, rank-preserving "
        "duality of these ideals.  The A4-left-cut target is especially sharp: "
        "the rank and one-edge profiles still agree, but composition of two "
        "coordinate deletions already differs.  Any OP mechanism through "
        "projective trace ideals must discard flag/incidence data and work by a "
        "genuinely aggregate cancellation.",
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
        rows.append(
            run_case(
                name,
                "fresh exact QPA/Horn run",
                generated_horns(config, arguments.timeout),
            )
        )
    for name, horns in certified_horns().items():
        rows.append(
            run_case(
                name,
                str(SOURCE_JSON.relative_to(REPO_ROOT)),
                horns,
            )
        )

    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "right modules",
        "closure_convention": "Fac(add C) and Sub(add C), including direct sums",
        "scope": "six mandatory controls plus two selected nonhereditary targets",
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/projective_trace_flag_obstruction.py"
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
                    "rank": row["rank_profile_match"],
                    "edges": row["cover_edge_profile_match"],
                    "two_step": row["two_step_profile_match"],
                    "words": [
                        row["Q"]["basic_word_count"],
                        row["S"]["basic_word_count"],
                    ],
                }
                for row in rows
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

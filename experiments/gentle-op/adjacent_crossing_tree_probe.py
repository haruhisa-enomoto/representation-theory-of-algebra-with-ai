"""Exact OP and Horn-component audit for the first adjacent-crossing gentle trees.

The calculation uses the trusted QPA Hom-image / joint-kernel backend in
``subcat.nonsb_op_test``.  Horn inputs are dumped before the Rust profile
enumerator runs, then independently decomposed and enumerated componentwise
here.  In particular, quotient closure is closure under quotients of direct
sums, not only quotients of individual indecomposables.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from collections import deque
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.nonsb_op_test import profiles
from subcat.qpa_pipeline_lib import REPO_ROOT, monomial_string_certificate


BASE = {
    "vertices": ["1", "2", "v", "3", "w", "4", "5", "6"],
    "arrows": [
        ("a", "1", "v"),
        ("b", "2", "v"),
        ("c", "v", "3"),
        ("e", "v", "w"),
        ("f", "4", "w"),
        ("g", "w", "5"),
        ("h", "w", "6"),
    ],
    "mono": [["a", "e"], ["b", "c"], ["e", "h"], ["f", "g"]],
    "bi": [],
}


ASYMMETRIC_LEAF = {
    "vertices": BASE["vertices"] + ["7"],
    "arrows": BASE["arrows"] + [("i", "3", "7")],
    "mono": BASE["mono"],
    "bi": [],
}


CASES = {
    "adjacent_crossings": BASE,
    "adjacent_crossings_asymmetric_leaf": ASYMMETRIC_LEAF,
}


def certificate_config(config: dict[str, Any]) -> dict[str, Any]:
    index = {vertex: position + 1 for position, vertex in enumerate(config["vertices"])}
    return {
        "vertices": len(config["vertices"]),
        "arrows": [
            {"name": name, "source": index[source], "target": index[target]}
            for name, source, target in config["arrows"]
        ],
        "relations": [{"path": list(path)} for path in config.get("mono", [])],
    }


def parse_horn(path: Path) -> tuple[int, list[tuple[int, int]]]:
    lines = [line.split() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines or lines[0][0] != "OP_PROFILE_V1":
        raise ValueError(f"unsupported Horn file {path}")
    n = int(lines[0][1])
    rules = [(int(parts[0]), int(parts[1])) for parts in lines[1:]]
    if len(rules) != int(lines[0][2]):
        raise ValueError(f"rule count mismatch in {path}")
    # Premises containing their own conclusion are tautologies.
    return n, [(target, premise) for target, premise in rules if not premise & (1 << target)]


def components(n: int, rules: list[tuple[int, int]]) -> list[list[int]]:
    neighbors = [set() for _ in range(n)]
    for target, premise in rules:
        sources = [source for source in range(n) if premise & (1 << source)]
        support = sources + [target]
        for left in support:
            neighbors[left].update(right for right in support if right != left)
    unseen = set(range(n))
    answer = []
    while unseen:
        root = min(unseen)
        stack = [root]
        unseen.remove(root)
        component = []
        while stack:
            item = stack.pop()
            component.append(item)
            for other in neighbors[item]:
                if other in unseen:
                    unseen.remove(other)
                    stack.append(other)
        answer.append(sorted(component))
    return sorted(answer, key=lambda block: (len(block), block))


def local_rules(
    component: list[int], rules: list[tuple[int, int]]
) -> tuple[list[tuple[int, int]], dict[int, int]]:
    relabel = {item: position for position, item in enumerate(component)}
    converted = []
    for target, premise in rules:
        if target not in relabel:
            continue
        local_premise = 0
        for item, position in relabel.items():
            if premise & (1 << item):
                local_premise |= 1 << position
        converted.append((relabel[target], local_premise))
    return converted, relabel


def closed_family(size: int, rules: list[tuple[int, int]]) -> set[int]:
    by_source: list[list[int]] = [[] for _ in range(size)]
    targets = []
    rule_sizes = []
    empty_targets = []
    for target, premise in rules:
        if premise == 0:
            empty_targets.append(target)
            continue
        rule_index = len(targets)
        targets.append(target)
        rule_sizes.append(premise.bit_count())
        for source in range(size):
            if premise & (1 << source):
                by_source[source].append(rule_index)

    def close(seed: int) -> int:
        result = seed
        counts = list(rule_sizes)
        queue = deque()
        for target in empty_targets:
            bit = 1 << target
            if not result & bit:
                result |= bit
                queue.append(target)
        for source in range(size):
            if result & (1 << source):
                queue.append(source)
        seen_sources = 0
        while queue:
            source = queue.popleft()
            source_bit = 1 << source
            if seen_sources & source_bit:
                continue
            seen_sources |= source_bit
            for rule_index in by_source[source]:
                counts[rule_index] -= 1
                if counts[rule_index] == 0:
                    target = targets[rule_index]
                    bit = 1 << target
                    if not result & bit:
                        result |= bit
                        queue.append(target)
        return result

    bottom = close(0)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        current = queue.popleft()
        for item in range(size):
            bit = 1 << item
            if current & bit:
                continue
            nxt = close(current | bit)
            if nxt not in family:
                family.add(nxt)
                queue.append(nxt)
    return family


def rank_profile(family: set[int], size: int) -> list[int]:
    profile = [0] * (size + 1)
    for state in family:
        profile[state.bit_count()] += 1
    return profile


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def component_report(n: int, rules: list[tuple[int, int]]) -> list[dict[str, Any]]:
    report = []
    for component in components(n, rules):
        converted, _ = local_rules(component, rules)
        family = closed_family(len(component), converted)
        report.append(
            {
                "items_zero_based": component,
                "size": len(component),
                "rules": len(converted),
                "closed_sets": len(family),
                "profile": rank_profile(family, len(component)),
            }
        )
    return report


def global_family(component: list[int], rules: list[tuple[int, int]]) -> set[int]:
    converted, relabel = local_rules(component, rules)
    family = closed_family(len(component), converted)
    return {
        sum(1 << item for item, position in relabel.items() if state & (1 << position))
        for state in family
    }


def literal_chain_product_test(
    q_rules: list[tuple[int, int]],
    s_rules: list[tuple[int, int]],
    q_report: list[dict[str, Any]],
    s_report: list[dict[str, Any]],
) -> dict[str, Any]:
    q_big = max(q_report, key=lambda row: row["size"])["items_zero_based"]
    s_big = max(s_report, key=lambda row: row["size"])["items_zero_based"]
    extras = sorted(set(s_big) - set(q_big))
    same_core = set(q_big) <= set(s_big) and len(extras) == 2
    result: dict[str, Any] = {
        "q_core_items_zero_based": q_big,
        "s_big_items_zero_based": s_big,
        "candidate_extra_items_zero_based": extras,
        "same_literal_25_item_core": same_core,
        "literal_product": False,
        "chain_factor_candidates": [],
    }
    s_family = global_family(s_big, s_rules)
    full_mask = sum(1 << item for item in s_big)
    for lower in s_big:
        for upper in s_big:
            if lower == upper:
                continue
            pair_mask = (1 << lower) | (1 << upper)
            core_mask = full_mask & ~pair_mask
            allowed = {0, 1 << lower, pair_mask}
            fibers: dict[int, set[int]] = {}
            for state in s_family:
                fibers.setdefault(state & core_mask, set()).add(state & pair_mask)
            if len(fibers) * 3 == len(s_family) and all(
                patterns == allowed for patterns in fibers.values()
            ):
                core_profile = [0] * (len(s_big) - 1)
                for state in fibers:
                    core_profile[state.bit_count()] += 1
                result["chain_factor_candidates"].append(
                    {
                        "lower_item_zero_based": lower,
                        "upper_item_zero_based": upper,
                        "core_items_zero_based": [
                            item for item in s_big if item not in {lower, upper}
                        ],
                        "core_closed_sets": len(fibers),
                        "core_profile": core_profile,
                    }
                )
    if same_core:
        q_family = global_family(q_big, q_rules)
        core_mask = sum(1 << item for item in q_big)
        fiber_patterns: dict[int, set[int]] = {}
        for state in s_family:
            fiber_patterns.setdefault(state & core_mask, set()).add(
                state & ~core_mask
            )
        for lower, upper in (extras, list(reversed(extras))):
            allowed = {0, 1 << lower, (1 << lower) | (1 << upper)}
            if set(fiber_patterns) == q_family and all(
                patterns == allowed for patterns in fiber_patterns.values()
            ):
                result.update(
                    {
                        "literal_product": True,
                        "chain_lower_item_zero_based": lower,
                        "chain_upper_item_zero_based": upper,
                        "core_closed_sets": len(q_family),
                        "big_closed_sets": len(s_family),
                    }
                )
                break
    if same_core and not result["literal_product"]:
        result.update(
            {
                "q_core_closed_sets": len(q_family),
                "s_big_closed_sets": len(s_family),
                "distinct_core_projections": len(fiber_patterns),
                "fiber_pattern_count_distribution": sorted(
                    {len(patterns) for patterns in fiber_patterns.values()}
                ),
            }
        )
    return result


def find_dump(temp: Path, side: str, n: int) -> Path:
    matches = list(temp.glob(f"case_{side}_n{n}.horn"))
    if len(matches) != 1:
        raise RuntimeError(f"expected one {side} Horn dump, found {matches}")
    return matches[0]


def run_case(name: str, config: dict[str, Any], timeout: int) -> dict[str, Any]:
    certificate = monomial_string_certificate(certificate_config(config))
    with tempfile.TemporaryDirectory(prefix=f"gentle-op-{name}-") as directory:
        temporary = Path(directory)
        old_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
        os.environ["OP_PROFILE_DUMP_PREFIX"] = str(temporary / "case")
        try:
            q_profile, s_profile, error = profiles(config, want_sub=True, timeout=timeout)
        finally:
            if old_prefix is None:
                os.environ.pop("OP_PROFILE_DUMP_PREFIX", None)
            else:
                os.environ["OP_PROFILE_DUMP_PREFIX"] = old_prefix
        if q_profile is None or s_profile is None:
            raise RuntimeError(f"{name}: profile computation failed: {error}")
        n = len(q_profile) - 1
        q_n, q_rules = parse_horn(find_dump(temporary, "FAC", n))
        s_n, s_rules = parse_horn(find_dump(temporary, "SUB", n))
        if q_n != n or s_n != n:
            raise AssertionError("Horn ground-set size mismatch")
        q_components = component_report(n, q_rules)
        s_components = component_report(n, s_rules)
        q_reconstructed = [1]
        for component in q_components:
            q_reconstructed = multiply(q_reconstructed, component["profile"])
        s_reconstructed = [1]
        for component in s_components:
            s_reconstructed = multiply(s_reconstructed, component["profile"])
        if q_reconstructed != q_profile or s_reconstructed != s_profile:
            raise AssertionError("component profiles do not reconstruct the full profile")
        result = {
            "case": name,
            "config": config,
            "config_sha256": hashlib.sha256(
                json.dumps(config, sort_keys=True).encode("utf-8")
            ).hexdigest(),
            "string_certificate": certificate,
            "n_indec": n,
            "profile_Q": q_profile,
            "profile_S": s_profile,
            "graded_op_match": q_profile == s_profile,
            "closed_count_Q": sum(q_profile),
            "closed_count_S": sum(s_profile),
            "Q_components": q_components,
            "S_components": s_components,
        }
        if name == "adjacent_crossings_asymmetric_leaf":
            result["literal_chain_product_test"] = literal_chain_product_test(
                q_rules, s_rules, q_components, s_components
            )
            q_big = max(q_components, key=lambda row: row["size"])
            s_big = max(s_components, key=lambda row: row["size"])
            result["large_profile_migration_by_q_integer_3"] = (
                multiply(q_big["profile"], [1, 1, 1]) == s_big["profile"]
            )
        return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="*", choices=sorted(CASES), default=sorted(CASES))
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument(
        "--out",
        type=Path,
        default=REPO_ROOT / "data/gentle-op/adjacent_crossing_tree_probe.json",
    )
    args = parser.parse_args()
    rows = []
    for name in args.cases:
        row = run_case(name, CASES[name], args.timeout)
        rows.append(row)
        print(
            name,
            "n=" + str(row["n_indec"]),
            "closed=" + str(row["closed_count_Q"]),
            "match=" + str(row["graded_op_match"]),
            "Q-components=" + str([part["size"] for part in row["Q_components"]]),
            "S-components=" + str([part["size"] for part in row["S_components"]]),
            flush=True,
        )
    payload = {
        "schema": "gentle_op_adjacent_crossing_tree_probe_v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "right modules",
        "closure_convention": "Fac(add C) and Sub(add C), including direct sums",
        "backend": "QPA Hom-image/joint-kernel Horn systems plus exact Rust profile enumerator",
        "command": "bash tools/uv-run python experiments/gentle-op/adjacent_crossing_tree_probe.py",
        "rows": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE", args.out)


if __name__ == "__main__":
    main()

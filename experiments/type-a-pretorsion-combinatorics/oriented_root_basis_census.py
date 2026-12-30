#!/usr/bin/env python3
"""Exact root-basis census for every small type-A orientation.

The computation is field-independent: it uses the oriented interval Hom,
source--sink image-closure, Euler-form, and spanning-tree models.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
import json
from pathlib import Path

from subcat.finite_family_generators import labeled_trees
from subcat.type_a_image_closure import (
    ext_dimension,
    hom_nonzero,
    interval_modules,
    is_exceptionality_defect_pair,
    requirement_support,
    root_requirements,
)


Interval = tuple[int, int]


def edge_to_interval(edge: tuple[int, int]) -> Interval:
    return edge[0] + 1, edge[1]


def orbit_key(word: str) -> str:
    flip = str.maketrans("RL", "LR")
    return min(
        word,
        word.translate(flip),
        word[::-1],
        word[::-1].translate(flip),
    )


def precompute(orientation: str):
    modules = interval_modules(len(orientation) + 1)
    index = {module: position for position, module in enumerate(modules)}
    closure_rows = []
    for root in modules:
        requirements = sorted(root_requirements(root, orientation))
        requirement_index = {
            requirement: bit for bit, requirement in enumerate(requirements)
        }
        supports = []
        for premise in modules:
            mask = 0
            for requirement in requirement_support(premise, root, orientation):
                mask |= 1 << requirement_index[requirement]
            supports.append(mask)
        closure_rows.append(((1 << len(requirements)) - 1, tuple(supports)))
    hom = tuple(
        tuple(hom_nonzero(first, second, orientation) for second in modules)
        for first in modules
    )
    ext = tuple(
        tuple(ext_dimension(first, second, orientation) for second in modules)
        for first in modules
    )
    return modules, index, tuple(closure_rows), hom, ext


def is_image_closed(selected: tuple[int, ...], closure_rows) -> bool:
    selected_set = set(selected)
    for root, (full, supports) in enumerate(closure_rows):
        if root in selected_set:
            continue
        cover = 0
        for premise in selected:
            cover |= supports[premise]
        if cover == full:
            return False
    return True


def is_pairwise_closed(selected, modules, index, hom) -> bool:
    selected_set = set(selected)
    for source in selected:
        for target in selected:
            if not hom[source][target]:
                continue
            source_interval = modules[source]
            target_interval = modules[target]
            image = (
                max(source_interval[0], target_interval[0]),
                min(source_interval[1], target_interval[1]),
            )
            if index[image] not in selected_set:
                return False
    return True


def census_word(rank: int, orientation: str, trees) -> dict:
    modules, index, closure_rows, hom, ext = precompute(orientation)
    distribution = Counter()
    first_types = Counter()
    pairwise_only = 0
    for tree in trees:
        selected = tuple(index[edge_to_interval(edge)] for edge in tree)
        closed = is_image_closed(selected, closure_rows)
        pairwise_closed = is_pairwise_closed(selected, modules, index, hom)
        if pairwise_closed and not closed:
            pairwise_only += 1
        if not closed:
            continue
        defect = sum(
            int(hom[second][first] and ext[first][second])
            for first in selected
            for second in selected
        )
        distribution[defect] += 1
        if defect != 1:
            continue
        bad_pairs = [
            (modules[first], modules[second])
            for first in selected
            for second in selected
            if is_exceptionality_defect_pair(
                modules[first], modules[second], orientation
            )
        ]
        assert len(bad_pairs) == 1
        first, second = bad_pairs[0]
        if first[0] <= second[0] and second[1] <= first[1]:
            first_types["monic"] += 1
        elif second[0] <= first[0] and first[1] <= second[1]:
            first_types["epic"] += 1
        else:
            first_types["proper-image"] += 1
    return {
        "orientation": orientation,
        "root_basis_count": sum(distribution.values()),
        "defect_distribution": {
            str(key): value for key, value in sorted(distribution.items())
        },
        "first_defect_morphism_types": dict(sorted(first_types.items())),
        "pairwise_closed_but_not_image_closed": pairwise_only,
    }


def write_summary(path: Path, payload: dict) -> None:
    lines = [
        "# Oriented image-closed root-basis census",
        "",
        f"- Date: {payload['date']}",
        "- Scope: every orientation orbit through `A_6`, plus alternating `A_7`.",
        "- Backend: field-independent Python interval/source--sink model.",
        "- Runtime: Python 3.12.11; deterministic exhaustive enumeration, no randomness.",
        "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/oriented_root_basis_census.py --json <local-path> --summary <local-path>`",
        "",
        "| n | word | total | defect polynomial coefficients | first types (epic/monic/proper) | pairwise-only |",
        "|---:|---|---:|---|---|---:|",
    ]
    for rank_row in payload["ranks"]:
        for row in rank_row["rows"]:
            first = row["first_defect_morphism_types"]
            lines.append(
                "| {rank} | `{word}` | {total} | `{distribution}` | "
                "`{epic}/{monic}/{proper}` | {pairwise} |".format(
                    rank=rank_row["rank"],
                    word=row["orientation"] or "∅",
                    total=row["root_basis_count"],
                    distribution=", ".join(
                        f"{key}:{value}"
                        for key, value in row["defect_distribution"].items()
                    ),
                    epic=first.get("epic", 0),
                    monic=first.get("monic", 0),
                    proper=first.get("proper-image", 0),
                    pairwise=row["pairwise_closed_but_not_image_closed"],
                )
            )
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json",
        type=Path,
        default=Path("data/type-a-pretorsion-combinatorics/oriented_root_basis_census_v1.json"),
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=Path("results/type-a-pretorsion-combinatorics/oriented_root_basis_census_v1.md"),
    )
    parser.add_argument("--date", default="2026-08-14")
    args = parser.parse_args()
    rank_rows = []
    for rank in range(1, 8):
        trees = tuple(tuple(tree) for tree in labeled_trees(rank + 1))
        if rank <= 6:
            words = sorted(
                {
                    orbit_key("".join(letters))
                    for letters in product("RL", repeat=rank - 1)
                }
            )
        else:
            words = ["RL" * 3]
        rows = [census_word(rank, word, trees) for word in words]
        rank_rows.append(
            {"rank": rank, "tree_count": len(trees), "rows": rows}
        )
        print(
            f"rank {rank}: trees={len(trees)} orientations={len(rows)} "
            f"totals={[row['root_basis_count'] for row in rows]}"
        )
    payload = {
        "date": args.date,
        "agent": "codex",
        "python": "3.12.11",
        "determinism": "exhaustive; no randomness",
        "command": "bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/oriented_root_basis_census.py --json <local-path> --summary <local-path>",
        "scope": "all orientation orbits A_1..A_6 and alternating A_7",
        "field_scope": "arbitrary field",
        "ranks": rank_rows,
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(payload, indent=2) + "\n")
    write_summary(args.summary, payload)


if __name__ == "__main__":
    main()

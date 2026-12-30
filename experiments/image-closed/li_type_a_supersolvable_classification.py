#!/usr/bin/env python3
"""Certify the supersolvability boundary for arbitrarily oriented type A.

The field-independent computation uses the oriented source/sink requirement
model from image-closed:49 and the private-requirement dependency criterion.
First-principles GF(2) Gen/Cogen closures provide an independent regression
check through A4 and validate both edges of every bad A5 cycle.

Usage from the repository root:

    bash tools/uv-run python \
      experiments/image-closed/li_type_a_supersolvable_classification.py
"""

from __future__ import annotations

import itertools
import json
import time
from collections import defaultdict
from pathlib import Path

from subcat.gf2rep import GenCogenEngine, build_type_a
from subcat.type_a_image_closure import (
    Interval,
    Requirement,
    dependency_graph,
    dependency_private_witnesses,
    interval_modules,
    is_acyclic,
    minimal_stem_containing,
    requirement_support,
    root_requirements,
    topological_order,
)


def find_repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "AGENTS.md").exists():
            return candidate
    raise RuntimeError("repository root not found")


REPO_ROOT = find_repo_root(Path(__file__).resolve().parent)
DATA_OUT = REPO_ROOT / "data/image-closed/li_type_a_supersolvable_classification.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_type_a_supersolvable_classification.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/image-closed/li_type_a_supersolvable_classification.py"
)
RUN_DATE = "2026-07-20"
MAX_N = 8


def words(n: int):
    for letters in itertools.product("RL", repeat=max(0, n - 1)):
        yield "".join(letters)


def arrows(orientation: str) -> list[tuple[int, int]]:
    return [
        (index, index + 1) if direction == "R" else (index + 1, index)
        for index, direction in enumerate(orientation)
    ]


def flip(orientation: str) -> str:
    return orientation.translate(str.maketrans("RL", "LR"))


def orbit(orientation: str) -> tuple[str, ...]:
    return tuple(
        sorted(
            {
                orientation,
                orientation[::-1],
                flip(orientation),
                flip(orientation)[::-1],
            }
        )
    )


def representative(orientation: str) -> str:
    return orbit(orientation)[0]


def module_name(module: Interval) -> str:
    return f"[{module[0]},{module[1]}]"


def requirement_name(requirement: Requirement) -> str:
    return f"{requirement[0]}:{requirement[1]}"


def cover_closure(orientation: str, support: int) -> tuple[int, int, int]:
    modules = interval_modules(len(orientation) + 1)
    selected = [
        module for index, module in enumerate(modules) if support >> index & 1
    ]
    qmask = smask = 0
    for root_index, root in enumerate(modules):
        root_bit = 1 << root_index
        covered = set().union(
            *(requirement_support(module, root, orientation) for module in selected)
        )
        requirements = root_requirements(root, orientation)
        qrequirements = {item for item in requirements if item[0] == "q"}
        srequirements = {item for item in requirements if item[0] == "s"}
        if support & root_bit or qrequirements <= covered:
            qmask |= root_bit
        if support & root_bit or srequirements <= covered:
            smask |= root_bit
    return qmask, smask, qmask & smask


def direct_edges_from_closure(h: list[int], module_count: int) -> set[tuple[int, int]]:
    """Recover dependency edges directly from a complete closure table."""
    edges: set[tuple[int, int]] = set()
    for root in range(module_count):
        root_bit = 1 << root
        for support in range(1 << module_count):
            if support & root_bit or not h[support] & root_bit:
                continue
            for premise in range(module_count):
                premise_bit = 1 << premise
                if support & premise_bit and not h[support ^ premise_bit] & root_bit:
                    edges.add((premise, root))
    return edges


def gf2_crosscheck(max_n: int = 4) -> dict:
    closure_count = edge_family_count = 0
    for n in range(1, max_n + 1):
        modules = interval_modules(n)
        for orientation in words(n):
            engine = GenCogenEngine(
                build_type_a(f"A{n}_{orientation or 'point'}", n, arrows(orientation))
            )
            q, s, h = engine.closures()
            for support in range(1 << len(modules)):
                assert cover_closure(orientation, support) == (
                    q[support],
                    s[support],
                    h[support],
                )
                closure_count += 1
            direct = direct_edges_from_closure(h, len(modules))
            combinatorial = {
                (modules.index(premise), modules.index(root))
                for premise, roots in dependency_graph(orientation).items()
                for root in roots
            }
            assert direct == combinatorial
            edge_family_count += 1
    return {
        "max_n": max_n,
        "orientation_count": sum(2 ** max(0, n - 1) for n in range(1, max_n + 1)),
        "subset_closure_triples": closure_count,
        "dependency_graphs": edge_family_count,
        "method": "complete GF(2) Gen/Cogen closure tables versus field-independent source/sink covers and private-requirement edges",
        "status": "exact agreement",
    }


def stem_certificate(
    orientation: str, premise: Interval, root: Interval
) -> dict:
    stem = minimal_stem_containing(orientation, premise, root)
    universe = root_requirements(root, orientation)
    covered = set().union(
        *(requirement_support(module, root, orientation) for module in stem)
    )
    assert universe <= covered
    deletions = []
    for removed in sorted(stem):
        remaining_cover = set().union(
            *(
                requirement_support(module, root, orientation)
                for module in stem - {removed}
            )
        )
        missing = sorted(universe - remaining_cover)
        assert missing
        deletions.append(
            {
                "removed": module_name(removed),
                "missing_requirements": [requirement_name(item) for item in missing],
            }
        )
    return {
        "premise": module_name(premise),
        "root": module_name(root),
        "stem": [module_name(module) for module in sorted(stem)],
        "root_requirements": [requirement_name(item) for item in sorted(universe)],
        "deletion_irredundancy": deletions,
    }


def mutual_edge_pair(orientation: str) -> tuple[Interval, Interval]:
    graph = dependency_graph(orientation)
    return next(
        (left, right)
        for left in sorted(graph)
        for right in sorted(graph[left])
        if left < right and left in graph[right]
    )


def a5_certificates() -> tuple[list[dict], dict]:
    bad_representatives = sorted(
        {
            representative(orientation)
            for orientation in words(5)
            if len(set(orientation)) > 1
        }
    )
    assert bad_representatives == ["LLLR", "LLRL", "LLRR", "LRLR", "LRRL"]
    certificates = []
    for orientation in bad_representatives:
        left, right = mutual_edge_pair(orientation)
        certificates.append(
            {
                "orientation": orientation,
                "orbit": list(orbit(orientation)),
                "cycle": [module_name(left), module_name(right), module_name(left)],
                "edges": [
                    stem_certificate(orientation, left, right),
                    stem_certificate(orientation, right, left),
                ],
            }
        )

    checked_orientations = checked_edges = 0
    for orientation in words(5):
        if len(set(orientation)) == 1:
            continue
        engine = GenCogenEngine(
            build_type_a(f"A5_{orientation}", 5, arrows(orientation))
        )
        modules = interval_modules(5)
        index = {module: position for position, module in enumerate(modules)}
        left, right = mutual_edge_pair(orientation)
        for premise, root in ((left, right), (right, left)):
            stem = minimal_stem_containing(orientation, premise, root)
            members = [index[module] for module in stem]
            assert engine.trace_full(index[root], members)
            assert engine.reject_zero(index[root], members)
            for removed in members:
                remaining = [member for member in members if member != removed]
                assert not (
                    engine.trace_full(index[root], remaining)
                    and engine.reject_zero(index[root], remaining)
                )
            checked_edges += 1
        checked_orientations += 1
    assert checked_orientations == 14 and checked_edges == 28
    return certificates, {
        "orientation_count": checked_orientations,
        "cycle_edge_count": checked_edges,
        "method": "first-principles GF(2) trace/reject; every displayed stem closes its root and every one-member deletion fails",
        "status": "exact agreement",
    }


def census(max_n: int = MAX_N) -> tuple[list[dict], dict]:
    rows = []
    by_n = defaultdict(lambda: {"acyclic": 0, "cyclic": 0})
    for n in range(1, max_n + 1):
        for orientation in words(n):
            graph = dependency_graph(orientation)
            acyclic = is_acyclic(graph)
            rows.append(
                {
                    "n": n,
                    "orientation": orientation,
                    "acyclic": acyclic,
                    "dependency_edge_count": sum(len(roots) for roots in graph.values()),
                }
            )
            by_n[n]["acyclic" if acyclic else "cyclic"] += 1
    spectrum = {
        str(n): {
            "orientation_count": 2 ** max(0, n - 1),
            **by_n[n],
        }
        for n in range(1, max_n + 1)
    }
    assert all(
        row["acyclic"]
        == (row["n"] <= 4 or len(set(row["orientation"])) <= 1)
        for row in rows
    )
    return rows, spectrum


def a4_positive_certificates() -> list[dict]:
    representatives = ["LLL", "LLR", "LRL"]
    output = []
    for orientation in representatives:
        graph = dependency_graph(orientation)
        order = topological_order(graph)
        position = {module: index for index, module in enumerate(order)}
        edges = [
            [module_name(premise), module_name(root)]
            for premise in sorted(graph)
            for root in sorted(graph[premise])
        ]
        assert all(
            position[premise] < position[root]
            for premise, roots in graph.items()
            for root in roots
        )
        output.append(
            {
                "orientation": orientation,
                "orbit": list(orbit(orientation)),
                "topological_order": [module_name(module) for module in order],
                "complete_dependency_edges": edges,
            }
        )
    return output


def markdown(payload: dict) -> str:
    lines = [
        "# Type-A image-closed supersolvability classification",
        "",
        f"Date: {RUN_DATE}.",
        "",
        "Field-independent source/sink-cover computation, with independent GF(2) regression checks.",
        "",
        "## Classification",
        "",
        "For any orientation `Q` of `A_n`, `Gamma_h(kQ)` is acyclic, equivalently "
        "`L_I(kQ)` is supersolvable, exactly when `n <= 4` or `Q` is equioriented.",
        "",
        "The proof uses the five nonconstant `A5` obstruction orbits below, quotient-stem "
        "persistence, and A-SORT for the equioriented positive family.",
        "",
        "## Orientation census",
        "",
        "| n | orientations | acyclic | cyclic |",
        "|---:|---:|---:|---:|",
    ]
    for n, row in payload["spectrum"].items():
        lines.append(
            f"| {n} | {row['orientation_count']} | {row['acyclic']} | {row['cyclic']} |"
        )
    lines.extend(
        [
            "",
            "## Minimal bad A5 orbits",
            "",
            "`R` means `i -> i+1` and `L` means `i+1 -> i`. Each listed pair is a "
            "directed two-cycle; the JSON artifact records both irredundant stems and "
            "their private source/sink requirements.",
            "",
            "| orientation | cycle | stem for first edge | stem for second edge |",
            "|---|---|---|---|",
        ]
    )
    for certificate in payload["a5_bad_orbit_certificates"]:
        first, second = certificate["edges"]
        lines.append(
            f"| `{certificate['orientation']}` | "
            f"`{' -> '.join(certificate['cycle'])}` | "
            f"`{{{', '.join(first['stem'])}}}` | "
            f"`{{{', '.join(second['stem'])}}}` |"
        )
    lines.extend(
        [
            "",
            "## Audits",
            "",
            f"- `{payload['gf2_crosscheck']['subset_closure_triples']}` complete subset "
            "closure triples through A4 agree with first-principles GF(2).",
            f"- All `{payload['a5_cycle_gf2_crosscheck']['cycle_edge_count']}` directed "
            "cycle edges in the fourteen nonconstant A5 orientations pass direct "
            "trace/reject and deletion-minimality checks.",
            f"- The source/sink dependency census exhausts all `{len(payload['rows'])}` "
            f"labelled orientations through A{payload['max_n']}.",
            "",
            "## Reproduction",
            "",
            "```bash",
            payload["command"],
            "```",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    started = time.perf_counter()
    crosscheck = gf2_crosscheck()
    bad_certificates, cycle_crosscheck = a5_certificates()
    rows, spectrum = census()
    payload = {
        "schema": "image_closed_type_a_supersolvable_classification_v1",
        "date": RUN_DATE,
        "command": COMMAND,
        "conventions": (
            "R on edge i means i->i+1; L means i+1->i. Gamma_h has premise->root "
            "when the premise occurs in a minimal image-closure stem at the root. "
            "Acyclicity is equivalent to supersolvability of L_I."
        ),
        "theorem": (
            "For every field and every orientation Q of A_n, L_I(kQ) is "
            "supersolvable iff n<=4 or Q is equioriented."
        ),
        "theoretical_dependencies": [
            "image-closed:49 oriented source/sink-cover theorem",
            "image-closed:50 quotient-stem persistence",
            "image-closed:53 equioriented A-SORT supersolvability",
            "two-geometries:19 Gamma acyclic iff convex-geometry lattice supersolvable",
        ],
        "max_n": MAX_N,
        "gf2_crosscheck": crosscheck,
        "a5_cycle_gf2_crosscheck": cycle_crosscheck,
        "spectrum": spectrum,
        "a4_positive_orbit_certificates": a4_positive_certificates(),
        "a5_bad_orbit_certificates": bad_certificates,
        "rows": rows,
        "seconds": round(time.perf_counter() - started, 6),
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")
    RESULTS_OUT.write_text(markdown(payload))
    print(json.dumps({key: value for key, value in payload.items() if key != "rows"}, indent=2))
    print(f"wrote {DATA_OUT}")
    print(f"wrote {RESULTS_OUT}")


if __name__ == "__main__":
    main()

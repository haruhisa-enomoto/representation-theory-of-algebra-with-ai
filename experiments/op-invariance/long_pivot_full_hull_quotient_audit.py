"""Audit full equal-hull contraction for the certified long-pivot controls.

The QPA/module and closure calculations are read from the permanent long-
approximation certificate.  This script groups hereditary states at fixed
coordinate rank by the exact pair ``(Fac(I_R), Sub(P_R))``, contracts those
full hull classes, and tests forward/reverse completeness and (co)confluence.
It also compares the strict edge signatures of representatives and checks
whether every nontrivial full hull class is connected by genuine plateau
pivots.
"""
from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/long_approximation_pivot_audit.json"
OUTPUT_JSON = ROOT / "data/op-invariance/long_pivot_full_hull_quotient_audit.json"
OUTPUT_MD = ROOT / "results/op-invariance/long_pivot_full_hull_quotient_audit.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/long_pivot_full_hull_quotient_audit.py"
)
CASES = {
    "asymmetric_nakayama",
    "commutative_diamond",
    "targeted_lollipop",
}


def adjacency(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing = {vertex: set() for vertex in vertices}
    incoming = {vertex: set() for vertex in vertices}
    for source, target in edges:
        if source not in vertices or target not in vertices:
            raise AssertionError(("edge outside vertex set", source, target))
        if source != target:
            outgoing[source].add(target)
            incoming[target].add(source)
    return outgoing, incoming


def weak_components(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, incoming = adjacency(vertices, edges)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        component = {root}
        queue = deque([root])
        while queue:
            vertex = queue.popleft()
            for other in outgoing[vertex] | incoming[vertex]:
                if other in unseen:
                    unseen.remove(other)
                    component.add(other)
                    queue.append(other)
        result.append(component)
    return result


def reachability(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, _ = adjacency(vertices, edges)
    descendants = {}
    for source in vertices:
        seen = {source}
        queue = deque([source])
        while queue:
            vertex = queue.popleft()
            for target in outgoing[vertex]:
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
        descendants[source] = seen
    return descendants


def critical_pairs(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, _ = adjacency(vertices, edges)
    descendants = reachability(vertices, edges)
    rows = []
    for source in sorted(vertices):
        targets = sorted(outgoing[source])
        for position, left in enumerate(targets):
            for right in targets[position + 1 :]:
                joins = descendants[left] & descendants[right]
                rows.append(
                    {
                        "source": source,
                        "left": left,
                        "right": right,
                        "joinable": bool(joins),
                        "least_join": min(joins) if joins else None,
                    }
                )
    return rows


def has_directed_cycle(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, _ = adjacency(vertices, edges)
    color = {vertex: 0 for vertex in vertices}

    def visit(vertex: int):
        color[vertex] = 1
        for target in outgoing[vertex]:
            if color[target] == 1:
                return True
            if color[target] == 0 and visit(target):
                return True
        color[vertex] = 2
        return False

    return any(color[vertex] == 0 and visit(vertex) for vertex in vertices)


def graph_summary(
    vertices: set[int],
    edges: set[tuple[int, int]],
    quotient_boundary_states: dict[int, int],
    submodule_boundary_states: dict[int, int],
):
    outgoing, incoming = adjacency(vertices, edges)
    components = weak_components(vertices, edges)
    component_of = {
        vertex: index
        for index, component in enumerate(components)
        for vertex in component
    }
    q_vertices = set(quotient_boundary_states)
    s_vertices = set(submodule_boundary_states)
    component_rows = []
    for component in components:
        q_here = sorted(component & q_vertices)
        s_here = sorted(component & s_vertices)
        sources = sorted(vertex for vertex in component if not incoming[vertex])
        sinks = sorted(vertex for vertex in component if not outgoing[vertex])
        component_rows.append(
            {
                "classes": sorted(component),
                "quotient_boundary_classes": q_here,
                "quotient_boundary_states": [
                    quotient_boundary_states[vertex] for vertex in q_here
                ],
                "submodule_boundary_classes": s_here,
                "submodule_boundary_states": [
                    submodule_boundary_states[vertex] for vertex in s_here
                ],
                "sources": sources,
                "sinks": sinks,
                "boundary_aligned": (
                    (not q_here and not s_here)
                    or (
                        len(q_here) == len(s_here) == 1
                        and q_here[0] in sources
                        and s_here[0] in sinks
                    )
                ),
                "literal_unique_source_sink": len(sources) == len(sinks) == 1,
            }
        )
    relevant = {
        index
        for index, row in enumerate(component_rows)
        if row["quotient_boundary_classes"] or row["submodule_boundary_classes"]
    }
    non_s_sinks = sorted(
        vertex for vertex in vertices - s_vertices if not outgoing[vertex]
    )
    non_q_sources = sorted(
        vertex for vertex in vertices - q_vertices if not incoming[vertex]
    )
    forward_relevant_failures = [
        vertex for vertex in non_s_sinks if component_of[vertex] in relevant
    ]
    reverse_relevant_failures = [
        vertex for vertex in non_q_sources if component_of[vertex] in relevant
    ]
    forward_pairs = critical_pairs(vertices, edges)
    reverse_edges = {(target, source) for source, target in edges}
    reverse_pairs = critical_pairs(vertices, reverse_edges)
    return {
        "vertices": len(vertices),
        "directed_edges": len(edges),
        "weak_components": len(components),
        "has_directed_cycle": has_directed_cycle(vertices, edges),
        "all_components_boundary_aligned": all(
            row["boundary_aligned"] for row in component_rows
        ),
        "all_components_literal_unique_source_sink": all(
            row["literal_unique_source_sink"] for row in component_rows
        ),
        "forward_complete_all_vertices": not non_s_sinks,
        "forward_failures": non_s_sinks,
        "forward_complete_boundary_relevant_components": not forward_relevant_failures,
        "forward_relevant_failures": forward_relevant_failures,
        "reverse_complete_all_vertices": not non_q_sources,
        "reverse_failures": non_q_sources,
        "reverse_complete_boundary_relevant_components": not reverse_relevant_failures,
        "reverse_relevant_failures": reverse_relevant_failures,
        "forward_critical_pairs": forward_pairs,
        "forward_locally_confluent": all(row["joinable"] for row in forward_pairs),
        "reverse_critical_pairs": reverse_pairs,
        "reverse_locally_confluent": all(row["joinable"] for row in reverse_pairs),
        "component_rows": component_rows,
    }


def plateau_connected(members: set[int], plateau_edges: set[tuple[int, int]]):
    if len(members) <= 1:
        return True
    internal = {
        (source, target)
        for source, target in plateau_edges
        if source in members and target in members
    }
    return len(weak_components(members, internal)) == 1


def representative_rows(
    members: list[int],
    class_of: dict[int, int],
    strict_edges: set[tuple[int, int]],
):
    rows = []
    for state in members:
        outgoing_classes = sorted(
            {
                class_of[target]
                for source, target in strict_edges
                if source == state and class_of[target] != class_of[state]
            }
        )
        incoming_classes = sorted(
            {
                class_of[source]
                for source, target in strict_edges
                if target == state and class_of[source] != class_of[state]
            }
        )
        rows.append(
            {
                "state": state,
                "outgoing_classes": outgoing_classes,
                "incoming_classes": incoming_classes,
            }
        )
    return rows


def analyze_case(case: dict):
    hull_groups = defaultdict(list)
    for row in case["hereditary_hull_rows"]:
        key = (row["rank"], row["quotient_hull"], row["submodule_hull"])
        hull_groups[key].append(row["state"])
    keys = sorted(hull_groups)
    class_of = {
        state: class_id
        for class_id, key in enumerate(keys)
        for state in hull_groups[key]
    }
    vertices = set(range(len(keys)))

    one_object_strict = {
        (row["source"], row["target"])
        for row in case["candidate_rows"]
        if row["outcome"] == "edge" and row["source"] != row["target"]
    }
    one_object_plateau = {
        (row["source"], row["target"])
        for row in case["candidate_rows"]
        if row["outcome"] == "not_reduced"
        and row.get("target") is not None
        and row["source"] != row["target"]
    }
    block_rows = case["balanced_block_pivot_audit"]["candidate_rows"]
    block_strict = {
        (row["source"], row["target"])
        for row in block_rows
        if row["outcome"] == "edge" and row["source"] != row["target"]
    }
    block_plateau = {
        (row["source"], row["target"])
        for row in block_rows
        if row["outcome"] == "not_reduced"
        and row.get("target") is not None
        and row["source"] != row["target"]
    }
    all_plateau = one_object_plateau | block_plateau

    q_state_to_class = {
        row["state"]: class_of[row["state"]]
        for row in case["hereditary_hull_rows"]
        if row["quotient_boundary"]
    }
    s_state_to_class = {
        row["state"]: class_of[row["state"]]
        for row in case["hereditary_hull_rows"]
        if row["submodule_boundary"]
    }
    quotient_boundary_states = {
        class_id: state for state, class_id in q_state_to_class.items()
    }
    submodule_boundary_states = {
        class_id: state for state, class_id in s_state_to_class.items()
    }
    if len(quotient_boundary_states) != len(q_state_to_class):
        raise AssertionError((case["case"], "multiple Q boundaries in hull class"))
    if len(submodule_boundary_states) != len(s_state_to_class):
        raise AssertionError((case["case"], "multiple S boundaries in hull class"))

    variants = {}
    class_rows_by_variant = {}
    for variant, strict_edges in (
        ("one_object", one_object_strict),
        ("one_object_plus_blocks", one_object_strict | block_strict),
    ):
        quotient_edges = {
            (class_of[source], class_of[target])
            for source, target in strict_edges
            if class_of[source] != class_of[target]
        }
        variants[variant] = graph_summary(
            vertices,
            quotient_edges,
            quotient_boundary_states,
            submodule_boundary_states,
        )
        rows = []
        for class_id, key in enumerate(keys):
            members = sorted(hull_groups[key])
            representatives = representative_rows(members, class_of, strict_edges)
            outgoing_signatures = {
                tuple(row["outgoing_classes"]) for row in representatives
            }
            incoming_signatures = {
                tuple(row["incoming_classes"]) for row in representatives
            }
            outgoing_availability = {
                bool(row["outgoing_classes"]) for row in representatives
            }
            incoming_availability = {
                bool(row["incoming_classes"]) for row in representatives
            }
            entry_representatives = [
                row["state"] for row in representatives if row["incoming_classes"]
            ]
            exit_representatives = [
                row["state"] for row in representatives if row["outgoing_classes"]
            ]
            rows.append(
                {
                    "class_id": class_id,
                    "rank": key[0],
                    "quotient_hull": key[1],
                    "submodule_hull": key[2],
                    "members": members,
                    "quotient_boundary_states": [
                        state for state in members if state in q_state_to_class
                    ],
                    "submodule_boundary_states": [
                        state for state in members if state in s_state_to_class
                    ],
                    "plateau_connected": plateau_connected(set(members), all_plateau),
                    "representatives": representatives,
                    "outgoing_signature_representative_independent": (
                        len(outgoing_signatures) <= 1
                    ),
                    "incoming_signature_representative_independent": (
                        len(incoming_signatures) <= 1
                    ),
                    "forward_availability_representative_independent": (
                        len(outgoing_availability) <= 1
                    ),
                    "reverse_availability_representative_independent": (
                        len(incoming_availability) <= 1
                    ),
                    "entry_representatives": entry_representatives,
                    "exit_representatives": exit_representatives,
                    "strict_relay_requires_representative_change": (
                        bool(entry_representatives)
                        and bool(exit_representatives)
                        and not set(entry_representatives) & set(exit_representatives)
                    ),
                }
            )
        class_rows_by_variant[variant] = rows
        variants[variant].update(
            {
                "classes_with_outgoing_signature_dependence": [
                    row["class_id"]
                    for row in rows
                    if not row["outgoing_signature_representative_independent"]
                ],
                "classes_with_incoming_signature_dependence": [
                    row["class_id"]
                    for row in rows
                    if not row["incoming_signature_representative_independent"]
                ],
                "classes_with_forward_availability_dependence": [
                    row["class_id"]
                    for row in rows
                    if not row["forward_availability_representative_independent"]
                ],
                "classes_with_reverse_availability_dependence": [
                    row["class_id"]
                    for row in rows
                    if not row["reverse_availability_representative_independent"]
                ],
                "strict_relay_classes_requiring_representative_change": [
                    row["class_id"]
                    for row in rows
                    if row["strict_relay_requires_representative_change"]
                ],
            }
        )

    one_rows = class_rows_by_variant["one_object"]
    boundary_classes = set(quotient_boundary_states) | set(submodule_boundary_states)
    return {
        "case": case["case"],
        "field": case["field"],
        "hereditary_states": len(case["hereditary_masks"]),
        "full_hull_classes": len(keys),
        "nontrivial_full_hull_classes": [
            row for row in one_rows if len(row["members"]) > 1
        ],
        "all_boundary_hull_classes_singleton": all(
            len(one_rows[class_id]["members"]) == 1
            for class_id in boundary_classes
        ),
        "all_nontrivial_full_hull_classes_plateau_connected": all(
            row["plateau_connected"]
            for row in one_rows
            if len(row["members"]) > 1
        ),
        "one_object_strict_edges": [list(edge) for edge in sorted(one_object_strict)],
        "one_object_plateau_edges": [list(edge) for edge in sorted(one_object_plateau)],
        "strict_block_edges": [list(edge) for edge in sorted(block_strict)],
        "plateau_block_edges": [list(edge) for edge in sorted(block_plateau)],
        "quotient_variants": variants,
    }


def render(payload: dict):
    lines = [
        "# Full equal-hull quotient audit for long pivots",
        "",
        f"Date: {payload['date']}",
        "",
        "Command:",
        "",
        "```bash",
        payload["command"],
        "```",
        "",
        "Conventions: finite-dimensional right modules over `GF(2)` in QPA",
        "oracle order. Full hull classes are formed at fixed coordinate rank",
        "from the exact stored pair `(Fac(I_R),Sub(P_R))`. Only the three",
        "previously certified long-pivot controls are analyzed.",
        "",
        "| case | states | full hull classes | nontrivial classes | plateau-connected | quotient comps | aligned | fwd complete (relevant) | rev complete (relevant) | confluent / co-confluent | representative-dependent classes |",
        "|---|---:|---:|---:|---|---:|---|---|---|---|---:|",
    ]
    for case in payload["cases"]:
        quotient = case["quotient_variants"]["one_object"]
        dependent = set(quotient["classes_with_outgoing_signature_dependence"])
        dependent.update(quotient["classes_with_incoming_signature_dependence"])
        lines.append(
            f"| {case['case']} | {case['hereditary_states']} | "
            f"{case['full_hull_classes']} | "
            f"{len(case['nontrivial_full_hull_classes'])} | "
            f"{case['all_nontrivial_full_hull_classes_plateau_connected']} | "
            f"{quotient['weak_components']} | "
            f"{quotient['all_components_boundary_aligned']} | "
            f"{quotient['forward_complete_boundary_relevant_components']} | "
            f"{quotient['reverse_complete_boundary_relevant_components']} | "
            f"{quotient['forward_locally_confluent']} / "
            f"{quotient['reverse_locally_confluent']} | {len(dependent)} |"
        )
    lines.extend(
        [
            "",
            "Nakayama and diamond have only singleton full hull classes, so",
            "their quotient conditions are exactly their state-level conditions.",
            "The lollipop has precisely two nontrivial full hull classes,",
            "`{49,97}` and `{51,99}`. Both are connected by the certified",
            "plateau pivots `97->49` and `99->51`.",
            "",
            "Strict edges are not representative-independent on the lollipop.",
            "The first class is entered at representative `97` by `112->97`",
            "and exited at representative `49` by `49->81`; the second is",
            "entered at `99` and exited at `51`. Thus no representative of",
            "either class carries both the strict entrance and strict exit.",
            "Changing representatives along the plateau is essential to both",
            "forward and reverse completeness. After full-hull contraction,",
            "all three one-object quotients are boundary-aligned, forward and",
            "reverse complete on boundary-relevant components, and locally",
            "confluent in both directions.",
            "",
            "The lollipop block edges do not change its two relay classes or",
            "the quotient components. The block-augmented quotient also passes",
            "the same completeness and (co)confluence conditions.",
            "",
            "## Source integrity",
            "",
            f"Input: `{payload['source']}`",
            "",
            f"SHA-256: `{payload['source_sha256']}`",
            "",
        ]
    )
    return "\n".join(lines)


def main():
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    cases = [
        analyze_case(case)
        for case in source["cases"]
        if case["case"] in CASES
    ]
    if {case["case"] for case in cases} != CASES:
        raise AssertionError("missing certified control")
    by_name = {case["case"]: case for case in cases}
    lollipop = by_name["targeted_lollipop"]
    nontrivial = [row["members"] for row in lollipop["nontrivial_full_hull_classes"]]
    lollipop_quotient = lollipop["quotient_variants"]["one_object"]
    if nontrivial != [[49, 97], [51, 99]]:
        raise AssertionError(("lollipop full hull classes", nontrivial))
    if len(lollipop_quotient["strict_relay_classes_requiring_representative_change"]) != 2:
        raise AssertionError(("lollipop representative relay", lollipop_quotient))
    lollipop_block_quotient = lollipop["quotient_variants"][
        "one_object_plus_blocks"
    ]
    if not (
        lollipop_block_quotient["all_components_boundary_aligned"]
        and lollipop_block_quotient[
            "forward_complete_boundary_relevant_components"
        ]
        and lollipop_block_quotient[
            "reverse_complete_boundary_relevant_components"
        ]
        and lollipop_block_quotient["forward_locally_confluent"]
        and lollipop_block_quotient["reverse_locally_confluent"]
    ):
        raise AssertionError(("lollipop block quotient", lollipop_block_quotient))
    if not all(
        case["all_boundary_hull_classes_singleton"]
        and case["all_nontrivial_full_hull_classes_plateau_connected"]
        and case["quotient_variants"]["one_object"][
            "all_components_boundary_aligned"
        ]
        and case["quotient_variants"]["one_object"][
            "forward_complete_boundary_relevant_components"
        ]
        and case["quotient_variants"]["one_object"][
            "reverse_complete_boundary_relevant_components"
        ]
        and case["quotient_variants"]["one_object"]["forward_locally_confluent"]
        and case["quotient_variants"]["one_object"]["reverse_locally_confluent"]
        for case in cases
    ):
        raise AssertionError("full-hull quotient regression")
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": (
            "finite-dimensional right modules over GF(2), QPA oracle order; "
            "full hull classes use fixed rank and exact quotient/submodule hull masks"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "cases": cases,
        "summary": {
            "all_boundary_hull_classes_singleton": all(
                case["all_boundary_hull_classes_singleton"] for case in cases
            ),
            "all_nontrivial_full_hull_classes_plateau_connected": all(
                case["all_nontrivial_full_hull_classes_plateau_connected"]
                for case in cases
            ),
            "all_one_object_quotients_boundary_aligned": all(
                case["quotient_variants"]["one_object"][
                    "all_components_boundary_aligned"
                ]
                for case in cases
            ),
            "all_one_object_quotients_forward_and_reverse_complete_relevant": all(
                case["quotient_variants"]["one_object"][
                    "forward_complete_boundary_relevant_components"
                ]
                and case["quotient_variants"]["one_object"][
                    "reverse_complete_boundary_relevant_components"
                ]
                for case in cases
            ),
            "all_one_object_quotients_confluent_and_coconfluent": all(
                case["quotient_variants"]["one_object"][
                    "forward_locally_confluent"
                ]
                and case["quotient_variants"]["one_object"][
                    "reverse_locally_confluent"
                ]
                for case in cases
            ),
            "lollipop_strict_relay_classes_requiring_representative_change": len(
                lollipop_quotient[
                    "strict_relay_classes_requiring_representative_change"
                ]
            ),
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(render(payload).rstrip() + "\n")
    print(json.dumps(payload["summary"], indent=2))


if __name__ == "__main__":
    main()

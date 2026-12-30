"""Audit a controlled hull-plateau repair of the long-pivot graph.

The exact approximation and closure calculations are read from the permanent
``long_approximation_pivot_audit.json`` certificate.  This script performs the
finite rewriting analysis only: it retains every strict hull-monotone edge and
adds an equal-hull one-object edge when the total composition length of the
coordinate state strictly decreases.  It also checks the order-free quotient
obtained by contracting weak components of the whole plateau graph.

Conventions inherited from the source certificate: finite-dimensional right
modules over GF(2), in QPA oracle order; coordinate states are subsets of the
noninjective indecomposables, and module length is the sum of the displayed
dimension vector.
"""
from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/long_approximation_pivot_audit.json"
OUTPUT_JSON = ROOT / "data/op-invariance/long_pivot_plateau_fiber_audit.json"
OUTPUT_MD = ROOT / "results/op-invariance/long_pivot_plateau_fiber_audit.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/long_pivot_plateau_fiber_audit.py"
)
CASES = {
    "asymmetric_nakayama",
    "commutative_diamond",
    "targeted_lollipop",
}


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def adjacency(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing = {vertex: set() for vertex in vertices}
    incoming = {vertex: set() for vertex in vertices}
    for source, target in edges:
        if source not in vertices or target not in vertices:
            raise AssertionError(("edge outside hereditary family", source, target))
        outgoing[source].add(target)
        incoming[target].add(source)
    return outgoing, incoming


def weak_components(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, incoming = adjacency(vertices, edges)
    unseen = set(vertices)
    components = []
    while unseen:
        root = min(unseen)
        component = {root}
        queue = deque([root])
        unseen.remove(root)
        while queue:
            vertex = queue.popleft()
            for other in outgoing[vertex] | incoming[vertex]:
                if other in unseen:
                    unseen.remove(other)
                    component.add(other)
                    queue.append(other)
        components.append(component)
    return components


def has_directed_cycle(vertices: set[int], edges: set[tuple[int, int]]) -> bool:
    outgoing, _ = adjacency(vertices, edges)
    color = {vertex: 0 for vertex in vertices}

    def visit(vertex: int) -> bool:
        color[vertex] = 1
        for target in outgoing[vertex]:
            if color[target] == 1:
                return True
            if color[target] == 0 and visit(target):
                return True
        color[vertex] = 2
        return False

    return any(color[vertex] == 0 and visit(vertex) for vertex in vertices)


def reachability(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, _ = adjacency(vertices, edges)
    result = {}
    for source in vertices:
        seen = {source}
        queue = deque([source])
        while queue:
            vertex = queue.popleft()
            for target in outgoing[vertex]:
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
        result[source] = seen
    return result


def local_confluence(vertices: set[int], edges: set[tuple[int, int]]):
    outgoing, _ = adjacency(vertices, edges)
    descendants = reachability(vertices, edges)
    critical_pairs = []
    nonjoinable = []
    for source in sorted(vertices):
        targets = sorted(outgoing[source])
        for left_pos, left in enumerate(targets):
            for right in targets[left_pos + 1 :]:
                common = descendants[left] & descendants[right]
                row = {
                    "source": source,
                    "left": left,
                    "right": right,
                    "joinable": bool(common),
                    "least_common_descendant": min(common) if common else None,
                }
                critical_pairs.append(row)
                if not common:
                    nonjoinable.append(row)
    return critical_pairs, nonjoinable


def boundary_summary(
    vertices: set[int],
    edges: set[tuple[int, int]],
    quotient_boundary: set[int],
    submodule_boundary: set[int],
):
    outgoing, incoming = adjacency(vertices, edges)
    components = weak_components(vertices, edges)
    rows = []
    for component in components:
        q_here = sorted(component & quotient_boundary)
        s_here = sorted(component & submodule_boundary)
        sources = sorted(vertex for vertex in component if not incoming[vertex])
        sinks = sorted(vertex for vertex in component if not outgoing[vertex])
        rows.append(
            {
                "vertices": sorted(component),
                "quotient_boundary": q_here,
                "submodule_boundary": s_here,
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
    critical_pairs, nonjoinable = local_confluence(vertices, edges)
    return {
        "directed_edges": len(edges),
        "weak_components": len(components),
        "has_directed_cycle": has_directed_cycle(vertices, edges),
        "quotient_boundary_sources": all(
            not incoming[vertex] for vertex in quotient_boundary
        ),
        "submodule_boundary_sinks": all(
            not outgoing[vertex] for vertex in submodule_boundary
        ),
        "all_components_boundary_aligned": all(
            row["boundary_aligned"] for row in rows
        ),
        "all_components_literal_unique_source_sink": all(
            row["literal_unique_source_sink"] for row in rows
        ),
        "critical_pair_count": len(critical_pairs),
        "locally_confluent": not nonjoinable,
        "nonjoinable_critical_pairs": nonjoinable,
        "component_rows": rows,
    }


def boundary_sets(case: dict):
    quotient_boundary = set()
    submodule_boundary = set()
    for row in case["component_rows"]:
        quotient_boundary.update(row["quotient_boundary"])
        submodule_boundary.update(row["submodule_boundary"])
    return quotient_boundary, submodule_boundary


def weak_plateau_contraction(
    vertices: set[int],
    strict_edges: set[tuple[int, int]],
    plateau_edges: set[tuple[int, int]],
    quotient_boundary: set[int],
    submodule_boundary: set[int],
):
    fibers = weak_components(vertices, plateau_edges)
    component_of = {
        vertex: index
        for index, component in enumerate(fibers)
        for vertex in component
    }
    quotient_vertices = set(range(len(fibers)))
    internal_strict_edges = [
        (source, target)
        for source, target in strict_edges
        if component_of[source] == component_of[target]
    ]
    if internal_strict_edges:
        raise AssertionError(("strict edge inside an equal-hull fiber", internal_strict_edges))
    quotient_edges = {
        (component_of[source], component_of[target])
        for source, target in strict_edges
    }
    q_counts = {
        index: len(component & quotient_boundary)
        for index, component in enumerate(fibers)
    }
    s_counts = {
        index: len(component & submodule_boundary)
        for index, component in enumerate(fibers)
    }
    quotient_q = {index for index, count in q_counts.items() if count}
    quotient_s = {index for index, count in s_counts.items() if count}
    summary = boundary_summary(
        quotient_vertices,
        quotient_edges,
        quotient_q,
        quotient_s,
    )
    summary.update(
        {
            "plateau_fibers": [sorted(component) for component in fibers],
            "nontrivial_plateau_fibers": [
                sorted(component) for component in fibers if len(component) > 1
            ],
            "fibers_with_multiple_quotient_boundaries": [
                index for index, count in q_counts.items() if count > 1
            ],
            "fibers_with_multiple_submodule_boundaries": [
                index for index, count in s_counts.items() if count > 1
            ],
            "fibers_with_both_boundary_types": [
                index
                for index in quotient_vertices
                if q_counts[index] and s_counts[index]
            ],
            "nontrivial_fibers_with_boundary": [
                index
                for index, component in enumerate(fibers)
                if len(component) > 1
                and bool(component & (quotient_boundary | submodule_boundary))
            ],
            "boundary_multiplicity_preserved": all(
                count <= 1 for count in q_counts.values()
            )
            and all(count <= 1 for count in s_counts.values()),
        }
    )
    return summary


def analyze_case(case: dict):
    vertices = set(case["hereditary_masks"])
    quotient_boundary, submodule_boundary = boundary_sets(case)
    strict_edges = {
        (row["source"], row["target"])
        for row in case["candidate_rows"]
        if row["outcome"] == "edge"
    }
    plateau_rows = [
        row
        for row in case["candidate_rows"]
        if row["outcome"] == "not_reduced" and row["source"] != row["target"]
    ]
    plateau_edges = {(row["source"], row["target"]) for row in plateau_rows}
    block_audit = case["balanced_block_pivot_audit"]
    block_edges = {
        (row["source"], row["target"])
        for row in block_audit["candidate_rows"]
        if row["outcome"] == "edge" and row["source"] != row["target"]
    }

    lengths = {
        row["index"]: sum(row["dimension_vector"])
        for row in case["modules"]
    }

    def coordinate_length(state: int):
        return sum(lengths[vertex] for vertex in bits(state))

    selected_rows = [
        row
        for row in plateau_rows
        if coordinate_length(row["target"]) < coordinate_length(row["source"])
    ]
    selected_edges = {(row["source"], row["target"]) for row in selected_rows}
    rejected_rows = [row for row in plateau_rows if row not in selected_rows]
    repaired_edges = strict_edges | selected_edges
    block_repaired_edges = strict_edges | block_edges | selected_edges

    annotated_plateaus = [
        {
            "source": row["source"],
            "source_R": row["source_R"],
            "target": row["target"],
            "target_R": list(bits(row["target"])),
            "removed_Z": row["removed_Z"],
            "inserted_tau_L": row["inserted_tau_L"],
            "source_coordinate_length": coordinate_length(row["source"]),
            "target_coordinate_length": coordinate_length(row["target"]),
            "length_drop": (
                coordinate_length(row["source"])
                - coordinate_length(row["target"])
            ),
            "selected": row in selected_rows,
        }
        for row in plateau_rows
    ]

    strict_summary = boundary_summary(
        vertices,
        strict_edges,
        quotient_boundary,
        submodule_boundary,
    )
    repaired_summary = boundary_summary(
        vertices,
        repaired_edges,
        quotient_boundary,
        submodule_boundary,
    )
    full_plateau_summary = boundary_summary(
        vertices,
        strict_edges | plateau_edges,
        quotient_boundary,
        submodule_boundary,
    )
    contracted_summary = weak_plateau_contraction(
        vertices,
        strict_edges | block_edges,
        plateau_edges,
        quotient_boundary,
        submodule_boundary,
    )

    if has_directed_cycle(vertices, strict_edges):
        raise AssertionError((case["case"], "strict graph cycle"))
    if has_directed_cycle(vertices, repaired_edges):
        raise AssertionError((case["case"], "length-repaired graph cycle"))
    if not repaired_summary["quotient_boundary_sources"]:
        raise AssertionError((case["case"], "Q-source implication"))
    if not repaired_summary["submodule_boundary_sinks"]:
        raise AssertionError((case["case"], "S-sink implication"))
    if contracted_summary["has_directed_cycle"]:
        raise AssertionError((case["case"], "contracted graph cycle"))

    return {
        "case": case["case"],
        "field": case["field"],
        "hereditary_states": len(vertices),
        "quotient_boundary_states": len(quotient_boundary),
        "submodule_boundary_states": len(submodule_boundary),
        "strict_graph": strict_summary,
        "balanced_block_audit_enabled": block_audit["enabled"],
        "distinct_reduced_block_edges": len(block_edges),
        "new_reduced_block_edges": len(block_edges - strict_edges),
        "raw_plateau_edge_count": len(plateau_edges),
        "raw_plateau_edges": annotated_plateaus,
        "length_descending_plateau_edge_count": len(selected_edges),
        "length_descending_rejected_plateau_edge_count": len(rejected_rows),
        "length_descending_repaired_graph": repaired_summary,
        "block_augmented_length_descending_repaired_graph": boundary_summary(
            vertices,
            block_repaired_edges,
            quotient_boundary,
            submodule_boundary,
        ),
        "full_raw_plateau_graph": full_plateau_summary,
        "weak_plateau_contraction": contracted_summary,
    }


def render(payload: dict) -> str:
    lines = [
        "# Long-pivot hull-plateau fiber audit",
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
        "oracle order. Coordinate length is composition length, computed as",
        "the sum of the stored dimension vector. The source certificate",
        "already verifies heredity, hull admissibility, and hull equality for",
        "every plateau candidate used here.",
        "",
        "The controlled repair keeps every strict hull-monotone edge and adds",
        "an equal-hull one-object edge only when total coordinate length",
        "strictly decreases.",
        "",
        "| case | hereditary | Q/S | strict edges | raw plateau | selected | repaired components | boundary-aligned | literal USO | critical pairs | confluent |",
        "|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|",
    ]
    for row in payload["cases"]:
        repaired = row["length_descending_repaired_graph"]
        lines.append(
            f"| {row['case']} | {row['hereditary_states']} | "
            f"{row['quotient_boundary_states']} / "
            f"{row['submodule_boundary_states']} | "
            f"{row['strict_graph']['directed_edges']} | "
            f"{row['raw_plateau_edge_count']} | "
            f"{row['length_descending_plateau_edge_count']} | "
            f"{repaired['weak_components']} | "
            f"{repaired['all_components_boundary_aligned']} | "
            f"{repaired['all_components_literal_unique_source_sink']} | "
            f"{repaired['critical_pair_count']} | "
            f"{repaired['locally_confluent']} |"
        )
    lines.extend(
        [
            "",
            "Every repaired graph is acyclic, every quotient-boundary state",
            "remains a source, and every submodule-boundary state remains a",
            "sink. Nakayama and diamond have no equal-hull one-object moves.",
        "The lollipop has exactly the two previously isolated moves; both",
            "drop total coordinate length by two, so the controlled rule keeps",
        "both and restores its six boundary-aligned components.",
        "The separately exhaustive lollipop block audit has four distinct",
        "reduced block edges, two new beyond the one-object graph. Adding those",
        "as well gives twelve edges, the same six boundary-aligned components,",
        "and preserves local confluence.",
            "",
            "Contracting each weak component of the full plateau graph is an",
            "order-free alternative on these controls. The contracted strict",
            "graph is acyclic in every case; no plateau fiber contains multiple",
            "Q boundaries or multiple S boundaries, and every nontrivial",
            "plateau fiber is boundary-free. Some singleton states are both Q",
            "and S boundaries, as they already were before contraction. The",
            "aggressive weak-fiber contraction preserves boundary extrema here;",
            "that boundary-purity statement is only a bounded check.",
            "",
            "The finite termination lemma itself is formal: strict edges rise",
            "in the primary hull-pair poset, while a selected plateau edge keeps",
            "that pair fixed and raises the secondary potential `-length(R)`.",
            "Their lexicographic pair therefore strictly increases on every",
            "edge.",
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


def main() -> None:
    source_bytes = SOURCE.read_bytes()
    source_payload = json.loads(source_bytes)
    cases = [
        analyze_case(case)
        for case in source_payload["cases"]
        if case["case"] in CASES
    ]
    if {case["case"] for case in cases} != CASES:
        raise AssertionError("missing requested exact control")

    by_name = {case["case"]: case for case in cases}
    lollipop = by_name["targeted_lollipop"]
    if not (
        lollipop["raw_plateau_edge_count"] == 2
        and lollipop["length_descending_plateau_edge_count"] == 2
        and lollipop["length_descending_repaired_graph"][
            "all_components_boundary_aligned"
        ]
        and lollipop["length_descending_repaired_graph"]["weak_components"] == 6
        and lollipop["block_augmented_length_descending_repaired_graph"][
            "directed_edges"
        ]
        == 12
        and lollipop["block_augmented_length_descending_repaired_graph"][
            "all_components_boundary_aligned"
        ]
        and lollipop["block_augmented_length_descending_repaired_graph"][
            "locally_confluent"
        ]
    ):
        raise AssertionError(("lollipop repair", lollipop))
    for name in ("asymmetric_nakayama", "commutative_diamond"):
        if by_name[name]["raw_plateau_edge_count"] != 0:
            raise AssertionError((name, "unexpected plateau"))
    if not all(
        case["length_descending_repaired_graph"]["quotient_boundary_sources"]
        and case["length_descending_repaired_graph"]["submodule_boundary_sinks"]
        and not case["length_descending_repaired_graph"]["has_directed_cycle"]
        and not case["weak_plateau_contraction"]["has_directed_cycle"]
        for case in cases
    ):
        raise AssertionError("termination or boundary implication failure")

    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": (
            "finite-dimensional right modules over GF(2), QPA oracle order; "
            "composition length is the sum of the stored dimension vector"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "selection_rule": (
            "retain a legal equal-hull one-object move R->R' exactly when "
            "sum_{Z in R'} length(Z) < sum_{Z in R} length(Z)"
        ),
        "cases": cases,
        "summary": {
            "all_repaired_graphs_acyclic": all(
                not case["length_descending_repaired_graph"]["has_directed_cycle"]
                for case in cases
            ),
            "all_Q_source_implications_preserved": all(
                case["length_descending_repaired_graph"][
                    "quotient_boundary_sources"
                ]
                for case in cases
            ),
            "all_S_sink_implications_preserved": all(
                case["length_descending_repaired_graph"][
                    "submodule_boundary_sinks"
                ]
                for case in cases
            ),
            "all_control_components_boundary_aligned": all(
                case["length_descending_repaired_graph"][
                    "all_components_boundary_aligned"
                ]
                for case in cases
            ),
            "all_control_graphs_locally_confluent": all(
                case["length_descending_repaired_graph"]["locally_confluent"]
                for case in cases
            ),
            "all_weak_plateau_contractions_acyclic": all(
                not case["weak_plateau_contraction"]["has_directed_cycle"]
                for case in cases
            ),
            "all_control_nontrivial_plateau_fibers_boundary_free": all(
                case["weak_plateau_contraction"][
                    "boundary_multiplicity_preserved"
                ]
                and not case["weak_plateau_contraction"][
                    "nontrivial_fibers_with_boundary"
                ]
                for case in cases
            ),
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(render(payload).rstrip() + "\n")
    print(json.dumps(payload["summary"], indent=2))


if __name__ == "__main__":
    main()

"""Stress-test a linear branching terminal-boundary Morse operator.

The fixed controls are actual QPA-derived module/AR controls already certified
in ``terminal_actual_boundary_residue_obstruction.json``.  Work in the reverse
direction.  If the reverse projective wall vertex ``nu(P)`` maps under the
opposite Nakayama completion to an original projective ``P``, replace the raw
coordinate ``P`` linearly by every indecomposable summand of ``rad P``, with
its boundary multiplicity.  For a source packet C this gives

    B(C) = sum_y m(y,P) [(hat_tau^-1 C - {P}) union {y}].

The script checks the first two-exit instance on reversed lollipop and the
three-exit multiplicity/collision stress on loop_two_exits.  It records exact
one-chain primitives, all maximal one-toggle matchings, and the interaction
with the existing anchor-priority relay.  This is a targeted discriminator,
not a census or a universal branching theorem.
"""
from __future__ import annotations

from collections import Counter, deque
from datetime import datetime
from hashlib import sha256
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE_TERMINAL = (
    ROOT / "data/op-invariance/terminal_actual_boundary_residue_obstruction.json"
)
SOURCE_RELAY = ROOT / "data/op-invariance/terminal_nakayama_boundary_relay.json"
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_branching_boundary_morse.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_branching_boundary_morse.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_branching_boundary_morse.py"
)
CONTROL_SPECS = {
    "lollipop_dual": {
        "original_projective": 1,
        "source_family": "reserved_reverse_relay_interval",
    },
    "loop_two_exits": {
        "original_projective": 0,
        "source_family": "full_reverse_terminal_family",
    },
}


def int_map(mapping: dict) -> dict[int, int]:
    return {int(source): int(target) for source, target in mapping.items()}


def term_map(side: dict) -> dict[int, dict]:
    return {int(mask): row for mask, row in side["terms"].items()}


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(1 << target for source, target in mapping.items() if mask >> source & 1)


def vertices(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def source_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def counter_rows(counter: Counter) -> list[dict]:
    return [
        {"mask": mask, "coefficient": coefficient}
        for mask, coefficient in sorted(counter.items())
        if coefficient
    ]


def clean_counter(counter: Counter) -> Counter:
    """Keep signed coefficients while dropping formal zero terms."""
    return Counter({key: value for key, value in counter.items() if value})


def boundary_of_edges(edges: list[dict]) -> Counter:
    boundary = Counter()
    for edge in edges:
        coefficient = edge.get("chain_coefficient", 1)
        boundary[edge["positive"]] += coefficient
        boundary[edge["negative"]] -= coefficient
    return clean_counter(boundary)


def sign_edges(coefficients: Counter) -> list[tuple[int, int]]:
    negative = sorted(mask for mask, value in coefficients.items() if value < 0)
    positive = sorted(mask for mask, value in coefficients.items() if value > 0)
    return [
        (left, right)
        for left in negative
        for right in positive
        if (left ^ right).bit_count() == 1
    ]


def all_maximal_matchings(
    coefficients: Counter, edges: list[tuple[int, int]]
) -> list[dict]:
    negative = sorted(mask for mask, value in coefficients.items() if value < 0)
    positive = sorted(mask for mask, value in coefficients.items() if value > 0)
    answer = []
    for selector in range(1 << len(edges)):
        selected = [edge for index, edge in enumerate(edges) if selector >> index & 1]
        used = [vertex for edge in selected for vertex in edge]
        if len(used) != len(set(used)):
            continue
        used_negative = {left for left, _ in selected}
        used_positive = {right for _, right in selected}
        residual_negative = sorted(set(negative) - used_negative)
        residual_positive = sorted(set(positive) - used_positive)
        if any(
            (left, right) in edges
            for left in residual_negative
            for right in residual_positive
        ):
            continue
        answer.append(
            {
                "edges": [
                    {
                        "negative": left,
                        "positive": right,
                        "toggle_vertex": (left ^ right).bit_length() - 1,
                    }
                    for left, right in sorted(selected)
                ],
                "size": len(selected),
                "complete": not residual_negative and not residual_positive,
                "residual_negative": residual_negative,
                "residual_positive": residual_positive,
            }
        )
    answer.sort(
        key=lambda row: (
            -row["size"],
            [(edge["negative"], edge["positive"]) for edge in row["edges"]],
        )
    )
    return answer


def coordinate_matchings(coefficients: Counter, n: int, projectives: list[int]) -> list[dict]:
    masks = set(coefficients)
    rows = []
    for vertex in range(n):
        if not all(
            (other := mask ^ (1 << vertex)) in masks
            and coefficients[other] == -coefficient
            for mask, coefficient in coefficients.items()
        ):
            continue
        edges = []
        for mask, coefficient in sorted(coefficients.items()):
            if coefficient >= 0:
                continue
            other = mask ^ (1 << vertex)
            edges.append(
                {
                    "negative": mask,
                    "positive": other,
                    "toggle_vertex": vertex,
                }
            )
        assert boundary_of_edges(edges) == coefficients
        rows.append(
            {
                "coordinate": vertex,
                "is_projective_wall_coordinate": vertex in projectives,
                "edges": edges,
            }
        )
    return rows


def signed_path_certificate(
    start_negative: int,
    end_positive: int,
    coefficients: Counter,
    path: list[int],
) -> dict:
    assert path[0] == start_negative and path[-1] == end_positive
    chain = []
    for source, target in zip(path, path[1:]):
        if coefficients[source] < 0:
            negative, positive, chain_coefficient = source, target, 1
        else:
            negative, positive, chain_coefficient = target, source, -1
        chain.append(
            {
                "negative": negative,
                "positive": positive,
                "toggle_vertex": (negative ^ positive).bit_length() - 1,
                "chain_coefficient": chain_coefficient,
            }
        )
    expected = Counter({end_positive: 1, start_negative: -1})
    assert boundary_of_edges(chain) == expected
    return {
        "path": path,
        "length": len(path) - 1,
        "signed_edge_chain": chain,
        "boundary": counter_rows(expected),
    }


def alternating_gradient_path(
    matching: dict,
    coefficients: Counter,
    edges: list[tuple[int, int]],
) -> dict:
    """Find an unmatched/matched-reverse alternating path between residues."""
    assert len(matching["residual_negative"]) == 1
    assert len(matching["residual_positive"]) == 1
    start_negative = matching["residual_negative"][0]
    end_positive = matching["residual_positive"][0]
    adjacency = {mask: [] for mask in coefficients}
    for negative, positive in edges:
        adjacency[negative].append(positive)
        adjacency[positive].append(negative)
    mate = {}
    matching_edges = set()
    for edge in matching["edges"]:
        negative, positive = edge["negative"], edge["positive"]
        mate[negative] = positive
        mate[positive] = negative
        matching_edges.add(frozenset((negative, positive)))

    parent = {start_negative: None}
    queue = deque([start_negative])
    while queue:
        source = queue.popleft()
        if source == end_positive:
            break
        if coefficients[source] > 0:
            candidates = [mate[source]] if source in mate else []
        else:
            candidates = [
                target
                for target in sorted(adjacency[source])
                if frozenset((source, target)) not in matching_edges
            ]
        for target in candidates:
            if target not in parent:
                parent[target] = source
                queue.append(target)
    if end_positive not in parent:
        raise AssertionError(
            ("no alternating gradient path", start_negative, end_positive)
        )
    path = []
    current = end_positive
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    edge_roles = []
    for index, (source, target) in enumerate(zip(path, path[1:])):
        matched = frozenset((source, target)) in matching_edges
        expected_matched = index % 2 == 1
        assert matched == expected_matched
        edge_roles.append("matched_reverse" if matched else "unmatched_forward")
    certificate = signed_path_certificate(
        start_negative, end_positive, coefficients, path
    )
    certificate["edge_roles"] = edge_roles
    certificate["alternating_for_stated_matching"] = True
    return certificate


def branch_data(name: str, control: dict, relay: dict, spec: dict) -> dict:
    tq = control["tq"]
    n = int(tq["n"])
    tau = int_map(tq["tau"])
    nu = int_map(control["total_tau_diagnostic"]["nu_on_projectives"])
    total_tau = {**tau, **nu}
    reverse_total_tau = {target: source for source, target in total_tau.items()}
    assert set(reverse_total_tau) == set(range(n))

    q_terms = term_map(control["Q"])
    s_terms = term_map(control["S"])
    projectives = sorted(nu)
    original_projective = spec["original_projective"]
    reverse_source_wall = nu[original_projective]

    boundary_row = next(
        row
        for row in control["boundary_defects"]
        if row["type"] == "projective" and int(row["vertex"]) == original_projective
    )
    row = [int(value) for value in boundary_row["row"]]
    assert row[original_projective] == 1
    branches = [
        {"target": vertex, "multiplicity": -coefficient}
        for vertex, coefficient in enumerate(row)
        if coefficient < 0
    ]
    assert len(branches) >= 2
    arrows = {(int(source), int(target)) for source, target in tq["arrows"]}
    assert all((branch["target"], original_projective) in arrows for branch in branches)

    if spec["source_family"] == "reserved_reverse_relay_interval":
        source_masks = relay["target_residual_masks"]
        assert source_masks
    else:
        source_masks = sorted(s_terms)
    source = {mask: s_terms[mask] for mask in source_masks}
    assert all(mask >> reverse_source_wall & 1 for mask in source)

    incidences = []
    coefficients = Counter()
    contribution_rows = {}
    outputs_by_source = {}
    for source_mask, source_row in sorted(source.items()):
        raw_mask = map_mask(source_mask, reverse_total_tau)
        assert raw_mask >> original_projective & 1
        outputs_by_source[source_mask] = []
        for branch in branches:
            output = (
                raw_mask & ~(1 << original_projective)
            ) | (1 << branch["target"])
            coefficient = int(source_row["signed_charge"]) * branch["multiplicity"]
            coefficients[output] += coefficient
            outputs_by_source[source_mask].append(output)
            incidences.append(
                {
                    "source_mask": source_mask,
                    "source_charge": int(source_row["signed_charge"]),
                    "raw_reverse_total_image": raw_mask,
                    "removed_raw_wall_coordinate": original_projective,
                    "branch_target": branch["target"],
                    "branch_multiplicity": branch["multiplicity"],
                    "output_mask": output,
                    "contribution": coefficient,
                }
            )
            detail = contribution_rows.setdefault(
                output,
                {"positive_multiplicity": 0, "negative_multiplicity": 0},
            )
            if coefficient > 0:
                detail["positive_multiplicity"] += coefficient
            else:
                detail["negative_multiplicity"] -= coefficient

    coefficients = Counter({mask: value for mask, value in coefficients.items() if value})
    assert coefficients
    assert all(abs(value) == 1 for value in coefficients.values())
    assert sum(coefficients.values()) == 0
    output_rows = []
    for mask, coefficient in sorted(coefficients.items()):
        detail = contribution_rows[mask]
        output_rows.append(
            {
                "mask": mask,
                "vertices": vertices(mask, n),
                "coefficient": coefficient,
                "raw_incidence_multiplicity": (
                    detail["positive_multiplicity"] + detail["negative_multiplicity"]
                ),
                **detail,
                "is_Q_terminal": mask in q_terms,
            }
        )
    assert not any(row["is_Q_terminal"] for row in output_rows)

    edges = sign_edges(coefficients)
    maximal_matchings = all_maximal_matchings(coefficients, edges)
    coordinate_rows = coordinate_matchings(coefficients, n, projectives)
    assert coordinate_rows
    complete = [row for row in maximal_matchings if row["complete"]]
    incomplete = [row for row in maximal_matchings if not row["complete"]]
    residual_types = sorted(
        {
            (tuple(row["residual_negative"]), tuple(row["residual_positive"]))
            for row in incomplete
        }
    )
    incomplete_certificates = [
        {
            "matching": matching,
            "alternating_gradient_path": alternating_gradient_path(
                matching, coefficients, edges
            ),
        }
        for matching in incomplete
    ]

    result = {
        "control": name,
        "actual_AR_boundary": {
            "original_projective": original_projective,
            "reverse_source_projective_wall": reverse_source_wall,
            "projective_boundary_row": row,
            "top_defect": int(boundary_row["value"]),
            "radical_branches": branches,
            "all_branches_are_actual_irreducible_arrows_into_projective": True,
        },
        "source_family": spec["source_family"],
        "source_masks": sorted(source),
        "source_charges": {
            str(mask): int(source[mask]["signed_charge"]) for mask in sorted(source)
        },
        "global_kept_deleted_factor": (-1) ** n,
        "grading_statement": (
            "The factor (-1)^n multiplies the entire source and target "
            "currents equally; it does not change matching or confluence."
        ),
        "linear_operator": (
            "B(C)=sum_y m(y,P)[(hat_tau^-1(C)-{P}) union {y}]"
        ),
        "raw_branch_incidences": incidences,
        "outputs_by_source": {
            str(mask): outputs for mask, outputs in sorted(outputs_by_source.items())
        },
        "aggregated_output_current": output_rows,
        "all_aggregated_outputs_nonterminal": True,
        "one_toggle_graph": {
            "edges": [
                {
                    "negative": negative,
                    "positive": positive,
                    "toggle_vertex": (negative ^ positive).bit_length() - 1,
                }
                for negative, positive in edges
            ],
            "maximal_matching_count": len(maximal_matchings),
            "complete_maximal_matching_count": len(complete),
            "incomplete_maximal_matching_count": len(incomplete),
            "maximal_matching_size_histogram": {
                str(size): count
                for size, count in sorted(Counter(row["size"] for row in maximal_matchings).items())
            },
            "distinct_incomplete_residuals": [
                {
                    "negative": list(negative),
                    "positive": list(positive),
                }
                for negative, positive in residual_types
            ],
            "maximal_matchings": maximal_matchings,
            "first_complete_matching": complete[0],
            "first_incomplete_matching": incomplete[0] if incomplete else None,
        },
        "global_coordinate_matchings": coordinate_rows,
        "all_global_coordinate_matchings_have_empty_residual": True,
        "incomplete_matching_certificates": incomplete_certificates,
        "first_incomplete_residual_path_certificate": (
            incomplete_certificates[0]["alternating_gradient_path"]
            if incomplete_certificates
            else None
        ),
    }

    if name == "lollipop_dual":
        assert sorted(source) == [107, 123]
        assert counter_rows(coefficients) == [
            {"mask": 120, "coefficient": 1},
            {"mask": 121, "coefficient": 1},
            {"mask": 124, "coefficient": -1},
            {"mask": 125, "coefficient": -1},
        ]
        assert len(maximal_matchings) == 1 and complete
        assert [row["coordinate"] for row in coordinate_rows] == [2]
        branch_edges = coordinate_rows[0]["edges"]
        source_positive = next(mask for mask, row in source.items() if row["signed_charge"] == 1)
        source_negative = next(mask for mask, row in source.items() if row["signed_charge"] == -1)
        handed_positive = next(
            mask for mask in relay["source_residual_masks"] if q_terms[mask]["signed_charge"] == 1
        )
        handed_negative = next(
            mask for mask in relay["source_residual_masks"] if q_terms[mask]["signed_charge"] == -1
        )
        degree_zero_positive = Counter({handed_positive: 1})
        degree_zero_positive.update(outputs_by_source[source_positive])
        degree_zero_negative = Counter({handed_negative: 1})
        degree_zero_negative.update(outputs_by_source[source_negative])
        degree_one = [
            {"negative": handed_negative, "positive": handed_positive},
            *branch_edges,
        ]
        chain_boundary = boundary_of_edges(degree_one)
        expected_boundary = Counter(degree_zero_positive)
        expected_boundary.subtract(degree_zero_negative)
        expected_boundary = clean_counter(expected_boundary)
        assert chain_boundary == expected_boundary
        q_internal_pairs = relay["internal_wall_toggle_contraction"][
            "representative_Q_pair_sample"
        ]
        reserved = set(relay["source_residual_masks"])
        branch_support = set(coefficients)
        internal_support = {
            mask
            for pair in q_internal_pairs
            for mask in (pair["negative"], pair["positive"])
        }
        assert not (reserved & branch_support)
        assert not (reserved & internal_support)
        assert not (branch_support & internal_support)
        ordinary_coefficients = Counter(
            {
                mask: int(q_terms[mask]["signed_charge"])
                for mask in internal_support
            }
        )
        complement_coefficients = Counter(coefficients)
        complement_coefficients.update(ordinary_coefficients)
        complement_coefficients = clean_counter(complement_coefficients)
        complement_edges = sign_edges(complement_coefficients)
        complement_matchings = all_maximal_matchings(
            complement_coefficients, complement_edges
        )
        assert len(complement_matchings) == 2
        assert all(row["complete"] for row in complement_matchings)
        assert not any(
            (negative in branch_support and positive in internal_support)
            or (negative in internal_support and positive in branch_support)
            for negative, positive in complement_edges
        )
        complement_coordinate_rows = coordinate_matchings(
            complement_coefficients, n, projectives
        )
        assert [row["coordinate"] for row in complement_coordinate_rows] == [2]

        anchored_coefficients = Counter(complement_coefficients)
        anchored_coefficients.update(
            {
                mask: int(q_terms[mask]["signed_charge"])
                for mask in reserved
            }
        )
        anchored_coefficients = clean_counter(anchored_coefficients)
        anchored_edges = sign_edges(anchored_coefficients)
        anchor_cross_edges = [
            {
                "negative": negative,
                "positive": positive,
                "toggle_vertex": (negative ^ positive).bit_length() - 1,
            }
            for negative, positive in anchored_edges
            if (negative in reserved) != (positive in reserved)
        ]
        assert len(anchor_cross_edges) == 3
        result["anchor_priority_chain_map"] = {
            "source_interval": {
                "negative": source_negative,
                "positive": source_positive,
            },
            "handed_inverse_target_interval": {
                "negative": handed_negative,
                "positive": handed_positive,
            },
            "degree_zero_image_positive_source": counter_rows(degree_zero_positive),
            "degree_zero_image_negative_source": counter_rows(degree_zero_negative),
            "degree_one_image": degree_one,
            "chain_map_identity_verified": True,
            "branch_matching": branch_edges,
            "ordinary_Q_complement_matching": q_internal_pairs,
            "three_supports_pairwise_disjoint": True,
            "no_branch_to_ordinary_complement_sign_edge": True,
            "anchor_to_complement_sign_edges": anchor_cross_edges,
            "anchor_priority_full_complement": {
                "current": counter_rows(complement_coefficients),
                "one_toggle_edges": [
                    {
                        "negative": negative,
                        "positive": positive,
                        "toggle_vertex": (negative ^ positive).bit_length() - 1,
                    }
                    for negative, positive in complement_edges
                ],
                "maximal_matching_count": len(complement_matchings),
                "complete_maximal_matching_count": sum(
                    row["complete"] for row in complement_matchings
                ),
                "incomplete_maximal_matching_count": sum(
                    not row["complete"] for row in complement_matchings
                ),
                "maximal_matchings": complement_matchings,
                "global_coordinate_matchings": complement_coordinate_rows,
                "unique_residual": [],
            },
            "reduced_map_after_either_contraction_order": (
                "the existing handed inverse interval isomorphism"
            ),
            "local_anchor_priority_unique_residual_and_confluence": True,
        }

    if name == "loop_two_exits":
        assert len(incidences) == 24
        assert len(coefficients) == 8
        assert sorted(row["raw_incidence_multiplicity"] for row in output_rows) == [
            1, 1, 3, 3, 3, 3, 5, 5
        ]
        assert len(maximal_matchings) == 17
        assert len(complete) == 9
        assert len(incomplete) == 8
        assert len(residual_types) == 4
        assert len(incomplete_certificates) == 8
        assert all(
            row["alternating_gradient_path"]["length"] == 3
            for row in incomplete_certificates
        )
        assert [row["coordinate"] for row in coordinate_rows] == [1, 2, 10]
        result["confluence_verdict"] = {
            "global_coordinate_rule": (
                "confluent to the empty residual for coordinates 1, 2, or 10; "
                "coordinates 1 and 2 are projective-wall toggles"
            ),
            "arbitrary_greedy_one_toggle_rule": (
                "not confluent: eight maximal size-three matchings leave four "
                "different antipodal signed residual pairs"
            ),
            "homological_qualification": (
                "each incomplete matching has a stored alternating length-three "
                "gradient path whose boundary is its antipodal residual; the "
                "obstruction is to literal residual uniqueness, not to chain "
                "homology"
            ),
        }
    return result


def markdown(payload: dict) -> str:
    lollipop = payload["controls"]["lollipop_dual"]
    loop = payload["controls"]["loop_two_exits"]
    loop_graph = loop["one_toggle_graph"]
    loop_path = loop["first_incomplete_residual_path_certificate"]
    def format_current(rows: list[dict]) -> str:
        pieces = []
        for index, row in enumerate(rows):
            coefficient = row["coefficient"]
            sign = "-" if coefficient < 0 else "+"
            term = f"[{row['mask']}]" if abs(coefficient) == 1 else f"{abs(coefficient)}[{row['mask']}]"
            if index == 0:
                pieces.append(("-" if coefficient < 0 else "") + term)
            else:
                pieces.append(f" {sign} {term}")
        return "".join(pieces)

    lollipop_current = format_current(lollipop["aggregated_output_current"])
    loop_current = format_current(loop["aggregated_output_current"])
    lines = [
        "# Linear branching-boundary Morse discriminator",
        "",
        f"Date: {payload['date']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        f"Scope: {payload['scope']}",
        "",
        "Conventions: right modules; exact QPA-derived AR controls; terminal "
        "charge `(-1)^(|C|+s(C))`; kept/deleted conversion contributes the "
        "global factor `(-1)^n` on both shores; anchor endpoints are reserved "
        "before any complementary Morse contraction.",
        "",
        "## Linear operator",
        "",
        "For an original projective `P`, the reverse source wall is `nu(P)`. "
        "The actual projective boundary identity decomposes `rad P` into the "
        "sources `y->P`, with multiplicities `m(y,P)`.  On a reverse-shore "
        "packet containing `nu(P)`, the tested operator is",
        "",
        "```text",
        "B(C)=sum_y m(y,P)[(hat_tau^-1(C)-{P}) union {y}].",
        "```",
        "",
        "This is defined from the genuine Nakayama labeling and the actual AR "
        "boundary row, not from an abstract TQ anti-isomorphism.  Repeated "
        "outputs are added with multiplicity before Morse matching.",
        "",
        "## First two-exit boundary: reversed lollipop",
        "",
        "The original projective `P=1` has `rad P=0 ⊕ 5` in the "
        "boundary row, and `nu(P)=3`.  Applying `B` to the reserved reverse "
        "interval `123(-)->107(+)` gives the nonterminal current",
        "",
        "```text",
        lollipop_current,
        "```",
        "",
        "It has the unique sign-compatible matching",
        "",
        "```text",
        "124(-)->120(+),   125(-)->121(+),",
        "```",
        "",
        "both along coordinate `2`.  These four vertices are disjoint from "
        "the reserved handed target interval `123(-)->122(+)` and from the "
        "ordinary Q-complement pairs `114/115` and `119/118`.  The script "
        "constructs the degree-zero and degree-one maps and verifies "
        "`∂F_1=F_0∂` exactly.  Contracting the branch correction "
        "and ordinary complement in either order leaves the same handed "
        "interval isomorphism.  More strongly, after reserving `122/123`, the "
        "full complement sign graph has exactly two maximal matchings and both "
        "are complete; its unique residual is empty.  Before reservation there "
        "are three anchor-to-complement sign edges (`114/122`, `123/115`, and "
        "`123/121`), so the priority is substantive.  Thus anchor-priority is "
        "locally confluent on this first exact multi-exit boundary.",
        "",
        "## Multiplicity collision stress: loop with two exits",
        "",
        "For original `P=0`, the exact boundary row is "
        "`rad P=1 ⊕ 2 ⊕ 6` and `nu(P)=3`.  The eight "
        "reverse terminal packets generate `24` raw branch incidences.  Set "
        "union makes them collide with output multiplicities "
        "`1,1,3,3,3,3,5,5`; signed aggregation reduces them to the cube "
        "current",
        "",
        "```text",
        loop_current,
        "```",
        "",
        "on optional coordinates `{1,2,10}`.  A single global toggle in any "
        "of those coordinates contracts the whole current, and coordinates "
        "`1,2` are genuine projective-wall toggles.  Hence the globally "
        "coherent coordinate rule has the unique empty residual.",
        "",
        "Arbitrary greedy one-edge contraction is not confluent.  The sign "
        f"graph has `{loop_graph['complete_maximal_matching_count']}` complete "
        f"maximal matchings and `{loop_graph['incomplete_maximal_matching_count']}` "
        "maximal size-three matchings.  The latter leave four distinct "
        "antipodal residual pairs.  The first certified dead end leaves",
        "",
        "```text",
        f"negative {loop_graph['first_incomplete_matching']['residual_negative']}, "
        f"positive {loop_graph['first_incomplete_matching']['residual_positive']}",
        "```",
        "",
        f"at Hamming distance `{loop_path['length']}`.  Its residual current "
        f"is nevertheless the boundary of the stored path `{loop_path['path']}`, "
        "whose edge roles are unmatched/matched-reverse/unmatched.  All eight "
        "incomplete matchings have such an exact alternating certificate.  Thus "
        "the obstruction is to literal residual uniqueness under local pair "
        "deletion; retaining the gradient-path differential removes it at chain "
        "level.",
        "",
        "## Exact conclusion",
        "",
        "The linear multiplicity-aware boundary operator survives the first "
        "two-exit actual control and is null on the complementary Morse "
        "summand, so it does not disturb the anchor-priority handed relay. "
        "The three-exit control proves that anchor priority alone is not a "
        "confluence theorem for arbitrary local matchings.  A universal rule "
        "must choose a globally coherent coordinate matching or retain the "
        "induced gradient-path differential.  This is not a proof of cyclic "
        "terminal reversal.",
        "",
        "## Source integrity",
        "",
        *[
            f"- `{path}`: `{digest}`"
            for path, digest in payload["source_artifacts"].items()
        ],
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    terminal = json.loads(SOURCE_TERMINAL.read_text())
    relay = json.loads(SOURCE_RELAY.read_text())
    controls = {
        name: branch_data(
            name,
            terminal["controls"][name],
            relay["controls"][name],
            spec,
        )
        for name, spec in CONTROL_SPECS.items()
    }
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "linear branching-boundary anchor-priority Morse discriminator",
        "date": now,
        "command": COMMAND,
        "scope": (
            "fixed exact QPA-derived reversed-lollipop two-exit boundary and "
            "loop_two_exits three-exit multiplicity stress; no census or "
            "universal cyclic-reversal claim"
        ),
        "source_artifacts": {
            str(SOURCE_TERMINAL.relative_to(ROOT)): source_hash(SOURCE_TERMINAL),
            str(SOURCE_RELAY.relative_to(ROOT)): source_hash(SOURCE_RELAY),
        },
        "controls": controls,
        "checks": {
            "actual_AR_boundary_rows_used": True,
            "multiplicities_aggregated_before_matching": True,
            "global_kept_deleted_factor_retained": True,
            "lollipop_anchor_priority_chain_map_and_local_confluence": True,
            "loop_global_coordinate_residual_is_choice_independent_zero": True,
            "loop_arbitrary_greedy_local_residual_is_not_unique": True,
            "loop_incomplete_residual_has_gradient_path_boundary": True,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(markdown(payload))
    print(
        json.dumps(
            {
                "date": now,
                "lollipop_maximal_matchings": controls["lollipop_dual"][
                    "one_toggle_graph"
                ]["maximal_matching_count"],
                "loop_complete_incomplete_maximal_matchings": [
                    controls["loop_two_exits"]["one_toggle_graph"][
                        "complete_maximal_matching_count"
                    ],
                    controls["loop_two_exits"]["one_toggle_graph"][
                        "incomplete_maximal_matching_count"
                    ],
                ],
                "output_json": str(OUTPUT_JSON.relative_to(ROOT)),
                "output_markdown": str(OUTPUT_MD.relative_to(ROOT)),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

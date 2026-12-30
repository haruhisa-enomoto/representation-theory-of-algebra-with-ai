"""Verify activity-cell structures and obstructions for mandatory marks.

The input meshes are the exact QPA-extracted controls already stored in
``ladder_law_full_verification_v1.json``.  For each control with at most 13
indecomposables, this script reconstructs the plus/minus admissible packets
and canonical mandatory marks, tests the intervals ``[B-sigma_B,B]``, checks
standard greedoid/antimatroid/delta-matroid axioms, and analyzes the bipartite
intersection graph of plus and minus cells.

Run from the repository root:

    uv run python experiments/op-invariance/cumulative_marked_activity_probe.py
"""

from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MESH_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUT_JSON = ROOT / "data/op-invariance/cumulative_marked_activity_probe.json"
OUT_MD = ROOT / "results/op-invariance/cumulative_marked_activity_probe.md"
COMMAND = "uv run python experiments/op-invariance/cumulative_marked_activity_probe.py"
CONVENTIONS = (
    "Finite-dimensional right modules; zero-based indecomposable indices are "
    "those of the stored exact AR meshes. A cell is the Boolean interval "
    "[B minus sigma_B, B], where B is a full-prefix admissible killed packet and "
    "sigma_B is its canonical mandatory plus/minus shell-label packet. The "
    "minus side is computed on the opposite translation quiver. Quotient "
    "closure and Hom support use the direct-sum-safe positive-part radical "
    "recurrence and Iyama ideal-deletion cut rule from the parent verifier."
)


def tq_from_mesh(mesh: dict) -> dict:
    arrows = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def a2_tq() -> dict:
    return {"n": 3, "arrows": [(0, 1), (1, 2)], "tau": {2: 0}}


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def radical_supports(tq: dict, outside: int) -> dict[int, int]:
    vertices = [vertex for vertex in range(tq["n"]) if outside >> vertex & 1]
    if not vertices:
        return {}
    index = {vertex: position for position, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)

    theta_rows = []
    tau_rows = []
    for vertex in vertices:
        row = defaultdict(int)
        for source in incoming[vertex]:
            if source in vertex_set:
                row[index[source]] += 1
        theta_rows.append(tuple(row.items()))
        translate = tq["tau"].get(vertex)
        tau_rows.append(index[translate] if translate in vertex_set and row else None)

    def theta(vector: list[int]) -> list[int]:
        result = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                result[source] += coefficient * multiplicity
        return result

    def tau(vector: list[int]) -> list[int]:
        result = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            translate = tau_rows[source]
            if coefficient and translate is not None:
                result[translate] += coefficient
        return result

    answer = {}
    for start in vertices:
        previous_two = [0] * len(vertices)
        previous_two[index[start]] = 1
        support = 1 << start
        previous_one = theta(previous_two)
        seen = set()
        while any(previous_one):
            state = (tuple(previous_two), tuple(previous_one))
            if state in seen:
                raise RuntimeError(("nonterminating factor ladder", outside, start))
            seen.add(state)
            for position, coefficient in enumerate(previous_one):
                if coefficient:
                    support |= 1 << vertices[position]
            current = [
                max(0, left - right)
                for left, right in zip(theta(previous_one), tau(previous_two))
            ]
            previous_two, previous_one = previous_one, current
        answer[start] = support
    return answer


def edge_hypergraph(tq: dict, final_packet: int) -> list[int]:
    full = (1 << tq["n"]) - 1
    outside = full ^ final_packet
    supports = radical_supports(tq, outside)
    projective_wall = sum(
        1 << vertex for vertex in range(tq["n"]) if vertex not in tq["tau"]
    )
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    edges = []
    for support in supports.values():
        if support & projective_wall:
            continue
        edge = 0
        for label in range(tq["n"]):
            shell = inverse_tau.get(label)
            if (
                final_packet >> label & 1
                and shell is not None
                and support >> shell & 1
            ):
                edge |= 1 << label
        edges.append(edge)
    return edges


def principal_data(edges: list[int]) -> tuple[bool, int | None]:
    if any(edge == 0 for edge in edges):
        return True, None
    mandatory = 0
    for edge in edges:
        if edge.bit_count() == 1:
            mandatory |= edge
    if any(not (edge & mandatory) for edge in edges):
        return False, mandatory
    return True, mandatory


def scan(tq: dict) -> dict[int, int]:
    answer = {}
    for packet in range(1 << tq["n"]):
        principal, mandatory = principal_data(edge_hypergraph(tq, packet))
        if not principal:
            raise AssertionError(("nonprincipal", packet))
        if mandatory is not None:
            answer[packet] = mandatory
    return answer


def submasks(mask: int):
    current = mask
    while True:
        yield current
        if current == 0:
            return
        current = (current - 1) & mask


def interval_partition(marks: dict[int, int], n: int) -> dict:
    owners = [-1] * (1 << n)
    memberships = [[] for _ in range(1 << n)]
    overlaps = []
    incidence_count = 0
    for top, mark in marks.items():
        lower = top ^ mark
        if mark & ~top:
            raise AssertionError(("mark not in top", top, mark))
        for selected in submasks(mark):
            member = lower | selected
            incidence_count += 1
            if owners[member] != -1:
                overlaps.append((member, owners[member], top))
            else:
                owners[member] = top
            memberships[member].append(top)
    holes = [member for member, owner in enumerate(owners) if owner == -1]
    overlap_members = [
        member for member, tops in enumerate(memberships) if len(tops) > 1
    ]
    return {
        "owners": owners,
        "memberships": memberships,
        "incidence_count": incidence_count,
        "overlap_count": len(overlaps),
        "overlap_member_count": len(overlap_members),
        "first_overlap": overlaps[:1],
        "hole_count": len(holes),
        "first_hole": holes[:1],
        "partitions_cube": not overlaps and not holes,
    }


def native_minus_one_from_marks(marks: dict[int, int], n: int) -> list[int]:
    """Compute F_P(-1) from audited prefix indicators.

    For a final packet B, h_B(P)=1 precisely when B is admissible and its
    mandatory mark is contained in P.  Thus F_P(-1) is the alternating sum
    over B containing P of h_B(P).
    """

    values = [0] * (1 << n)
    for top, mark in marks.items():
        for prefix in submasks(top):
            if mark & ~prefix:
                continue
            values[prefix] += (-1) ** ((top ^ prefix).bit_count())
    return values


def upper_zeta(values: list[int], n: int) -> list[int]:
    answer = list(values)
    for element in range(n):
        bit = 1 << element
        for mask in range(1 << n):
            if not mask & bit:
                answer[mask] += answer[mask | bit]
    return answer


def fmt(mask: int, n: int) -> list[int]:
    return [i for i in range(n) if mask >> i & 1]


def exchange_tests(feasible: set[int], n: int) -> dict:
    ordered = sorted(feasible, key=lambda x: (x.bit_count(), x))
    full = (1 << n) - 1
    accessible_failure = None
    for x in ordered:
        if x and not any((x ^ (1 << u)) in feasible for u in range(n) if x >> u & 1):
            accessible_failure = x
            break

    coaccessible_failure = None
    for x in ordered:
        if x != full and not any(
            (x | (1 << u)) in feasible for u in range(n) if not (x >> u & 1)
        ):
            coaccessible_failure = x
            break

    intersection_failure = None
    union_failure = None
    for position, x in enumerate(ordered):
        for y in ordered[position:]:
            if intersection_failure is None and (x & y) not in feasible:
                intersection_failure = (x, y, x & y)
            if union_failure is None and (x | y) not in feasible:
                union_failure = (x, y, x | y)
            if intersection_failure is not None and union_failure is not None:
                break
        if intersection_failure is not None and union_failure is not None:
            break

    augmentation_failure = None
    by_rank = defaultdict(list)
    for x in ordered:
        by_rank[x.bit_count()].append(x)
    for y in ordered:
        addable = 0
        for u in range(n):
            bit = 1 << u
            if not y & bit and y | bit in feasible:
                addable |= bit
        for rank in range(y.bit_count() + 1, n + 1):
            for x in by_rank[rank]:
                if not ((x & ~y) & addable):
                    augmentation_failure = (x, y, addable)
                    break
            if augmentation_failure is not None:
                break
        if augmentation_failure is not None:
            break

    # Standard delta-matroid symmetric exchange.  Self-partner means a single
    # toggle, and a distinct partner means a double toggle.
    partners = {}
    for x in ordered:
        rows = [0] * n
        for u in range(n):
            bu = 1 << u
            if x ^ bu in feasible:
                rows[u] |= bu
            for v in range(n):
                if v != u and x ^ bu ^ (1 << v) in feasible:
                    rows[u] |= 1 << v
        partners[x] = rows

    symmetric_exchange_failure = None
    for x in ordered:
        for y in ordered:
            diff = x ^ y
            pending = diff
            while pending:
                bit = pending & -pending
                u = bit.bit_length() - 1
                if not (partners[x][u] & diff):
                    symmetric_exchange_failure = (x, y, u)
                    break
                pending ^= bit
            if symmetric_exchange_failure is not None:
                break
        if symmetric_exchange_failure is not None:
            break

    return {
        "contains_empty": 0 in feasible,
        "contains_full": full in feasible,
        "accessible_failure": accessible_failure,
        "coaccessible_failure": coaccessible_failure,
        "intersection_failure": intersection_failure,
        "union_failure": union_failure,
        "augmentation_failure": augmentation_failure,
        "symmetric_exchange_failure": symmetric_exchange_failure,
        "is_greedoid": 0 in feasible and accessible_failure is None and augmentation_failure is None,
        "is_antimatroid": 0 in feasible and accessible_failure is None and union_failure is None,
        "is_delta_matroid": symmetric_exchange_failure is None,
    }


def hopcroft_karp(left: list[int], right: list[int], adjacency: dict[int, set[int]]) -> dict:
    nil = -1
    pair_left = {u: nil for u in left}
    pair_right = {v: nil for v in right}
    distance = {}

    def bfs() -> bool:
        queue = deque()
        for u in left:
            if pair_left[u] == nil:
                distance[u] = 0
                queue.append(u)
            else:
                distance[u] = -1
        found = False
        while queue:
            u = queue.popleft()
            for v in adjacency.get(u, ()):
                mate = pair_right[v]
                if mate == nil:
                    found = True
                elif distance[mate] < 0:
                    distance[mate] = distance[u] + 1
                    queue.append(mate)
        return found

    def dfs(u: int) -> bool:
        for v in adjacency.get(u, ()):
            mate = pair_right[v]
            if mate == nil or (distance.get(mate) == distance[u] + 1 and dfs(mate)):
                pair_left[u] = v
                pair_right[v] = u
                return True
        distance[u] = -1
        return False

    size = 0
    while bfs():
        for u in left:
            if pair_left[u] == nil and dfs(u):
                size += 1
    return {"size": size, "pair_left": pair_left, "pair_right": pair_right}


def intersection_matching(
    plus_marks: dict[int, int],
    minus_marks: dict[int, int],
    plus_partition: dict,
    minus_partition: dict,
) -> dict:
    plus_memberships = plus_partition["memberships"]
    minus_memberships = minus_partition["memberships"]
    adjacency_all = defaultdict(set)
    adjacency_rank = defaultdict(set)
    adjacency_mark = defaultdict(set)
    adjacency_bigraded = defaultdict(set)
    pointwise_grade_mismatches = []
    pointwise_rank_mismatches = []
    pointwise_mark_mismatches = []
    plus_grade_domains = defaultdict(set)
    minus_grade_domains = defaultdict(set)
    for member, (lefts, rights) in enumerate(zip(plus_memberships, minus_memberships)):
        if not lefts or not rights:
            continue
        for left in lefts:
            plus_grade_domains[(left.bit_count(), plus_marks[left].bit_count())].add(member)
        for right in rights:
            minus_grade_domains[(right.bit_count(), minus_marks[right].bit_count())].add(member)
        for left in lefts:
            left_grade = (left.bit_count(), plus_marks[left].bit_count())
            for right in rights:
                right_grade = (right.bit_count(), minus_marks[right].bit_count())
                adjacency_all[left].add(right)
                if left_grade[0] == right_grade[0]:
                    adjacency_rank[left].add(right)
                if left_grade[1] == right_grade[1]:
                    adjacency_mark[left].add(right)
                if left_grade == right_grade:
                    adjacency_bigraded[left].add(right)
                else:
                    pointwise_grade_mismatches.append((member, left, right, left_grade, right_grade))
                if left_grade[0] != right_grade[0]:
                    pointwise_rank_mismatches.append((member, left, right, left_grade, right_grade))
                if left_grade[1] != right_grade[1]:
                    pointwise_mark_mismatches.append((member, left, right, left_grade, right_grade))

    left_all = sorted(plus_marks)
    right_all = sorted(minus_marks)
    unrestricted = hopcroft_karp(left_all, right_all, adjacency_all)
    rank_matching = hopcroft_karp(left_all, right_all, adjacency_rank)
    mark_matching = hopcroft_karp(left_all, right_all, adjacency_mark)

    # A weaker but structurally natural matching may use an entire connected
    # component of the cell-intersection graph rather than a single edge.
    right_adjacency = defaultdict(set)
    for left, neighbors in adjacency_all.items():
        for right in neighbors:
            right_adjacency[right].add(left)
    seen_left = set()
    seen_right = set()
    components = []
    for start in left_all:
        if start in seen_left:
            continue
        queue = deque([("L", start)])
        left_component = set()
        right_component = set()
        edge_count = 0
        while queue:
            side, vertex = queue.popleft()
            if side == "L":
                if vertex in seen_left:
                    continue
                seen_left.add(vertex)
                left_component.add(vertex)
                edge_count += len(adjacency_all.get(vertex, ()))
                for neighbor in adjacency_all.get(vertex, ()):
                    if neighbor not in seen_right:
                        queue.append(("R", neighbor))
            else:
                if vertex in seen_right:
                    continue
                seen_right.add(vertex)
                right_component.add(vertex)
                for neighbor in right_adjacency.get(vertex, ()):
                    if neighbor not in seen_left:
                        queue.append(("L", neighbor))
        left_hist = defaultdict(int)
        right_hist = defaultdict(int)
        for top in left_component:
            left_hist[plus_marks[top].bit_count()] += 1
        for top in right_component:
            right_hist[minus_marks[top].bit_count()] += 1
        ranks = {top.bit_count() for top in left_component | right_component}
        components.append({
            "left": sorted(left_component),
            "right": sorted(right_component),
            "left_mark_histogram": dict(sorted(left_hist.items())),
            "right_mark_histogram": dict(sorted(right_hist.items())),
            "ranks": sorted(ranks),
            "edges": edge_count,
            "mark_balanced": dict(left_hist) == dict(right_hist),
        })
    unbalanced_components = [component for component in components if not component["mark_balanced"]]
    rank_mixed_components = [component for component in components if len(component["ranks"]) != 1]

    # Every ground-set member lies in cells from only one full intersection
    # component: all plus and minus cells containing it form a complete
    # bipartite subgraph.  This lets us compare incidence multiplicities
    # componentwise even when cells on one shore overlap.
    left_component_index = {}
    right_component_index = {}
    for component_index, component in enumerate(components):
        for top in component["left"]:
            left_component_index[top] = component_index
        for top in component["right"]:
            right_component_index[top] = component_index
    component_incidence_mismatches = [[] for _ in components]
    for member, (lefts, rights) in enumerate(zip(plus_memberships, minus_memberships)):
        if not lefts or not rights:
            continue
        component_indices = (
            {left_component_index[top] for top in lefts}
            | {right_component_index[top] for top in rights}
        )
        if len(component_indices) != 1:
            raise AssertionError(("member spans intersection components", member))
        component_index = next(iter(component_indices))
        if len(lefts) != len(rights):
            component_incidence_mismatches[component_index].append(
                (member, len(lefts), len(rights))
            )
    for component, mismatches in zip(components, component_incidence_mismatches):
        component["incidence_multiplicity_balanced"] = not mismatches
        component["first_incidence_multiplicity_mismatch"] = mismatches[:1]
    incidence_unbalanced_components = [
        component
        for component in components
        if not component["incidence_multiplicity_balanced"]
    ]

    grade_keys = sorted(
        {(top.bit_count(), mark.bit_count()) for top, mark in plus_marks.items()}
        | {(top.bit_count(), mark.bit_count()) for top, mark in minus_marks.items()}
    )
    grade_results = []
    total_bigraded = 0
    first_deficiency = None
    first_domain_mismatch = None
    for grade in grade_keys:
        left = sorted(top for top, mark in plus_marks.items() if (top.bit_count(), mark.bit_count()) == grade)
        right = sorted(top for top, mark in minus_marks.items() if (top.bit_count(), mark.bit_count()) == grade)
        matching = hopcroft_karp(left, right, adjacency_bigraded)
        total_bigraded += matching["size"]
        row = {
            "grade": grade,
            "left": len(left),
            "right": len(right),
            "matching": matching["size"],
        }
        grade_results.append(row)
        if first_deficiency is None and matching["size"] != len(left):
            unmatched = [u for u in left if matching["pair_left"][u] == -1]
            first_deficiency = {**row, "first_unmatched_left": unmatched[:1]}
        if first_domain_mismatch is None and plus_grade_domains[grade] != minus_grade_domains[grade]:
            first_domain_mismatch = {
                "grade": grade,
                "plus_only": list(plus_grade_domains[grade] - minus_grade_domains[grade])[:1],
                "minus_only": list(minus_grade_domains[grade] - plus_grade_domains[grade])[:1],
            }

    selected_components = []
    for component in components:
        if 7 in component["left"] or 7 in component["right"]:
            selected_components.append({
                **component,
                "left_cells": [
                    {"top": top, "mark": plus_marks[top]}
                    for top in component["left"]
                ],
                "right_cells": [
                    {"top": top, "mark": minus_marks[top]}
                    for top in component["right"]
                ],
            })

    return {
        "unrestricted_matching_size": unrestricted["size"],
        "unrestricted_perfect": unrestricted["size"] == len(left_all) == len(right_all),
        "rank_matching_size": rank_matching["size"],
        "rank_perfect": rank_matching["size"] == len(left_all) == len(right_all),
        "mark_matching_size": mark_matching["size"],
        "mark_perfect": mark_matching["size"] == len(left_all) == len(right_all),
        "component_count": len(components),
        "largest_component_shore": max((len(component["left"]) for component in components), default=0),
        "component_mark_balance": not unbalanced_components,
        "first_unbalanced_component": unbalanced_components[:1],
        "component_incidence_multiplicity_balance": not incidence_unbalanced_components,
        "first_incidence_unbalanced_component": incidence_unbalanced_components[:1],
        "component_rank_purity": not rank_mixed_components,
        "first_rank_mixed_component": rank_mixed_components[:1],
        "pointwise_grade_mismatch_count": len(pointwise_grade_mismatches),
        "first_pointwise_grade_mismatch": pointwise_grade_mismatches[:1],
        "pointwise_rank_mismatch_count": len(pointwise_rank_mismatches),
        "first_pointwise_rank_mismatch": pointwise_rank_mismatches[:1],
        "pointwise_mark_mismatch_count": len(pointwise_mark_mismatches),
        "first_pointwise_mark_mismatch": pointwise_mark_mismatches[:1],
        "bigraded_matching_size": total_bigraded,
        "bigraded_perfect": total_bigraded == len(left_all) == len(right_all),
        "first_bigraded_deficiency": first_deficiency,
        "bigraded_domains_equal": first_domain_mismatch is None,
        "first_bigraded_domain_mismatch": first_domain_mismatch,
        "grade_results": grade_results,
        "component_containing_mask_7": selected_components[:1],
    }


def analyze(name: str, tq: dict) -> dict:
    n = tq["n"]
    plus = scan(tq)
    minus = scan(reverse_tq(tq))
    if set(plus) != set(minus):
        raise AssertionError((name, "admissible loci differ"))
    plus_partition = interval_partition(plus, n)
    minus_partition = interval_partition(minus, n)
    feasible = set(plus)
    exchanges = exchange_tests(feasible, n)
    complement = {(1 << n) - 1 ^ x for x in feasible}
    complement_exchanges = exchange_tests(complement, n)
    matching = intersection_matching(plus, minus, plus_partition, minus_partition)
    plus_polynomial = defaultdict(int)
    minus_polynomial = defaultdict(int)
    for top, mark in plus.items():
        plus_polynomial[(top.bit_count(), mark.bit_count())] += 1
    for top, mark in minus.items():
        minus_polynomial[(top.bit_count(), mark.bit_count())] += 1
    plus_domain = {i for i, owner in enumerate(plus_partition["owners"]) if owner >= 0}
    minus_domain = {i for i, owner in enumerate(minus_partition["owners"]) if owner >= 0}
    plus_native_minus_one = native_minus_one_from_marks(plus, n)
    minus_native_minus_one = native_minus_one_from_marks(minus, n)
    plus_incidence_counts = [len(tops) for tops in plus_partition["memberships"]]
    minus_incidence_counts = [len(tops) for tops in minus_partition["memberships"]]
    plus_zeta_reconstruction = upper_zeta(plus_native_minus_one, n)
    minus_zeta_reconstruction = upper_zeta(minus_native_minus_one, n)
    incidence_multiplicity_mismatches = [
        {
            "member": fmt(member, n),
            "plus": len(plus_partition["memberships"][member]),
            "minus": len(minus_partition["memberships"][member]),
            "plus_tops": [
                fmt(top, n) for top in plus_partition["memberships"][member]
            ],
            "minus_tops": [
                fmt(top, n) for top in minus_partition["memberships"][member]
            ],
        }
        for member in range(1 << n)
        if len(plus_partition["memberships"][member])
        != len(minus_partition["memberships"][member])
    ]

    def incidence_histogram(partition: dict) -> dict[int, int]:
        histogram = defaultdict(int)
        for tops in partition["memberships"]:
            histogram[len(tops)] += 1
        return dict(sorted(histogram.items()))

    def value_histogram(values: list[int]) -> dict[int, int]:
        histogram = defaultdict(int)
        for value in values:
            histogram[value] += 1
        return dict(sorted(histogram.items()))

    def clean_partition(partition: dict) -> dict:
        return {
            key: value
            for key, value in partition.items()
            if key not in {"owners", "memberships"}
        }

    def overlap_detail(partition: dict, marks: dict[int, int]):
        if not partition["first_overlap"]:
            return None
        member, first, second = partition["first_overlap"][0]
        return {
            "member": fmt(member, n),
            "first_top": fmt(first, n),
            "first_mark": fmt(marks[first], n),
            "first_lower": fmt(first ^ marks[first], n),
            "second_top": fmt(second, n),
            "second_mark": fmt(marks[second], n),
            "second_lower": fmt(second ^ marks[second], n),
        }

    def mask_record(mask: int) -> dict:
        return {"mask": mask, "set": fmt(mask, n)}

    def clean_exchange(raw: dict, family: set[int]) -> dict:
        answer = {
            key: value for key, value in raw.items() if not key.endswith("failure")
        }
        for key in ("accessible_failure", "coaccessible_failure"):
            value = raw[key]
            answer[key] = None if value is None else mask_record(value)
        for key in ("intersection_failure", "union_failure"):
            value = raw[key]
            answer[key] = None if value is None else {
                "first": mask_record(value[0]),
                "second": mask_record(value[1]),
                "failed_result": mask_record(value[2]),
            }
        value = raw["augmentation_failure"]
        answer["augmentation_failure"] = None if value is None else {
            "larger": mask_record(value[0]),
            "smaller": mask_record(value[1]),
            "addable_from_smaller": mask_record(value[2]),
        }
        value = raw["symmetric_exchange_failure"]
        if value is None:
            answer["symmetric_exchange_failure"] = None
        else:
            first, second, element = value
            difference = first ^ second
            candidates = []
            for partner in range(n):
                if not difference >> partner & 1:
                    continue
                toggle = 1 << element
                if partner != element:
                    toggle |= 1 << partner
                candidate = first ^ toggle
                candidates.append({
                    "partner": partner,
                    "candidate": mask_record(candidate),
                    "feasible": candidate in family,
                })
            answer["symmetric_exchange_failure"] = {
                "first": mask_record(first),
                "second": mask_record(second),
                "element": element,
                "candidates": candidates,
            }
        return answer

    exchange_clean = clean_exchange(exchanges, feasible)
    complement_clean = clean_exchange(complement_exchanges, complement)

    return {
        "name": name,
        "n": n,
        "admissible_count": len(feasible),
        "admissible_loci_equal": set(plus) == set(minus),
        "plus_partition": clean_partition(plus_partition),
        "minus_partition": clean_partition(minus_partition),
        "interval_domains_equal": plus_domain == minus_domain,
        "plus_domain_size": len(plus_domain),
        "minus_domain_size": len(minus_domain),
        "first_plus_only_domain_member": [fmt(x, n) for x in sorted(plus_domain - minus_domain)[:1]],
        "first_minus_only_domain_member": [fmt(x, n) for x in sorted(minus_domain - plus_domain)[:1]],
        "pointwise_incidence_multiplicities_equal": not incidence_multiplicity_mismatches,
        "incidence_multiplicity_mismatch_count": len(incidence_multiplicity_mismatches),
        "first_incidence_multiplicity_mismatch": incidence_multiplicity_mismatches[:1],
        "plus_incidence_multiplicity_histogram": incidence_histogram(plus_partition),
        "minus_incidence_multiplicity_histogram": incidence_histogram(minus_partition),
        "incidence_is_upper_zeta_of_native_minus_one_plus": (
            plus_zeta_reconstruction == plus_incidence_counts
        ),
        "incidence_is_upper_zeta_of_native_minus_one_minus": (
            minus_zeta_reconstruction == minus_incidence_counts
        ),
        "native_minus_one_values_equal": (
            plus_native_minus_one == minus_native_minus_one
        ),
        "first_native_minus_one_mismatch": [
            {
                "prefix": fmt(prefix, n),
                "plus": plus_native_minus_one[prefix],
                "minus": minus_native_minus_one[prefix],
            }
            for prefix in range(1 << n)
            if plus_native_minus_one[prefix] != minus_native_minus_one[prefix]
        ][:1],
        "native_minus_one_value_histogram_plus": value_histogram(plus_native_minus_one),
        "native_minus_one_value_histogram_minus": value_histogram(minus_native_minus_one),
        "nonempty_full_mark_count_plus": sum(
            top != 0 and mark == top for top, mark in plus.items()
        ),
        "nonempty_full_mark_count_minus": sum(
            top != 0 and mark == top for top, mark in minus.items()
        ),
        "first_plus_overlap_detail": overlap_detail(plus_partition, plus),
        "first_minus_overlap_detail": overlap_detail(minus_partition, minus),
        "first_hole_plus_edges": (
            edge_hypergraph(tq, plus_partition["first_hole"][0])
            if plus_partition["first_hole"] else None
        ),
        "first_hole_minus_edges": (
            edge_hypergraph(reverse_tq(tq), minus_partition["first_hole"][0])
            if minus_partition["first_hole"] else None
        ),
        "admissible_exchange": exchange_clean,
        "complement_exchange": complement_clean,
        "intersection_matching": matching,
        "marked_polynomials_equal": dict(plus_polynomial) == dict(minus_polynomial),
        "marked_polynomial": [
            {"rank": rank, "mark_size": mark_size, "count": count}
            for (rank, mark_size), count in sorted(plus_polynomial.items())
        ],
        "small_plus_cells": [
            {"top": fmt(top, n), "mark": fmt(mark, n), "lower": fmt(top ^ mark, n)}
            for top, mark in sorted(plus.items())
        ] if n <= 3 else None,
        "small_minus_cells": [
            {"top": fmt(top, n), "mark": fmt(mark, n), "lower": fmt(top ^ mark, n)}
            for top, mark in sorted(minus.items())
        ] if n <= 3 else None,
    }


def polynomial_by_rank(rows: list[dict], n: int) -> list[str]:
    table = {
        (row["rank"], row["mark_size"]): row["count"] for row in rows
    }
    answer = []
    for rank in range(n + 1):
        terms = []
        for mark_size in range(rank + 1):
            coefficient = table.get((rank, mark_size), 0)
            if not coefficient:
                continue
            suffix = "" if mark_size == 0 else ("t" if mark_size == 1 else f"t^{mark_size}")
            terms.append(f"{coefficient}{suffix}")
        answer.append(" + ".join(terms) if terms else "0")
    return answer


def render_markdown(document: dict) -> str:
    lines = [
        "# Cumulative mandatory-mark activity probe",
        "",
        f"Date: `{document['date']}`",
        "",
        f"Command: `{document['command']}`",
        "",
        "## Conventions",
        "",
        document["conventions"],
        "",
        "## Summary",
        "",
        "| case | n | admissible | common domain | overlap members + / - | holes + / - | "
        "admissible G / D | complement G / D | rank-mixed intersections | direct mark matching | "
        "pointwise incidence | component incidence / mark | marked polynomial |",
        "|---|---:|---:|---:|---:|---:|---|---|---:|---:|---|---|---|",
    ]
    for case in document["cases"]:
        matching = case["intersection_matching"]
        plus = case["plus_partition"]
        minus = case["minus_partition"]
        lines.append(
            f"| {case['name']} | {case['n']} | {case['admissible_count']} | "
            f"{case['plus_domain_size']} ({case['interval_domains_equal']}) | "
            f"{plus['overlap_member_count']} / {minus['overlap_member_count']} | "
            f"{plus['hole_count']} / {minus['hole_count']} | "
            f"{case['admissible_exchange']['is_greedoid']} / "
            f"{case['admissible_exchange']['is_delta_matroid']} | "
            f"{case['complement_exchange']['is_greedoid']} / "
            f"{case['complement_exchange']['is_delta_matroid']} | "
            f"{matching['pointwise_rank_mismatch_count']} | "
            f"{matching['mark_matching_size']} / {case['admissible_count']} | "
            f"{case['pointwise_incidence_multiplicities_equal']} | "
            f"{matching['component_incidence_multiplicity_balance']} / "
            f"{matching['component_mark_balance']} | "
            f"{case['marked_polynomials_equal']} |"
        )

    nak = next(case for case in document["cases"] if case["name"] == "nak2c3")
    a3 = next(case for case in document["cases"] if case["name"] == "A3_fork")
    a2 = next(case for case in document["cases"] if case["name"] == "A2")
    a3_component = a3["intersection_matching"]["component_containing_mask_7"][0]
    lines.extend([
        "",
        "All fourteen controls have the same plus/minus interval union and no "
        "rank-mixed plus/minus cell intersections. The interval families are "
        "not always partitions: `nak2c3` and `loop_two_exits` have overlaps. "
        "Their pointwise interval-incidence multiplicities still agree, both "
        "globally and inside every intersection component. Every component "
        "also has the same mark-size histogram on its two shores in this exact "
        "scope.",
        "",
        "## Three distinct activity assertions",
        "",
        "The activity mechanism separates into three claims.",
        "",
        "1. On each side, the cells are disjoint and the plus/minus unions are "
        "   the same domain. This is the common-domain partition hypothesis; "
        "   it fails on `nak2c3` and `loop_two_exits`.",
        "2. Whenever a plus cell and a minus cell intersect, their top packets "
        "   have the same cardinality. This rank-purity assertion survives all "
        "   fourteen controls, including the two overlap cases.",
        "3. Disjointness in claim 1 can be replaced by pointwise incidence-"
        "   multiplicity equality. Under that equality and claim 2, mark "
        "   balance inside each intersection component follows formally by "
        "   triangular inversion. If the common "
        "   top rank is `r` and `a_s` counts cells with `|sigma|=s`, then the "
        "   number of domain members of rank `r-d` is",
        "",
        "   ```text",
        "   N_d = sum_{sets R of rank r-d} m(R)",
        "       = sum_{s>=d} a_s binomial(s,d).",
        "   ```",
        "",
        "   The binomial matrix is unitriangular, so the common component "
        "   multiplicity function determines every `a_s`. Thus the two shores "
        "   admit a componentwise rank-and-mark preserving matching, although "
        "   that matching need not "
        "   use intersection edges.",
        "",
        "## Incidence multiplicity as a native `q=-1` transform",
        "",
        "Let `F_P^+(x)` and `F_P^-(x)` be the deflation- and inflation-"
        "closure polynomials of the native factor `U_P=E_P/[P]`. Direct "
        "Boolean inversion gives, on either side,",
        "",
        "```text",
        "m_epsilon(R) = sum_{P superset R} F_P^epsilon(-1).",
        "```",
        "",
        "Thus pointwise interval-incidence equality for every `R` is "
        "equivalent, by upper Boolean Mobius inversion, to the individual "
        "native relative `q=-1` identities `F_P^+(-1)=F_P^-(-1)` for every "
        "prefix `P`. The verifier checks both the upper-zeta formula and these "
        "native equalities on all fourteen controls. This is a stronger local "
        "mechanism than equality of the two interval unions: it retains "
        "overlap multiplicity and exposes exact-category Euler cancellation "
        "inside each native factor.",
        "",
        "The full-mark slice `sigma_B=B` is empty for nonzero `B` on both "
        "sides in all fourteen controls. Hence a bare `tau^-` slide on that "
        "slice is only vacuously tested here; no universal nonexistence or "
        "transport theorem is asserted.",
        "",
        "## The inward-A3 cross-packet component",
        "",
        "The component containing the killed-projective packet `{0,1,2}` "
        "has five rank-three packets on each shore. Its plus and minus mark "
        "histograms are both `{0:1, 1:3, 2:1}`. This is the exact cross-packet "
        "compensation missing from the packetwise Nakayama-mark obstruction.",
        "",
        "| top packet | plus mark | minus mark |",
        "|---|---|---|",
    ])
    left_marks = {row["top"]: row["mark"] for row in a3_component["left_cells"]}
    right_marks = {row["top"]: row["mark"] for row in a3_component["right_cells"]}
    for top in sorted(set(left_marks) | set(right_marks)):
        lines.append(
            f"| `{fmt(top, a3['n'])}` | `{fmt(left_marks[top], a3['n'])}` | "
            f"`{fmt(right_marks[top], a3['n'])}` |"
        )
    lines.extend([
        "",
        "## Minimal interval-partition obstruction",
        "",
        "For the cyclic Nakayama algebra `1 -a-> 2 -b-> 1` with relations "
        "`aba=bab=0`, the plus and minus families both contain the two cells",
        "",
        "```text",
        "[ {0,1,2,3}, {0,1,2,3,4} ]",
        "[ {0,1,2,3}, {0,1,2,3,5} ].",
        "```",
        "",
        "They overlap at `{0,1,2,3}`. There are five excess interval "
        "incidences on each side and one uncovered Boolean-cube member, so the "
        "cells are not an activity partition. The aggregate marked polynomial "
        "still agrees on the two sides:",
        "",
        "| rank | coefficient in t |",
        "|---:|---|",
    ])
    for rank, polynomial in enumerate(polynomial_by_rank(nak["marked_polynomial"], nak["n"])):
        lines.append(f"| {rank} | `{polynomial}` |")

    plus_cut_count = sum(edge == 0 for edge in nak["first_hole_plus_edges"])
    minus_cut_count = sum(edge == 0 for edge in nak["first_hole_minus_edges"])
    lines.extend([
        "",
        "The unique hole `{0,1}` has four empty shell-support edges on each "
        f"side (`{plus_cut_count}` plus, `{minus_cut_count}` minus), i.e. four "
        "intrinsic cut obstructions outside the full wall. This makes a cut "
        "activity correction plausible, but not as an unsigned external "
        "interval: every other Boolean-cube member is already in the internal "
        "union, so any nontrivial interval grown upward from the hole overlaps "
        "existing cells. A singleton fills the hole but leaves the five "
        "double-covered members. The incidence correction is `+1` at the hole "
        "and `-1` at each of the five overlaps, of total augmentation `-4`, "
        "numerically matching the four cuts. No canonical cut-to-overlap "
        "incidence is asserted.",
    ])

    symmetric = a3["admissible_exchange"]["symmetric_exchange_failure"]
    augmentation = a3["admissible_exchange"]["augmentation_failure"]
    deficit = a2["intersection_matching"]["first_bigraded_deficiency"]
    lines.extend([
        "",
        "## Exchange and matching obstructions",
        "",
        "On the inward hereditary `A3` fork, the common admissible locus "
        "contains `{0,2,4}` but none of its one-element deletions. Hence it is "
        "not accessible and is not a greedoid or antimatroid. Greedoid "
        "augmentation already fails for the larger set `{0,2,4}` and the "
        "smaller set `empty`: the only addable elements from `empty` are "
        f"`{augmentation['addable_from_smaller']['set']}`, disjoint from the larger set.",
        "",
        "The same locus is not a delta-matroid. For `X=empty`, "
        "`Y={0,2,4}`, and `u=0`, symmetric exchange tests exactly the candidates",
        "",
        "```text",
        ", ".join(str(row["candidate"]["set"]) for row in symmetric["candidates"]),
        "```",
        "",
        "and none is admissible. The complement family also fails both the "
        "greedoid and delta-matroid axioms (full witnesses are in the JSON).",
        "",
        "A literal mark-preserving matching along intersection edges is already "
        "impossible on hereditary `A2`. In grade `(rank,mark)=(2,0)` there are "
        f"{deficit['left']} plus and {deficit['right']} minus cells but maximum matching "
        f"size {deficit['matching']}; globally the direct mark-preserving matching has "
        f"size {a2['intersection_matching']['mark_matching_size']} of {a2['admissible_count']}. "
        "The nontrivial component is instead an alternating path whose two shores "
        "have mark multisets `{0,1}` and `{0,1}`.",
        "",
        "## Checks",
        "",
    ])
    for key, value in document["checks"].items():
        lines.append(f"- `{key}`: `{value}`")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    stored = json.loads(MESH_SOURCE.read_text())
    cases = [("A2", a2_tq())]
    for tag, mesh in sorted(stored["mesh_data"].items()):
        if int(mesh["n"]) <= 13:
            cases.append((tag, tq_from_mesh(mesh)))
    analyzed = [analyze(name, tq) for name, tq in cases]
    by_name = {case["name"]: case for case in analyzed}

    primary_partition_cases = {
        "A2", "A3_fork", "D4_star", "lollipop_dual", "crossing"
    }
    a3 = by_name["A3_fork"]
    a2 = by_name["A2"]
    nak = by_name["nak2c3"]
    checks = {
        "fourteen_controls": len(analyzed) == 14,
        "pointwise_admissible_loci_equal": all(
            case["admissible_loci_equal"] for case in analyzed
        ),
        "all_interval_unions_common": all(
            case["interval_domains_equal"] for case in analyzed
        ),
        "all_pointwise_incidence_multiplicities_equal": all(
            case["pointwise_incidence_multiplicities_equal"] for case in analyzed
        ),
        "all_incidence_upper_zeta_identities": all(
            case["incidence_is_upper_zeta_of_native_minus_one_plus"]
            and case["incidence_is_upper_zeta_of_native_minus_one_minus"]
            for case in analyzed
        ),
        "all_native_minus_one_values_equal": all(
            case["native_minus_one_values_equal"] for case in analyzed
        ),
        "primary_five_are_disjoint": all(
            by_name[name][side]["overlap_member_count"] == 0
            for name in primary_partition_cases
            for side in ("plus_partition", "minus_partition")
        ),
        "all_intersections_rank_pure": all(
            case["intersection_matching"]["pointwise_rank_mismatch_count"] == 0
            and case["intersection_matching"]["component_rank_purity"]
            for case in analyzed
        ),
        "all_components_mark_balanced": all(
            case["intersection_matching"]["component_mark_balance"]
            for case in analyzed
        ),
        "all_components_incidence_multiplicity_balanced": all(
            case["intersection_matching"]["component_incidence_multiplicity_balance"]
            for case in analyzed
        ),
        "all_marked_polynomials_equal": all(
            case["marked_polynomials_equal"] for case in analyzed
        ),
        "nak2c3_overlaps": (
            nak["plus_partition"]["overlap_member_count"] > 0
            and nak["minus_partition"]["overlap_member_count"] > 0
        ),
        "a3_locus_not_greedoid_or_delta": (
            not a3["admissible_exchange"]["is_greedoid"]
            and not a3["admissible_exchange"]["is_delta_matroid"]
        ),
        "a3_complement_not_greedoid_or_delta": (
            not a3["complement_exchange"]["is_greedoid"]
            and not a3["complement_exchange"]["is_delta_matroid"]
        ),
        "a2_direct_bigraded_matching_deficient": (
            a2["intersection_matching"]["bigraded_matching_size"]
            < a2["admissible_count"]
        ),
        "a3_single_mark_component_balanced": (
            by_name["A3_fork"]["intersection_matching"]
            ["component_containing_mask_7"][0]["mark_balanced"]
        ),
        "full_mark_slice_vacuous_on_all_controls": all(
            case["nonempty_full_mark_count_plus"] == 0
            and case["nonempty_full_mark_count_minus"] == 0
            for case in analyzed
        ),
        "nak2c3_four_cut_hole": (
            nak["first_hole_plus_edges"] == [0, 0, 0, 0]
            and nak["first_hole_minus_edges"] == [0, 0, 0, 0]
            and nak["plus_partition"]["overlap_member_count"]
            - nak["plus_partition"]["hole_count"] == 4
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    expected_overlap = {
        "member": [0, 1, 2, 3],
        "first_top": [0, 1, 2, 3, 4],
        "second_top": [0, 1, 2, 3, 5],
    }
    observed_overlap = nak["first_plus_overlap_detail"]
    for key, expected in expected_overlap.items():
        if observed_overlap[key] != expected:
            raise AssertionError(("nak2c3 overlap", key, observed_overlap[key], expected))

    document = {
        "name": "cumulative_marked_activity_probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "The hand A2 mesh and every exact stored AR mesh with n<=13 in "
            "data/op-invariance/ladder_law_full_verification_v1.json: fourteen "
            "controls total. All killed packets are reconstructed on both sides."
        ),
        "source": str(MESH_SOURCE.relative_to(ROOT)),
        "nak2c3_presentation": stored["algebra_configs"]["nak2c3"],
        "cases": analyzed,
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(document, indent=2) + "\n")
    OUT_MD.write_text(render_markdown(document))
    print(json.dumps(checks, indent=2))
    print("nak2c3 overlap", nak["first_plus_overlap_detail"])
    print("A3 symmetric exchange", a3["admissible_exchange"]["symmetric_exchange_failure"])
    print(
        "A2 direct bigraded matching",
        a2["intersection_matching"]["bigraded_matching_size"],
        "/",
        a2["admissible_count"],
    )


if __name__ == "__main__":
    main()

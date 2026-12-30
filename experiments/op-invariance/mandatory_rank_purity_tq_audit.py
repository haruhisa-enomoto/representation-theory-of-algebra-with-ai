"""Audit mandatory-cell cross-rank purity on bounded translation quivers.

The exhaustive sector uses a topological labelling.  For each injective
partial translation ``tau``, translation incidence

    mult(y -> x) = mult(tau(x) -> y)

partitions ordered pairs into equality orbits.  We retain the orbits whose
arrows all point forward, assign each orbit multiplicity zero or one, and
retain connected presentations.  This exhausts connected acyclic binary
translation quivers, with labelled/topological duplication.

The second sector re-audits the stored asymmetric ladder-profile corpus.  It
is intentionally checked against the defining translation-incidence axiom
before its marked data are interpreted.

Run from the repository root:

    uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, permutations, product
import argparse
import json
from math import gcd
from pathlib import Path
import time


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/op-invariance"
OUT_JSON = DATA / "mandatory_rank_purity_tq_audit.json"
OUT_MD = ROOT / "results/op-invariance/mandatory_rank_purity_tq_audit.md"
CHARACTERISTIC_JSON = DATA / "cross_rank_characteristic_wave.json"
CHARACTERISTIC_MD = ROOT / "results/op-invariance/cross_rank_characteristic_wave.md"
COMMAND = "uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py"
CHARACTERISTIC_COMMAND = COMMAND + " --characteristic-wave"
MESH_SOURCE = DATA / "ladder_law_full_verification_v1.json"
MALFORMED_SOURCES = (
    "ladder_profile_translation_quivers.json",
    "ladder_profile_translation_quivers_ax_seed101.json",
    "ladder_profile_translation_quivers_ax_seed202.json",
    "ladder_profile_translation_quivers_ax_seed303.json",
    "ladder_profile_translation_quivers_ax_seed404.json",
    "ladder_profile_translation_quivers_ax_seed505.json",
)


def reverse_tq(tq: dict) -> dict:
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    if len(set(tau.values())) != len(tau):
        raise ValueError("translation is not injective")
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tau.items()},
    }


def validate_tq(tq: dict) -> dict:
    n = tq["n"]
    arrows = Counter(tuple(edge) for edge in tq["arrows"])
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    defects = [
        {
            "x": x,
            "tau_x": tx,
            "y": y,
            "multiplicity_y_to_x": arrows[y, x],
            "multiplicity_tau_x_to_y": arrows[tx, y],
        }
        for x, tx in sorted(tau.items())
        for y in range(n)
        if arrows[y, x] != arrows[tx, y]
    ]
    return {
        "range_ok": all(0 <= x < n and 0 <= y < n for x, y in tau.items())
        and all(0 <= x < n and 0 <= y < n for x, y in arrows),
        "tau_injective": len(set(tau.values())) == len(tau),
        "translation_incidence": not defects,
        "first_translation_defect": defects[:1],
    }


def adjacency(tq: dict) -> tuple[list[list[int]], list[list[int]]]:
    incoming = [[] for _ in range(tq["n"])]
    outgoing = [[] for _ in range(tq["n"])]
    for (source, target), multiplicity in Counter(tq["arrows"]).items():
        incoming[target].extend([source] * multiplicity)
        outgoing[source].extend([target] * multiplicity)
    return incoming, outgoing


def weakly_connected(tq: dict) -> bool:
    if tq["n"] <= 1:
        return True
    graph = [set() for _ in range(tq["n"])]
    for source, target in set(tq["arrows"]):
        graph[source].add(target)
        graph[target].add(source)
    seen = {0}
    stack = [0]
    while stack:
        for vertex in graph[stack.pop()]:
            if vertex not in seen:
                seen.add(vertex)
                stack.append(vertex)
    return len(seen) == tq["n"]


def topological_order(tq: dict) -> list[int] | None:
    incoming, outgoing = adjacency(tq)
    indegree = [len(set(row)) for row in incoming]
    queue = deque(x for x, degree in enumerate(indegree) if degree == 0)
    order = []
    while queue:
        x = queue.popleft()
        order.append(x)
        for y in set(outgoing[x]):
            indegree[y] -= 1
            if indegree[y] == 0:
                queue.append(y)
    return order if len(order) == tq["n"] else None


def ladder_good(tq: dict, deleted_mask: int) -> bool:
    n = tq["n"]
    tau = tq["tau"]
    incoming, _ = adjacency(tq)
    deleted = [x for x in range(n) if deleted_mask >> x & 1]
    if not deleted:
        return True
    deleted_set = set(deleted)
    index = {x: i for i, x in enumerate(deleted)}
    theta_rows = []
    tau_rows = []
    for x in deleted:
        row = Counter(y for y in incoming[x] if y in deleted_set)
        theta_rows.append([(index[y], value) for y, value in row.items()])
        tx = tau.get(x)
        tau_rows.append(index[tx] if tx in deleted_set and row else None)
    roots = {index[x] for x in deleted if x not in tau}

    def theta(vector: list[int]) -> list[int]:
        answer = [0] * len(deleted)
        for i, coefficient in enumerate(vector):
            for j, multiplicity in theta_rows[i]:
                answer[j] += coefficient * multiplicity
        return answer

    def translate(vector: list[int]) -> list[int]:
        answer = [0] * len(deleted)
        for i, coefficient in enumerate(vector):
            if coefficient and tau_rows[i] is not None:
                answer[tau_rows[i]] += coefficient
        return answer

    for start in range(len(deleted)):
        if start in roots:
            continue
        older = [0] * len(deleted)
        older[start] = 1
        current = theta(older)
        seen = set()
        while any(current) and not any(current[root] for root in roots):
            state = (tuple(older), tuple(current))
            if state in seen:
                return False
            seen.add(state)
            following = [
                max(0, left - right)
                for left, right in zip(theta(current), translate(older))
            ]
            older, current = current, following
        if not any(current[root] for root in roots):
            return False
    return True


def no_transitive_triangle(tq: dict) -> bool:
    arrows = set(tq["arrows"])
    return not any(
        (u, w) in arrows
        for u, v in arrows
        for a, w in arrows
        if a == v and len({u, v, w}) == 3
    )


def a0_a4(tq: dict) -> bool:
    validation = validate_tq(tq)
    arrows = Counter(tq["arrows"])
    tau = tq["tau"]
    image = set(tau.values())
    two_cycles = [
        (u, v) for u, v in arrows if u < v and arrows[v, u]
    ]
    full = (1 << tq["n"]) - 1
    return (
        validation["range_ok"]
        and validation["tau_injective"]
        and validation["translation_incidence"]
        and all(source != target for source, target in arrows)
        and all(value == 1 for value in arrows.values())
        and ladder_good(tq, full)
        and ladder_good(reverse_tq(tq), full)
        and no_transitive_triangle(tq)
        and all(tau.get(u) == u or tau.get(v) == v for u, v in two_cycles)
        and all(
            not (u not in tau and v not in tau)
            and not (u not in image and v not in image)
            for u, v in two_cycles
        )
    )


def fundamental_hammocks(tq: dict):
    order = topological_order(tq)
    if order is None:
        return None
    incoming, outgoing = adjacency(tq)
    tau = tq["tau"]
    inverse_tau = {y: x for x, y in tau.items()}
    projectives = [x for x in range(tq["n"]) if x not in tau]
    injectives = [x for x in range(tq["n"]) if x not in inverse_tau]
    forward = {}
    for projective in projectives:
        values = [0] * tq["n"]
        for x in order:
            values[x] = (
                sum(values[y] for y in incoming[x])
                - (values[tau[x]] if x in tau else 0)
                + int(x == projective)
            )
        forward[projective] = values
    return projectives, injectives, forward, outgoing


def has_positive_additive_function(tq: dict) -> bool:
    data = fundamental_hammocks(tq)
    if data is None:
        return False
    projectives, injectives, forward, outgoing = data
    if not projectives:
        return False
    rows = [[forward[p][x] for p in projectives] for x in range(tq["n"])]
    rows += [
        [
            forward[p][q] - sum(forward[p][y] for y in outgoing[q])
            for p in projectives
        ]
        for q in injectives
    ]
    from scipy.optimize import linprog

    solution = linprog(
        [0.0] * len(projectives),
        A_ub=[[-entry for entry in row] for row in rows],
        b_ub=[-1.0] * len(rows),
        bounds=[(1.0, None)] * len(projectives),
        method="highs",
    )
    if not solution.success:
        return False
    coefficients = [
        Fraction(float(value)).limit_denominator(1_000_000)
        for value in solution.x
    ]
    values = [
        sum(Fraction(entry) * coefficient for entry, coefficient in zip(row, coefficients))
        for row in rows
    ]
    if not all(coefficient > 0 for coefficient in coefficients) or not all(
        value > 0 for value in values
    ):
        raise AssertionError("floating A5 witness did not rationalize exactly")
    scale = 1
    for coefficient in coefficients:
        scale = scale * coefficient.denominator // gcd(scale, coefficient.denominator)
    return all(int(coefficient * scale) > 0 for coefficient in coefficients)


def radical_supports(tq: dict, outside: int) -> dict[int, int]:
    vertices = [x for x in range(tq["n"]) if outside >> x & 1]
    if not vertices:
        return {}
    index = {x: i for i, x in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming, _ = adjacency(tq)
    rows = []
    translations = []
    for x in vertices:
        row = Counter(y for y in incoming[x] if y in vertex_set)
        rows.append([(index[y], value) for y, value in row.items()])
        tx = tq["tau"].get(x)
        translations.append(index[tx] if tx in vertex_set and row else None)

    def theta(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for i, coefficient in enumerate(vector):
            for j, multiplicity in rows[i]:
                answer[j] += coefficient * multiplicity
        return answer

    def translate(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for i, coefficient in enumerate(vector):
            if coefficient and translations[i] is not None:
                answer[translations[i]] += coefficient
        return answer

    answer = {}
    for start in vertices:
        older = [0] * len(vertices)
        older[index[start]] = 1
        support = 1 << start
        current = theta(older)
        seen = set()
        while any(current):
            state = (tuple(older), tuple(current))
            if state in seen:
                raise RuntimeError("nonterminating radical ladder")
            seen.add(state)
            for position, coefficient in enumerate(current):
                if coefficient:
                    support |= 1 << vertices[position]
            following = [
                max(0, left - right)
                for left, right in zip(theta(current), translate(older))
            ]
            older, current = current, following
        answer[start] = support
    return answer


def edge_hypergraph(tq: dict, packet: int) -> list[int]:
    outside = ((1 << tq["n"]) - 1) ^ packet
    projective_wall = sum(1 << x for x in range(tq["n"]) if x not in tq["tau"])
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    edges = []
    for support in radical_supports(tq, outside).values():
        if support & projective_wall:
            continue
        edge = 0
        for label in range(tq["n"]):
            shell = inverse_tau.get(label)
            if packet >> label & 1 and shell is not None and support >> shell & 1:
                edge |= 1 << label
        edges.append(edge)
    return edges


def scan_marks(tq: dict) -> dict[int, int]:
    marks = {}
    for packet in range(1 << tq["n"]):
        edges = edge_hypergraph(tq, packet)
        if any(edge == 0 for edge in edges):
            continue
        mandatory = 0
        for edge in edges:
            if edge.bit_count() == 1:
                mandatory |= edge
        if any(not edge & mandatory for edge in edges):
            raise AssertionError(("nonprincipal mandatory hypergraph", packet))
        marks[packet] = mandatory
    return marks


def submasks(mask: int):
    current = mask
    while True:
        yield current
        if current == 0:
            return
        current = (current - 1) & mask


def memberships(marks: dict[int, int], n: int) -> list[list[int]]:
    answer = [[] for _ in range(1 << n)]
    for top, mark in marks.items():
        lower = top ^ mark
        for selected in submasks(mark):
            answer[lower | selected].append(top)
    return answer


def marked_tests(tq: dict) -> dict:
    plus = scan_marks(tq)
    minus = scan_marks(reverse_tq(tq))
    plus_members = memberships(plus, tq["n"])
    minus_members = memberships(minus, tq["n"])
    incidence_equal = all(
        len(left) == len(right)
        for left, right in zip(plus_members, minus_members)
    )
    witness = None
    for member, (lefts, rights) in enumerate(zip(plus_members, minus_members)):
        for left in lefts:
            for right in rights:
                if left.bit_count() != right.bit_count():
                    witness = {
                        "member": member,
                        "plus_top": left,
                        "minus_top": right,
                        "plus_mark": plus[left],
                        "minus_mark": minus[right],
                    }
                    break
            if witness:
                break
        if witness:
            break
    return {
        "principal_plus": True,
        "principal_minus": True,
        "pointwise_incidence_multiplicity_equal": incidence_equal,
        "cross_rank_pure": witness is None,
        "first_cross_rank_failure": witness,
    }


def partial_injections(n: int):
    vertices = range(n)
    for size in range(n + 1):
        for domain in combinations(vertices, size):
            for image in combinations(vertices, size):
                for ordered_image in permutations(image):
                    yield dict(zip(domain, ordered_image))


def equality_orbits(n: int, tau: dict[int, int]) -> list[list[tuple[int, int]]]:
    parent = list(range(n * n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> None:
        x, y = find(x), find(y)
        if x != y:
            parent[y] = x

    for x, tx in tau.items():
        for y in range(n):
            union(y * n + x, tx * n + y)
    components: dict[int, list[tuple[int, int]]] = {}
    for source in range(n):
        for target in range(n):
            components.setdefault(find(source * n + target), []).append((source, target))
    return list(components.values())


def forward_orbits(n: int, tau: dict[int, int]) -> list[list[tuple[int, int]]]:
    return [
        orbit
        for orbit in equality_orbits(n, tau)
        if all(source < target for source, target in orbit)
    ]


def tq_from_assignment(n: int, tau: dict, orbits: list, values: tuple[int, ...]) -> dict:
    return {
        "n": n,
        "tau": dict(tau),
        "arrows": [
            edge
            for value, orbit in zip(values, orbits)
            if value
            for edge in orbit
        ],
    }


def exhaustive_row(n: int) -> dict:
    counts = Counter()
    first_failure = None
    for tau in partial_injections(n):
        orbits = forward_orbits(n, tau)
        for values in product((0, 1), repeat=len(orbits)):
            tq = tq_from_assignment(n, tau, orbits, values)
            if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                continue
            counts["connected_presentations"] += 1
            tests = marked_tests(tq)
            counts["principal_marked_presentations"] += 1
            counts["pointwise_incidence_equal"] += tests[
                "pointwise_incidence_multiplicity_equal"
            ]
            counts["cross_rank_pure"] += tests["cross_rank_pure"]
            tier = a0_a4(tq)
            counts["A0_A4"] += tier
            if tier:
                counts["A0_A4_cross_rank_pure"] += tests["cross_rank_pure"]
                additive = has_positive_additive_function(tq)
                counts["A5_positive_additive"] += additive
                counts["A5_cross_rank_pure"] += additive and tests["cross_rank_pure"]
            if not tests["cross_rank_pure"] and first_failure is None:
                first_failure = {"tq": tq, **tests}
    return {"n": n, **dict(counts), "first_cross_rank_failure": first_failure}


def fmt(mask: int, n: int) -> list[int]:
    return [x for x in range(n) if mask >> x & 1]


def clean_witness(witness: dict | None, n: int) -> dict | None:
    if witness is None:
        return None
    return {
        "member": fmt(witness["member"], n),
        "plus_top": fmt(witness["plus_top"], n),
        "minus_top": fmt(witness["minus_top"], n),
        "plus_mark": fmt(witness["plus_mark"], n),
        "minus_mark": fmt(witness["minus_mark"], n),
    }


def malformed_corpus() -> dict:
    counts = Counter()
    source_rows = []
    first_defect = None
    smallest_failure = None
    for source_name in MALFORMED_SOURCES:
        rows = json.loads((DATA / source_name).read_text())["mismatches"]
        source_rows.append({"source": source_name, "records": len(rows)})
        for index, row in enumerate(rows):
            raw = row["tq"]
            tq = {
                "n": int(raw["n"]),
                "arrows": [tuple(edge) for edge in raw["arrows"]],
                "tau": {int(x): int(y) for x, y in raw["tau"].items()},
            }
            counts["records"] += 1
            validation = validate_tq(tq)
            valid = all(
                validation[key]
                for key in ("range_ok", "tau_injective", "translation_incidence")
            )
            counts["valid_translation_quivers"] += valid
            if not valid and first_defect is None:
                first_defect = {
                    "source": source_name,
                    "index": index,
                    **validation,
                }
            tests = marked_tests(tq)
            counts["principal_marked_records"] += 1
            counts["pointwise_incidence_equal"] += tests[
                "pointwise_incidence_multiplicity_equal"
            ]
            counts["cross_rank_pure"] += tests["cross_rank_pure"]
            if tests["first_cross_rank_failure"] is not None:
                key = (tq["n"], len(tq["arrows"]), len(tq["tau"]), source_name, index)
                if smallest_failure is None or key < smallest_failure[0]:
                    smallest_failure = (
                        key,
                        {
                            "source": source_name,
                            "index": index,
                            "n": tq["n"],
                            "arrow_occurrences": len(tq["arrows"]),
                            "tau_size": len(tq["tau"]),
                            "stored_axiom_flags": row.get("axioms", {}),
                            "tq": {
                                "n": tq["n"],
                                "arrows": [list(edge) for edge in tq["arrows"]],
                                "tau": {str(x): y for x, y in sorted(tq["tau"].items())},
                            },
                            "witness": clean_witness(
                                tests["first_cross_rank_failure"], tq["n"]
                            ),
                            "translation_validation": validation,
                        },
                    )
    return {
        **dict(counts),
        "sources": source_rows,
        "first_translation_defect": first_defect,
        "smallest_cross_rank_failure": None if smallest_failure is None else smallest_failure[1],
    }


def scan_marks_and_singleton_witnesses(
    tq: dict,
) -> tuple[dict[int, int], dict[int, dict[int, set[int]]]]:
    """Return mandatory marks and the witnesses for each singleton edge."""
    marks = {}
    singleton_witnesses = {}
    n = tq["n"]
    full = (1 << n) - 1
    projective_wall = sum(1 << x for x in range(n) if x not in tq["tau"])
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    for packet in range(1 << n):
        outside = full ^ packet
        edges = []
        witnesses = defaultdict(set)
        for witness, support in radical_supports(tq, outside).items():
            if support & projective_wall:
                continue
            edge = 0
            for label in range(n):
                shell = inverse_tau.get(label)
                if packet >> label & 1 and shell is not None and support >> shell & 1:
                    edge |= 1 << label
            edges.append(edge)
            if edge.bit_count() == 1:
                witnesses[edge.bit_length() - 1].add(witness)
        if any(edge == 0 for edge in edges):
            continue
        mandatory = 0
        for edge in edges:
            if edge.bit_count() == 1:
                mandatory |= edge
        if any(not edge & mandatory for edge in edges):
            raise AssertionError(("nonprincipal mandatory hypergraph", packet))
        marks[packet] = mandatory
        singleton_witnesses[packet] = {
            label: set(values) for label, values in witnesses.items()
        }
    return marks, singleton_witnesses


def reachability_masks(tq: dict) -> list[int]:
    _, outgoing = adjacency(tq)
    answer = []
    for start in range(tq["n"]):
        seen = 1 << start
        stack = [start]
        while stack:
            for target in outgoing[stack.pop()]:
                if not seen >> target & 1:
                    seen |= 1 << target
                    stack.append(target)
        answer.append(seen)
    return answer


def directed_path_counts(tq: dict) -> list[list[int]]:
    """Count directed paths, including the trivial path at each vertex."""
    order = topological_order(tq)
    if order is None:
        raise ValueError("directed path counts require an acyclic quiver")
    _, outgoing = adjacency(tq)
    answer = []
    for start in range(tq["n"]):
        counts = [0] * tq["n"]
        counts[start] = 1
        for source in order:
            for target in outgoing[source]:
                counts[target] += counts[source]
        answer.append(counts)
    return answer


def integer_determinant(matrix: list[list[int]]) -> int:
    """Compute an exact determinant by fraction-free elimination."""
    n = len(matrix)
    if n == 0:
        return 1
    if any(len(row) != n for row in matrix):
        raise ValueError("determinant requires a square matrix")
    work = [row[:] for row in matrix]
    sign = 1
    previous_pivot = 1
    for pivot_index in range(n - 1):
        if work[pivot_index][pivot_index] == 0:
            swap_index = next(
                (
                    row
                    for row in range(pivot_index + 1, n)
                    if work[row][pivot_index]
                ),
                None,
            )
            if swap_index is None:
                return 0
            work[pivot_index], work[swap_index] = (
                work[swap_index],
                work[pivot_index],
            )
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, n):
            for column in range(pivot_index + 1, n):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                if numerator % previous_pivot:
                    raise AssertionError("Bareiss division was not exact")
                work[row][column] = numerator // previous_pivot
            work[row][pivot_index] = 0
        previous_pivot = pivot
    return sign * work[-1][-1]


def matching_size(adjacencies: list[list[int]], right_size: int) -> int:
    matching = [-1] * right_size

    def augment(left: int, seen: set[int]) -> bool:
        for right in adjacencies[left]:
            if right in seen:
                continue
            seen.add(right)
            if matching[right] < 0 or augment(matching[right], seen):
                matching[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in range(len(adjacencies)))


def support_matrix(adjacencies: list[list[int]], right_size: int) -> list[list[int]]:
    return [
        [int(right in row) for right in range(right_size)]
        for row in adjacencies
    ]


def path_transfer_matrix(
    plus_witnesses: dict[int, set[int]],
    minus_witnesses: dict[int, set[int]],
    left: list[int],
    right: list[int],
    path_counts: list[list[int]],
) -> list[list[int]]:
    """Count paths in the naive layered boundary-characteristic network."""
    answer = []
    for d in left:
        plus = plus_witnesses.get(d, set())
        row = []
        for e in right:
            minus = minus_witnesses.get(e, set())
            row.append(
                int(e in plus)
                + int(d in minus)
                + sum(
                    path_counts[minus_witness][plus_witness]
                    for minus_witness in minus
                    for plus_witness in plus
                )
            )
        answer.append(row)
    return answer


def support_components(
    adjacencies: list[list[int]], right_size: int
) -> list[dict]:
    """Return the bipartite connected components of a support graph."""
    left_neighbors = [set(row) for row in adjacencies]
    right_neighbors = [set() for _ in range(right_size)]
    for left, row in enumerate(adjacencies):
        for right in row:
            right_neighbors[right].add(left)
    seen_left = set()
    seen_right = set()
    components = []
    starts = [
        *(('left', left) for left in range(len(adjacencies))),
        *(('right', right) for right in range(right_size)),
    ]
    for side, vertex in starts:
        if (side == "left" and vertex in seen_left) or (
            side == "right" and vertex in seen_right
        ):
            continue
        left_vertices = set()
        right_vertices = set()
        stack = [(side, vertex)]
        while stack:
            current_side, current = stack.pop()
            if current_side == "left":
                if current in left_vertices:
                    continue
                left_vertices.add(current)
                seen_left.add(current)
                stack.extend(("right", right) for right in left_neighbors[current])
            else:
                if current in right_vertices:
                    continue
                right_vertices.add(current)
                seen_right.add(current)
                stack.extend(("left", left) for left in right_neighbors[current])
        edge_count = sum(
            len(left_neighbors[left] & right_vertices)
            for left in left_vertices
        )
        components.append({
            "left_indices": sorted(left_vertices),
            "right_indices": sorted(right_vertices),
            "balanced": len(left_vertices) == len(right_vertices),
            "complete_bipartite": edge_count
            == len(left_vertices) * len(right_vertices),
        })
    return components


def first_induced_2k2(adjacencies: list[list[int]]) -> dict | None:
    """Find two incomparable left neighborhoods, equivalently an induced 2K2."""
    neighborhoods = [set(row) for row in adjacencies]
    for first, second in combinations(range(len(adjacencies)), 2):
        first_only = neighborhoods[first] - neighborhoods[second]
        second_only = neighborhoods[second] - neighborhoods[first]
        if first_only and second_only:
            return {
                "left_indices": [first, second],
                "right_indices": [min(first_only), min(second_only)],
            }
    return None


def hall_margin_profile(adjacencies: list[list[int]]) -> dict:
    """Enumerate Hall margins for all nonempty subsets of the left shore."""
    histogram = Counter()
    proper_histogram = Counter()
    tight_count = 0
    proper_tight_count = 0
    first_proper_tight = None
    tight_subsets = []
    full_mask = (1 << len(adjacencies)) - 1
    neighborhoods = [set(row) for row in adjacencies]
    for mask in range(1, full_mask + 1):
        left_indices = [
            index for index in range(len(adjacencies)) if mask >> index & 1
        ]
        right_indices = sorted(
            set().union(*(neighborhoods[index] for index in left_indices))
        )
        margin = len(right_indices) - len(left_indices)
        histogram[margin] += 1
        if mask != full_mask:
            proper_histogram[margin] += 1
        if margin == 0:
            tight_count += 1
            tight_subsets.append((mask, left_indices, right_indices))
            if mask != full_mask:
                proper_tight_count += 1
                if first_proper_tight is None:
                    first_proper_tight = {
                        "left_indices": left_indices,
                        "right_indices": right_indices,
                    }
    minimal_proper_tight = [
        (mask, left_indices, right_indices)
        for mask, left_indices, right_indices in tight_subsets
        if mask != full_mask
        and not any(
            other_mask != mask
            and other_mask != full_mask
            and other_mask & mask == other_mask
            for other_mask, _, _ in tight_subsets
        )
    ]
    first_minimal_proper_tight_noncomplete = None
    for _, left_indices, right_indices in minimal_proper_tight:
        if any(
            not set(right_indices) <= neighborhoods[left]
            for left in left_indices
        ):
            first_minimal_proper_tight_noncomplete = {
                "left_indices": left_indices,
                "right_indices": right_indices,
            }
            break
    return {
        "margin_histogram": dict(sorted(histogram.items())),
        "proper_margin_histogram": dict(sorted(proper_histogram.items())),
        "minimum_margin": min(histogram, default=None),
        "minimum_proper_margin": min(proper_histogram, default=None),
        "tight_subset_count": tight_count,
        "proper_tight_subset_count": proper_tight_count,
        "first_proper_tight_subset": first_proper_tight,
        "first_minimal_proper_tight_noncomplete": (
            first_minimal_proper_tight_noncomplete
        ),
    }


def characteristic_relation(
    plus_witnesses: dict[int, set[int]],
    minus_witnesses: dict[int, set[int]],
    left: list[int],
    right: list[int],
    reachability: list[int],
    allowed_witness_mask: int | None = None,
) -> list[list[int]]:
    adjacency = []
    for d in left:
        row = []
        plus = plus_witnesses.get(d, set())
        if allowed_witness_mask is not None:
            plus = {x for x in plus if allowed_witness_mask >> x & 1}
        for index, e in enumerate(right):
            minus = minus_witnesses.get(e, set())
            if allowed_witness_mask is not None:
                minus = {x for x in minus if allowed_witness_mask >> x & 1}
            if e in plus or d in minus or any(
                reachability[minus_witness] >> plus_witness & 1
                for minus_witness in minus
                for plus_witness in plus
            ):
                row.append(index)
        adjacency.append(row)
    return adjacency


def characteristic_analysis(tq: dict) -> dict:
    plus, plus_witnesses = scan_marks_and_singleton_witnesses(tq)
    reversed_tq = reverse_tq(tq)
    minus, minus_witnesses = scan_marks_and_singleton_witnesses(reversed_tq)
    plus_members = memberships(plus, tq["n"])
    minus_members = memberships(minus, tq["n"])
    incidence_equal = all(
        len(left) == len(right)
        for left, right in zip(plus_members, minus_members)
    )
    reachability = reachability_masks(tq)
    path_counts = directed_path_counts(tq)
    pair_count = 0
    rank_failures = 0
    matching_failures = 0
    first_failure = None
    support_singular_matched = 0
    path_transfer_singular_matched = 0
    first_support_singular = None
    first_path_transfer_singular = None
    unbalanced_components = 0
    noncomplete_components = 0
    induced_2k2_pairs = 0
    first_unbalanced_component = None
    first_noncomplete_component = None
    first_induced_2k2_pair = None
    hall_margin_histogram = Counter()
    proper_hall_margin_histogram = Counter()
    hall_deficient_pairs = 0
    proper_tight_subsets = 0
    first_proper_tight_subset = None
    minimal_proper_tight_noncomplete_pairs = 0
    first_minimal_proper_tight_noncomplete = None
    for plus_top, plus_mark in plus.items():
        for minus_top, minus_mark in minus.items():
            left_mask = plus_top & ~minus_top
            right_mask = minus_top & ~plus_top
            if left_mask & ~plus_mark or right_mask & ~minus_mark:
                continue
            pair_count += 1
            left = fmt(left_mask, tq["n"])
            right = fmt(right_mask, tq["n"])
            adjacency = characteristic_relation(
                plus_witnesses[plus_top],
                minus_witnesses[minus_top],
                left,
                right,
                reachability,
            )
            support = support_matrix(adjacency, len(right))
            transfer = path_transfer_matrix(
                plus_witnesses[plus_top],
                minus_witnesses[minus_top],
                left,
                right,
                path_counts,
            )
            if support != [
                [int(value > 0) for value in row] for row in transfer
            ]:
                raise AssertionError("path-transfer support mismatch")
            size = matching_size(adjacency, len(right))
            rank_ok = len(left) == len(right)
            matching_ok = rank_ok and size == len(left)
            rank_failures += not rank_ok
            matching_failures += not matching_ok
            matrix_record = {
                "plus_top": fmt(plus_top, tq["n"]),
                "minus_top": fmt(minus_top, tq["n"]),
                "left_labels": left,
                "right_labels": right,
                "support_matrix": support,
                "path_transfer_matrix": transfer,
            }
            components = support_components(adjacency, len(right))
            for component in components:
                if not component["balanced"]:
                    unbalanced_components += 1
                    if first_unbalanced_component is None:
                        first_unbalanced_component = {
                            **matrix_record,
                            "component": {
                                **component,
                                "left_labels": [
                                    left[index]
                                    for index in component["left_indices"]
                                ],
                                "right_labels": [
                                    right[index]
                                    for index in component["right_indices"]
                                ],
                            },
                        }
                if not component["complete_bipartite"]:
                    noncomplete_components += 1
                    if first_noncomplete_component is None:
                        first_noncomplete_component = {
                            **matrix_record,
                            "component": {
                                **component,
                                "left_labels": [
                                    left[index]
                                    for index in component["left_indices"]
                                ],
                                "right_labels": [
                                    right[index]
                                    for index in component["right_indices"]
                                ],
                            },
                        }
            hall_profile = hall_margin_profile(adjacency)
            hall_margin_histogram.update(hall_profile["margin_histogram"])
            proper_hall_margin_histogram.update(
                hall_profile["proper_margin_histogram"]
            )
            hall_deficient_pairs += (
                hall_profile["minimum_margin"] is not None
                and hall_profile["minimum_margin"] < 0
            )
            proper_tight_subsets += hall_profile["proper_tight_subset_count"]
            if (
                hall_profile["first_proper_tight_subset"] is not None
                and first_proper_tight_subset is None
            ):
                tight = hall_profile["first_proper_tight_subset"]
                first_proper_tight_subset = {
                    **matrix_record,
                    "left_subset": [left[index] for index in tight["left_indices"]],
                    "right_neighborhood": [
                        right[index] for index in tight["right_indices"]
                    ],
                }
            if hall_profile["first_minimal_proper_tight_noncomplete"] is not None:
                minimal_proper_tight_noncomplete_pairs += 1
                if first_minimal_proper_tight_noncomplete is None:
                    tight = hall_profile[
                        "first_minimal_proper_tight_noncomplete"
                    ]
                    first_minimal_proper_tight_noncomplete = {
                        **matrix_record,
                        "left_subset": [
                            left[index] for index in tight["left_indices"]
                        ],
                        "right_neighborhood": [
                            right[index] for index in tight["right_indices"]
                        ],
                    }
            induced_2k2 = first_induced_2k2(adjacency)
            if induced_2k2 is not None:
                induced_2k2_pairs += 1
                if first_induced_2k2_pair is None:
                    first_induced_2k2_pair = {
                        **matrix_record,
                        "induced_2k2": {
                            **induced_2k2,
                            "left_labels": [
                                left[index]
                                for index in induced_2k2["left_indices"]
                            ],
                            "right_labels": [
                                right[index]
                                for index in induced_2k2["right_indices"]
                            ],
                        },
                    }
            if matching_ok and left:
                support_determinant = integer_determinant(support)
                transfer_determinant = integer_determinant(transfer)
                if support_determinant == 0:
                    support_singular_matched += 1
                    if first_support_singular is None:
                        first_support_singular = {
                            **matrix_record,
                            "support_determinant": support_determinant,
                            "path_transfer_determinant": transfer_determinant,
                        }
                if transfer_determinant == 0:
                    path_transfer_singular_matched += 1
                    if first_path_transfer_singular is None:
                        first_path_transfer_singular = {
                            **matrix_record,
                            "support_determinant": support_determinant,
                            "path_transfer_determinant": transfer_determinant,
                            "plus_singleton_witnesses": {
                                str(label): sorted(
                                    plus_witnesses[plus_top].get(label, set())
                                )
                                for label in left
                            },
                            "minus_singleton_witnesses": {
                                str(label): sorted(
                                    minus_witnesses[minus_top].get(label, set())
                                )
                                for label in right
                            },
                        }
            if not matching_ok and first_failure is None:
                first_failure = {
                    "plus_top": fmt(plus_top, tq["n"]),
                    "minus_top": fmt(minus_top, tq["n"]),
                    "left_labels": left,
                    "right_labels": right,
                    "plus_singleton_witnesses": {
                        str(label): sorted(plus_witnesses[plus_top].get(label, set()))
                        for label in left
                    },
                    "minus_singleton_witnesses": {
                        str(label): sorted(minus_witnesses[minus_top].get(label, set()))
                        for label in right
                    },
                    "adjacency": adjacency,
                    "matching_size": size,
                }
    return {
        "plus_admissible_packets": len(plus),
        "minus_admissible_packets": len(minus),
        "pointwise_incidence_multiplicity_equal": incidence_equal,
        "cross_pairs": pair_count,
        "rank_failure_count": rank_failures,
        "characteristic_matching_failure_count": matching_failures,
        "first_characteristic_failure": first_failure,
        "support_singular_matched_pair_count": support_singular_matched,
        "path_transfer_singular_matched_pair_count": path_transfer_singular_matched,
        "first_support_singular_matched_pair": first_support_singular,
        "first_path_transfer_singular_matched_pair": first_path_transfer_singular,
        "unbalanced_component_count": unbalanced_components,
        "noncomplete_component_count": noncomplete_components,
        "induced_2k2_pair_count": induced_2k2_pairs,
        "first_unbalanced_component": first_unbalanced_component,
        "first_noncomplete_component": first_noncomplete_component,
        "first_induced_2k2_pair": first_induced_2k2_pair,
        "hall_margin_histogram": dict(sorted(hall_margin_histogram.items())),
        "proper_hall_margin_histogram": dict(
            sorted(proper_hall_margin_histogram.items())
        ),
        "hall_deficient_pair_count": hall_deficient_pairs,
        "proper_tight_subset_count": proper_tight_subsets,
        "first_proper_tight_subset": first_proper_tight_subset,
        "minimal_proper_tight_noncomplete_pair_count": (
            minimal_proper_tight_noncomplete_pairs
        ),
        "first_minimal_proper_tight_noncomplete": (
            first_minimal_proper_tight_noncomplete
        ),
    }


def tq_from_mesh(mesh: dict) -> dict:
    arrows = []
    for target, sources in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in sources)
    for target, sources in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in sources)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def characteristic_exhaustive_row(n: int) -> dict:
    counts = Counter()
    first_failure = None
    first_support_singular = None
    first_path_transfer_singular = None
    first_noncomplete_component = None
    first_induced_2k2_pair = None
    first_proper_tight_subset = None
    for tau in partial_injections(n):
        orbits = forward_orbits(n, tau)
        for values in product((0, 1), repeat=len(orbits)):
            tq = tq_from_assignment(n, tau, orbits, values)
            if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                continue
            counts["connected_presentations"] += 1
            analysis = characteristic_analysis(tq)
            counts["pointwise_incidence_equal"] += analysis[
                "pointwise_incidence_multiplicity_equal"
            ]
            counts["cross_rank_pure"] += analysis["rank_failure_count"] == 0
            counts["characteristic_matching"] += (
                analysis["characteristic_matching_failure_count"] == 0
            )
            counts["support_nonsingular"] += (
                analysis["support_singular_matched_pair_count"] == 0
            )
            counts["path_transfer_nonsingular"] += (
                analysis["path_transfer_singular_matched_pair_count"] == 0
            )
            counts["all_components_balanced"] += (
                analysis["unbalanced_component_count"] == 0
            )
            counts["all_components_complete_bipartite"] += (
                analysis["noncomplete_component_count"] == 0
            )
            counts["all_support_graphs_chain"] += (
                analysis["induced_2k2_pair_count"] == 0
            )
            counts["all_hall_margins_nonnegative"] += (
                analysis["hall_deficient_pair_count"] == 0
            )
            counts["has_proper_tight_subset"] += (
                analysis["proper_tight_subset_count"] > 0
            )
            if analysis["first_characteristic_failure"] is not None and first_failure is None:
                first_failure = {
                    "tq": tq,
                    **analysis["first_characteristic_failure"],
                }
            if (
                analysis["first_support_singular_matched_pair"] is not None
                and first_support_singular is None
            ):
                first_support_singular = {
                    "tq": tq,
                    **analysis["first_support_singular_matched_pair"],
                }
            if (
                analysis["first_path_transfer_singular_matched_pair"] is not None
                and first_path_transfer_singular is None
            ):
                first_path_transfer_singular = {
                    "tq": tq,
                    **analysis["first_path_transfer_singular_matched_pair"],
                }
            if (
                analysis["first_noncomplete_component"] is not None
                and first_noncomplete_component is None
            ):
                first_noncomplete_component = {
                    "tq": tq,
                    **analysis["first_noncomplete_component"],
                }
            if (
                analysis["first_induced_2k2_pair"] is not None
                and first_induced_2k2_pair is None
            ):
                first_induced_2k2_pair = {
                    "tq": tq,
                    **analysis["first_induced_2k2_pair"],
                }
            if (
                analysis["first_proper_tight_subset"] is not None
                and first_proper_tight_subset is None
            ):
                first_proper_tight_subset = {
                    "tq": tq,
                    **analysis["first_proper_tight_subset"],
                }
    return {
        "n": n,
        **dict(counts),
        "first_failure": first_failure,
        "first_support_singular_matched_pair": first_support_singular,
        "first_path_transfer_singular_matched_pair": first_path_transfer_singular,
        "first_noncomplete_component": first_noncomplete_component,
        "first_induced_2k2_pair": first_induced_2k2_pair,
        "first_proper_tight_subset": first_proper_tight_subset,
    }


def a3_mechanism_tests(mesh_document: dict) -> dict:
    fork = tq_from_mesh(mesh_document["mesh_data"]["A3_fork"])
    line = tq_from_mesh(mesh_document["mesh_data"]["A3_line"])
    fork_plus, fork_plus_witnesses = scan_marks_and_singleton_witnesses(fork)
    fork_reverse = reverse_tq(fork)
    fork_minus, fork_minus_witnesses = scan_marks_and_singleton_witnesses(fork_reverse)
    line_plus, line_plus_witnesses = scan_marks_and_singleton_witnesses(line)
    line_reverse = reverse_tq(line)
    line_minus, line_minus_witnesses = scan_marks_and_singleton_witnesses(line_reverse)

    # Inward A3: R={0}, B={0,1}, C={0,3}.
    fork_B, fork_C = (1 << 0) | (1 << 1), (1 << 0) | (1 << 3)
    fork_left, fork_right = [1], [3]
    fork_F = ((1 << fork["n"]) - 1) ^ (fork_B | fork_C)
    fork_full = characteristic_relation(
        fork_plus_witnesses[fork_B],
        fork_minus_witnesses[fork_C],
        fork_left,
        fork_right,
        reachability_masks(fork),
    )
    fork_F_only = characteristic_relation(
        fork_plus_witnesses[fork_B],
        fork_minus_witnesses[fork_C],
        fork_left,
        fork_right,
        reachability_masks(fork),
        fork_F,
    )
    inverse_tau = {target: source for source, target in fork["tau"].items()}
    raw_slide_top = (1 << 0) | (1 << inverse_tau[1])

    # Equioriented A3: R={0}, D={1,2}, E={3,4}.
    line_B = (1 << 0) | (1 << 1) | (1 << 2)
    line_C = (1 << 0) | (1 << 3) | (1 << 4)
    line_left, line_right = [1, 2], [3, 4]
    same_witness_adjacency = []
    for d in line_left:
        same_witness_adjacency.append([
            index
            for index, e in enumerate(line_right)
            if line_plus_witnesses[line_B].get(d, set())
            & line_minus_witnesses[line_C].get(e, set())
        ])
    line_full = characteristic_relation(
        line_plus_witnesses[line_B],
        line_minus_witnesses[line_C],
        line_left,
        line_right,
        reachability_masks(line),
    )
    line_support = support_matrix(line_full, len(line_right))
    line_transfer = path_transfer_matrix(
        line_plus_witnesses[line_B],
        line_minus_witnesses[line_C],
        line_left,
        line_right,
        directed_path_counts(line),
    )

    actual_edges = set(fork["arrows"])
    orbit_imbalances = []
    for orbit in equality_orbits(fork["n"], fork["tau"]):
        orbit_edges = [edge for edge in orbit if edge in actual_edges]
        if not orbit_edges:
            continue
        vertices = set(x for edge in orbit_edges for x in edge)
        left_count = sum(vertex in fork_left for vertex in vertices)
        right_count = sum(vertex in fork_right for vertex in vertices)
        if left_count != right_count:
            orbit_imbalances.append({
                "edges": [list(edge) for edge in orbit_edges],
                "vertices": sorted(vertices),
                "left_count": left_count,
                "right_count": right_count,
            })

    return {
        "inward_A3": {
            "base": [0],
            "plus_top": fmt(fork_B, fork["n"]),
            "minus_top": fmt(fork_C, fork["n"]),
            "plus_mark": fmt(fork_plus[fork_B], fork["n"]),
            "minus_mark": fmt(fork_minus[fork_C], fork["n"]),
            "raw_tau_slide_top": fmt(raw_slide_top, fork["n"]),
            "raw_tau_slide_minus_admissible": raw_slide_top in fork_minus,
            "F_only_adjacency": fork_F_only,
            "F_only_matching_size": matching_size(fork_F_only, 1),
            "full_characteristic_adjacency": fork_full,
            "full_characteristic_matching_size": matching_size(fork_full, 1),
            "orbitwise_imbalances": orbit_imbalances,
        },
        "equioriented_A3": {
            "base": [0],
            "plus_top": fmt(line_B, line["n"]),
            "minus_top": fmt(line_C, line["n"]),
            "plus_mark": fmt(line_plus[line_B], line["n"]),
            "minus_mark": fmt(line_minus[line_C], line["n"]),
            "plus_singleton_witnesses": {
                str(d): sorted(line_plus_witnesses[line_B].get(d, set()))
                for d in line_left
            },
            "minus_singleton_witnesses": {
                str(e): sorted(line_minus_witnesses[line_C].get(e, set()))
                for e in line_right
            },
            "same_witness_adjacency": same_witness_adjacency,
            "same_witness_matching_size": matching_size(same_witness_adjacency, 2),
            "full_characteristic_adjacency": line_full,
            "full_characteristic_matching_size": matching_size(line_full, 2),
            "support_matrix": line_support,
            "support_determinant": integer_determinant(line_support),
            "path_transfer_matrix": line_transfer,
            "path_transfer_determinant": integer_determinant(line_transfer),
        },
    }


def targeted_n7_completion_wave() -> dict:
    malformed = {
        "n": 7,
        "arrows": [(1, 2), (1, 3), (3, 4), (4, 5), (2, 6), (3, 6)],
        "tau": {5: 3, 6: 1},
    }
    repaired = {
        **malformed,
        "arrows": malformed["arrows"] + [(6, 5)],
    }
    malformed_analysis = characteristic_analysis(malformed)
    repaired_analysis = characteristic_analysis(repaired)

    # Relabel the topological order 0,1,2,3,4,6,5 as 0,...,6.  The repaired
    # core is exactly the union of three forward equality orbits.  Enumerate
    # only its connected equality-orbit completions, not the full n=7 census.
    tau = {5: 1, 6: 3}
    orbits = forward_orbits(7, tau)
    core_edges = {
        (1, 2), (2, 5),
        (1, 3), (3, 5), (5, 6),
        (3, 4), (4, 6),
    }
    core_orbits = {
        index for index, orbit in enumerate(orbits) if set(orbit) <= core_edges
    }
    if set(edge for index in core_orbits for edge in orbits[index]) != core_edges:
        raise AssertionError("n=7 repaired core did not split into full orbits")
    optional_orbits = [index for index in range(len(orbits)) if index not in core_orbits]
    counts = Counter()
    first_failure = None
    for choices in product((0, 1), repeat=len(optional_orbits)):
        selected = set(core_orbits)
        selected.update(
            index
            for index, choice in zip(optional_orbits, choices)
            if choice
        )
        tq = {
            "n": 7,
            "tau": tau,
            "arrows": [
                edge for index in sorted(selected) for edge in orbits[index]
            ],
        }
        if not weakly_connected(tq):
            continue
        counts["connected_completions"] += 1
        validation = validate_tq(tq)
        exact = all(
            validation[key]
            for key in ("range_ok", "tau_injective", "translation_incidence")
        )
        counts["exact_translation_incidence"] += exact
        analysis = characteristic_analysis(tq)
        counts["pointwise_incidence_equal"] += analysis[
            "pointwise_incidence_multiplicity_equal"
        ]
        counts["cross_rank_pure"] += analysis["rank_failure_count"] == 0
        counts["characteristic_matching"] += (
            analysis["characteristic_matching_failure_count"] == 0
        )
        counts["support_nonsingular"] += (
            analysis["support_singular_matched_pair_count"] == 0
        )
        counts["path_transfer_nonsingular"] += (
            analysis["path_transfer_singular_matched_pair_count"] == 0
        )
        counts["all_components_balanced"] += (
            analysis["unbalanced_component_count"] == 0
        )
        counts["all_components_complete_bipartite"] += (
            analysis["noncomplete_component_count"] == 0
        )
        counts["all_support_graphs_chain"] += (
            analysis["induced_2k2_pair_count"] == 0
        )
        counts["all_hall_margins_nonnegative"] += (
            analysis["hall_deficient_pair_count"] == 0
        )
        counts["has_proper_tight_subset"] += (
            analysis["proper_tight_subset_count"] > 0
        )
        tier = a0_a4(tq)
        counts["A0_A4"] += tier
        counts["A5_positive_additive"] += tier and has_positive_additive_function(tq)
        if analysis["first_characteristic_failure"] is not None and first_failure is None:
            first_failure = {
                "selected_orbits": sorted(selected),
                "tq": tq,
                **analysis["first_characteristic_failure"],
            }
    return {
        "malformed_seed505_index16": {
            "validation": validate_tq(malformed),
            "analysis": malformed_analysis,
        },
        "minimal_orbit_repair_adds_arrow": [6, 5],
        "repaired_but_disconnected": {
            "validation": validate_tq(repaired),
            "weakly_connected": weakly_connected(repaired),
            "analysis": repaired_analysis,
            "A0_A4": a0_a4(repaired),
            "A5_positive_additive": has_positive_additive_function(repaired),
        },
        "topologically_relabelled_completion_family": {
            "tau": {str(x): y for x, y in sorted(tau.items())},
            "forward_equality_orbits": [
                [list(edge) for edge in orbit] for orbit in orbits
            ],
            "required_core_orbits": sorted(core_orbits),
            "optional_orbits": optional_orbits,
            **dict(counts),
            "first_failure": first_failure,
        },
    }


def render(document: dict) -> str:
    lines = [
        "# Mandatory-cell rank-purity translation-quiver audit",
        "",
        f"Date: `{document['date']}`",
        "",
        f"Command: `{document['command']}`",
        "",
        f"Runtime: `{document['runtime_seconds']:.1f}` seconds.",
        "",
        "## Exhaustive exact translation-incidence sector",
        "",
        "Binary acyclic equality-orbit presentations are counted with labelled/",
        "topological duplication. Every connected presentation is reconstructed on",
        "both marked sides for every final packet.",
        "",
        "| n | connected | principal | incidence equal | rank pure | A0-A4 | A5 |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in document["exhaustive"]:
        lines.append(
            f"| {row['n']} | {row['connected_presentations']} | "
            f"{row['principal_marked_presentations']} | "
            f"{row['pointwise_incidence_equal']} | {row['cross_rank_pure']} | "
            f"{row.get('A0_A4', 0)} | {row.get('A5_positive_additive', 0)} |"
        )
    lines += [
        "",
        "There is no rank-purity failure through `n=6`. In particular every",
        "A0-A4 and every A5-positive presentation in this bounded sector passes.",
        "This is computational evidence, not a theorem for translation quivers or",
        "AR quivers.",
        "",
        "## Stored asymmetric ladder corpus",
        "",
        f"The six sources contain `{document['malformed']['records']}` stored",
        "profile-asymmetric records. Exact revalidation gives",
        f"`{document['malformed']['valid_translation_quivers']}` valid translation",
        "quivers. All marked hypergraphs are principal and all pointwise incidence",
        "multiplicities agree, but none of the records is cross-rank-pure.",
        "Accordingly this corpus is malformed ladder data, not a synthetic",
        "translation-quiver tier; its stored A0-A4 booleans do not repair the",
        "missing defining incidence axiom.",
        "",
        "The smallest recorded rank failure has `n=7`: at member `{4}`, the plus",
        "owner `{3,4}` has rank two while the minus owner `{4}` has rank one. Its",
        "exact translation defect is stored in the JSON.",
        "",
        "## Checks",
        "",
    ]
    for key, value in document["checks"].items():
        lines.append(f"- `{key}`: `{value}`")
    lines.append("")
    return "\n".join(lines)


def render_characteristic_wave(document: dict) -> str:
    lines = [
        "# Cross-rank characteristic-matching wave",
        "",
        f"Date: `{document['date']}`",
        "",
        f"Command: `{document['command']}`",
        "",
        f"Runtime: `{document['runtime_seconds']:.1f}` seconds.",
        "",
        "## Candidate structural lemma",
        "",
        "For a cross pair with `B=R union D` and `C=R union E`, let `P_d`",
        "be the plus singleton witnesses of `d in D` and let `M_e` be the",
        "minus singleton witnesses of `e in E`. Join `d` to `e` when `e` is",
        "itself a plus witness, `d` is itself a minus witness, or some",
        "`m in M_e` reaches some `p in P_d` by a directed ambient AR path.",
        "Every tested characteristic graph has a perfect matching.",
        "This is a computational candidate, not a proved Hall theorem.",
        "",
        "## Exhaustive exact sector",
        "",
        "| n | exact presentations | rank pure | Hall | path transfer nonsingular | chain support | proper tight |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in document["exhaustive_through_n5"]:
        lines.append(
            f"| {row['n']} | {row['connected_presentations']} | "
            f"{row['cross_rank_pure']} | {row['characteristic_matching']} | "
            f"{row['path_transfer_nonsingular']} | "
            f"{row['all_support_graphs_chain']} | "
            f"{row['has_proper_tight_subset']} |"
        )
    lines += [
        "",
        "The same matching check passes on every listed acyclic stored exact",
        "control, including both hereditary `A3` tests.",
        "Every support component is balanced, as is forced by the verified",
        "perfect matching, but stronger matrix and graph forms fail.",
        "",
        "## Hall-margin and transfer discriminators",
        "",
        "| control | cross pairs | proper tight subsets | noncomplete components | induced 2K2 pairs | singular support | singular path transfer |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in document["acyclic_controls"]:
        lines.append(
            f"| {row['name']} | {row['cross_pairs']} | "
            f"{row['proper_tight_subset_count']} | "
            f"{row['noncomplete_component_count']} | "
            f"{row['induced_2k2_pair_count']} | "
            f"{row['support_singular_matched_pair_count']} | "
            f"{row['path_transfer_singular_matched_pair_count']} |"
        )
    lines += [
        "",
        "The exact `D4_star` control first gives a connected balanced but",
        "noncomplete component with support matrix `[[0,1],[1,1]]`; its",
        "singleton first row is a proper tight Hall set. Chain/Ferrers support",
        "already fails in the exact `n=4` sector via the identity support",
        "matrix, and in the A5-positive `A4_mixed` control via an induced",
        "`2K2` inside `[[0,1,1],[1,1,1],[1,1,0]]`.",
        "The `A5_zigzag` control even has a minimal proper tight block whose",
        "induced support is not complete, so tight sets do not reduce to",
        "complete boundary blocks.",
        "",
        "The unweighted support matrix is singular in equioriented `A3`.",
        "Weighting each edge by direct boundary contacts plus the number of",
        "directed witness-to-witness paths repairs that example, but is singular",
        "on the A5-positive `crossing` control: the recorded matrix is",
        "`[[1,2,2],[2,6,6],[2,6,6]]`. Thus neither determinant formulation",
        "proves Hall on this scope.",
        "",
        "## Mandatory mechanism failures",
        "",
        "In inward `A3`, the bare `tau^-` slide is nonadmissible, restricting",
        "the characteristic to the common outside sector gives no edge, and",
        "individual equality orbits have unequal `D/E` counts. The full ambient",
        "characteristic has the required edge. In equioriented `A3`, matching",
        "identical singleton witnesses has size one rather than two, while the",
        "full characteristic graph has a perfect matching.",
        "",
        "## Targeted n=7 discriminator",
        "",
        "The smallest malformed rank witness misses the equality-orbit arrow",
        "`6->5`. Adding that arrow restores exact translation incidence and rank",
        "purity (the repaired core is disconnected only because vertex `0` was",
        "already isolated). After topological relabelling, all connected",
        "equality-orbit completions containing this repaired three-orbit core give:",
        "",
        "| completions | exact | incidence equal | rank pure | Hall | balanced components | A0-A4 | A5 |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    target = document["targeted_n7"]["topologically_relabelled_completion_family"]
    lines.append(
        f"| {target['connected_completions']} | {target['exact_translation_incidence']} | "
        f"{target['pointwise_incidence_equal']} | {target['cross_rank_pure']} | "
        f"{target['characteristic_matching']} | "
        f"{target['all_components_balanced']} | {target['A0_A4']} | "
        f"{target['A5_positive_additive']} |"
    )
    lines += [
        "",
        "This is a mechanism-guided completion fibre, not an `n=7` census.",
        "No A5-positive completion occurs, so it supplies no new AR-realizability",
        "claim.",
        "",
        "## Checks",
        "",
    ]
    for key, value in document["checks"].items():
        lines.append(f"- `{key}`: `{value}`")
    lines.append("")
    return "\n".join(lines)


def characteristic_main() -> None:
    started = time.monotonic()
    mesh_document = json.loads(MESH_SOURCE.read_text())
    exhaustive = [characteristic_exhaustive_row(n) for n in range(2, 6)]
    control_names = (
        "A3_fork",
        "A3_line",
        "A3_rad2",
        "D4_star",
        "crossing",
        "A4_line",
        "A4_mixed",
        "A5_zigzag",
    )
    controls = [{
        "name": "A2",
        "n": 3,
        **characteristic_analysis({
            "n": 3,
            "arrows": [(0, 1), (1, 2)],
            "tau": {2: 0},
        }),
    }]
    for name in control_names:
        tq = tq_from_mesh(mesh_document["mesh_data"][name])
        if topological_order(tq) is None:
            raise AssertionError(("control was not acyclic", name))
        controls.append({"name": name, "n": tq["n"], **characteristic_analysis(tq)})
    control_by_name = {row["name"]: row for row in controls}
    mechanisms = a3_mechanism_tests(mesh_document)
    targeted = targeted_n7_completion_wave()
    target_family = targeted["topologically_relabelled_completion_family"]
    expected_counts = [2, 12, 156, 3942]
    checks = {
        "exhaustive_counts_match": [
            row["connected_presentations"] for row in exhaustive
        ] == expected_counts,
        "all_exhaustive_incidence_equal": all(
            row["pointwise_incidence_equal"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exhaustive_rank_pure": all(
            row["cross_rank_pure"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exhaustive_characteristic_matched": all(
            row["characteristic_matching"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exhaustive_hall_margins_nonnegative": all(
            row["all_hall_margins_nonnegative"]
            == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exhaustive_components_balanced": all(
            row["all_components_balanced"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exhaustive_path_transfers_nonsingular": all(
            row["path_transfer_nonsingular"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "support_determinant_already_fails_through_n5": any(
            row["support_nonsingular"] < row["connected_presentations"]
            for row in exhaustive
        ),
        "exact_n4_has_induced_2k2": exhaustive[2][
            "first_induced_2k2_pair"
        ] is not None,
        "all_acyclic_controls_rank_pure": all(
            row["rank_failure_count"] == 0 for row in controls
        ),
        "all_acyclic_controls_characteristic_matched": all(
            row["characteristic_matching_failure_count"] == 0 for row in controls
        ),
        "all_acyclic_controls_hall_margins_nonnegative": all(
            row["hall_deficient_pair_count"] == 0 for row in controls
        ),
        "all_acyclic_controls_components_balanced": all(
            row["unbalanced_component_count"] == 0 for row in controls
        ),
        "D4_has_balanced_noncomplete_tight_component": (
            control_by_name["D4_star"]["first_noncomplete_component"] is not None
            and control_by_name["D4_star"]["first_proper_tight_subset"]
            is not None
        ),
        "A4_mixed_has_induced_2k2": control_by_name["A4_mixed"][
            "first_induced_2k2_pair"
        ] is not None,
        "A5_has_noncomplete_minimal_proper_tight_block": control_by_name[
            "A5_zigzag"
        ]["first_minimal_proper_tight_noncomplete"] is not None,
        "crossing_path_transfer_is_singular_but_matched": (
            control_by_name["crossing"][
                "first_path_transfer_singular_matched_pair"
            ]
            is not None
        ),
        "inward_A3_raw_slide_fails": not mechanisms["inward_A3"][
            "raw_tau_slide_minus_admissible"
        ],
        "inward_A3_F_only_fails": mechanisms["inward_A3"][
            "F_only_matching_size"
        ] == 0,
        "inward_A3_orbitwise_balance_fails": bool(
            mechanisms["inward_A3"]["orbitwise_imbalances"]
        ),
        "inward_A3_full_characteristic_matches": mechanisms["inward_A3"][
            "full_characteristic_matching_size"
        ] == 1,
        "equioriented_A3_same_witness_fails": mechanisms["equioriented_A3"][
            "same_witness_matching_size"
        ] == 1,
        "equioriented_A3_full_characteristic_matches": mechanisms[
            "equioriented_A3"
        ]["full_characteristic_matching_size"] == 2,
        "equioriented_A3_support_matrix_is_singular": mechanisms[
            "equioriented_A3"
        ]["support_determinant"] == 0,
        "equioriented_A3_path_transfer_is_nonsingular": mechanisms[
            "equioriented_A3"
        ]["path_transfer_determinant"] != 0,
        "malformed_n7_is_not_translation_incident": not targeted[
            "malformed_seed505_index16"
        ]["validation"]["translation_incidence"],
        "malformed_n7_is_rank_mixed": targeted["malformed_seed505_index16"][
            "analysis"
        ]["rank_failure_count"] > 0,
        "single_orbit_repair_is_exact": targeted["repaired_but_disconnected"][
            "validation"
        ]["translation_incidence"],
        "single_orbit_repair_is_rank_pure": targeted["repaired_but_disconnected"][
            "analysis"
        ]["rank_failure_count"] == 0,
        "targeted_n7_completion_count": target_family["connected_completions"] == 120,
        "all_targeted_n7_exact": target_family["exact_translation_incidence"] == 120,
        "all_targeted_n7_incidence_equal": target_family[
            "pointwise_incidence_equal"
        ] == 120,
        "all_targeted_n7_rank_pure": target_family["cross_rank_pure"] == 120,
        "all_targeted_n7_characteristic_matched": target_family[
            "characteristic_matching"
        ] == 120,
        "all_targeted_n7_hall_margins_nonnegative": target_family[
            "all_hall_margins_nonnegative"
        ] == 120,
        "all_targeted_n7_components_balanced": target_family[
            "all_components_balanced"
        ] == 120,
        "targeted_n7_A0_A4_count": target_family["A0_A4"] == 13,
        "targeted_n7_has_no_A5_positive_case": target_family[
            "A5_positive_additive"
        ] == 0,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    document = {
        "name": "cross_rank_characteristic_wave",
        "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "command": CHARACTERISTIC_COMMAND,
        "scope": (
            "Characteristic-Hall matching on every connected acyclic binary "
            "exact translation-incidence presentation through n=5, nine exact "
            "acyclic controls, and the 120 connected equality-orbit completions "
            "of the repaired minimal malformed n=7 core."
        ),
        "candidate": (
            "Join a plus full-owner label d to a minus full-owner label e on "
            "direct boundary contact (e is a plus witness or d a minus witness), "
            "or if some minus singleton witness reaches some plus singleton "
            "witness along a directed ambient translation characteristic; "
            "conjecturally this graph satisfies Hall for every cross pair."
        ),
        "exhaustive_through_n5": exhaustive,
        "acyclic_controls": controls,
        "A3_mechanism_tests": mechanisms,
        "targeted_n7": targeted,
        "checks": checks,
        "runtime_seconds": time.monotonic() - started,
    }
    CHARACTERISTIC_JSON.write_text(json.dumps(document, indent=2) + "\n")
    CHARACTERISTIC_MD.write_text(render_characteristic_wave(document))
    print(json.dumps(checks, indent=2))
    print(f"runtime_seconds={document['runtime_seconds']:.1f}")


def main() -> None:
    started = time.monotonic()
    exhaustive = [exhaustive_row(n) for n in range(2, 7)]
    malformed = malformed_corpus()
    checks = {
        "exact_counts_match_existing_orbit_audit": [
            row["connected_presentations"] for row in exhaustive
        ] == [2, 12, 156, 3942, 180498],
        "all_exact_marked_hypergraphs_principal": all(
            row["principal_marked_presentations"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exact_pointwise_incidence_equal": all(
            row["pointwise_incidence_equal"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "all_exact_cross_rank_pure": all(
            row["cross_rank_pure"] == row["connected_presentations"]
            for row in exhaustive
        ),
        "A0_A4_counts_match_existing_orbit_audit": [
            row.get("A0_A4", 0) for row in exhaustive
        ] == [1, 4, 26, 296, 5193],
        "A5_counts_match_existing_orbit_audit": [
            row.get("A5_positive_additive", 0) for row in exhaustive
        ] == [0, 1, 0, 1, 6],
        "all_A0_A4_cross_rank_pure": all(
            row.get("A0_A4", 0) == row.get("A0_A4_cross_rank_pure", 0)
            for row in exhaustive
        ),
        "all_A5_cross_rank_pure": all(
            row.get("A5_positive_additive", 0) == row.get("A5_cross_rank_pure", 0)
            for row in exhaustive
        ),
        "malformed_corpus_122_records": malformed["records"] == 122,
        "malformed_corpus_has_no_valid_TQ": malformed["valid_translation_quivers"] == 0,
        "malformed_corpus_all_principal": malformed["principal_marked_records"] == 122,
        "malformed_corpus_all_incidence_equal": malformed["pointwise_incidence_equal"] == 122,
        "malformed_corpus_none_rank_pure": malformed["cross_rank_pure"] == 0,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    document = {
        "name": "mandatory_rank_purity_tq_audit",
        "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "command": COMMAND,
        "scope": (
            "All connected acyclic binary translation-incidence presentations "
            "through n=6, with labelled/topological duplication; plus read-only "
            "revalidation of 122 stored asymmetric ladder-profile records."
        ),
        "conventions": (
            "Right-module marked mesh convention; cells [B-sigma_B,B]; "
            "cross-rank purity compares ambient top cardinalities whenever a plus "
            "and minus cell share a Boolean-cube member."
        ),
        "exhaustive": exhaustive,
        "malformed": malformed,
        "checks": checks,
        "runtime_seconds": time.monotonic() - started,
    }
    OUT_JSON.write_text(json.dumps(document, indent=2) + "\n")
    OUT_MD.write_text(render(document))
    print(json.dumps(checks, indent=2))
    print(f"runtime_seconds={document['runtime_seconds']:.1f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--characteristic-wave", action="store_true")
    arguments = parser.parse_args()
    if arguments.characteristic_wave:
        characteristic_main()
    else:
        main()

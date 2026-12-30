"""Test the actual AR boundary-length obstruction to cyclic terminal residue.

This is a targeted structural discriminator, not a growing positive census.
It does three things:

1. verifies the two-sided composition-length boundary identities on the
   mandatory two-cycle Nakayama, lollipop, and loop-with-two-exits controls;
2. exhausts the four-vertex cyclic binary exact translation-incidence tier
   after the no-bypass and permitted-two-cycle filters;
3. isolates every nonzero terminal residue before the actual projective and
   injective boundary defects are imposed, and checks that those defects
   exclude all of them exactly.

Run from the repository root:

    uv run python experiments/op-invariance/terminal_actual_boundary_residue_obstruction.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MESH_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUT_JSON = ROOT / "data/op-invariance/terminal_actual_boundary_residue_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/terminal_actual_boundary_residue_obstruction.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_actual_boundary_residue_obstruction.py"
)


CONTROL_LENGTHS = {
    "nak2c3": [3, 3, 1, 1, 2, 2],
    "lollipop_dual": [1, 4, 2, 3, 1, 2, 3],
    "loop_two_exits": [4, 1, 1, 2, 2, 2, 1, 5, 3, 3, 3],
}

# QPA module order pairs P_i with I_i.  This is genuine fixed-algebra
# Nakayama data, not a bijection inferred from the bare translation quiver.
CONTROL_NU = {
    "nak2c3": {0: 0, 1: 1},
    "lollipop_dual": {0: 2, 1: 3},
    "loop_two_exits": {0: 3, 1: 4, 2: 5},
}

CHARGE_TWO_TQ = {
    "n": 4,
    "arrows": [
        (0, 1),
        (1, 0),
        (1, 2),
        (2, 1),
        (1, 3),
        (3, 1),
        (0, 2),
        (2, 0),
        (0, 3),
        (3, 2),
    ],
    "tau": {0: 3, 1: 1, 3: 2},
}
CHARGE_TWO_POSITIVE_ADDITIVE = [1, 2, 1, 2]


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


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
    components: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for source in range(n):
        for target in range(n):
            components[find(source * n + target)].append((source, target))
    return list(components.values())


def weakly_connected(tq: dict) -> bool:
    graph = [set() for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        graph[source].add(target)
        graph[target].add(source)
    seen = {0}
    stack = [0]
    while stack:
        for target in graph[stack.pop()]:
            if target not in seen:
                seen.add(target)
                stack.append(target)
    return len(seen) == tq["n"]


def has_directed_cycle(tq: dict) -> bool:
    outgoing = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        outgoing[source].append(target)
    state = [0] * tq["n"]

    def visit(source: int) -> bool:
        state[source] = 1
        for target in outgoing[source]:
            if state[target] == 1:
                return True
            if state[target] == 0 and visit(target):
                return True
        state[source] = 2
        return False

    return any(state[x] == 0 and visit(x) for x in range(tq["n"]))


def incoming(tq: dict) -> list[list[int]]:
    rows = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        rows[target].append(source)
    return rows


def nonempty_meshes(tq: dict) -> bool:
    rows = incoming(tq)
    return all(rows[x] for x in tq["tau"])


def no_transitive_triangle(tq: dict) -> bool:
    arrows = set(tq["arrows"])
    return not any(
        (u, w) in arrows
        for u, v in arrows
        for a, w in arrows
        if a == v and len({u, v, w}) == 3
    )


def two_cycle_filter(tq: dict) -> bool:
    arrows = set(tq["arrows"])
    projectives = set(range(tq["n"])) - set(tq["tau"])
    injectives = set(range(tq["n"])) - set(tq["tau"].values())
    for u, v in arrows:
        if u >= v or (v, u) not in arrows:
            continue
        if tq["tau"].get(u) != u and tq["tau"].get(v) != v:
            return False
        if {u, v} <= projectives or {u, v} <= injectives:
            return False
    return True


def sectional_bypasses(tq: dict) -> list[list[int]]:
    """Return arrows admitting a sectional bypass, using the finite pair graph."""
    arrows = set(tq["arrows"])
    outgoing = [[] for _ in range(tq["n"])]
    for source, target in arrows:
        outgoing[source].append(target)
    answer = []
    for source, target in sorted(arrows):
        stack = []
        seen = set()
        for first in outgoing[source]:
            if first == target:
                continue
            state = (source, first)
            stack.append(state)
            seen.add(state)
        found = False
        while stack and not found:
            previous, current = stack.pop()
            for following in outgoing[current]:
                if tq["tau"].get(following) == previous:
                    continue
                if following == target and current != source:
                    found = True
                    break
                state = (current, following)
                if state not in seen:
                    seen.add(state)
                    stack.append(state)
        if found:
            answer.append([source, target])
    return answer


def mesh_equalities(tq: dict) -> list[list[int]]:
    arrows = Counter(tq["arrows"])
    rows = []
    for x, tx in sorted(tq["tau"].items()):
        row = [0] * tq["n"]
        row[x] += 1
        row[tx] += 1
        for y in range(tq["n"]):
            row[y] -= arrows[y, x]
        rows.append(row)
    return rows


def boundary_defect_rows(tq: dict) -> list[dict]:
    arrows = Counter(tq["arrows"])
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    injectives = sorted(set(range(tq["n"])) - set(tq["tau"].values()))
    rows = []
    for projective in projectives:
        row = [0] * tq["n"]
        row[projective] += 1
        for source in range(tq["n"]):
            row[source] -= arrows[source, projective]
        rows.append({"type": "projective", "vertex": projective, "row": row})
    for injective in injectives:
        row = [0] * tq["n"]
        row[injective] += 1
        for target in range(tq["n"]):
            row[target] -= arrows[injective, target]
        rows.append({"type": "injective", "vertex": injective, "row": row})
    return rows


def mesh_matrix(tq: dict) -> list[list[int]]:
    """Return Phi=I-Theta+Tau, with columns indexed by mesh endpoints."""
    n = tq["n"]
    answer = [[int(row == column) for column in range(n)] for row in range(n)]
    for source, target in tq["arrows"]:
        answer[source][target] -= 1
    for target, translated in tq["tau"].items():
        answer[translated][target] += 1
    return answer


def exact_determinant(matrix: list[list[int]]) -> int:
    """Compute an integer determinant by exact rational elimination."""
    work = [[Fraction(entry) for entry in row] for row in matrix]
    determinant = Fraction(1)
    for column in range(len(work)):
        pivot = next(
            (row for row in range(column, len(work)) if work[row][column]),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            determinant = -determinant
        pivot_value = work[column][column]
        determinant *= pivot_value
        for row in range(column + 1, len(work)):
            if not work[row][column]:
                continue
            factor = work[row][column] / pivot_value
            for entry in range(column, len(work)):
                work[row][entry] -= factor * work[column][entry]
    assert determinant.denominator == 1
    return determinant.numerator


def nullspace_basis(rows: list[list[int]], n: int) -> list[list[Fraction]]:
    matrix = [[Fraction(value) for value in row] for row in rows]
    pivot_columns = []
    pivot_row = 0
    for column in range(n):
        choice = next(
            (row for row in range(pivot_row, len(matrix)) if matrix[row][column]),
            None,
        )
        if choice is None:
            continue
        matrix[pivot_row], matrix[choice] = matrix[choice], matrix[pivot_row]
        divisor = matrix[pivot_row][column]
        matrix[pivot_row] = [value / divisor for value in matrix[pivot_row]]
        for row in range(len(matrix)):
            if row == pivot_row or not matrix[row][column]:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                left - factor * right
                for left, right in zip(matrix[row], matrix[pivot_row])
            ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    free_columns = [column for column in range(n) if column not in pivot_columns]
    basis = []
    for free in free_columns:
        vector = [Fraction(0) for _ in range(n)]
        vector[free] = Fraction(1)
        for row, pivot in enumerate(pivot_columns):
            vector[pivot] = -matrix[row][free]
        basis.append(vector)
    return basis


def strict_homogeneous_feasible(
    equalities: list[list[int]], inequalities: list[list[int]], n: int
) -> bool:
    """Exact Fourier--Motzkin test for Eh=0 and Bh>0.

    A finite strict homogeneous system is feasible iff, after scaling, it has
    a solution with every row of B at least one.
    """
    basis = nullspace_basis(equalities, n)
    dimension = len(basis)
    if not dimension:
        return False
    system = []
    for row in inequalities:
        coefficients = [
            sum(Fraction(row[i]) * basis[j][i] for i in range(n))
            for j in range(dimension)
        ]
        if not any(coefficients):
            return False
        system.append((coefficients, Fraction(1)))
    for variable in reversed(range(dimension)):
        positive = []
        negative = []
        zero = []
        for coefficients, rhs in system:
            coefficient = coefficients[variable]
            reduced = coefficients[:variable] + coefficients[variable + 1 :]
            if coefficient > 0:
                positive.append((coefficient, reduced, rhs))
            elif coefficient < 0:
                negative.append((coefficient, reduced, rhs))
            else:
                zero.append((reduced, rhs))
        following = list(zero)
        for p, prow, prhs in positive:
            for m, mrow, mrhs in negative:
                combined = [
                    p * left - m * right for left, right in zip(mrow, prow)
                ]
                following.append((combined, p * mrhs - m * prhs))
        system = following
        if any(not any(coefficients) and rhs > 0 for coefficients, rhs in system):
            return False
    return all(rhs <= 0 for _, rhs in system)


def positive_additive_feasible(tq: dict, *, actual_boundary: bool) -> bool:
    inequalities = [
        [1 if x == vertex else 0 for x in range(tq["n"])]
        for vertex in range(tq["n"])
    ]
    if actual_boundary:
        inequalities.extend(row["row"] for row in boundary_defect_rows(tq))
    return strict_homogeneous_feasible(
        mesh_equalities(tq), inequalities, tq["n"]
    )


def dead_vertices(tq: dict, packet: int) -> tuple[int, ...]:
    vertices = [x for x in range(tq["n"]) if packet >> x & 1]
    if not vertices:
        return ()
    index = {x: position for position, x in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming_rows = incoming(tq)
    theta_rows = []
    tau_rows = []
    for x in vertices:
        row = Counter(index[y] for y in incoming_rows[x] if y in vertex_set)
        theta_rows.append(tuple(row.items()))
        tx = tq["tau"].get(x)
        tau_rows.append(index[tx] if row and tx in vertex_set else None)
    projective_positions = {
        index[x] for x in vertices if x not in tq["tau"]
    }

    def theta(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                answer[source] += coefficient * multiplicity
        return answer

    def translate(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            target = tau_rows[source]
            if coefficient and target is not None:
                answer[target] += coefficient
        return answer

    dead = []
    for start, x in enumerate(vertices):
        if start in projective_positions:
            continue
        older = [0] * len(vertices)
        older[start] = 1
        current = theta(older)
        reached = any(current[position] for position in projective_positions)
        seen = set()
        while not reached and any(current):
            state = (tuple(older), tuple(current))
            if state in seen:
                raise RuntimeError(("nonterminating ladder", packet, x))
            seen.add(state)
            following = [
                max(0, left - right)
                for left, right in zip(theta(current), translate(older))
            ]
            older, current = current, following
            reached = any(current[position] for position in projective_positions)
        if not reached:
            dead.append(x)
    return tuple(dead)


def induced_reachability(tq: dict, packet: int) -> dict[int, set[int]]:
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            outgoing[source].append(target)
    answer = {}
    for start in range(tq["n"]):
        if not packet >> start & 1:
            continue
        seen = {start}
        stack = [start]
        while stack:
            for target in outgoing[stack.pop()]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        answer[start] = seen
    return answer


def sink_sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int]]:
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components = []
    while unseen:
        start = min(unseen)
        component = {
            x for x in unseen if x in reachability[start] and start in reachability[x]
        }
        components.append(component)
        unseen -= component
    component_of = {
        x: position
        for position, component in enumerate(components)
        for x in component
    }
    sinks = []
    for position, component in enumerate(components):
        if not any(
            component_of[target] != position
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        ):
            sinks.append(position)
    return components, sinks


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def terminal_wall_terms(tq: dict) -> dict[int, dict]:
    full = (1 << tq["n"]) - 1
    projectives = set(range(tq["n"])) - set(tq["tau"])
    terms = {}
    for packet in range(1 << tq["n"]):
        if zone(tq, packet) != full:
            continue
        if not any(packet >> x & 1 for x in projectives):
            continue
        dead = set(dead_vertices(tq, packet))
        if not dead:
            continue
        components, sinks = sink_sccs(tq, packet)
        component_of = {
            x: position
            for position, component in enumerate(components)
            for x in component
        }
        if not all(dead & components[position] for position in sinks):
            continue
        if any(component_of[x] not in sinks for x in dead):
            continue
        signed_charge = (-1) ** (packet.bit_count() + len(sinks))
        terms[packet] = {
            "packet_mask": packet,
            "packet": [x for x in range(tq["n"]) if packet >> x & 1],
            "dead": sorted(dead),
            "sink_scc_count": len(sinks),
            "signed_charge": signed_charge,
        }
    return terms


def characteristic_order(tq: dict) -> list[int]:
    inverse = {target: source for source, target in tq["tau"].items()}
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    order = []
    for projective in projectives:
        x = projective
        while x not in order:
            order.append(x)
            if x not in inverse:
                break
            x = inverse[x]
    unused = set(range(tq["n"])) - set(order)
    while unused:
        start = min(unused)
        x = start
        while x in unused:
            order.append(x)
            unused.remove(x)
            x = inverse[x]
    return projectives + [x for x in order if x not in set(projectives)]


def greedy_matching(terms: dict[int, dict], order: list[int]) -> dict:
    residual = set(terms)
    pairs = []
    for vertex in order:
        stage = []
        for lower in sorted(packet for packet in residual if not packet >> vertex & 1):
            upper = lower | (1 << vertex)
            if upper not in residual:
                continue
            if (
                terms[lower]["sink_scc_count"]
                - terms[upper]["sink_scc_count"]
            ) % 2:
                continue
            stage.append([lower, upper, vertex])
        for lower, upper, _ in stage:
            residual.remove(lower)
            residual.remove(upper)
        pairs.extend(stage)
    return {
        "pairs": pairs,
        "critical_packets": sorted(residual),
        "critical_charge": sum(terms[packet]["signed_charge"] for packet in residual),
    }


def analysis(tq: dict) -> dict:
    terms = terminal_wall_terms(tq)
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    return {
        "wall_term_count": len(terms),
        "wall_charge": sum(term["signed_charge"] for term in terms.values()),
        "projectives": projectives,
        "terms": {str(packet): term for packet, term in sorted(terms.items())},
        "projective_matching": greedy_matching(terms, projectives),
        "full_matching": greedy_matching(terms, characteristic_order(tq)),
    }


def all_packet_ladders_terminate(tq: dict) -> bool:
    try:
        for side in (tq, reverse_tq(tq)):
            for packet in range(1 << tq["n"]):
                dead_vertices(side, packet)
    except RuntimeError:
        return False
    return True


def canonical_form(tq: dict) -> tuple:
    forms = []
    for image in permutations(range(tq["n"])):
        arrows = tuple(sorted((image[u], image[v]) for u, v in tq["arrows"]))
        tau = tuple(sorted((image[x], image[tx]) for x, tx in tq["tau"].items()))
        forms.append((tau, arrows))
    return min(forms)


def pinch_witnesses(tq: dict) -> list[dict]:
    arrows = set(tq["arrows"])
    projectives = set(range(tq["n"])) - set(tq["tau"])
    injectives = set(range(tq["n"])) - set(tq["tau"].values())
    witnesses = []
    for fixed in range(tq["n"]):
        if tq["tau"].get(fixed) != fixed:
            continue
        ps = [
            x for x in projectives if (x, fixed) in arrows and (fixed, x) in arrows
        ]
        ins = [
            x for x in injectives if (x, fixed) in arrows and (fixed, x) in arrows
        ]
        for projective in ps:
            for injective in ins:
                if projective != injective:
                    witnesses.append(
                        {
                            "tau_fixed": fixed,
                            "projective": projective,
                            "injective": injective,
                        }
                    )
    return witnesses


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(1 << mapping[x] for x in mapping if mask >> x & 1)


def normalized_tq(tq: dict) -> tuple:
    return (
        tuple(sorted(tq["arrows"])),
        tuple(sorted(tq["tau"].items())),
    )


def relabel_tq(tq: dict, mapping: dict[int, int]) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(mapping[u], mapping[v]) for u, v in tq["arrows"]],
        "tau": {mapping[x]: mapping[tx] for x, tx in tq["tau"].items()},
    }


def reversal_anti_isomorphisms(tq: dict, q: dict, s: dict) -> list[dict]:
    if tq["n"] > 8:
        raise ValueError("fixed anti-isomorphism audit is intentionally small")
    target = normalized_tq(reverse_tq(tq))
    q_terms = {int(mask): term for mask, term in q["terms"].items()}
    s_terms = {int(mask): term for mask, term in s["terms"].items()}
    result = []
    for image in permutations(range(tq["n"])):
        mapping = dict(enumerate(image))
        if normalized_tq(relabel_tq(tq, mapping)) != target:
            continue
        transport = []
        for mask, term in sorted(q_terms.items()):
            target_mask = map_mask(mask, mapping)
            target_term = s_terms.get(target_mask)
            transport.append(
                {
                    "source": mask,
                    "image": target_mask,
                    "charge_preserved": bool(
                        target_term
                        and target_term["signed_charge"] == term["signed_charge"]
                    ),
                }
            )
        result.append(
            {
                "mapping": mapping,
                "terminal_family_transport": transport,
                "all_terminal_charges_preserved": all(
                    row["charge_preserved"] for row in transport
                ),
            }
        )
    return result


def total_tau_diagnostic(name: str, tq: dict, q: dict, s: dict) -> dict:
    total = dict(tq["tau"])
    total.update(CONTROL_NU[name])
    q_terms = {int(mask): term for mask, term in q["terms"].items()}
    s_terms = {int(mask): term for mask, term in s["terms"].items()}
    rows = []
    for mask, term in sorted(q_terms.items()):
        image = map_mask(mask, total)
        target = s_terms.get(image)
        rows.append(
            {
                "source": mask,
                "image": image,
                "source_charge": term["signed_charge"],
                "image_is_terminal": target is not None,
                "target_charge": None if target is None else target["signed_charge"],
                "charge_preserved": bool(
                    target and target["signed_charge"] == term["signed_charge"]
                ),
            }
        )
    return {
        "nu_on_projectives": CONTROL_NU[name],
        "total_tau": total,
        "raw_terminal_images": rows,
        "raw_terminal_hit_count": sum(row["image_is_terminal"] for row in rows),
        "charge_preserving_hit_count": sum(row["charge_preserved"] for row in rows),
    }


def exact_row_values(rows: list[list[int]], vector: list[int]) -> list[int]:
    return [sum(left * right for left, right in zip(row, vector)) for row in rows]


def control_diagnostics(mesh_data: dict) -> dict:
    result = {}
    for name in CONTROL_LENGTHS:
        tq = tq_from_mesh(mesh_data[name])
        reverse = reverse_tq(tq)
        lengths = CONTROL_LENGTHS[name]
        mesh_values = exact_row_values(mesh_equalities(tq), lengths)
        defects = boundary_defect_rows(tq)
        defect_values = exact_row_values([row["row"] for row in defects], lengths)
        q = analysis(tq)
        s = analysis(reverse)
        assert all(value == 0 for value in mesh_values)
        assert all(value > 0 for value in defect_values)
        assert no_transitive_triangle(tq)
        assert two_cycle_filter(tq)
        assert not sectional_bypasses(tq)
        assert exact_determinant(mesh_matrix(tq)) == 1
        assert q["wall_charge"] == s["wall_charge"] == 0
        assert not q["full_matching"]["critical_packets"]
        assert not s["full_matching"]["critical_packets"]
        result[name] = {
            "tq": tq,
            "composition_lengths": lengths,
            "mesh_matrix_determinant": exact_determinant(mesh_matrix(tq)),
            "mesh_equality_values": mesh_values,
            "boundary_defects": [
                {**row, "value": value} for row, value in zip(defects, defect_values)
            ],
            "no_transitive_triangle": no_transitive_triangle(tq),
            "two_cycle_filter": two_cycle_filter(tq),
            "sectional_bypasses": sectional_bypasses(tq),
            "Q": q,
            "S": s,
            "total_tau_diagnostic": total_tau_diagnostic(name, tq, q, s),
        }
    # The two-cycle Nakayama has genuine TQ anti-isomorphisms distinct from nu.
    nak = result["nak2c3"]
    tq = nak["tq"]
    anti = reversal_anti_isomorphisms(tq, nak["Q"], nak["S"])
    assert len(anti) == 2
    assert all(row["all_terminal_charges_preserved"] for row in anti)
    nak["reversal_anti_isomorphisms"] = anti
    nak["reversal_symmetry_provenance"] = (
        "genuine exact-TQ anti-isomorphisms; neither is the canonical Nakayama "
        "extension, whose endpoint map fixes 0 and 1"
    )
    return result


def focused_charge_two_boundary_failure() -> dict:
    tq = CHARGE_TWO_TQ
    lengths = CHARGE_TWO_POSITIVE_ADDITIVE
    defects = boundary_defect_rows(tq)
    mesh_values = exact_row_values(mesh_equalities(tq), lengths)
    defect_values = exact_row_values([row["row"] for row in defects], lengths)
    q = analysis(tq)
    s = analysis(reverse_tq(tq))
    assert all(value == 0 for value in mesh_values)
    assert all(value > 0 for value in lengths)
    assert any(value <= 0 for value in defect_values)
    assert exact_determinant(mesh_matrix(tq)) == -8
    assert not positive_additive_feasible(tq, actual_boundary=True)
    assert q["wall_charge"] == s["wall_charge"] == 2
    return {
        "tq": tq,
        "positive_mesh_additive_vector": lengths,
        "mesh_matrix_determinant": exact_determinant(mesh_matrix(tq)),
        "mesh_equality_values": mesh_values,
        "boundary_defects": [
            {**row, "value": value} for row, value in zip(defects, defect_values)
        ],
        "actual_boundary_feasible": False,
        "Q_wall_charge": q["wall_charge"],
        "S_wall_charge": s["wall_charge"],
        "interpretation": (
            "The unique projective and injective boundary defects are both -4; "
            "the presentation cannot be an actual unvalued AR quiver even before "
            "using its transitive-triangle and forbidden-two-cycle failures."
        ),
    }


def four_vertex_discriminator() -> dict:
    n = 4
    counts = Counter()
    classes: dict[tuple, dict] = {}
    for tau in partial_injections(n):
        allowed_orbits = [
            orbit
            for orbit in equality_orbits(n, tau)
            if all(source != target for source, target in orbit)
        ]
        for values in product((0, 1), repeat=len(allowed_orbits)):
            tq = {
                "n": n,
                "tau": dict(tau),
                "arrows": [
                    edge
                    for value, orbit in zip(values, allowed_orbits)
                    if value
                    for edge in orbit
                ],
            }
            if len(set(tq["arrows"])) != len(tq["arrows"]):
                continue
            if not weakly_connected(tq) or not has_directed_cycle(tq):
                continue
            counts["connected_cyclic"] += 1
            if not nonempty_meshes(tq):
                continue
            counts["nonempty_meshes"] += 1
            if not no_transitive_triangle(tq):
                continue
            counts["no_transitive_triangle"] += 1
            if not two_cycle_filter(tq):
                continue
            counts["permitted_two_cycles"] += 1
            if sectional_bypasses(tq):
                continue
            counts["no_sectional_bypass"] += 1
            if not positive_additive_feasible(tq, actual_boundary=False):
                continue
            counts["positive_mesh_additive"] += 1
            if not all_packet_ladders_terminate(tq):
                continue
            counts["all_factor_ladders_terminate"] += 1
            q = analysis(tq)
            s = analysis(reverse_tq(tq))
            has_residue = bool(
                q["full_matching"]["critical_packets"]
                or s["full_matching"]["critical_packets"]
            )
            if has_residue:
                counts["preboundary_nonzero_residue"] += 1
                key = canonical_form(tq)
                if key not in classes:
                    classes[key] = {
                        "labelled_multiplicity": 0,
                        "representative": tq,
                        "Q": q,
                        "S": s,
                        "pinch_witnesses": pinch_witnesses(tq),
                        "actual_boundary_feasible": positive_additive_feasible(
                            tq, actual_boundary=True
                        ),
                    }
                classes[key]["labelled_multiplicity"] += 1
            if not positive_additive_feasible(tq, actual_boundary=True):
                continue
            counts["actual_two_sided_boundary"] += 1
            if q["wall_charge"] or s["wall_charge"]:
                counts["actual_boundary_nonzero_charge"] += 1
            if q["wall_charge"] != s["wall_charge"]:
                counts["actual_boundary_reversal_mismatch"] += 1
            if has_residue:
                counts["actual_boundary_nonzero_residue"] += 1

    class_rows = []
    for position, (key, row) in enumerate(sorted(classes.items()), start=1):
        assert not row["actual_boundary_feasible"]
        mechanism = "tau-fixed boundary pinch" if row["pinch_witnesses"] else "boundary zigzag"
        class_rows.append(
            {
                "class": position,
                "canonical_tau": [list(pair) for pair in key[0]],
                "canonical_arrows": [list(pair) for pair in key[1]],
                "mesh_matrix_determinant": exact_determinant(
                    mesh_matrix(row["representative"])
                ),
                "mechanism": mechanism,
                **row,
            }
        )
    assert len(class_rows) == 4
    assert sum(row["labelled_multiplicity"] for row in class_rows) == counts[
        "preboundary_nonzero_residue"
    ]
    assert not counts["actual_boundary_nonzero_charge"]
    assert not counts["actual_boundary_reversal_mismatch"]
    assert not counts["actual_boundary_nonzero_residue"]
    for key in (
        "actual_boundary_nonzero_charge",
        "actual_boundary_reversal_mismatch",
        "actual_boundary_nonzero_residue",
    ):
        counts.setdefault(key, 0)
    return {"counts": dict(counts), "preboundary_residue_classes": class_rows}


def write_summary(payload: dict) -> None:
    counts = payload["four_vertex_discriminator"]["counts"]
    class_rows = [
        "| class | labelled copies | mechanism | det Phi | Q/S charge | canonical tau | canonical arrows |",
        "|---:|---:|---|---:|---|---|---|",
    ]
    for row in payload["four_vertex_discriminator"]["preboundary_residue_classes"]:
        class_rows.append(
            f"| {row['class']} | {row['labelled_multiplicity']} | {row['mechanism']} | "
            f"{row['mesh_matrix_determinant']} | "
            f"{row['Q']['wall_charge']}/{row['S']['wall_charge']} | "
            f"`{row['canonical_tau']}` | `{row['canonical_arrows']}` |"
        )
    control_rows = [
        "| control | lengths | det Phi | minimum boundary defect | Q/S wall charge | canonical total-tau terminal hits |",
        "|---|---|---:|---:|---|---|",
    ]
    for name, row in payload["controls"].items():
        total = row["total_tau_diagnostic"]
        control_rows.append(
            f"| {name} | `{row['composition_lengths']}` | "
            f"{row['mesh_matrix_determinant']} | "
            f"{min(item['value'] for item in row['boundary_defects'])} | "
            f"{row['Q']['wall_charge']}/{row['S']['wall_charge']} | "
            f"{total['raw_terminal_hit_count']}/{row['Q']['wall_term_count']} "
            f"({total['charge_preserving_hit_count']} charge-preserving) |"
        )
    lines = [
        "# Actual-boundary cyclic terminal-residue obstruction",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Scope: {payload['scope']}",
        "",
        "Conventions: algebraically closed/unvalued AR quivers; exact translation "
        "incidence; projective wall `V-dom(tau)`; terminal sign "
        "`(-1)^(|C|+#sinkSCC(C))`; kept-set grading; full mesh matrix "
        "`Phi=I-Theta+Tau` with mesh-endpoint columns.",
        "",
        "For an actual AR quiver, composition length satisfies every mesh "
        "equality and the strict boundary defects",
        "",
        "```text",
        "len(P) - sum_(Y->P) len(Y) > 0,",
        "len(I) - sum_(I->Y) len(Y) > 0.",
        "```",
        "",
        "These are the lengths of the top of `P` and the socle of `I`.  They "
        "are strictly stronger than a positive additive function on internal "
        "meshes.",
        "",
        "The earlier self-opposite charge-2 presentation has positive mesh "
        "vector `(1,2,1,2)`, but its unique projective and injective boundary "
        "defects are both `-4`, and its full mesh-matrix determinant is `-8`.  "
        "It is therefore excluded by the actual AR "
        "length test independently of its transitive triangles and forbidden "
        "two-cycles.",
        "",
        "## Four-vertex discriminator",
        "",
        f"The exact screen has `{counts['all_factor_ladders_terminate']}` cyclic "
        "presentations after exact incidence, nonempty meshes, no transitive "
        "triangle, the permitted-two-cycle rules, no sectional bypass, positive "
        "mesh additivity, and factor-ladder termination.  Exactly "
        f"`{counts['preboundary_nonzero_residue']}` labelled presentations in four "
        "isomorphism classes have nonzero full-characteristic terminal residue "
        "before the boundary defects are imposed.",
        "",
        *class_rows,
        "",
        "The first two classes contain a tau-fixed vertex in 2-cycles with "
        "distinct projective and injective vertices.  The mesh has length "
        "`2 len(w)` while the two boundary summands already have total length "
        "strictly greater than `2 len(w)`, an immediate contradiction.  The "
        "other two classes are dual boundary zigzags; substituting their two "
        "mesh equations makes the projective radical inequality contradict the "
        "injective socle inequality.",
        "",
        "The two pinch classes have `det Phi=0`, while both boundary zigzags "
        "have `det Phi=1`.  Hence determinant one removes the pinches but not "
        "the zigzags; the strict two-sided boundary lengths are genuinely "
        "stronger on this residue tier.  Determinant one is used here only as "
        "a necessary-looking realizability diagnostic, never as a sufficient "
        "criterion.",
        "",
        f"After the full two-sided boundary test, `{counts['actual_two_sided_boundary']}` "
        "labelled presentations remain.  All have zero wall charge on both "
        "shores and perfect full-characteristic matching; reversal mismatches: "
        f"`{counts['actual_boundary_reversal_mismatch']}`.  This is an exact "
        "four-object result, not an unbounded theorem.",
        "",
        "## Mandatory actual controls",
        "",
        *control_rows,
        "",
        "All three controls satisfy the exact length identities and strict "
        "boundary defects and have perfect same-shore characteristic matching. "
        "The direct total translation extending tau by the genuine Nakayama "
        "bijection does not transport the raw terminal families.  On the "
        "lollipop it does capture the single relay `122(+1) -> 107(+1)`; on "
        "the two-cycle Nakayama control, perfect raw transport uses either of "
        "two genuine TQ anti-isomorphisms, whereas canonical nu fixes the two "
        "projectives and transports only two terms.  Thus bare total-tau "
        "transport is refuted, while a "
        "Nakayama-plus-boundary-relay chain map remains viable.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")


def main() -> None:
    source = json.loads(MESH_SOURCE.read_text())
    payload = {
        "name": "terminal_actual_boundary_residue_obstruction",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Mandatory two-cycle Nakayama, lollipop, and loop-two-exits actual "
            "AR controls, plus the exhaustive four-vertex cyclic binary exact "
            "translation-incidence structural discriminator; not a census."
        ),
        "conventions": {
            "field": "algebraically closed/unvalued AR quiver",
            "profile_grading": "kept-set size",
            "projective_wall": "V minus dom(tau)",
            "terminal_sign": "(-1)^(packet size + sink-SCC count)",
            "mesh_matrix": (
                "Phi=I-Theta+Tau with columns indexed by mesh endpoints; "
                "determinants are exact integers"
            ),
            "actual_boundary": (
                "positive composition length, internal mesh equalities, "
                "strict projective-radical and injective-socle defects"
            ),
        },
        "controls": control_diagnostics(source["mesh_data"]),
        "focused_charge_two_boundary_failure": focused_charge_two_boundary_failure(),
        "four_vertex_discriminator": four_vertex_discriminator(),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    write_summary(payload)
    print(
        json.dumps(
            {
                "four_vertex_counts": payload["four_vertex_discriminator"]["counts"],
                "obstruction_classes": len(
                    payload["four_vertex_discriminator"]["preboundary_residue_classes"]
                ),
                "control_wall_charges": {
                    name: [row["Q"]["wall_charge"], row["S"]["wall_charge"]]
                    for name, row in payload["controls"].items()
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

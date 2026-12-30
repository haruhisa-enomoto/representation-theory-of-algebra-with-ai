"""Targeted exact checks for terminal q=-1 wall-charge cancellation.

The probe uses the hand A2 mesh and six stored exact controls: inward A3,
branching D4, cyclic lollipop, k[x]/(x^4), 2-cycle Nakayama of Loewy length
three, and loop-with-two-exits.  For every killed packet on both orientations it compares
the defining cone-cover sum for ``mu`` with the sink-SCC formula.  It then
tests pointwise first-toggle and residual-coordinate Morse matchings on the
wall-containing terminal terms.  The inward-A3 matching must reproduce the
four pairs obtained by toggling vertex 3.

Run from the repository root:

    uv run python experiments/op-invariance/terminal_wall_charge_scc_probe.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MESH_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUT_JSON = ROOT / "data/op-invariance/terminal_wall_charge_scc_probe.json"
OUT_MD = ROOT / "results/op-invariance/terminal_wall_charge_scc_probe.md"
COMMAND = "uv run python experiments/op-invariance/terminal_wall_charge_scc_probe.py"


def tq_from_mesh(mesh: dict) -> dict:
    arrows: list[tuple[int, int]] = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def dead_vertices(tq: dict, packet: int) -> tuple[int, ...]:
    """Compute Theorem-L dead vertices in one killed packet."""
    vertices = [vertex for vertex in range(tq["n"]) if packet >> vertex & 1]
    if not vertices:
        return ()
    index = {vertex: position for position, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)

    theta_rows = []
    tau_rows = []
    for vertex in vertices:
        row = Counter(index[source] for source in incoming[vertex] if source in vertex_set)
        theta_rows.append(tuple(row.items()))
        translate = tq["tau"].get(vertex)
        tau_rows.append(index[translate] if row and translate in vertex_set else None)

    projective_positions = {
        index[vertex] for vertex in vertices if vertex not in tq["tau"]
    }

    def theta(vector: list[int]) -> list[int]:
        result = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                result[source] += coefficient * multiplicity
        return result

    def translate(vector: list[int]) -> list[int]:
        result = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            target = tau_rows[source]
            if coefficient and target is not None:
                result[target] += coefficient
        return result

    dead = []
    for start, vertex in enumerate(vertices):
        if start in projective_positions:
            continue
        previous_two = [0] * len(vertices)
        previous_two[start] = 1
        previous_one = theta(previous_two)
        reached = any(previous_one[position] for position in projective_positions)
        seen = set()
        while not reached and any(previous_one):
            state = (tuple(previous_two), tuple(previous_one))
            if state in seen:
                raise RuntimeError(("nonterminating ladder", packet, vertex))
            seen.add(state)
            current = [
                max(0, left - right)
                for left, right in zip(theta(previous_one), translate(previous_two))
            ]
            previous_two, previous_one = previous_one, current
            reached = any(previous_one[position] for position in projective_positions)
        if not reached:
            dead.append(vertex)
    return tuple(dead)


def induced_reachability(tq: dict, packet: int) -> dict[int, set[int]]:
    vertices = [vertex for vertex in range(tq["n"]) if packet >> vertex & 1]
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            outgoing[source].append(target)
    reachability = {}
    for vertex in vertices:
        reached = {vertex}
        stack = [vertex]
        while stack:
            source = stack.pop()
            for target in outgoing[source]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        reachability[vertex] = reached
    return reachability


def sink_sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int]]:
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components: list[set[int]] = []
    while unseen:
        vertex = min(unseen)
        component = {
            other
            for other in unseen
            if other in reachability[vertex] and vertex in reachability[other]
        }
        components.append(component)
        unseen -= component
    component_of = {
        vertex: position
        for position, component in enumerate(components)
        for vertex in component
    }
    sink_positions = []
    for position, component in enumerate(components):
        if not any(
            component_of[target] != position
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        ):
            sink_positions.append(position)
    return components, sink_positions


def mu_by_definition(tq: dict, packet: int, dead: tuple[int, ...]) -> int:
    if not packet or not dead:
        return 0
    reachability = induced_reachability(tq, packet)
    vertices = {vertex for vertex in range(tq["n"]) if packet >> vertex & 1}
    cones = {
        target: {source for source in vertices if target in reachability[source]}
        for target in dead
    }
    answer = 0
    for selected in range(1, 1 << len(dead)):
        union = set()
        for position, target in enumerate(dead):
            if selected >> position & 1:
                union |= cones[target]
        if union == vertices:
            answer += (-1) ** selected.bit_count()
    return answer


def mu_by_sink_scc(tq: dict, packet: int, dead: tuple[int, ...]) -> int:
    if not packet or not dead:
        return 0
    components, sink_positions = sink_sccs(tq, packet)
    dead_set = set(dead)
    component_of = {
        vertex: position
        for position, component in enumerate(components)
        for vertex in component
    }
    if any(not (dead_set & components[position]) for position in sink_positions):
        return 0
    if any(component_of[vertex] not in sink_positions for vertex in dead):
        return 0
    return (-1) ** len(sink_positions)


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def scan(tq: dict) -> dict:
    n = tq["n"]
    full = (1 << n) - 1
    projectives = {vertex for vertex in range(n) if vertex not in tq["tau"]}
    profile = [0] * (n + 1)
    terms = []
    scc_failures = []
    for packet in range(1 << n):
        dead = dead_vertices(tq, packet)
        if not dead:
            profile[n - packet.bit_count()] += 1
        mu_definition = mu_by_definition(tq, packet, dead)
        mu_scc = mu_by_sink_scc(tq, packet, dead)
        if mu_definition != mu_scc:
            scc_failures.append(packet)
        if mu_definition and zone(tq, packet) == full:
            components, sink_positions = sink_sccs(tq, packet)
            wall = any(packet >> projective & 1 for projective in projectives)
            terms.append(
                {
                    "packet": [vertex for vertex in range(n) if packet >> vertex & 1],
                    "packet_mask": packet,
                    "dead": list(dead),
                    "sink_sccs": [
                        sorted(components[position]) for position in sink_positions
                    ],
                    "sink_scc_count": len(sink_positions),
                    "mu": mu_definition,
                    "signed_charge": mu_definition * (-1) ** packet.bit_count(),
                    "wall_containing": wall,
                }
            )
    total_terminal_charge = sum(term["signed_charge"] for term in terms)
    wall_terms = [term for term in terms if term["wall_containing"]]
    wall_free_terms = [term for term in terms if not term["wall_containing"]]
    wall_charge = sum(term["signed_charge"] for term in wall_terms)
    wall_free_charge = sum(term["signed_charge"] for term in wall_free_terms)
    lp_minus_one = sum(coefficient * (-1) ** rank for rank, coefficient in enumerate(profile))
    if lp_minus_one != (-1) ** n * total_terminal_charge:
        raise AssertionError((lp_minus_one, total_terminal_charge))
    return {
        "n": n,
        "projectives": sorted(projectives),
        "profile_kept_size": profile,
        "lp_minus_one": lp_minus_one,
        "scc_formula_failures": scc_failures,
        "terminal_terms": terms,
        "terminal_term_count": len(terms),
        "total_terminal_charge": total_terminal_charge,
        "wall_term_count": len(wall_terms),
        "wall_charge": wall_charge,
        "wall_free_term_count": len(wall_free_terms),
        "wall_free_charge": wall_free_charge,
    }


def tau_characteristic_order(tq: dict) -> list[int]:
    """Order complete tau strings from their projective endpoints.

    Translation is injective on the stored exact AR meshes.  Sorting the
    projective endpoints and then the least unused vertex of each periodic
    characteristic makes the order reproducible for the fixed labelled
    controls.  The mathematical matching below accepts any fixed total order;
    the labels are not claimed to be an intrinsic ordering of an AR quiver.
    """
    inverse: dict[int, int] = {}
    for source, target in tq["tau"].items():
        if target in inverse:
            raise AssertionError(("tau is not injective", target))
        inverse[target] = source
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    order: list[int] = []
    for projective in projectives:
        vertex = projective
        while True:
            order.append(vertex)
            if vertex not in inverse:
                break
            vertex = inverse[vertex]
    unused = set(range(tq["n"])) - set(order)
    while unused:
        start = min(unused)
        vertex = start
        while True:
            if vertex not in unused:
                if vertex != start:
                    raise AssertionError(("periodic tau characteristic collided", start, vertex))
                break
            order.append(vertex)
            unused.remove(vertex)
            if vertex not in inverse:
                raise AssertionError(("tau characteristic has no wall or cycle", vertex))
            vertex = inverse[vertex]
    if sorted(order) != list(range(tq["n"])):
        raise AssertionError(("tau strings do not partition vertices", order))
    return order


def wall_term_map(side: dict) -> dict[int, dict]:
    return {
        term["packet_mask"]: term
        for term in side["terminal_terms"]
        if term["wall_containing"]
    }


def sign_reversing_toggle(term: dict, partner: dict) -> bool:
    """The Boolean toggle reverses charge iff sink-SCC parity agrees."""
    return (term["sink_scc_count"] - partner["sink_scc_count"]) % 2 == 0


def toggle_options(terms: dict[int, dict], packet: int, order: list[int]) -> list[int]:
    term = terms[packet]
    return [
        vertex
        for vertex in order
        if (partner := terms.get(packet ^ (1 << vertex))) is not None
        and sign_reversing_toggle(term, partner)
    ]


def pointwise_first_toggle(terms: dict[int, dict], order: list[int]) -> dict:
    """Test the naive rule: toggle the first legal coordinate at each state."""
    selected = {
        packet: (options[0] if (options := toggle_options(terms, packet, order)) else None)
        for packet in sorted(terms)
    }
    failures = []
    pairs = []
    for packet, vertex in selected.items():
        if vertex is None:
            continue
        partner = packet ^ (1 << vertex)
        if selected.get(partner) != vertex:
            failures.append(
                {
                    "packet": packet,
                    "selected_vertex": vertex,
                    "partner": partner,
                    "partner_selected_vertex": selected.get(partner),
                }
            )
        elif packet < partner:
            pairs.append([packet, partner, vertex])
    return {
        "order": order,
        "is_involution": not failures,
        "involution_failures": failures,
        "pair_count_if_involution": len(pairs) if not failures else None,
        "pairs_if_involution": pairs if not failures else [],
        "states_without_legal_toggle": [
            packet for packet, vertex in selected.items() if vertex is None
        ],
    }


def greedy_coordinate_matching(terms: dict[int, dict], order: list[int]) -> dict:
    """Match residual states along successive Boolean coordinates.

    At coordinate ``v`` every still-unmatched pair ``C,C triangle {v}`` with
    the same sink-SCC parity is removed.  Unlike the pointwise first-toggle
    map, this is automatically an involution.  It is the standard residual
    coordinate (lexicographic) Morse matching.
    """
    residual = set(terms)
    pairs: list[list[int]] = []
    matched_coordinate: dict[int, int] = {}
    for vertex in order:
        coordinate_pairs = []
        for lower in sorted(packet for packet in residual if not packet >> vertex & 1):
            upper = lower | (1 << vertex)
            if upper not in residual:
                continue
            if not sign_reversing_toggle(terms[lower], terms[upper]):
                continue
            coordinate_pairs.append((lower, upper))
        for lower, upper in coordinate_pairs:
            residual.remove(lower)
            residual.remove(upper)
            matched_coordinate[lower] = vertex
            matched_coordinate[upper] = vertex
            pairs.append([lower, upper, vertex])
    matching = {lower: upper for lower, upper, _ in pairs}
    matching.update({upper: lower for lower, upper, _ in pairs})
    pair_invariants = []
    for lower, upper, vertex in pairs:
        lower_term = terms[lower]
        upper_term = terms[upper]
        if lower_term["signed_charge"] != -upper_term["signed_charge"]:
            raise AssertionError(("matched charges do not cancel", lower, upper))
        pair_invariants.append(
            {
                "lower": lower,
                "upper": upper,
                "vertex": vertex,
                "both_full_zone_wall_scc_admissible": True,
                "sink_scc_parity_preserved": (
                    lower_term["sink_scc_count"] - upper_term["sink_scc_count"]
                )
                % 2
                == 0,
                "sink_scc_count_preserved": (
                    lower_term["sink_scc_count"] == upper_term["sink_scc_count"]
                ),
                "dead_set_preserved": lower_term["dead"] == upper_term["dead"],
                "sink_sccs_preserved": (
                    lower_term["sink_sccs"] == upper_term["sink_sccs"]
                ),
                "signed_charges": [
                    lower_term["signed_charge"],
                    upper_term["signed_charge"],
                ],
            }
        )
    legal_cycle = directed_morse_cycle(terms, matching, eligible_only=True)
    full_hasse_cycle = directed_morse_cycle(terms, matching, eligible_only=False)
    return {
        "order": order,
        "pair_count": len(pairs),
        "pairs": pairs,
        "pair_invariants": pair_invariants,
        "critical_packets": sorted(residual),
        "critical_charge": sum(terms[packet]["signed_charge"] for packet in residual),
        "acyclic_legal_toggle_graph": legal_cycle is None,
        "legal_toggle_directed_cycle_if_any": legal_cycle,
        "acyclic_full_induced_hasse_graph": full_hasse_cycle is None,
        "full_hasse_directed_cycle_if_any": full_hasse_cycle,
        "matched_coordinate": {str(packet): vertex for packet, vertex in matched_coordinate.items()},
    }


def directed_morse_cycle(
    terms: dict[int, dict],
    matching: dict[int, int],
    *,
    eligible_only: bool,
) -> list[int] | None:
    """Find a directed cycle after reversing the matched Hasse edges.

    With ``eligible_only`` the graph retains only sign-compatible terminal
    toggles.  This is the signed cancellation graph on which the usual
    lexicographic proof applies.  The full induced Boolean Hasse graph is also
    checked on the fixed controls, but that stronger acyclicity is not formal
    for an arbitrary parity-filtered family.
    """
    outgoing: dict[int, list[int]] = defaultdict(list)
    packets = set(terms)
    n = max((packet.bit_length() for packet in packets), default=0)
    for lower in sorted(packets):
        for vertex in range(n):
            if lower >> vertex & 1:
                continue
            upper = lower | (1 << vertex)
            if upper not in packets:
                continue
            if eligible_only and not sign_reversing_toggle(terms[lower], terms[upper]):
                continue
            if matching.get(lower) == upper:
                outgoing[upper].append(lower)
            else:
                outgoing[lower].append(upper)

    state: dict[int, int] = {}
    stack: list[int] = []
    position: dict[int, int] = {}

    def visit(packet: int) -> list[int] | None:
        state[packet] = 1
        position[packet] = len(stack)
        stack.append(packet)
        for partner in outgoing[packet]:
            if state.get(partner, 0) == 0:
                if (cycle := visit(partner)) is not None:
                    return cycle
            elif state[partner] == 1:
                return stack[position[partner] :] + [partner]
        stack.pop()
        position.pop(packet)
        state[packet] = 2
        return None

    for packet in sorted(packets):
        if state.get(packet, 0) == 0:
            if (cycle := visit(packet)) is not None:
                return cycle
    return None


def packet_context(tq: dict, side: dict, packet: int) -> dict:
    """Record the exact wall/SCC context of a critical packet."""
    term = wall_term_map(side)[packet]
    projectives = set(side["projectives"])
    components, sink_positions = sink_sccs(tq, packet)
    component_of = {
        vertex: position
        for position, component in enumerate(components)
        for vertex in component
    }


def packet_diagnostic(tq: dict, packet: int) -> dict:
    """Compact exact diagnostic for a packet whether or not it is terminal."""
    dead = dead_vertices(tq, packet)
    components, sink_positions = sink_sccs(tq, packet)
    mu = mu_by_sink_scc(tq, packet, dead)
    projectives = set(range(tq["n"])) - set(tq["tau"])
    return {
        "packet": [vertex for vertex in range(tq["n"]) if packet >> vertex & 1],
        "packet_mask": packet,
        "dead": list(dead),
        "sink_sccs": [sorted(components[position]) for position in sink_positions],
        "sink_scc_count": len(sink_positions),
        "mu": mu,
        "full_zone": zone(tq, packet) == (1 << tq["n"]) - 1,
        "wall_containing": any(packet >> vertex & 1 for vertex in projectives),
        "terminal_wall_term": bool(
            mu
            and zone(tq, packet) == (1 << tq["n"]) - 1
            and any(packet >> vertex & 1 for vertex in projectives)
        ),
        "signed_charge": mu * (-1) ** packet.bit_count(),
    }


def wall_free_core_reversal_test(
    tq: dict,
    side: dict,
    opposite_side: dict,
    critical_packets: list[int],
) -> list[dict]:
    """Test whether deleting wall contacts exposes a WF-dual term.

    The wall-free theorem never applies to the original critical wall packet.
    This diagnostic asks the strongest nearby question: after all wall vertices
    are removed, is the resulting core itself a full-zone wall-free terminal
    term, and does ``C -> tau C`` find its certified reversed-side mate?
    """
    projectives = set(side["projectives"])
    projective_mask = sum(1 << vertex for vertex in projectives)
    terms = {term["packet_mask"]: term for term in side["terminal_terms"]}
    opposite_terms = {
        term["packet_mask"]: term for term in opposite_side["terminal_terms"]
    }
    tests = []
    for packet in critical_packets:
        core = packet & ~projective_mask
        core_term = terms.get(core)
        qualifies = bool(core_term and not core_term["wall_containing"])
        translated = None
        translated_term = None
        paired = False
        if qualifies:
            translated = sum(1 << tq["tau"][vertex] for vertex in range(tq["n"]) if core >> vertex & 1)
            translated_term = opposite_terms.get(translated)
            paired = bool(
                translated_term
                and not translated_term["wall_containing"]
                and translated_term["mu"] == core_term["mu"]
                and len(translated_term["packet"]) == len(core_term["packet"])
            )
        tests.append(
            {
                "critical_packet": packet,
                "wall_deleted_core": core,
                "core_is_full_zone_wall_free_terminal": qualifies,
                "tau_core": translated,
                "tau_core_term": translated_term,
                "wall_free_reversal_pair_verified": paired,
            }
        )
    return tests
    dead = set(term["dead"])
    wall_context = []
    for vertex in sorted(projectives & set(term["packet"])):
        position = component_of[vertex]
        wall_context.append(
            {
                "vertex": vertex,
                "component": sorted(components[position]),
                "sink": position in sink_positions,
                "component_meets_dead": bool(components[position] & dead),
            }
        )
    core = packet & ~sum(1 << vertex for vertex in projectives)
    all_terms = {entry["packet_mask"]: entry for entry in side["terminal_terms"]}
    return {
        "packet": term["packet"],
        "packet_mask": packet,
        "signed_charge": term["signed_charge"],
        "dead": term["dead"],
        "sink_sccs": term["sink_sccs"],
        "wall_context": wall_context,
        "wall_deleted_core": [
            vertex for vertex in range(tq["n"]) if core >> vertex & 1
        ],
        "wall_deleted_core_is_full_zone_terminal": core in all_terms,
        "wall_deleted_core_is_wall_free_terminal": (
            core in all_terms and not all_terms[core]["wall_containing"]
        ),
    }


def matching_analysis(tq: dict, side: dict) -> dict:
    terms = wall_term_map(side)
    projective_order = list(side["projectives"])
    characteristic_order = tau_characteristic_order(tq)
    wall_then_characteristic_order = projective_order + [
        vertex for vertex in characteristic_order if vertex not in set(projective_order)
    ]
    projective_greedy = greedy_coordinate_matching(terms, projective_order)
    full_greedy = greedy_coordinate_matching(terms, characteristic_order)
    wall_then_full_greedy = greedy_coordinate_matching(
        terms, wall_then_characteristic_order
    )
    return {
        "wall_term_count": len(terms),
        "wall_charge": side["wall_charge"],
        "projective_pointwise_first": pointwise_first_toggle(terms, projective_order),
        "characteristic_pointwise_first": pointwise_first_toggle(terms, characteristic_order),
        "wall_then_characteristic_pointwise_first": pointwise_first_toggle(
            terms, wall_then_characteristic_order
        ),
        "projective_residual_matching": projective_greedy,
        "full_characteristic_residual_matching": full_greedy,
        "wall_then_characteristic_residual_matching": wall_then_full_greedy,
        "projective_critical_context": [
            packet_context(tq, side, packet)
            for packet in projective_greedy["critical_packets"]
        ],
        "full_characteristic_critical_context": [
            packet_context(tq, side, packet)
            for packet in full_greedy["critical_packets"]
        ],
        "wall_then_characteristic_critical_context": [
            packet_context(tq, side, packet)
            for packet in wall_then_full_greedy["critical_packets"]
        ],
    }


def main() -> None:
    mesh_payload = json.loads(MESH_SOURCE.read_text())
    controls = {
        "A2": {"n": 3, "arrows": [(0, 1), (1, 2)], "tau": {2: 0}},
        "inward_A3": tq_from_mesh(mesh_payload["mesh_data"]["A3_fork"]),
        "D4_star": tq_from_mesh(mesh_payload["mesh_data"]["D4_star"]),
        "lollipop_dual": tq_from_mesh(mesh_payload["mesh_data"]["lollipop_dual"]),
        "kx4": tq_from_mesh(mesh_payload["mesh_data"]["kx4"]),
        "nak2c3": tq_from_mesh(mesh_payload["mesh_data"]["nak2c3"]),
        "loop_two_exits": tq_from_mesh(mesh_payload["mesh_data"]["loop_two_exits"]),
    }
    cases = {}
    matchings = {}
    oriented_tqs = {}
    for name, tq in controls.items():
        reverse = reverse_tq(tq)
        oriented_tqs[name] = {"Q": tq, "S": reverse}
        cases[name] = {"Q": scan(tq), "S": scan(reverse)}
        matchings[name] = {
            "Q": matching_analysis(tq, cases[name]["Q"]),
            "S": matching_analysis(reverse, cases[name]["S"]),
        }
        for side in ("Q", "S"):
            if cases[name][side]["scc_formula_failures"]:
                raise AssertionError((name, side, "sink-SCC formula failure"))
        if cases[name]["Q"]["wall_charge"] != cases[name]["S"]["wall_charge"]:
            raise AssertionError((name, "wall-charge mismatch"))
        if cases[name]["Q"]["wall_free_charge"] != cases[name]["S"]["wall_free_charge"]:
            raise AssertionError((name, "wall-free charge mismatch"))

    for name in controls:
        for side, opposite in (("Q", "S"), ("S", "Q")):
            for matching_key in (
                "projective_residual_matching",
                "full_characteristic_residual_matching",
                "wall_then_characteristic_residual_matching",
            ):
                matchings[name][side][matching_key]["wall_free_core_reversal_test"] = (
                    wall_free_core_reversal_test(
                        oriented_tqs[name][side],
                        cases[name][side],
                        cases[name][opposite],
                        matchings[name][side][matching_key]["critical_packets"],
                    )
                )

    a3_q = cases["inward_A3"]["Q"]
    a3_s = cases["inward_A3"]["S"]
    if a3_q["wall_term_count"] != 0 or a3_s["wall_term_count"] != 8:
        raise AssertionError("the inward-A3 terminal asymmetry changed")
    by_mask = {
        term["packet_mask"]: term
        for term in a3_s["terminal_terms"]
        if term["wall_containing"]
    }
    toggle_vertex = 3
    toggle_pairs = []
    for packet, term in sorted(by_mask.items()):
        partner = packet ^ (1 << toggle_vertex)
        if partner not in by_mask:
            raise AssertionError(("missing toggle partner", packet, partner))
        partner_term = by_mask[partner]
        if term["mu"] != partner_term["mu"]:
            raise AssertionError(("mu changed under toggle", packet, partner))
        if term["signed_charge"] != -partner_term["signed_charge"]:
            raise AssertionError(("charge did not reverse", packet, partner))
        if packet < partner:
            toggle_pairs.append([term["packet"], partner_term["packet"]])
    if len(toggle_pairs) != 4:
        raise AssertionError(toggle_pairs)
    a3_matching = matchings["inward_A3"]["S"]["projective_residual_matching"]
    if a3_matching["critical_packets"] or a3_matching["pair_count"] != 4:
        raise AssertionError(("A3 projective matching changed", a3_matching))
    if {pair[2] for pair in a3_matching["pairs"]} != {3}:
        raise AssertionError(("A3 did not use vertex 3", a3_matching["pairs"]))

    loop_tq = oriented_tqs["loop_two_exits"]["Q"]
    loop_terms = wall_term_map(cases["loop_two_exits"]["Q"])
    loop_order = tau_characteristic_order(loop_tq)
    obstruction_family = []
    base = sum(1 << vertex for vertex in (0, 4, 5, 6, 7, 8, 9))
    for spectator_mask in range(4):
        spectators = sum(
            1 << vertex
            for bit, vertex in enumerate((1, 2))
            if spectator_mask >> bit & 1
        )
        middle = base | spectators
        with_three = middle | (1 << 3)
        with_ten = middle | (1 << 10)
        with_three_and_ten = with_three | (1 << 10)
        middle_first = toggle_options(loop_terms, middle, loop_order)[0]
        with_three_first = toggle_options(loop_terms, with_three, loop_order)[0]
        with_ten_first = toggle_options(loop_terms, with_ten, loop_order)[0]
        if (middle_first, with_three_first, with_ten_first) != (10, 3, 10):
            raise AssertionError(
                ("loop first-toggle obstruction changed", spectator_mask)
            )
        obstruction_family.append(
            {
                "optional_spectators": [
                    vertex for vertex in (1, 2) if spectators >> vertex & 1
                ],
                "B": packet_diagnostic(loop_tq, middle),
                "B_first_toggle": middle_first,
                "B_toggle_target": packet_diagnostic(loop_tq, with_ten),
                "C": packet_diagnostic(loop_tq, with_three),
                "C_first_toggle": with_three_first,
                "C_toggle_target": packet_diagnostic(loop_tq, middle),
                "C_plus_earlier_vertex_10": packet_diagnostic(
                    loop_tq, with_three_and_ten
                ),
                "B_plus_10_first_toggle": with_ten_first,
            }
        )

    for name in controls:
        for side in ("Q", "S"):
            for key in (
                "projective_residual_matching",
                "full_characteristic_residual_matching",
                "wall_then_characteristic_residual_matching",
            ):
                if not matchings[name][side][key]["acyclic_legal_toggle_graph"]:
                    raise AssertionError((name, side, key, "legal-toggle Morse cycle"))
                if not matchings[name][side][key]["acyclic_full_induced_hasse_graph"]:
                    raise AssertionError((name, side, key, "full-Hasse Morse cycle"))

    payload = {
        "name": "terminal_wall_charge_scc_probe",
        "date": "2026-07-15",
        "command": COMMAND,
        "scope": (
            "All killed packets on the hand A2 mesh and six stored exact AR meshes "
            "(inward A3, branching D4, cyclic lollipop, k[x]/(x^4), 2-cycle "
            "Nakayama Loewy length 3, and loop-with-two-exits), on both orientations; "
            "this is a targeted mechanism battery, not a census."
        ),
        "conventions": {
            "profile_grading": "kept-set size",
            "zone": "C union all one-step predecessors of C",
            "mu": "alternating sum over nonempty dead-endpoint sets whose ancestor cones cover C",
            "wall": "projective wall on the displayed orientation",
        },
        "cases": cases,
        "same_shore_matchings": matchings,
        "loop_two_exits_pointwise_characteristic_obstruction": {
            "tau_characteristic_order": loop_order,
            "description": (
                "For B_E={0,4,5,6,7,8,9} union E and C_E=B_E union {3}, "
                "E subset {1,2}, the pointwise first rule sends B_E along vertex "
                "10 but sends C_E back to B_E along vertex 3.  Adding 3 destroys "
                "the earlier legality of 10, so the pointwise rule is not an "
                "involution."
            ),
            "family": obstruction_family,
        },
        "inward_A3_terminal_wall_toggle": {
            "Q_wall_term_count": a3_q["wall_term_count"],
            "S_wall_term_count": a3_s["wall_term_count"],
            "toggle_vertex": toggle_vertex,
            "pairs": toggle_pairs,
            "Q_wall_charge": a3_q["wall_charge"],
            "S_wall_charge": a3_s["wall_charge"],
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    table_rows = []
    for name in controls:
        for side in ("Q", "S"):
            analysis = matchings[name][side]
            projective_first = analysis["projective_pointwise_first"]
            characteristic_first = analysis["characteristic_pointwise_first"]
            wall_first = analysis["wall_then_characteristic_residual_matching"]
            table_rows.append(
                "| {} | {} | {} | {} | {} / {} | {} / {} | {} / {} |".format(
                    name,
                    side,
                    analysis["wall_term_count"],
                    analysis["wall_charge"],
                    "yes" if projective_first["is_involution"] else "no",
                    len(projective_first["states_without_legal_toggle"]),
                    "yes" if characteristic_first["is_involution"] else "no",
                    len(characteristic_first["involution_failures"]),
                    wall_first["pair_count"],
                    len(wall_first["critical_packets"]),
                )
            )

    lines = [
        "# Terminal wall-charge same-shore matching probe",
        "",
        "Date: 2026-07-15",
        "",
        "Command:",
        "",
        "```bash",
        COMMAND,
        "```",
        "",
        "The probe exhausts all killed packets only on the seven targeted exact",
        "controls named below, in both orientations.  The defining cone-cover",
        "coefficient agrees with the sink-SCC formula on every packet.",
        "",
        "| control | side | wall terms | charge | projective first: involution / no-toggle | raw tau first: involution / failures | wall-first residual: pairs / critical |",
        "|---|---:|---:|---:|---:|---:|---:|",
        *table_rows,
        "",
        "For inward A3, the Q side has no terminal wall-containing lethal term.",
        "The S side has eight.  They form four sign-reversing pairs under the",
        "single toggle of vertex `3`; `mu=-1` is preserved in every pair.  Thus",
        "both wall charges are zero even though no termwise cross-shore pairing is",
        "possible.",
        "",
        "Projective toggles alone leave two critical packets on the reversed",
        "lollipop and four on each side of the 2-cycle Nakayama control.  Continuing",
        "along the full tau characteristics cancels them all.  Deleting their wall",
        "contacts does not uniformly produce a wall-free terminal term, so the",
        "existing wall-free reversal theorem does not already pair this residue.",
        "",
        "The raw pointwise first-toggle rule along tau strings is not an involution",
        "on the Q side of loop-with-two-exits.  For",
        "`B_E={0,4,5,6,7,8,9} union E`, `E subset {1,2}`, vertex `10` is first",
        "legal, while for `C_E=B_E union {3}` vertex `3` is first legal and returns",
        "to `B_E`.  The packet `C_E union {10}` has full zone and wall contact but",
        "no dead vertex, so legality of the earlier toggle changed through the full",
        "ladder hammock.  Giving all projective coordinates priority repairs this",
        "fixed control; it is not asserted as a universal pointwise theorem.",
        "",
        "The kept-size grading check is",
        "`LP(-1)=(-1)^n*(total full-zone charge)` on every displayed side.",
        "",
        "For each wall-terminal family the output also tests the naive pointwise",
        "first legal toggle and the residual-coordinate matching, first on the",
        "projective wall and then along all tau strings.  The latter matchings are",
        "checked directly for sign reversal and for acyclicity in both the legal",
        "toggle graph and the full induced Boolean Hasse graph.  Legal-graph",
        "acyclicity is the lexicographic lemma; full-Hasse acyclicity and absence of",
        "wall-first critical packets are only verified on this fixed battery.",
        "Critical packets, wall/SCC contexts, and wall-free-core reversal tests are",
        "recorded in the JSON certificate.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(
        json.dumps(
            {
                "scc_formula_failures": sum(
                    len(cases[name][side]["scc_formula_failures"])
                    for name in cases
                    for side in ("Q", "S")
                ),
                "inward_A3_Q_wall_terms": a3_q["wall_term_count"],
                "inward_A3_S_wall_terms": a3_s["wall_term_count"],
                "inward_A3_toggle_pairs": len(toggle_pairs),
                "inward_A3_wall_charges": [a3_q["wall_charge"], a3_s["wall_charge"]],
                "lollipop_matching_summary": {
                    side: {
                        key: {
                            "pairs": matchings["lollipop_dual"][side][key]["pair_count"],
                            "critical": len(
                                matchings["lollipop_dual"][side][key]["critical_packets"]
                            ),
                            "critical_charge": matchings["lollipop_dual"][side][key][
                                "critical_charge"
                            ],
                        }
                        for key in (
                            "projective_residual_matching",
                            "full_characteristic_residual_matching",
                        )
                    }
                    for side in ("Q", "S")
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

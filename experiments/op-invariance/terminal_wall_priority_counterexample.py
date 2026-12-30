"""Refute universal wall-priority perfectness on an exact translation quiver.

The focused certificate is the four-vertex presentation

    0 -> 1 -> 2 -> 3,
    tau(0)=3, tau(2)=0, tau(3)=1.

It has one terminal wall packet and no legal sign-reversing coordinate toggle.
The optional exhaustive part reconstructs every connected acyclic binary exact
translation-incidence presentation with a topological labelling through the
requested size and checks the same wall-priority staged matching.

Run from the repository root:

    uv run python experiments/op-invariance/terminal_wall_priority_counterexample.py --max-n 6
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/terminal_wall_priority_counterexample.json"
OUT_MD = ROOT / "results/op-invariance/terminal_wall_priority_counterexample.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_wall_priority_counterexample.py --max-n 6"
)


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
            components.setdefault(find(source * n + target), []).append(
                (source, target)
            )
    return list(components.values())


def forward_orbits(n: int, tau: dict[int, int]) -> list[list[tuple[int, int]]]:
    return [
        orbit
        for orbit in equality_orbits(n, tau)
        if all(source < target for source, target in orbit)
    ]


def weakly_connected(tq: dict) -> bool:
    if tq["n"] <= 1:
        return True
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


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def translation_incidence_defects(tq: dict) -> list[dict]:
    arrows = Counter(tq["arrows"])
    return [
        {
            "x": x,
            "tau_x": tx,
            "y": y,
            "multiplicity_y_to_x": arrows[y, x],
            "multiplicity_tau_x_to_y": arrows[tx, y],
        }
        for x, tx in sorted(tq["tau"].items())
        for y in range(tq["n"])
        if arrows[y, x] != arrows[tx, y]
    ]


def incoming(tq: dict) -> list[list[int]]:
    answer = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        answer[target].append(source)
    return answer


def dead_vertices(tq: dict, packet: int) -> tuple[int, ...]:
    """Compute the positive-part factor-ladder dead vertices."""
    vertices = [x for x in range(tq["n"]) if packet >> x & 1]
    if not vertices:
        return ()
    index = {x: i for i, x in enumerate(vertices)}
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
    for x in range(tq["n"]):
        if not packet >> x & 1:
            continue
        reached = {x}
        stack = [x]
        while stack:
            for target in outgoing[stack.pop()]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        answer[x] = reached
    return answer


def sink_sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int]]:
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components: list[set[int]] = []
    while unseen:
        x = min(unseen)
        component = {
            y
            for y in unseen
            if y in reachability[x] and x in reachability[y]
        }
        components.append(component)
        unseen -= component
    component_of = {
        x: position
        for position, component in enumerate(components)
        for x in component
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


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def packet_diagnostic(tq: dict, packet: int) -> dict:
    full = (1 << tq["n"]) - 1
    projectives = {x for x in range(tq["n"]) if x not in tq["tau"]}
    dead = set(dead_vertices(tq, packet))
    components, sink_positions = sink_sccs(tq, packet)
    component_of = {
        x: position
        for position, component in enumerate(components)
        for x in component
    }
    every_sink_dead = bool(sink_positions) and all(
        dead & components[position] for position in sink_positions
    )
    no_nonsink_dead = all(
        component_of[x] in sink_positions for x in dead
    )
    mu = (-1) ** len(sink_positions) if dead and every_sink_dead and no_nonsink_dead else 0
    full_zone = zone(tq, packet) == full
    wall_containing = any(packet >> x & 1 for x in projectives)
    return {
        "packet_mask": packet,
        "packet": [x for x in range(tq["n"]) if packet >> x & 1],
        "dead": sorted(dead),
        "sink_sccs": [
            sorted(components[position]) for position in sink_positions
        ],
        "sink_scc_count": len(sink_positions),
        "every_sink_scc_contains_dead": every_sink_dead,
        "no_nonsink_scc_contains_dead": no_nonsink_dead,
        "mu": mu,
        "full_zone": full_zone,
        "wall_containing": wall_containing,
        "terminal_wall_term": bool(mu and full_zone and wall_containing),
        "signed_charge": mu * (-1) ** packet.bit_count(),
    }


def terminal_wall_terms(tq: dict) -> dict[int, dict]:
    answer = {}
    full = (1 << tq["n"]) - 1
    projectives = {x for x in range(tq["n"]) if x not in tq["tau"]}
    for packet in range(1 << tq["n"]):
        if zone(tq, packet) != full:
            continue
        if not any(packet >> x & 1 for x in projectives):
            continue
        diagnostic = packet_diagnostic(tq, packet)
        if diagnostic["terminal_wall_term"]:
            answer[packet] = diagnostic
    return answer


def wall_then_characteristic_order(tq: dict) -> list[int]:
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    characteristic_order: list[int] = []
    for projective in projectives:
        x = projective
        while x not in characteristic_order:
            characteristic_order.append(x)
            if x not in inverse_tau:
                break
            x = inverse_tau[x]
    unused = set(range(tq["n"])) - set(characteristic_order)
    while unused:
        start = min(unused)
        x = start
        while x in unused:
            characteristic_order.append(x)
            unused.remove(x)
            x = inverse_tau[x]
    return projectives + [
        x for x in characteristic_order if x not in set(projectives)
    ]


def greedy_matching(terms: dict[int, dict], order: list[int]) -> dict:
    residual = set(terms)
    pairs = []
    stages = []
    for x in order:
        coordinate_pairs = []
        for lower in sorted(packet for packet in residual if not packet >> x & 1):
            upper = lower | (1 << x)
            if upper not in residual:
                continue
            if (
                terms[lower]["sink_scc_count"]
                - terms[upper]["sink_scc_count"]
            ) % 2:
                continue
            coordinate_pairs.append([lower, upper, x])
        for lower, upper, _ in coordinate_pairs:
            residual.remove(lower)
            residual.remove(upper)
        pairs.extend(coordinate_pairs)
        stages.append(
            {
                "vertex": x,
                "pairs": coordinate_pairs,
                "residual": sorted(residual),
            }
        )
    return {
        "order": order,
        "pairs": pairs,
        "critical_packets": sorted(residual),
        "critical_charge": sum(
            terms[packet]["signed_charge"] for packet in residual
        ),
        "stages": stages,
    }


def no_transitive_triangle(tq: dict) -> bool:
    arrows = set(tq["arrows"])
    return not any(
        (u, w) in arrows
        for u, v in arrows
        for a, w in arrows
        if a == v and len({u, v, w}) == 3
    )


def a0_a4_acyclic_binary(
    tq: dict, *, forward_full_coverage: bool | None = None
) -> bool:
    full = (1 << tq["n"]) - 1
    if forward_full_coverage is None:
        forward_full_coverage = not dead_vertices(tq, full)
    return (
        not translation_incidence_defects(tq)
        and len(set(tq["arrows"])) == len(tq["arrows"])
        and all(source != target for source, target in tq["arrows"])
        and forward_full_coverage
        and not dead_vertices(reverse_tq(tq), full)
        and no_transitive_triangle(tq)
    )


def analyze_matching(tq: dict) -> dict:
    terms = terminal_wall_terms(tq)
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    full_order = wall_then_characteristic_order(tq)
    projective_matching = greedy_matching(terms, projectives)
    full_matching = greedy_matching(terms, full_order)
    return {
        "wall_term_count": len(terms),
        "wall_charge": sum(term["signed_charge"] for term in terms.values()),
        "projectives": projectives,
        "wall_then_characteristic_order": full_order,
        "projective_matching": projective_matching,
        "full_matching": full_matching,
        "terms": {str(packet): term for packet, term in sorted(terms.items())},
    }


def has_nonzero_wall_fiber_kappa(analysis: dict) -> bool:
    """Test the projective-wall Euler vector from the terminal terms."""
    projective_mask = sum(1 << x for x in analysis["projectives"])
    kappas = Counter()
    for packet_text, term in analysis["terms"].items():
        packet = int(packet_text)
        core = packet & ~projective_mask
        eta = term["sink_scc_count"] % 2
        wall_part = packet & projective_mask
        kappas[core, eta] += (-1) ** wall_part.bit_count()
    return any(kappas.values())


def exhaustive_row(n: int) -> dict:
    counts = Counter()
    first_failure = None
    for tau in partial_injections(n):
        orbits = forward_orbits(n, tau)
        for values in product((0, 1), repeat=len(orbits)):
            tq = {
                "n": n,
                "tau": dict(tau),
                "arrows": [
                    edge
                    for value, orbit in zip(values, orbits)
                    if value
                    for edge in orbit
                ],
            }
            if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                continue
            counts["connected_presentations"] += 1
            analysis = analyze_matching(tq)
            has_wall_terms = analysis["wall_term_count"] > 0
            projective_residue = bool(
                analysis["projective_matching"]["critical_packets"]
            )
            full_residue = bool(analysis["full_matching"]["critical_packets"])
            nonzero_charge = analysis["wall_charge"] != 0
            counts["with_wall_terms"] += has_wall_terms
            counts["projective_residue_nonempty"] += projective_residue
            counts["full_residue_nonempty"] += full_residue
            counts["nonzero_wall_charge"] += nonzero_charge
            forward_full_coverage = not dead_vertices(tq, (1 << n) - 1)
            nonzero_kappa = has_nonzero_wall_fiber_kappa(analysis)
            counts["forward_full_coverage"] += forward_full_coverage
            counts["forward_full_coverage_with_wall_terms"] += (
                forward_full_coverage and has_wall_terms
            )
            counts["forward_full_coverage_projective_residue_nonempty"] += (
                forward_full_coverage and projective_residue
            )
            counts["forward_full_coverage_nonzero_wall_fiber_kappa"] += (
                forward_full_coverage and nonzero_kappa
            )
            tier = a0_a4_acyclic_binary(
                tq, forward_full_coverage=forward_full_coverage
            )
            counts["A0_A4"] += tier
            counts["A0_A4_with_wall_terms"] += tier and has_wall_terms
            counts["A0_A4_full_residue_nonempty"] += tier and full_residue
            if full_residue and first_failure is None:
                first_failure = {"tq": tq, "analysis": analysis}
    return {"n": n, **dict(counts), "first_full_residue": first_failure}


def relabel_tq(tq: dict, relabelling: dict[int, int]) -> dict:
    return {
        "n": tq["n"],
        "arrows": sorted(
            (relabelling[source], relabelling[target])
            for source, target in tq["arrows"]
        ),
        "tau": {
            relabelling[source]: relabelling[target]
            for source, target in tq["tau"].items()
        },
    }


def normalize_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": sorted(tq["arrows"]),
        "tau": dict(sorted(tq["tau"].items())),
    }


def focused_certificate() -> dict:
    tq = {
        "n": 4,
        "arrows": [(0, 1), (1, 2), (2, 3)],
        "tau": {0: 3, 2: 0, 3: 1},
    }
    analysis = analyze_matching(tq)
    if analysis["full_matching"]["critical_packets"] != [14]:
        raise AssertionError(analysis)
    if analysis["wall_term_count"] != 1 or analysis["wall_charge"] != 1:
        raise AssertionError(analysis)
    terminal = analysis["terms"]["14"]
    projective_mask = sum(1 << x for x in analysis["projectives"])
    core = 14 & ~projective_mask
    eta = terminal["sink_scc_count"] % 2
    wall_part = 14 & projective_mask
    wall_euler_coefficient = (-1) ** wall_part.bit_count()
    relabelling = {x: 3 - x for x in range(4)}
    self_reversal = normalize_tq(
        relabel_tq(tq, relabelling)
    ) == normalize_tq(reverse_tq(tq))
    toggles = {
        str(x): packet_diagnostic(tq, 14 ^ (1 << x)) for x in range(4)
    }
    if any(row["terminal_wall_term"] for row in toggles.values()):
        raise AssertionError(toggles)
    return {
        "tq": tq,
        "translation_incidence_defects": translation_incidence_defects(tq),
        "weakly_connected": weakly_connected(tq),
        "acyclic_binary": True,
        "projectives": analysis["projectives"],
        "terminal_wall_family": analysis["terms"],
        "wall_charge": analysis["wall_charge"],
        "wall_then_characteristic_order": analysis[
            "wall_then_characteristic_order"
        ],
        "matching": analysis["full_matching"],
        "toggle_diagnostics_from_critical_packet": toggles,
        "projective_fiber": {
            "nonwall_core_mask": core,
            "nonwall_core": [x for x in range(4) if core >> x & 1],
            "sink_scc_parity": eta,
            "wall_extensions": [
                [x for x in range(4) if wall_part >> x & 1]
            ],
            "wall_euler_coefficient": wall_euler_coefficient,
            "fiber_signed_charge": (
                (-1) ** (core.bit_count() + eta)
                * wall_euler_coefficient
            ),
        },
        "full_packet_dead_vertices": list(dead_vertices(tq, 15)),
        "passes_A0_A4": a0_a4_acyclic_binary(tq),
        "positive_additivity_obstruction": {
            "mesh_vertex": 0,
            "translate": 3,
            "incoming_middle": [],
            "equation": "h(0)+h(3)=0",
            "reason": "impossible for a strictly positive additive function",
        },
        "reversal_relabelling": relabelling,
        "self_reversal_verified": self_reversal,
    }


def write_summary(payload: dict) -> None:
    rows = [
        "| n | exact connected | wall terms occur | projective residue | full residue | nonzero wall charge | A0-A4 | A0-A4 wall terms | A0-A4 full residue |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["exhaustive_rows"]:
        rows.append(
            "| {n} | {connected_presentations} | {with_wall_terms} | "
            "{projective_residue_nonempty} | {full_residue_nonempty} | "
            "{nonzero_wall_charge} | {A0_A4} | {A0_A4_with_wall_terms} | "
            "{A0_A4_full_residue_nonempty} |".format(**row)
        )
    coverage_rows = [
        "| n | forward full coverage | wall terms occur | projective residue | nonzero wall-fiber kappa |",
        "|---:|---:|---:|---:|---:|",
    ]
    for row in payload["exhaustive_rows"]:
        coverage_rows.append(
            "| {n} | {forward_full_coverage} | "
            "{forward_full_coverage_with_wall_terms} | "
            "{forward_full_coverage_projective_residue_nonempty} | "
            "{forward_full_coverage_nonzero_wall_fiber_kappa} |".format(**row)
        )
    forward_coverage_total = sum(
        row["forward_full_coverage"] for row in payload["exhaustive_rows"]
    )
    lines = [
        "# Terminal wall-priority perfectness counterexample",
        "",
        "Date: 2026-07-15",
        "",
        "Command:",
        "",
        "```bash",
        payload["command"],
        "```",
        "",
        "The connected acyclic binary exact translation-incidence presentation",
        "",
        "```text",
        "0 -> 1 -> 2 -> 3,",
        "tau(0)=3, tau(2)=0, tau(3)=1",
        "```",
        "",
        "has projective wall `{1}` and exactly one terminal wall packet",
        "`C={1,2,3}`.  It has `Dead(C)={3}`, one sink SCC `{3}`, and signed",
        "charge `+1`.  The wall-priority characteristic order is `1,3,0,2`,",
        "but no one-coordinate toggle of `C` is another terminal wall packet.",
        "The staged matching therefore has the singleton critical residue `{C}`.",
        "",
        "The exact projective-fiber coefficient is `kappa=-1` for nonwall core",
        "`{2,3}` and sink-SCC parity one; after the universal sign factor its",
        "fiber charge is `+1`.  Reversal is isomorphic under `i -> 3-i`, so this",
        "residue is reversal-paired rather than internally cancellable.",
        "",
        "The witness is not asserted to be an AR quiver: the full packet has",
        "dead vertices `{0,3}`, so it fails the A0-A4 full-coverage tier.  It is",
        "also incompatible with positive additivity: the empty mesh at `0` with",
        "`tau(0)=3` would force `h(0)+h(3)=0`.  It is therefore",
        "an exact translation-incidence counterexample to universal matching",
        "perfectness, not an algebra or OP counterexample.",
        "",
        "## Exhaustive topologically labelled sector",
        "",
        *rows,
        "",
        "The first failure has four vertices.  Every A0-A4 presentation through",
        "six vertices still has a perfect wall-priority full-characteristic",
        "matching; that bounded fact is evidence only, not a theorem.",
        "",
        "## Forward-full-coverage discriminator",
        "",
        "Forward full coverage means exactly that the full packet has no dead",
        "vertex on the displayed orientation.  It imposes neither reverse full",
        "coverage nor the no-transitive-triangle condition.",
        "",
        *coverage_rows,
        "",
        f"All `{forward_coverage_total:,}` forward-full-coverage presentations in",
        "the displayed scope cancel",
        "already at the projective stage; all their wall-fiber kappa coefficients",
        "vanish.  This is a bounded exact discriminator, not an unbounded theorem",
        "and not a realizability claim.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=6)
    args = parser.parse_args()
    if not 2 <= args.max_n <= 6:
        raise ValueError("the permanent exact scope is 2 <= max-n <= 6")
    certificate = focused_certificate()
    rows = [exhaustive_row(n) for n in range(2, args.max_n + 1)]
    first = next(
        (row["first_full_residue"] for row in rows if row["first_full_residue"]),
        None,
    )
    if args.max_n >= 4:
        if first is None or normalize_tq(first["tq"]) != normalize_tq(
            certificate["tq"]
        ):
            raise AssertionError(("unexpected first counterexample", first))
    expected_presentations = {2: 2, 3: 12, 4: 156, 5: 3942, 6: 180498}
    expected_a0_a4 = {2: 1, 3: 4, 4: 26, 5: 296, 6: 5193}
    for row in rows:
        n = row["n"]
        if row["connected_presentations"] != expected_presentations[n]:
            raise AssertionError(("presentation count changed", row))
        if row["A0_A4"] != expected_a0_a4[n]:
            raise AssertionError(("A0-A4 count changed", row))
        if row["A0_A4_full_residue_nonempty"]:
            raise AssertionError(("A0-A4 perfectness failed", row))
    if args.max_n == 6:
        coverage_totals = {
            key: sum(row[key] for row in rows)
            for key in (
                "forward_full_coverage",
                "forward_full_coverage_with_wall_terms",
                "forward_full_coverage_projective_residue_nonempty",
                "forward_full_coverage_nonzero_wall_fiber_kappa",
            )
        }
        if coverage_totals != {
            "forward_full_coverage": 33674,
            "forward_full_coverage_with_wall_terms": 136,
            "forward_full_coverage_projective_residue_nonempty": 0,
            "forward_full_coverage_nonzero_wall_fiber_kappa": 0,
        }:
            raise AssertionError(("forward-coverage discriminator changed", coverage_totals))
    payload = {
        "name": "terminal_wall_priority_counterexample",
        "date": "2026-07-15",
        "command": COMMAND if args.max_n == 6 else COMMAND.replace("6", str(args.max_n)),
        "scope": (
            "Focused four-vertex certificate, plus exhaustive connected acyclic "
            "binary exact translation-incidence presentations with topological "
            f"labelling for 2 <= n <= {args.max_n}."
        ),
        "conventions": {
            "zone": "C union all one-step predecessors of C",
            "terminal": (
                "full zone, projective-wall contact, every sink SCC contains "
                "death, and no nonsink SCC contains death"
            ),
            "charge": "(-1)^(|C| + number of sink SCCs)",
            "matching": (
                "projective coordinates first, then inverse-tau characteristics; "
                "pair only terminal packets of equal sink-SCC parity"
            ),
        },
        "focused_counterexample": certificate,
        "exhaustive_rows": rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    write_summary(payload)
    print(
        json.dumps(
            {
                "first_counterexample_n": first["tq"]["n"] if first else None,
                "critical_packets": certificate["matching"]["critical_packets"],
                "wall_charge": certificate["wall_charge"],
                "exhaustive_presentations": sum(
                    row["connected_presentations"] for row in rows
                ),
                "A0_A4_failures": sum(
                    row["A0_A4_full_residue_nonempty"] for row in rows
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

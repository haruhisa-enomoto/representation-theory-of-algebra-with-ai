"""Verify a cyclic positive-additive obstruction to source-SCC wall cancellation.

This is a fixed four-vertex certificate, not a census and not an AR
realizability claim.  It checks exact translation incidence, a strictly
positive additive function, termination of every factor ladder, forward full
coverage, terminal wall charge, wall-fiber kappa, and reversal.

Run from the repository root:

    uv run python experiments/op-invariance/terminal_cyclic_source_scc_obstruction.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/terminal_cyclic_source_scc_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/terminal_cyclic_source_scc_obstruction.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_cyclic_source_scc_obstruction.py"
)

TQ = {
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
POSITIVE_ADDITIVE = [1, 2, 1, 2]
REVERSAL_ISOMORPHISM = {0: 2, 1: 1, 2: 0, 3: 3}


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def incoming(tq: dict) -> list[list[int]]:
    rows = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        rows[target].append(source)
    return rows


def exact_incidence_table(tq: dict) -> list[dict]:
    arrows = Counter(tq["arrows"])
    rows = []
    for x, tx in sorted(tq["tau"].items()):
        incoming_row = [arrows[y, x] for y in range(tq["n"])]
        translated_outgoing = [arrows[tx, y] for y in range(tq["n"])]
        rows.append(
            {
                "x": x,
                "tau_x": tx,
                "incoming_multiplicities": incoming_row,
                "outgoing_multiplicities_from_tau_x": translated_outgoing,
                "equal": incoming_row == translated_outgoing,
            }
        )
    return rows


def reachability(tq: dict, packet: int) -> dict[int, set[int]]:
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


def sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int], list[int]]:
    reach = reachability(tq, packet)
    unseen = set(reach)
    components = []
    while unseen:
        start = min(unseen)
        component = {
            x for x in unseen if x in reach[start] and start in reach[x]
        }
        components.append(component)
        unseen -= component
    component_of = {
        x: position
        for position, component in enumerate(components)
        for x in component
    }
    sources = []
    sinks = []
    for position, component in enumerate(components):
        has_incoming = any(
            component_of[source] != position
            for source, target in tq["arrows"]
            if target in component and packet >> source & 1
        )
        has_outgoing = any(
            component_of[target] != position
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        )
        if not has_incoming:
            sources.append(position)
        if not has_outgoing:
            sinks.append(position)
    return components, sources, sinks


def dead_vertices(tq: dict, packet: int) -> tuple[tuple[int, ...], dict[str, list]]:
    """Return dead vertices and exact positive-part ladder traces."""
    vertices = [x for x in range(tq["n"]) if packet >> x & 1]
    if not vertices:
        return (), {}
    index = {x: position for position, x in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming_rows = incoming(tq)
    theta_rows = []
    tau_rows = []
    for x in vertices:
        row = Counter(index[y] for y in incoming_rows[x] if y in vertex_set)
        theta_rows.append(tuple(sorted(row.items())))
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
    traces = {}
    for start, x in enumerate(vertices):
        if start in projective_positions:
            continue
        older = [0] * len(vertices)
        older[start] = 1
        current = theta(older)
        trace = [[older[position] for position in range(len(vertices))], current[:]]
        reached = any(current[position] for position in projective_positions)
        seen = set()
        while not reached and any(current):
            state = (tuple(older), tuple(current))
            if state in seen:
                raise RuntimeError(("nonterminating factor ladder", packet, x, state))
            seen.add(state)
            following = [
                max(0, left - right)
                for left, right in zip(theta(current), translate(older))
            ]
            older, current = current, following
            trace.append(current[:])
            reached = any(current[position] for position in projective_positions)
        if not reached:
            dead.append(x)
        traces[str(x)] = [
            {str(vertices[position]): value for position, value in enumerate(vector) if value}
            for vector in trace
        ]
    return tuple(dead), traces


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def diagnostic(tq: dict, packet: int) -> dict:
    full = (1 << tq["n"]) - 1
    projectives = set(range(tq["n"])) - set(tq["tau"])
    dead, traces = dead_vertices(tq, packet)
    dead_set = set(dead)
    components, _, sink_positions = sccs(tq, packet)
    component_of = {
        x: position
        for position, component in enumerate(components)
        for x in component
    }
    admissible = bool(dead) and all(
        dead_set & components[position] for position in sink_positions
    ) and all(component_of[x] in sink_positions for x in dead)
    mu = (-1) ** len(sink_positions) if admissible else 0
    wall = any(packet >> x & 1 for x in projectives)
    terminal = bool(mu and zone(tq, packet) == full)
    return {
        "packet_mask": packet,
        "packet": [x for x in range(tq["n"]) if packet >> x & 1],
        "dead": list(dead),
        "sink_sccs": [sorted(components[position]) for position in sink_positions],
        "sink_scc_count": len(sink_positions),
        "full_zone": zone(tq, packet) == full,
        "wall_containing": wall,
        "mu": mu,
        "terminal": terminal,
        "signed_charge": mu * (-1) ** packet.bit_count() if terminal else 0,
        "ladder_traces": traces,
    }


def scan(tq: dict) -> dict:
    rows = [diagnostic(tq, packet) for packet in range(1 << tq["n"])]
    good = [row for row in rows if not row["dead"]]
    profile = [0] * (tq["n"] + 1)
    for row in good:
        profile[tq["n"] - len(row["packet"])] += 1
    terminal = [row for row in rows if row["terminal"]]
    wall = [row for row in terminal if row["wall_containing"]]
    wall_free = [row for row in terminal if not row["wall_containing"]]
    projective_mask = sum(
        1 << x for x in range(tq["n"]) if x not in tq["tau"]
    )
    fibers: dict[tuple[int, int], list[int]] = defaultdict(list)
    for row in wall:
        fibers[(row["packet_mask"] & ~projective_mask, row["sink_scc_count"] % 2)].append(
            row["packet_mask"] & projective_mask
        )
    kappa = [
        {
            "nonwall_core_mask": core,
            "nonwall_core": [x for x in range(tq["n"]) if core >> x & 1],
            "sink_parity": parity,
            "wall_extension_masks": sorted(extensions),
            "kappa": sum((-1) ** extension.bit_count() for extension in extensions),
        }
        for (core, parity), extensions in sorted(fibers.items())
    ]
    legal_edges = []
    by_mask = {row["packet_mask"]: row for row in wall}
    for lower, row in sorted(by_mask.items()):
        for x in range(tq["n"]):
            if lower >> x & 1:
                continue
            upper = lower | (1 << x)
            if upper in by_mask and (
                row["sink_scc_count"] - by_mask[upper]["sink_scc_count"]
            ) % 2 == 0:
                legal_edges.append([lower, upper, x])
    lp_minus_one = sum(value * (-1) ** rank for rank, value in enumerate(profile))
    return {
        "projectives": [x for x in range(tq["n"]) if x not in tq["tau"]],
        "full_packet_dead": list(dead_vertices(tq, (1 << tq["n"]) - 1)[0]),
        "all_packet_ladders_terminate": True,
        "good_packet_masks": [row["packet_mask"] for row in good],
        "profile_kept_size": profile,
        "profile_at_minus_one": lp_minus_one,
        "terminal_terms": terminal,
        "wall_term_masks": [row["packet_mask"] for row in wall],
        "wall_charge": sum(row["signed_charge"] for row in wall),
        "wall_free_charge": sum(row["signed_charge"] for row in wall_free),
        "wall_fiber_kappa": kappa,
        "legal_wall_toggle_edges": legal_edges,
    }


def additive_table(tq: dict, h: list[int]) -> list[dict]:
    rows = incoming(tq)
    return [
        {
            "x": x,
            "tau_x": tx,
            "h_x_plus_h_tau_x": h[x] + h[tx],
            "incoming_h_sum": sum(h[y] for y in rows[x]),
            "equal": h[x] + h[tx] == sum(h[y] for y in rows[x]),
        }
        for x, tx in sorted(tq["tau"].items())
    ]


def transitive_triangles(tq: dict) -> list[list[int]]:
    arrows = set(tq["arrows"])
    return sorted(
        [u, v, w]
        for u, v in arrows
        for a, w in arrows
        if a == v and len({u, v, w}) == 3 and (u, w) in arrows
    )


def two_cycle_diagnostics(tq: dict) -> list[dict]:
    arrows = set(tq["arrows"])
    image = set(tq["tau"].values())
    answer = []
    for u, v in sorted(arrows):
        if u >= v or (v, u) not in arrows:
            continue
        answer.append(
            {
                "vertices": [u, v],
                "one_endpoint_tau_fixed": (
                    tq["tau"].get(u) == u or tq["tau"].get(v) == v
                ),
                "both_projective": u not in tq["tau"] and v not in tq["tau"],
                "both_injective": u not in image and v not in image,
            }
        )
    return answer


def mapped_tq(tq: dict, rho: dict[int, int]) -> dict:
    return {
        "n": tq["n"],
        "arrows": sorted((rho[x], rho[y]) for x, y in tq["arrows"]),
        "tau": {rho[x]: rho[tx] for x, tx in tq["tau"].items()},
    }


def main() -> None:
    reverse = reverse_tq(TQ)
    incidence = exact_incidence_table(TQ)
    additive = additive_table(TQ, POSITIVE_ADDITIVE)
    full = (1 << TQ["n"]) - 1
    components, source_positions, _ = sccs(TQ, full)
    q_scan = scan(TQ)
    s_scan = scan(reverse)
    mapped = mapped_tq(TQ, REVERSAL_ISOMORPHISM)
    reverse_normalized = {
        "n": reverse["n"],
        "arrows": sorted(reverse["arrows"]),
        "tau": dict(sorted(reverse["tau"].items())),
    }
    mapped_normalized = {
        "n": mapped["n"],
        "arrows": mapped["arrows"],
        "tau": dict(sorted(mapped["tau"].items())),
    }

    assert len(TQ["arrows"]) == len(set(TQ["arrows"]))
    assert all(x != y for x, y in TQ["arrows"])
    assert len(set(TQ["tau"].values())) == len(TQ["tau"])
    assert all(row["equal"] for row in incidence)
    assert all(row["equal"] for row in additive)
    assert all(value > 0 for value in POSITIVE_ADDITIVE)
    assert [sorted(components[position]) for position in source_positions] == [[0, 1, 2, 3]]
    assert q_scan["full_packet_dead"] == []
    assert s_scan["full_packet_dead"] == []
    assert q_scan["profile_kept_size"] == [1, 1, 2, 1, 1]
    assert s_scan["profile_kept_size"] == q_scan["profile_kept_size"]
    assert q_scan["wall_term_masks"] == [13, 14]
    assert s_scan["wall_term_masks"] == [11, 13]
    assert q_scan["wall_charge"] == s_scan["wall_charge"] == 2
    assert q_scan["legal_wall_toggle_edges"] == []
    assert s_scan["legal_wall_toggle_edges"] == []
    assert mapped_normalized == reverse_normalized
    two_cycles = two_cycle_diagnostics(TQ)
    assert any(not row["one_endpoint_tau_fixed"] for row in two_cycles)

    payload = {
        "name": "terminal_cyclic_source_scc_obstruction",
        "date": "2026-07-15",
        "command": COMMAND,
        "scope": (
            "Fixed four-vertex connected cyclic binary exact translation-incidence "
            "presentation; this certifies a positive-additive/full-coverage "
            "same-shore terminal obstruction, not AR realizability or OP failure."
        ),
        "conventions": {
            "profile_grading": "kept-set size",
            "projective_wall": "V minus dom(tau)",
            "zone": "packet union all one-step predecessors",
            "terminal_sign": "(-1)^(packet size + sink-SCC count)",
        },
        "tq": TQ,
        "translation_incidence": incidence,
        "tau_injective": True,
        "loop_free_binary": True,
        "positive_additive_function": POSITIVE_ADDITIVE,
        "positive_additivity_checks": additive,
        "source_sccs": [sorted(components[position]) for position in source_positions],
        "forward": q_scan,
        "reverse_tq": reverse,
        "reverse": s_scan,
        "reversal_isomorphism": REVERSAL_ISOMORPHISM,
        "reversal_isomorphism_verified": mapped_normalized == reverse_normalized,
        "transitive_triangles": transitive_triangles(TQ),
        "two_cycle_diagnostics": two_cycles,
        "a0_a4_warning": (
            "Fails the no-transitive-triangle filter and the permitted-two-cycle "
            "filter; no AR realization is asserted."
        ),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    q_wall = [
        row for row in q_scan["terminal_terms"] if row["wall_containing"]
    ]
    s_wall = [
        row for row in s_scan["terminal_terms"] if row["wall_containing"]
    ]
    lines = [
        "# Cyclic source-SCC terminal obstruction",
        "",
        f"Command: `{COMMAND}`",
        "",
        "Conventions: binary loop-free exact translation incidence; projective wall "
        "`V-dom(tau)`; kept-set profile; terminal sign "
        "`(-1)^(|C|+#sinkSCC(C))`.",
        "",
        "The fixed presentation has one source SCC, namely all four vertices, "
        "projective wall `{2}`, forward and reverse full coverage, and positive "
        "additive vector `h=(1,2,1,2)`.",
        "",
        "| side | profile | wall packets | charges | wall charge | legal wall toggles |",
        "|---|---|---|---|---:|---|",
        f"| Q | `{q_scan['profile_kept_size']}` | `{q_scan['wall_term_masks']}` | "
        f"`{[row['signed_charge'] for row in q_wall]}` | {q_scan['wall_charge']} | "
        f"`{q_scan['legal_wall_toggle_edges']}` |",
        f"| S | `{s_scan['profile_kept_size']}` | `{s_scan['wall_term_masks']}` | "
        f"`{[row['signed_charge'] for row in s_wall]}` | {s_scan['wall_charge']} | "
        f"`{s_scan['legal_wall_toggle_edges']}` |",
        "",
        "Every wall-fiber kappa is nonzero on the Q side, so neither the source "
        "projective nor any later single coordinate gives an Euler cylinder. "
        "The involution `0<->2, 1->1, 3->3` identifies the presentation with its "
        "reversal, so reversal balance and the equal profile survive.",
        "",
        "This is an abstract exact-TQ/positive-additive obstruction only.  It has "
        "transitive triangles and a forbidden two-cycle under the current A0--A4 "
        "realizability filters; no algebra or AR realization is claimed.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

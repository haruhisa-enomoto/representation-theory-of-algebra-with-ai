"""Verify the source-projective toggle mechanism for terminal wall charge.

The structural theorem proved in the accompanying note says that a finite
acyclic loop-free exact translation-incidence presentation with a nonempty
incoming middle at every tau-defined vertex has a global sign-reversing
terminal-wall toggle at any graph source.  This script certifies the minimal
empty-mesh obstruction, the first full-coverage paired control, and the same
targeted topologically labelled sector already used by the wall-priority
counterexample experiment.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations, permutations, product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_source_projective_toggle.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_source_projective_toggle.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_source_projective_toggle.py"
)


def partial_injections(n: int):
    vertices = range(n)
    for size in range(n + 1):
        for domain in combinations(vertices, size):
            for image in combinations(vertices, size):
                for ordered_image in permutations(image):
                    yield dict(zip(domain, ordered_image))


def equality_orbits(n: int, tau: dict[int, int]):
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


def forward_orbits(n: int, tau: dict[int, int]):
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


def incoming(tq: dict):
    rows = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        rows[target].append(source)
    return rows


def outgoing(tq: dict):
    rows = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        rows[source].append(target)
    return rows


def reverse_tq(tq: dict):
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def translation_incidence_defects(tq: dict):
    arrows = Counter(tq["arrows"])
    return [
        {
            "x": x,
            "tau_x": tx,
            "y": y,
            "y_to_x": arrows[y, x],
            "tau_x_to_y": arrows[tx, y],
        }
        for x, tx in sorted(tq["tau"].items())
        for y in range(tq["n"])
        if arrows[y, x] != arrows[tx, y]
    ]


def nonempty_meshes(tq: dict) -> bool:
    rows = incoming(tq)
    return all(rows[x] for x in tq["tau"])


def graph_sources(tq: dict):
    rows = incoming(tq)
    return [x for x in range(tq["n"]) if not rows[x]]


def dead_vertices(tq: dict, packet: int):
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

    def theta(vector: list[int]):
        answer = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                answer[source] += coefficient * multiplicity
        return answer

    def translate(vector: list[int]):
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


def induced_reachability(tq: dict, packet: int):
    rows: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            rows[source].append(target)
    answer = {}
    for x in range(tq["n"]):
        if not packet >> x & 1:
            continue
        reached = {x}
        stack = [x]
        while stack:
            for target in rows[stack.pop()]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        answer[x] = reached
    return answer


def sink_sccs(tq: dict, packet: int):
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components = []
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
    sinks = []
    for position, component in enumerate(components):
        if not any(
            component_of[target] != position
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        ):
            sinks.append(position)
    return components, sinks


def zone(tq: dict, packet: int):
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def packet_diagnostic(tq: dict, packet: int):
    full = (1 << tq["n"]) - 1
    projectives = set(range(tq["n"])) - set(tq["tau"])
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
    no_nonsink_dead = all(component_of[x] in sink_positions for x in dead)
    mu = (
        (-1) ** len(sink_positions)
        if dead and every_sink_dead and no_nonsink_dead
        else 0
    )
    terminal = bool(
        mu
        and zone(tq, packet) == full
        and any(packet >> x & 1 for x in projectives)
    )
    return {
        "packet": [x for x in range(tq["n"]) if packet >> x & 1],
        "dead": sorted(dead),
        "sink_sccs": [sorted(components[position]) for position in sink_positions],
        "sink_scc_count": len(sink_positions),
        "mu": mu,
        "full_zone": zone(tq, packet) == full,
        "terminal": terminal,
        "charge": mu * (-1) ** packet.bit_count() if terminal else 0,
    }


def terminal_terms(tq: dict):
    return {
        packet: packet_diagnostic(tq, packet)
        for packet in range(1 << tq["n"])
        if packet_diagnostic(tq, packet)["terminal"]
    }


def forward_full_coverage(tq: dict) -> bool:
    full = (1 << tq["n"]) - 1
    return not dead_vertices(tq, full)


def wall_fiber_kappa(tq: dict, terms: dict[int, dict]):
    projective_mask = sum(
        1 << x for x in range(tq["n"]) if x not in tq["tau"]
    )
    fibers: dict[tuple[int, int], list[int]] = defaultdict(list)
    for packet, diagnostic in terms.items():
        key = (packet & ~projective_mask, diagnostic["sink_scc_count"] % 2)
        fibers[key].append(packet & projective_mask)
    return [
        {
            "nonwall_core": [
                x for x in range(tq["n"]) if core >> x & 1
            ],
            "sink_parity": parity,
            "wall_extensions": [
                [x for x in range(tq["n"]) if wall >> x & 1]
                for wall in sorted(walls)
            ],
            "kappa": sum((-1) ** wall.bit_count() for wall in walls),
        }
        for (core, parity), walls in sorted(fibers.items())
    ]


def source_toggle_certificate(tq: dict):
    defects = translation_incidence_defects(tq)
    if defects:
        raise AssertionError(("translation incidence", defects))
    sources = graph_sources(tq)
    projectives = set(range(tq["n"])) - set(tq["tau"])
    rows = outgoing(tq)
    source_rows = []
    for source in sources:
        source_rows.append(
            {
                "source": source,
                "is_projective": source in projectives,
                "outgoing": rows[source],
                "all_targets_projective": all(
                    target in projectives for target in rows[source]
                ),
            }
        )
    terms = terminal_terms(tq)
    toggle_source = min(sources)
    pairs = []
    failures = []
    for packet, diagnostic in sorted(terms.items()):
        partner = packet ^ (1 << toggle_source)
        if partner not in terms:
            failures.append((packet, partner, "partner not terminal"))
            continue
        partner_row = terms[partner]
        if diagnostic["sink_scc_count"] != partner_row["sink_scc_count"]:
            failures.append((packet, partner, "sink parity changed"))
            continue
        if diagnostic["dead"] != partner_row["dead"]:
            failures.append((packet, partner, "death changed"))
            continue
        if packet < partner:
            pairs.append(
                {
                    "lower_mask": packet,
                    "upper_mask": partner,
                    "lower_packet": diagnostic["packet"],
                    "upper_packet": partner_row["packet"],
                    "dead": diagnostic["dead"],
                    "sink_sccs": diagnostic["sink_sccs"],
                    "charges": [diagnostic["charge"], partner_row["charge"]],
                }
            )
    fibers = wall_fiber_kappa(tq, terms)
    return {
        "n": tq["n"],
        "arrows": tq["arrows"],
        "tau": tq["tau"],
        "nonempty_meshes": nonempty_meshes(tq),
        "forward_full_coverage": forward_full_coverage(tq),
        "sources": source_rows,
        "toggle_source": toggle_source,
        "terminal_term_count": len(terms),
        "terminal_terms": {str(mask): row for mask, row in sorted(terms.items())},
        "toggle_pairs": pairs,
        "toggle_failures": failures,
        "wall_fibers": fibers,
        "all_kappa_zero": all(row["kappa"] == 0 for row in fibers),
    }


def exhaustive_discriminator(n: int):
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
            mesh = nonempty_meshes(tq)
            coverage = forward_full_coverage(tq)
            if coverage and not mesh:
                raise AssertionError(("coverage without nonempty mesh", tq))
            if not mesh:
                continue
            counts["nonempty_mesh_presentations"] += 1
            counts["forward_covered_presentations"] += coverage
            certificate = source_toggle_certificate(tq)
            has_terms = certificate["terminal_term_count"] > 0
            counts["nonempty_mesh_with_wall_terms"] += has_terms
            counts["forward_covered_with_wall_terms"] += coverage and has_terms
            if certificate["toggle_failures"] or not certificate["all_kappa_zero"]:
                counts["source_toggle_failures"] += 1
                if first_failure is None:
                    first_failure = certificate
    return {"n": n, **dict(counts), "first_failure": first_failure}


def render(payload: dict) -> str:
    lines = [
        "# Source-projective toggle for terminal wall charge",
        "",
        f"Date: {payload['date']}",
        "",
        "Command:",
        "",
        "```bash",
        payload["command"],
        "```",
        "",
        "Conventions: connected acyclic binary exact translation-incidence",
        "presentations with topological labelling; terminal charge is",
        "`(-1)^(|C|+#sink SCCs)`.",
        "",
        "The minimal four-vertex residue fails the nonempty-mesh condition:",
        "its graph source `0` is tau-defined. The first forward-covered wall",
        "control has terminal masks `22` and `23`, paired by toggling source",
        "projective `0`; its only wall fiber has `K(z)=z+z^2` and `kappa=0`.",
        "",
        "## Targeted existing sector",
        "",
        "| n | nonempty-mesh | with wall terms | forward-covered | forward-covered with wall terms | source-toggle failures |",
        "|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["exhaustive_rows"]:
        lines.append(
            f"| {row['n']} | {row.get('nonempty_mesh_presentations', 0)} | "
            f"{row.get('nonempty_mesh_with_wall_terms', 0)} | "
            f"{row.get('forward_covered_presentations', 0)} | "
            f"{row.get('forward_covered_with_wall_terms', 0)} | "
            f"{row.get('source_toggle_failures', 0)} |"
        )
    lines.extend(
        [
            "",
            "This is the same bounded topologically labelled sector as the",
            "wall-priority counterexample, used only as a targeted regression",
            "check for the structural source toggle. The proof, not this table,",
            "gives the unbounded acyclic theorem.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    obstruction = {
        "n": 4,
        "arrows": [(0, 1), (1, 2), (2, 3)],
        "tau": {0: 3, 2: 0, 3: 1},
    }
    paired_control = {
        "n": 5,
        "arrows": [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4)],
        "tau": {2: 0, 4: 1},
    }
    obstruction_certificate = source_toggle_certificate(obstruction)
    paired_certificate = source_toggle_certificate(paired_control)
    if obstruction_certificate["nonempty_meshes"]:
        raise AssertionError("minimal obstruction unexpectedly has nonempty meshes")
    if obstruction_certificate["terminal_term_count"] != 1:
        raise AssertionError(obstruction_certificate)
    if not (
        paired_certificate["nonempty_meshes"]
        and paired_certificate["forward_full_coverage"]
        and paired_certificate["terminal_term_count"] == 2
        and not paired_certificate["toggle_failures"]
        and paired_certificate["all_kappa_zero"]
    ):
        raise AssertionError(paired_certificate)

    rows = [exhaustive_discriminator(n) for n in range(2, 7)]
    if any(row.get("source_toggle_failures", 0) for row in rows):
        raise AssertionError("source toggle failed in targeted exact sector")
    totals = {
        key: sum(row.get(key, 0) for row in rows)
        for key in (
            "nonempty_mesh_presentations",
            "nonempty_mesh_with_wall_terms",
            "forward_covered_presentations",
            "forward_covered_with_wall_terms",
            "source_toggle_failures",
        )
    }
    expected = {
        "nonempty_mesh_presentations": 33838,
        "nonempty_mesh_with_wall_terms": 183,
        "forward_covered_presentations": 33674,
        "forward_covered_with_wall_terms": 136,
        "source_toggle_failures": 0,
    }
    if totals != expected:
        raise AssertionError(("targeted totals changed", totals, expected))

    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Focused four- and five-vertex certificates plus the existing "
            "connected acyclic binary exact topological sector through n=6"
        ),
        "minimal_empty_mesh_obstruction": obstruction_certificate,
        "first_forward_covered_wall_pair": paired_certificate,
        "exhaustive_rows": rows,
        "totals": totals,
        "checks": {
            "forward_coverage_implies_nonempty_mesh_in_scope": True,
            "all_nonempty_mesh_presentations_source_toggle": True,
            "all_nonempty_mesh_wall_fibers_have_zero_kappa": True,
            "targeted_totals_match_independent_scratch_discriminator": True,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(render(payload))
    print(json.dumps({"totals": totals, "checks": payload["checks"]}, indent=2))


if __name__ == "__main__":
    main()

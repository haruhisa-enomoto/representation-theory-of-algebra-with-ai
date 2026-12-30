"""Audit the corrected terminal discriminator for Kupisch (2,3,4,3).

This is a single-candidate test.  It reconstructs the exact QPA AR mesh of the
cyclic Nakayama algebra with Kupisch series ``(2,3,4,3)``, then checks only the
corrected terminal-wall discriminator:

* reverse-shore maximal cells with at least two fixed reverse walls;
* the genuine inverse-completed-translation owner map;
* nonsimple owners whose radical branch lies outside the cell directions;
* absence or presence of an arrow-graph source primitive;
* raw completed-translation transport, colored-TQ anti-isomorphisms, and the
  canonical second-step positive-anchor diagnostic.

Run from the repository root with

    uv run python experiments/op-invariance/terminal_nakayama_kupisch_2343.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import networkx as nx

from subcat.armesh import extract_mesh


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_nakayama_kupisch_2343.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_nakayama_kupisch_2343.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_nakayama_kupisch_2343.py"
)
CONFIG = {
    "vertices": ["0", "1", "2", "3"],
    "arrows": [
        ["a", "0", "1"],
        ["b", "1", "2"],
        ["c", "2", "3"],
        ["d", "3", "0"],
    ],
    "mono": [
        ["a", "b"],
        ["b", "c", "d"],
        ["c", "d", "a", "b"],
        ["d", "a", "b"],
    ],
    "bi": [],
}
KUPISCH = (2, 3, 4, 3)
COKUPISCH = (3, 4, 2, 3)
QPA_SOURCES = [
    ROOT / "lib/python/subcat/armesh.py",
    ROOT / "lib/python/subcat/nonsb_op_test.py",
    ROOT / "lib/python/subcat/qpa_pipeline_lib.py",
]


def gap_qpa_versions() -> dict[str, str]:
    program = (
        'Print("GAP ", GAPInfo.Version, "\\n"); '
        'LoadPackage("qpa"); '
        'p:=PackageInfo("qpa"); '
        'Print("QPA ", p[1].Version, "\\n"); QUIT;'
    )
    run = subprocess.run(
        ["gap", "-q", "-c", program],
        check=True,
        capture_output=True,
        text=True,
    )
    rows = {}
    for line in run.stdout.splitlines():
        if line.startswith("GAP ") or line.startswith("QPA "):
            name, version = line.split(maxsplit=1)
            rows[name] = version
    assert set(rows) == {"GAP", "QPA"}
    return rows


def bits(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def submasks(mask: int):
    subset = mask
    while True:
        yield subset
        if subset == 0:
            return
        subset = (subset - 1) & mask


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(
        1 << mapping[vertex]
        for vertex in mapping
        if mask >> vertex & 1
    )


def counter_rows(counter: Counter) -> list[dict]:
    return [
        {"mask": mask, "coefficient": coefficient}
        for mask, coefficient in sorted(counter.items())
        if coefficient
    ]


def dihedral_orbit(sequence: tuple[int, ...]) -> list[list[int]]:
    rows = set()
    for source in (sequence, tuple(reversed(sequence))):
        for shift in range(len(source)):
            rows.add(source[shift:] + source[:shift])
    return [list(row) for row in sorted(rows)]


def canonical_index(top: int, length: int) -> int:
    if length == KUPISCH[top]:
        return top
    if length == 1:
        return 4 + top
    extras = {(1, 2): 8, (2, 2): 9, (2, 3): 10, (3, 2): 11}
    if (top, length) in extras:
        return extras[top, length]
    raise AssertionError((top, length))


def canonical_module_name(index: int) -> str:
    if index < 4:
        return f"P_{index}=M({index},{KUPISCH[index]})"
    if index < 8:
        return f"S_{index - 4}=M({index - 4},1)"
    labels = {8: (1, 2), 9: (2, 2), 10: (2, 3), 11: (3, 2)}
    top, length = labels[index]
    return f"M({top},{length})"


def canonicalize_mesh(mesh: dict) -> tuple[dict, dict[int, int]]:
    mapping = {}
    labels = {}
    for qpa_index in range(int(mesh["n"])):
        top_vector = list(mesh["tops"][qpa_index])
        assert sum(top_vector) == 1
        top = top_vector.index(1)
        length = int(mesh["lens"][qpa_index])
        target = canonical_index(top, length)
        mapping[qpa_index] = target
        labels[target] = {"top": top, "length": length}
    assert set(mapping.values()) == set(range(12))

    canonical = {
        "n": 12,
        "lens": {mapping[x]: int(value) for x, value in mesh["lens"].items()},
        "proj": {mapping[x]: bool(value) for x, value in mesh["proj"].items()},
        "inj": {mapping[x]: bool(value) for x, value in mesh["inj"].items()},
        "tau": {
            mapping[source]: mapping[target]
            for source, target in mesh["tau"].items()
        },
        "mid": {
            mapping[target]: [mapping[source] for source in sources]
            for target, sources in mesh["mid"].items()
        },
        "radp": {
            mapping[target]: [mapping[source] for source in sources]
            for target, sources in mesh["radp"].items()
        },
        "module_labels": {
            str(index): {"name": canonical_module_name(index), **labels[index]}
            for index in range(12)
        },
    }
    return canonical, mapping


def translation_quiver(mesh: dict) -> dict:
    arrows = []
    for target in range(int(mesh["n"])):
        sources = (
            mesh["radp"][target] if mesh["proj"][target] else mesh["mid"][target]
        )
        arrows.extend((int(source), target) for source in sources)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {
            int(source): int(target) for source, target in mesh["tau"].items()
        },
    }


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def normalized_tq(tq: dict) -> tuple:
    return tuple(sorted(tq["arrows"])), tuple(sorted(tq["tau"].items()))


def relabel_tq(tq: dict, mapping: dict[int, int]) -> dict:
    return {
        "n": tq["n"],
        "arrows": [
            (mapping[source], mapping[target])
            for source, target in tq["arrows"]
        ],
        "tau": {
            mapping[source]: mapping[target]
            for source, target in tq["tau"].items()
        },
    }


def exact_translation_incidence(tq: dict) -> bool:
    multiplicity = Counter(tq["arrows"])
    return all(
        multiplicity[(source, target)]
        == multiplicity[(tq["tau"][target], source)]
        for target in tq["tau"]
        for source in range(tq["n"])
    )


def graph_sources(tq: dict) -> list[int]:
    return sorted(set(range(tq["n"])) - {target for _, target in tq["arrows"]})


def dead_vertices(tq: dict, packet: int) -> tuple[int, ...]:
    """Positive-part factor-ladder deaths inside one killed packet."""
    vertices = bits(packet, tq["n"])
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
        row = Counter(
            index[source] for source in incoming[vertex] if source in vertex_set
        )
        theta_rows.append(tuple(row.items()))
        translate = tq["tau"].get(vertex)
        tau_rows.append(index[translate] if row and translate in vertex_set else None)
    projective_positions = {
        index[vertex] for vertex in vertices if vertex not in tq["tau"]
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
            reached = any(
                previous_one[position] for position in projective_positions
            )
        if not reached:
            dead.append(vertex)
    return tuple(dead)


def induced_reachability(tq: dict, packet: int) -> dict[int, set[int]]:
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            outgoing[source].append(target)
    answer = {}
    for start in bits(packet, tq["n"]):
        reached = {start}
        stack = [start]
        while stack:
            for target in outgoing[stack.pop()]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        answer[start] = reached
    return answer


def sink_sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int]]:
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components = []
    while unseen:
        start = min(unseen)
        component = {
            vertex
            for vertex in unseen
            if vertex in reachability[start] and start in reachability[vertex]
        }
        components.append(component)
        unseen -= component
    component_of = {
        vertex: position
        for position, component in enumerate(components)
        for vertex in component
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


def terminal_terms(tq: dict, *, require_wall: bool) -> dict[int, dict]:
    full = (1 << tq["n"]) - 1
    projective_mask = sum(
        1 << vertex for vertex in set(range(tq["n"])) - set(tq["tau"])
    )
    answer = {}
    for packet in range(1 << tq["n"]):
        if zone(tq, packet) != full:
            continue
        if require_wall and not packet & projective_mask:
            continue
        dead = set(dead_vertices(tq, packet))
        if not dead:
            continue
        components, sink_positions = sink_sccs(tq, packet)
        component_of = {
            vertex: position
            for position, component in enumerate(components)
            for vertex in component
        }
        if any(not (dead & components[position]) for position in sink_positions):
            continue
        if any(component_of[vertex] not in sink_positions for vertex in dead):
            continue
        mu = (-1) ** len(sink_positions)
        answer[packet] = {
            "packet_mask": packet,
            "vertices": bits(packet, tq["n"]),
            "dead": sorted(dead),
            "sink_sccs": [
                sorted(components[position]) for position in sink_positions
            ],
            "sink_scc_count": len(sink_positions),
            "signed_charge": mu * (-1) ** packet.bit_count(),
        }
    return answer


def maximal_alternating_cells(terms: dict[int, dict], n: int) -> list[dict]:
    coefficients = {
        packet: int(row["signed_charge"]) for packet, row in terms.items()
    }
    full = (1 << n) - 1
    candidates = []
    for base, base_sign in coefficients.items():
        available = full ^ base
        for directions in submasks(available):
            if all(
                coefficients.get(base | subset)
                == base_sign * (-1) ** subset.bit_count()
                for subset in submasks(directions)
            ):
                candidates.append((base, base | directions, directions, base_sign))
    maximal = [
        row
        for row in candidates
        if not any(
            row != other
            and other[0] & row[0] == other[0]
            and row[1] & other[1] == row[1]
            for other in candidates
        )
    ]
    return [
        {
            "base": base,
            "top": top,
            "directions_mask": directions,
            "directions": bits(directions, n),
            "dimension": directions.bit_count(),
            "base_sign": sign,
        }
        for base, top, directions, sign in sorted(maximal)
    ]


def cell_current(cell: dict) -> Counter:
    return Counter(
        {
            cell["base"] | subset: cell["base_sign"]
            * (-1) ** subset.bit_count()
            for subset in submasks(cell["directions_mask"])
        }
    )


def branch_rows(tq: dict, projectives: list[int]) -> dict[int, list[int]]:
    incoming: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
    return {projective: sorted(incoming[projective]) for projective in projectives}


def apply_branch(
    current: Counter, projective: int, branches: dict[int, list[int]]
) -> Counter:
    answer = Counter()
    for mask, coefficient in current.items():
        assert mask >> projective & 1
        reduced = mask & ~(1 << projective)
        for target in branches[projective]:
            answer[reduced | (1 << target)] += coefficient
    return Counter({mask: value for mask, value in answer.items() if value})


def terminal_transport(
    source_terms: dict[int, dict],
    target_terms: dict[int, dict],
    mapping: dict[int, int],
) -> dict:
    rows = []
    for source, source_row in sorted(source_terms.items()):
        target = map_mask(source, mapping)
        target_row = target_terms.get(target)
        rows.append(
            {
                "source": source,
                "target": target,
                "source_charge": source_row["signed_charge"],
                "target_charge": (
                    None if target_row is None else target_row["signed_charge"]
                ),
                "target_is_terminal": target_row is not None,
                "charge_preserved": bool(
                    target_row is not None
                    and target_row["signed_charge"]
                    == source_row["signed_charge"]
                ),
            }
        )
    targets = {row["target"] for row in rows}
    return {
        "source_count": len(source_terms),
        "target_count": len(target_terms),
        "image_in_target_count": sum(row["target_is_terminal"] for row in rows),
        "charge_preserved_count": sum(row["charge_preserved"] for row in rows),
        "bijection": targets == set(target_terms),
        "all_charges_preserved": all(row["charge_preserved"] for row in rows),
        "rows": rows,
    }


def relay_audit(
    tq: dict,
    total_tau: dict[int, int],
    q_terms: dict[int, dict],
    s_terms: dict[int, dict],
) -> dict:
    positive_sources = [
        mask
        for mask, row in sorted(q_terms.items())
        if row["signed_charge"] == 1
    ]
    anchors = []
    selected = []
    for source_plus in positive_sources:
        target_plus = map_mask(source_plus, total_tau)
        if (
            target_plus not in s_terms
            or s_terms[target_plus]["signed_charge"] != 1
        ):
            continue
        tests = []
        valid = []
        for source_minus, minus_row in sorted(q_terms.items()):
            difference = source_plus ^ source_minus
            if minus_row["signed_charge"] != -1 or difference.bit_count() != 1:
                continue
            toggle = difference.bit_length() - 1
            raw_coordinate = total_tau[toggle]
            raw_minus = map_mask(source_minus, total_tau)
            test = {
                "source_minus": source_minus,
                "source_toggle_vertex": toggle,
                "raw_image_coordinate": raw_coordinate,
                "raw_target_minus": raw_minus,
                "raw_target_is_negative_terminal": bool(
                    raw_minus in s_terms
                    and s_terms[raw_minus]["signed_charge"] == -1
                ),
            }
            if raw_coordinate not in tq["tau"]:
                test["relay_status"] = "tau_undefined_at_raw_coordinate"
            else:
                relayed_coordinate = tq["tau"][raw_coordinate]
                relayed_target = target_plus ^ (1 << relayed_coordinate)
                valid_relay = bool(
                    relayed_target in s_terms
                    and s_terms[relayed_target]["signed_charge"] == -1
                )
                test.update(
                    {
                        "relayed_coordinate": relayed_coordinate,
                        "relayed_target_minus": relayed_target,
                        "relay_status": "valid" if valid_relay else "not_terminal",
                    }
                )
                if valid_relay:
                    valid.append(test)
            tests.append(test)
        anchors.append(
            {
                "source_plus": source_plus,
                "target_plus": target_plus,
                "adjacent_negative_tests": tests,
                "valid_relay_count": len(valid),
            }
        )
        if len(valid) == 1:
            row = valid[0]
            selected.append(
                {
                    "source_plus": source_plus,
                    "source_minus": row["source_minus"],
                    "source_toggle_vertex": row["source_toggle_vertex"],
                    "target_plus": target_plus,
                    "raw_image_coordinate": row["raw_image_coordinate"],
                    "raw_target_minus": row["raw_target_minus"],
                    "relayed_coordinate": row["relayed_coordinate"],
                    "target_minus": row["relayed_target_minus"],
                    "formula": "rho(x)=tau(hat_tau(x))",
                }
            )
    return {
        "positive_source_count": len(positive_sources),
        "charge_preserving_raw_anchor_count": len(anchors),
        "anchors": anchors,
        "unique_second_step_relay_count": len(selected),
        "unique_second_step_relays": selected,
        "source_reserved_masks": sorted(
            {
                mask
                for row in selected
                for mask in (row["source_minus"], row["source_plus"])
            }
        ),
        "target_reserved_masks": sorted(
            {
                mask
                for row in selected
                for mask in (row["target_minus"], row["target_plus"])
            }
        ),
    }


def colored_tq_anti_isomorphisms(tq: dict) -> list[dict[int, int]]:
    def graph(source: dict) -> nx.MultiDiGraph:
        answer = nx.MultiDiGraph()
        answer.add_nodes_from(range(source["n"]))
        for source_vertex, target_vertex in source["arrows"]:
            answer.add_edge(source_vertex, target_vertex, relation="arrow")
        for source_vertex, target_vertex in source["tau"].items():
            answer.add_edge(source_vertex, target_vertex, relation="tau")
        return answer

    matcher = nx.algorithms.isomorphism.MultiDiGraphMatcher(
        graph(tq),
        graph(reverse_tq(tq)),
        edge_match=nx.algorithms.isomorphism.categorical_multiedge_match(
            "relation", None
        ),
    )
    return [
        dict(sorted(mapping.items())) for mapping in matcher.isomorphisms_iter()
    ]


def owner_audit(
    cell: dict,
    reverse_walls: list[int],
    inverse_total_tau: dict[int, int],
    inverse_nu: dict[int, int],
    mesh: dict,
    branches: dict[int, list[int]],
) -> dict:
    fixed_walls = [
        wall for wall in reverse_walls if cell["base"] >> wall & 1
    ]
    mapped_base = map_mask(cell["base"], inverse_total_tau)
    mapped_directions = map_mask(cell["directions_mask"], inverse_total_tau)
    current = cell_current(
        {
            "base": mapped_base,
            "directions_mask": mapped_directions,
            "base_sign": cell["base_sign"],
        }
    )
    owner_rows = []
    currents = []
    for wall in fixed_walls:
        owner = inverse_nu[wall]
        assert inverse_total_tau[wall] == owner
        assert mapped_base >> owner & 1
        image = apply_branch(current, owner, branches)
        branch = branches[owner]
        outside = [
            target for target in branch if not mapped_directions >> target & 1
        ]
        row = {
            "reverse_wall": wall,
            "original_owner": owner,
            "owner_length": mesh["lens"][owner],
            "owner_is_nonsimple": mesh["lens"][owner] > 1,
            "owner_fixed_in_pulled_back_base": True,
            "radical_branches": branch,
            "branches_outside_directions": outside,
            "branches_fixed_in_base": [
                target for target in branch if mapped_base >> target & 1
            ],
            "radical_direction_absorption": not bool(outside),
            "branch_current_nonzero": bool(image),
            "branch_current": counter_rows(image),
        }
        owner_rows.append(row)
        currents.append(image)
    survives = all(
        row["owner_is_nonsimple"]
        and row["branches_outside_directions"]
        and row["branch_current_nonzero"]
        for row in owner_rows
    )
    supports = [set(current) for current in currents]
    return {
        **cell,
        "fixed_reverse_walls": fixed_walls,
        "pulled_back_base": mapped_base,
        "pulled_back_directions_mask": mapped_directions,
        "pulled_back_directions": bits(mapped_directions, 12),
        "owners": owner_rows,
        "every_fixed_owner_survives": survives,
        "owner_branch_currents_pairwise_distinct": all(
            currents[left] != currents[right]
            for left in range(len(currents))
            for right in range(left + 1, len(currents))
        ),
        "owner_branch_supports_pairwise_disjoint": all(
            not (supports[left] & supports[right])
            for left in range(len(supports))
            for right in range(left + 1, len(supports))
        ),
    }


def main() -> None:
    backend_versions = gap_qpa_versions()
    raw_mesh = extract_mesh(CONFIG, timeout=180)
    assert raw_mesh is not None
    assert int(raw_mesh["n"]) == 12
    mesh, qpa_to_canonical = canonicalize_mesh(raw_mesh)

    expected_lengths = {
        0: 2,
        1: 3,
        2: 4,
        3: 3,
        4: 1,
        5: 1,
        6: 1,
        7: 1,
        8: 2,
        9: 2,
        10: 3,
        11: 2,
    }
    expected_tau = {4: 5, 5: 6, 6: 7, 7: 4, 8: 9, 9: 11, 10: 3, 11: 0}
    expected_mid = {
        4: [0],
        5: [8],
        6: [9],
        7: [11],
        8: [1, 6],
        9: [7, 10],
        10: [2, 11],
        11: [3, 4],
    }
    expected_radp = {0: [5], 1: [9], 2: [3], 3: [0]}
    assert mesh["lens"] == expected_lengths
    assert mesh["proj"] == {index: index < 4 for index in range(12)}
    assert mesh["inj"] == {
        index: index in {1, 2, 8, 10} for index in range(12)
    }
    assert mesh["tau"] == expected_tau
    assert {
        target: sorted(sources) for target, sources in mesh["mid"].items()
    } == expected_mid
    assert mesh["radp"] == expected_radp

    tq = translation_quiver(mesh)
    reverse = reverse_tq(tq)
    assert exact_translation_incidence(tq)
    assert exact_translation_incidence(reverse)
    projectives = sorted(set(range(12)) - set(tq["tau"]))
    injectives = sorted(set(range(12)) - set(tq["tau"].values()))
    reverse_projectives = sorted(set(range(12)) - set(reverse["tau"]))
    assert projectives == [0, 1, 2, 3]
    assert injectives == reverse_projectives == [1, 2, 8, 10]
    branches = branch_rows(tq, projectives)
    assert branches == expected_radp
    assert graph_sources(tq) == graph_sources(reverse) == []

    # I_0=M(2,3), I_1=P_2, I_2=M(1,2), I_3=P_1.
    nu = {0: 10, 1: 2, 2: 8, 3: 1}
    inverse_nu = {target: source for source, target in nu.items()}
    assert [mesh["lens"][nu[p]] for p in projectives] == list(COKUPISCH)
    total_tau = {**tq["tau"], **nu}
    inverse_total_tau = {target: source for source, target in total_tau.items()}
    assert set(total_tau) == set(total_tau.values()) == set(range(12))
    assert all(inverse_total_tau[wall] == inverse_nu[wall] for wall in injectives)
    orbit = dihedral_orbit(KUPISCH)
    assert list(COKUPISCH) not in orbit

    all_terms = {
        "Q": terminal_terms(tq, require_wall=False),
        "S": terminal_terms(reverse, require_wall=False),
    }
    wall_terms = {
        "Q": terminal_terms(tq, require_wall=True),
        "S": terminal_terms(reverse, require_wall=True),
    }
    assert len(all_terms["Q"]) == len(wall_terms["Q"]) == 32
    assert len(all_terms["S"]) == len(wall_terms["S"]) == 28
    assert set(all_terms["Q"]) == set(wall_terms["Q"])
    assert set(all_terms["S"]) == set(wall_terms["S"])
    assert sum(row["signed_charge"] for row in wall_terms["Q"].values()) == 0
    assert sum(row["signed_charge"] for row in wall_terms["S"].values()) == 0

    cells = {
        shore: maximal_alternating_cells(wall_terms[shore], 12)
        for shore in ("Q", "S")
    }
    assert len(cells["Q"]) == 9
    assert len(cells["S"]) == 8
    multi_reverse = [
        cell
        for cell in cells["S"]
        if sum(cell["base"] >> wall & 1 for wall in reverse_projectives) >= 2
    ]
    assert [
        (cell["base"], tuple(cell["directions"])) for cell in multi_reverse
    ] == [
        (2987, (2, 4, 6)),
        (2987, (4, 6, 10)),
        (3883, (4, 6, 7)),
        (3945, (1, 4, 7)),
        (3945, (2, 4, 7)),
    ]
    audited_cells = [
        owner_audit(
            cell,
            reverse_projectives,
            inverse_total_tau,
            inverse_nu,
            mesh,
            branches,
        )
        for cell in multi_reverse
    ]
    surviving_cells = [
        cell for cell in audited_cells if cell["every_fixed_owner_survives"]
    ]
    absorbed_cells = [
        cell for cell in audited_cells if not cell["every_fixed_owner_survives"]
    ]
    assert [
        (cell["base"], tuple(cell["directions"])) for cell in surviving_cells
    ] == [(2987, (2, 4, 6)), (3945, (2, 4, 7))]
    assert all(
        cell["owner_branch_currents_pairwise_distinct"]
        and cell["owner_branch_supports_pairwise_disjoint"]
        for cell in surviving_cells
    )
    assert len(absorbed_cells) == 3

    transport_all = terminal_transport(all_terms["Q"], all_terms["S"], total_tau)
    transport_wall = terminal_transport(
        wall_terms["Q"], wall_terms["S"], total_tau
    )
    assert transport_all == transport_wall
    assert transport_wall["image_in_target_count"] == 10
    assert transport_wall["charge_preserved_count"] == 10
    assert not transport_wall["bijection"]
    assert not transport_wall["all_charges_preserved"]

    total_relabel = relabel_tq(tq, total_tau)
    total_is_automorphism = normalized_tq(total_relabel) == normalized_tq(tq)
    total_is_anti_isomorphism = normalized_tq(total_relabel) == normalized_tq(
        reverse
    )
    assert not total_is_automorphism
    assert not total_is_anti_isomorphism
    symmetry_failure_witness = {
        "original_arrow": [5, 0],
        "completed_translation_image": [6, 10],
        "image_is_Q_arrow": (6, 10) in set(tq["arrows"]),
        "image_is_S_arrow": (6, 10) in set(reverse["arrows"]),
    }
    assert symmetry_failure_witness == {
        "original_arrow": [5, 0],
        "completed_translation_image": [6, 10],
        "image_is_Q_arrow": False,
        "image_is_S_arrow": False,
    }
    anti_isomorphisms = colored_tq_anti_isomorphisms(tq)
    assert anti_isomorphisms == []

    anchors = relay_audit(tq, total_tau, wall_terms["Q"], wall_terms["S"])
    assert anchors["positive_source_count"] == 16
    assert anchors["charge_preserving_raw_anchor_count"] == 5
    assert anchors["unique_second_step_relay_count"] == 2
    assert anchors["unique_second_step_relays"] == [
        {
            "source_plus": 3895,
            "source_minus": 3959,
            "source_toggle_vertex": 6,
            "target_plus": 3949,
            "raw_image_coordinate": 7,
            "raw_target_minus": 4077,
            "relayed_coordinate": 4,
            "target_minus": 3965,
            "formula": "rho(x)=tau(hat_tau(x))",
        },
        {
            "source_plus": 4087,
            "source_minus": 4023,
            "source_toggle_vertex": 6,
            "target_plus": 4093,
            "raw_image_coordinate": 7,
            "raw_target_minus": 3965,
            "relayed_coordinate": 4,
            "target_minus": 4077,
            "formula": "rho(x)=tau(hat_tau(x))",
        },
    ]
    raw_anchor_targets = {row["target_plus"] for row in anchors["anchors"]}
    target_reserved = set(anchors["target_reserved_masks"])
    for cell in surviving_cells:
        vertices = {
            cell["base"] | subset
            for subset in submasks(cell["directions_mask"])
        }
        cell["anchor_incidence"] = {
            "raw_positive_anchor_targets": sorted(vertices & raw_anchor_targets),
            "reserved_second_step_target_endpoints": sorted(
                vertices & target_reserved
            ),
        }
    assert surviving_cells[0]["anchor_incidence"] == {
        "raw_positive_anchor_targets": [],
        "reserved_second_step_target_endpoints": [],
    }
    assert surviving_cells[1]["anchor_incidence"] == {
        "raw_positive_anchor_targets": [3949, 4073, 4093],
        "reserved_second_step_target_endpoints": [3949, 3965, 4077, 4093],
    }

    date = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "terminal_nakayama_kupisch_2343",
        "date": date,
        "command": COMMAND,
        "scope": (
            "the single cyclic Nakayama candidate with Kupisch (2,3,4,3); "
            "all 2^12 killed packets on both exact QPA shores"
        ),
        "conventions": {
            "modules": (
                "right-module AR convention; QPA reconstruction canonicalized "
                "by simple top and composition length"
            ),
            "canonical_indices": (
                "P_a=a (0<=a<4), S_a=4+a; 8=M(1,2), 9=M(2,2), "
                "10=M(2,3), 11=M(3,2)"
            ),
            "terminal_charge": "(-1)^(packet size + number of sink SCCs)",
            "wall_restriction": (
                "a terminal packet must contain a projective coordinate of "
                "that shore"
            ),
            "reverse_owner_handedness": (
                "pull the reverse cell back by inverse completed translation; "
                "a fixed reverse wall w is owned by nu^-1(w), and branching "
                "uses the original rad_A row"
            ),
        },
        "algebra": {
            "config": CONFIG,
            "Kupisch": list(KUPISCH),
            "co_Kupisch": list(COKUPISCH),
            "dihedral_orbit_of_Kupisch": orbit,
            "co_Kupisch_is_not_dihedrally_equivalent": True,
        },
        "exact_source_provenance": {
            "field": "GF(2)",
            "backend": "GAP/QPA AR knitting via subcat.armesh.extract_mesh",
            "GAP_version": backend_versions["GAP"],
            "QPA_version": backend_versions["QPA"],
            "networkx_version": nx.__version__,
            "experiment_script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "raw_qpa_mesh": raw_mesh,
            "qpa_to_canonical": {
                str(source): target
                for source, target in sorted(qpa_to_canonical.items())
            },
            "source_hashes": {
                str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                for path in QPA_SOURCES
            },
        },
        "exact_AR_reconstruction": {
            "canonical_modules": mesh["module_labels"],
            "projectives": projectives,
            "injectives_and_reverse_walls": injectives,
            "tau": {
                str(source): target for source, target in sorted(tq["tau"].items())
            },
            "middle_terms": {
                str(target): sorted(sources)
                for target, sources in sorted(mesh["mid"].items())
            },
            "projective_radicals": {
                str(target): sources for target, sources in sorted(branches.items())
            },
            "arrows": [list(edge) for edge in tq["arrows"]],
            "exact_translation_incidence_Q": True,
            "exact_translation_incidence_S": True,
            "graph_sources_Q": [],
            "graph_sources_S": [],
        },
        "genuine_nakayama_handedness": {
            "injective_labels": {
                "I_0": 10,
                "I_1": 2,
                "I_2": 8,
                "I_3": 1,
            },
            "nu_on_original_projectives": {
                str(source): target for source, target in sorted(nu.items())
            },
            "inverse_nu_reverse_wall_to_original_owner": {
                str(source): target
                for source, target in sorted(inverse_nu.items())
            },
            "completed_translation": {
                str(source): target
                for source, target in sorted(total_tau.items())
            },
            "inverse_completed_translation": {
                str(source): target
                for source, target in sorted(inverse_total_tau.items())
            },
        },
        "terminal_families": {
            "Q_count": len(wall_terms["Q"]),
            "S_count": len(wall_terms["S"]),
            "Q_charge": sum(
                row["signed_charge"] for row in wall_terms["Q"].values()
            ),
            "S_charge": sum(
                row["signed_charge"] for row in wall_terms["S"].values()
            ),
            "every_terminal_term_meets_its_shore_wall": True,
            "Q_terms": {
                str(mask): row for mask, row in sorted(wall_terms["Q"].items())
            },
            "S_terms": {
                str(mask): row for mask, row in sorted(wall_terms["S"].items())
            },
            "maximal_cells_Q": cells["Q"],
            "maximal_cells_S": cells["S"],
        },
        "corrected_terminal_discriminator": {
            "multi_fixed_reverse_cell_count": len(audited_cells),
            "all_multi_fixed_reverse_cells": audited_cells,
            "all_owner_surviving_cell_count": len(surviving_cells),
            "all_owner_surviving_cells": surviving_cells,
            "partly_absorbed_cell_count": len(absorbed_cells),
            "partly_absorbed_cells": absorbed_cells,
            "graph_source_primitive_absent": True,
        },
        "transport_and_anchors": {
            "completed_translation_is_TQ_automorphism": total_is_automorphism,
            "completed_translation_is_TQ_anti_isomorphism": total_is_anti_isomorphism,
            "completed_translation_symmetry_failure_witness": symmetry_failure_witness,
            "colored_TQ_anti_isomorphism_search": {
                "method": (
                    "exact NetworkX MultiDiGraph isomorphism with arrow and tau "
                    "edges relation-colored"
                ),
                "count": len(anti_isomorphisms),
                "mappings": anti_isomorphisms,
            },
            "raw_completed_translation_on_terminal_family": transport_wall,
            "positive_anchor_and_second_step_audit": anchors,
        },
        "verdict": {
            "corrected_all_owner_sector_exists": True,
            "surviving_sector_cells": [
                {
                    "base": cell["base"],
                    "directions": cell["directions"],
                    "fixed_reverse_walls": cell["fixed_reverse_walls"],
                }
                for cell in surviving_cells
            ],
            "simple_owner_obstruction": False,
            "universal_radical_direction_absorption": False,
            "graph_source_primitive": False,
            "raw_completed_translation_resolves_family": False,
            "TQ_anti_isomorphism_resolves_family": False,
            "anchors_resolve_every_surviving_cell": False,
            "terminal_reversal_counterexample": False,
            "OP_counterexample": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Terminal discriminator for cyclic Nakayama Kupisch (2,3,4,3)",
        "",
        f"Date: {date}",
        f"Command: `{COMMAND}`",
        "",
        "## Exact candidate",
        "",
        "QPA reconstructs 12 indecomposables. The original projectives are "
        "`0,1,2,3`; the injectives, hence reverse walls, are `1,2,8,10`. "
        "The genuine Nakayama map is `0->10, 1->2, 2->8, 3->1`. Its "
        "inverse, not a predecessor-label surrogate, is used for every "
        "reverse-wall owner. Neither arrow graph has a source.",
        "",
        "The co-Kupisch series is `(3,4,2,3)`, outside the dihedral orbit of "
        "`(2,3,4,3)`.",
        "",
        "## Corrected terminal sector",
        "",
        "Every terminal term meets its shore wall. Q has 32 terms and nine "
        "maximal cubes; S has 28 terms and eight maximal cubes. Five S cubes "
        "fix at least two reverse walls. Exactly two pass the all-owner test:",
        "",
        "- `[2987;2,4,6]` fixes walls `1,8`, hence owners `3,2`; after "
        "inverse-total pullback its directions are `1,5,7`, while the "
        "radical branches are `0,3`.",
        "",
        "- `[3945;2,4,7]` fixes walls `8,10`, hence owners `2,0`; after "
        "inverse-total pullback its directions are `1,6,7`, while the "
        "radical branches are `3,5`.",
        "",
        "All four displayed owners are nonsimple. Each unique radical branch "
        "lies outside the pulled-back directions, so all four branch currents "
        "are nonzero. Within each cube the two owner currents are distinct "
        "and have disjoint supports. The other three multi-fixed cubes each "
        "have one owner killed by radical-direction absorption; this does not "
        "remove the two surviving cubes.",
        "",
        "## Transport and anchors",
        "",
        "Completed translation is neither a TQ automorphism nor a TQ "
        "anti-isomorphism: the arrow `5->0` maps to `6->10`, which is an arrow "
        "of neither shore. An exact relation-colored TQ search finds no "
        "anti-isomorphism at all.",
        "",
        "Raw completed translation maps only 10 of the 32 Q terminal terms "
        "to S terminal terms; all ten preserve charge, but the remaining 22 "
        "are nonterminal, and S has only 28 terms. Thus the special global "
        "transport from the self-injective `C3/J3` control is absent.",
        "",
        "Of 16 positive Q terms, five have positive raw S images. Two have a "
        "unique second-step relay. Their four target endpoints lie in the "
        "surviving cube `[3945;2,4,7]`; the other surviving cube "
        "`[2987;2,4,6]` contains no raw positive anchor target and no reserved "
        "second-step endpoint. Hence the tested anchor rule does not resolve "
        "the entire surviving sector.",
        "",
        "This is a discriminator witness, not yet a terminal-reversal, weak-OP, "
        "or OP counterexample. It shows that the corrected sector survives all "
        "four tested easy mechanisms on this one candidate.",
    ]
    OUTPUT_MD.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

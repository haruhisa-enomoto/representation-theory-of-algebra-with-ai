"""Exact terminal audit for one asymmetric Auslander-boundary truncation.

This is a single mechanism-guided candidate, together with a read-only audit
of the five AR-cyclic controls in the established exact corpus.  It is not an
algebra census.  The candidate is the three-vertex bound quiver

    1 <-> 2 <-> 3,

with relations ``aA=0``, ``BbB=0``, and ``Aa=bB``.  The verifier reconstructs
its complete QPA AR mesh over GF(2), derives the genuine Nakayama completion
from projective tops and injective socles, and exhausts all ``2^19`` killed
packets on both terminal shores.  It then checks global coordinate toggles,
colored translation-quiver anti-isomorphisms, completed-translation transport,
the canonical second-step anchor rule, mandatory bypass frames, arbitrary
Hamming-one sign matchings, and the exact Fac/Sub/opposite-Fac profiles.

Run from the repository root:

    uv run python experiments/op-invariance/terminal_asymmetric_boundary_truncation.py
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import networkx as nx

from subcat.armesh import extract_mesh
from subcat.nonsb_op_test import gap_program, op_cfg, profiles
from subcat.qpa_pipeline_lib import run_gap_program


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_asymmetric_boundary_truncation.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_asymmetric_boundary_truncation.md"
CORPUS_JSON = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_asymmetric_boundary_truncation.py"
)
CONFIG = {
    "vertices": ["1", "2", "3"],
    "arrows": [
        ["a", "1", "2"],
        ["A", "2", "1"],
        ["b", "2", "3"],
        ["B", "3", "2"],
    ],
    "mono": [["a", "A"], ["B", "b", "B"]],
    "bi": [[["A", "a"], ["b", "B"]]],
}
DIRECTED_EXTENSION_CONFIG = {
    "vertices": ["1", "2", "3", "4"],
    "arrows": [
        ["a", "1", "2"],
        ["A", "2", "1"],
        ["b", "2", "3"],
        ["B", "3", "2"],
        ["d", "1", "4"],
    ],
    "mono": [["a", "A"], ["B", "b"], ["B", "A"], ["A", "d"]],
    "bi": [[["A", "a"], ["b", "B"]]],
}
SOURCE_FILES = [
    ROOT / "lib/python/subcat/armesh.py",
    ROOT / "lib/python/subcat/nonsb_op_test.py",
    ROOT / "lib/python/subcat/qpa_pipeline_lib.py",
    CORPUS_JSON,
    ROOT / "data/op-invariance/terminal_nakayama_boundary_relay.json",
    ROOT / "data/op-invariance/terminal_mandatory_controls_exclusion.json",
]
EXPECTED_PROFILE = [
    1,
    3,
    7,
    14,
    22,
    33,
    44,
    53,
    61,
    64,
    62,
    57,
    49,
    38,
    28,
    19,
    11,
    6,
    3,
    1,
]


def backend_versions() -> dict[str, str]:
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
    result = {}
    for line in run.stdout.splitlines():
        if line.startswith("GAP ") or line.startswith("QPA "):
            name, version = line.split(maxsplit=1)
            result[name] = version
    assert set(result) == {"GAP", "QPA"}
    return result


def bits(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(
        1 << mapping[vertex]
        for vertex in mapping
        if mask >> vertex & 1
    )


def translation_quiver(mesh: dict) -> dict:
    arrows = []
    for target in range(int(mesh["n"])):
        sources = (
            mesh["radp"][target]
            if mesh["proj"][target]
            else mesh["mid"][target]
        )
        arrows.extend((int(source), target) for source in sources)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {
            int(source): int(target)
            for source, target in mesh["tau"].items()
        },
    }


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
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
    targets = {target for _, target in tq["arrows"]}
    return sorted(set(range(tq["n"])) - targets)


def has_directed_cycle(tq: dict) -> bool:
    graph = nx.MultiDiGraph()
    graph.add_nodes_from(range(tq["n"]))
    graph.add_edges_from(tq["arrows"])
    return not nx.is_directed_acyclic_graph(graph)


def incidence(tq: dict) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    incoming: dict[int, list[int]] = defaultdict(list)
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
        outgoing[source].append(target)
    return incoming, outgoing


def dead_vertices(tq: dict, packet: int) -> tuple[int, ...]:
    """Positive-part factor-ladder deaths inside one killed packet."""
    vertices = bits(packet, tq["n"])
    if not vertices:
        return ()
    position = {vertex: index for index, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming, _ = incidence(tq)
    theta_rows = []
    tau_rows = []
    for vertex in vertices:
        row = Counter(
            position[source]
            for source in incoming[vertex]
            if source in vertex_set
        )
        theta_rows.append(tuple(row.items()))
        translate = tq["tau"].get(vertex)
        tau_rows.append(
            position[translate]
            if row and translate in vertex_set
            else None
        )
    projective_positions = {
        position[vertex]
        for vertex in vertices
        if vertex not in tq["tau"]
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
        reached = any(
            previous_one[index] for index in projective_positions
        )
        seen = set()
        while not reached and any(previous_one):
            state = (tuple(previous_two), tuple(previous_one))
            if state in seen:
                raise RuntimeError(("nonterminating ladder", packet, vertex))
            seen.add(state)
            current = [
                max(0, left - right)
                for left, right in zip(
                    theta(previous_one), translate(previous_two)
                )
            ]
            previous_two, previous_one = previous_one, current
            reached = any(
                previous_one[index] for index in projective_positions
            )
        if not reached:
            dead.append(vertex)
    return tuple(dead)


def sink_sccs(tq: dict, packet: int) -> list[set[int]]:
    packet_vertices = bits(packet, tq["n"])
    graph = nx.DiGraph()
    graph.add_nodes_from(packet_vertices)
    graph.add_edges_from(
        (source, target)
        for source, target in tq["arrows"]
        if packet >> source & 1 and packet >> target & 1
    )
    components = [set(component) for component in nx.strongly_connected_components(graph)]
    component_of = {
        vertex: index
        for index, component in enumerate(components)
        for vertex in component
    }
    return [
        component
        for index, component in enumerate(components)
        if not any(
            component_of[target] != index
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        )
    ]


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def terminal_terms(tq: dict) -> dict[int, dict]:
    full = (1 << tq["n"]) - 1
    projective_mask = sum(
        1 << vertex
        for vertex in set(range(tq["n"])) - set(tq["tau"])
    )
    answer = {}
    for packet in range(1 << tq["n"]):
        if zone(tq, packet) != full or not packet & projective_mask:
            continue
        dead = set(dead_vertices(tq, packet))
        if not dead:
            continue
        sinks = sink_sccs(tq, packet)
        if any(not dead & component for component in sinks):
            continue
        sink_union = set().union(*sinks)
        if not dead <= sink_union:
            continue
        answer[packet] = {
            "packet_mask": packet,
            "vertices": bits(packet, tq["n"]),
            "dead": sorted(dead),
            "sink_sccs": [sorted(component) for component in sinks],
            "sink_scc_count": len(sinks),
            "signed_charge": (-1) ** (packet.bit_count() + len(sinks)),
        }
    return answer


def terminal_digest(terms: dict[int, dict]) -> str:
    rows = [
        {
            "mask": mask,
            "dead": row["dead"],
            "sink_sccs": row["sink_sccs"],
            "signed_charge": row["signed_charge"],
        }
        for mask, row in sorted(terms.items())
    ]
    raw = json.dumps(rows, separators=(",", ":"), sort_keys=True).encode()
    return sha256(raw).hexdigest()


def global_toggles(terms: dict[int, dict], n: int) -> list[int]:
    if not terms:
        return []
    return [
        vertex
        for vertex in range(n)
        if all(
            (mask ^ (1 << vertex)) in terms
            and terms[mask ^ (1 << vertex)]["signed_charge"]
            == -row["signed_charge"]
            for mask, row in terms.items()
        )
    ]


def colored_tq_anti_isomorphisms(tq: dict) -> list[dict[int, int]]:
    def graph(source: dict) -> nx.MultiDiGraph:
        result = nx.MultiDiGraph()
        result.add_nodes_from(range(source["n"]))
        for source_vertex, target_vertex in source["arrows"]:
            result.add_edge(source_vertex, target_vertex, relation="arrow")
        for source_vertex, target_vertex in source["tau"].items():
            result.add_edge(source_vertex, target_vertex, relation="tau")
        return result

    matcher = nx.algorithms.isomorphism.MultiDiGraphMatcher(
        graph(tq),
        graph(reverse_tq(tq)),
        edge_match=nx.algorithms.isomorphism.categorical_multiedge_match(
            "relation", None
        ),
    )
    return [
        dict(sorted(mapping.items()))
        for mapping in matcher.isomorphisms_iter()
    ]


def module_metadata(config: dict) -> list[dict]:
    """Re-enumerate the QPA modules and record dimension/top/socle vectors."""
    program = gap_program(config)
    marker = "for m in [1..n] do for z in [1..n] do"
    program = program[: program.index(marker)]
    program += "\n" + "\n".join(
        [
            "for m in [1..n] do",
            '  Print("META ",m," DV ",JoinStringsWithSeparator(List(DimensionVector(mods[m]),String),","),',
            '    " TOP ",JoinStringsWithSeparator(List(DimensionVector(TopOfModule(mods[m])),String),","),',
            '    " SOC ",JoinStringsWithSeparator(List(DimensionVector(SocleOfModule(mods[m])),String),","),"\\n");',
            "od;",
            "QUIT;",
        ]
    )
    status, output = run_gap_program(program, 600)
    if status != "ok":
        raise RuntimeError((status, output[-500:]))
    rows = {}
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if parts and parts[0] == "META":
            index = int(parts[1]) - 1
            rows[index] = {
                "index": index,
                "dimension_vector": [int(value) for value in parts[3].split(",")],
                "top_vector": [int(value) for value in parts[5].split(",")],
                "socle_vector": [int(value) for value in parts[7].split(",")],
            }
    return [rows[index] for index in range(len(rows))]


def nakayama_completion(mesh: dict, modules: list[dict]) -> tuple[dict, dict]:
    projectives = [index for index in range(mesh["n"]) if mesh["proj"][index]]
    injectives = [index for index in range(mesh["n"]) if mesh["inj"][index]]
    nu = {}
    witness = {}
    for projective in projectives:
        simple = modules[projective]["top_vector"]
        assert sum(simple) == 1
        targets = [
            injective
            for injective in injectives
            if modules[injective]["socle_vector"] == simple
        ]
        assert len(targets) == 1
        nu[projective] = targets[0]
        witness[str(projective)] = {
            "projective_top": simple,
            "injective": targets[0],
            "injective_socle": modules[targets[0]]["socle_vector"],
        }
    total_tau = {**mesh["tau"], **nu}
    assert set(total_tau) == set(total_tau.values()) == set(range(mesh["n"]))
    return total_tau, witness


def transport_audit(
    source_terms: dict[int, dict],
    target_terms: dict[int, dict],
    mapping: dict[int, int],
) -> dict:
    rows = []
    for source, source_row in sorted(source_terms.items()):
        target = map_mask(source, mapping)
        target_row = target_terms.get(target)
        rows.append(
            (
                source,
                target,
                source_row["signed_charge"],
                None if target_row is None else target_row["signed_charge"],
            )
        )
    encoded = json.dumps(rows, separators=(",", ":")).encode()
    image = {row[1] for row in rows}
    return {
        "source_count": len(source_terms),
        "target_count": len(target_terms),
        "image_in_target_count": sum(row[3] is not None for row in rows),
        "charge_preserved_count": sum(
            row[3] is not None and row[2] == row[3] for row in rows
        ),
        "bijection": image == set(target_terms),
        "all_charges_preserved": all(
            row[3] is not None and row[2] == row[3] for row in rows
        ),
        "row_digest_sha256": sha256(encoded).hexdigest(),
    }


def relay_audit(
    tq: dict,
    total_tau: dict[int, int],
    q_terms: dict[int, dict],
    s_terms: dict[int, dict],
) -> dict:
    positives = [
        mask
        for mask, row in sorted(q_terms.items())
        if row["signed_charge"] == 1
    ]
    anchors = 0
    valid_histogram = Counter()
    selected = []
    for source_plus in positives:
        target_plus = map_mask(source_plus, total_tau)
        if (
            target_plus not in s_terms
            or s_terms[target_plus]["signed_charge"] != 1
        ):
            continue
        anchors += 1
        valid = []
        for toggle in range(tq["n"]):
            source_minus = source_plus ^ (1 << toggle)
            if (
                source_minus not in q_terms
                or q_terms[source_minus]["signed_charge"] != -1
            ):
                continue
            raw_coordinate = total_tau[toggle]
            if raw_coordinate not in tq["tau"]:
                continue
            relayed_coordinate = tq["tau"][raw_coordinate]
            target_minus = target_plus ^ (1 << relayed_coordinate)
            if (
                target_minus in s_terms
                and s_terms[target_minus]["signed_charge"] == -1
            ):
                valid.append(
                    {
                        "source_plus": source_plus,
                        "source_minus": source_minus,
                        "source_toggle_vertex": toggle,
                        "target_plus": target_plus,
                        "raw_image_coordinate": raw_coordinate,
                        "relayed_coordinate": relayed_coordinate,
                        "target_minus": target_minus,
                    }
                )
        valid_histogram[len(valid)] += 1
        if len(valid) == 1:
            selected.append(valid[0])
    return {
        "positive_source_count": len(positives),
        "charge_preserving_raw_anchor_count": anchors,
        "valid_relay_count_histogram": {
            str(count): multiplicity
            for count, multiplicity in sorted(valid_histogram.items())
        },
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


def bypass_frames(tq: dict) -> list[tuple[int, int, int, int]]:
    incoming, outgoing = incidence(tq)
    projectives = set(range(tq["n"])) - set(tq["tau"])
    frames = []
    for b, a in tq["tau"].items():
        if len(incoming[b]) != 2 or sorted(outgoing[a]) != sorted(incoming[b]):
            continue
        for x in incoming[b]:
            z = next(vertex for vertex in incoming[b] if vertex != x)
            if (
                x not in projectives
                and incoming[x] == [a]
                and outgoing[x] == [b]
                and z in outgoing[a]
                and b in outgoing[z]
            ):
                frames.append((a, x, z, b))
    return sorted(set(frames))


def frame_edges(
    terms: dict[int, dict], frames: list[tuple[int, int, int, int]]
) -> set[frozenset[int]]:
    edges = set()
    for a, x, z, b in frames:
        required = (1 << a) | (1 << z) | (1 << b)
        for mask, row in terms.items():
            if mask >> x & 1 or mask & required != required:
                continue
            target = mask | (1 << x)
            if (
                target in terms
                and terms[target]["signed_charge"] == -row["signed_charge"]
            ):
                edges.add(frozenset((mask, target)))
    return edges


def sign_matching(
    terms: dict[int, dict],
    n: int,
    allowed_edges: set[frozenset[int]] | None = None,
) -> dict:
    negatives = sorted(
        mask for mask, row in terms.items() if row["signed_charge"] == -1
    )
    positives = sorted(
        mask for mask, row in terms.items() if row["signed_charge"] == 1
    )
    positive_set = set(positives)
    adjacency = {negative: [] for negative in negatives}
    for negative in negatives:
        for vertex in range(n):
            positive = negative ^ (1 << vertex)
            edge = frozenset((negative, positive))
            if (
                positive in positive_set
                and (allowed_edges is None or edge in allowed_edges)
            ):
                adjacency[negative].append(positive)

    # Deterministic Hopcroft--Karp: left vertices are sorted above, and each
    # neighbor list is built in increasing toggle-coordinate order.  No set or
    # hash iteration selects an augmenting path.
    left_match: dict[int, int | None] = {negative: None for negative in negatives}
    right_match: dict[int, int | None] = {positive: None for positive in positives}
    distance: dict[int, int] = {}
    infinity = len(negatives) + 1

    def layer() -> bool:
        queue = deque()
        for negative in negatives:
            if left_match[negative] is None:
                distance[negative] = 0
                queue.append(negative)
            else:
                distance[negative] = infinity
        augmenting = False
        while queue:
            negative = queue.popleft()
            for positive in adjacency[negative]:
                mate = right_match[positive]
                if mate is None:
                    augmenting = True
                elif distance[mate] == infinity:
                    distance[mate] = distance[negative] + 1
                    queue.append(mate)
        return augmenting

    def augment(negative: int) -> bool:
        for positive in adjacency[negative]:
            mate = right_match[positive]
            if mate is None or (
                distance[mate] == distance[negative] + 1 and augment(mate)
            ):
                left_match[negative] = positive
                right_match[positive] = negative
                return True
        distance[negative] = infinity
        return False

    while layer():
        for negative in negatives:
            if left_match[negative] is None:
                augment(negative)

    pairs = sorted(
        (
            negative,
            left_match[negative],
            (negative ^ left_match[negative]).bit_length() - 1,
        )
        for negative in negatives
        if left_match[negative] is not None
    )
    paired_negative = {row[0] for row in pairs}
    paired_positive = {row[1] for row in pairs}
    return {
        "negative_count": len(negatives),
        "positive_count": len(positives),
        "edge_count": sum(len(neighbors) for neighbors in adjacency.values()),
        "maximum_matching_size": len(pairs),
        "perfect": len(pairs) == len(negatives) == len(positives),
        "unmatched_negative_masks": sorted(set(negatives) - paired_negative),
        "unmatched_positive_masks": sorted(set(positives) - paired_positive),
        "matching_coordinate_histogram": {
            str(vertex): multiplicity
            for vertex, multiplicity in sorted(Counter(row[2] for row in pairs).items())
        },
        "matching_digest_sha256": sha256(
            json.dumps(pairs, separators=(",", ":")).encode()
        ).hexdigest(),
        "_matching_pairs": pairs,
    }


def normalize_stored_mesh(raw: dict) -> dict:
    return {
        "n": int(raw["n"]),
        "proj": {int(key): bool(value) for key, value in raw["proj"].items()},
        "inj": {int(key): bool(value) for key, value in raw["inj"].items()},
        "tau": {int(key): int(value) for key, value in raw["tau"].items()},
        "mid": {
            int(key): [int(value) for value in values]
            for key, values in raw["mid"].items()
        },
        "radp": {
            int(key): [int(value) for value in values]
            for key, values in raw["radp"].items()
        },
    }


def corpus_audit() -> list[dict]:
    data = json.loads(CORPUS_JSON.read_text())
    names = ["lollipop_dual", "kx4", "kx5", "nak2c3", "loop_two_exits"]
    rows = []
    for name in names:
        tq = translation_quiver(normalize_stored_mesh(data["mesh_data"][name]))
        reverse = reverse_tq(tq)
        q_terms = terminal_terms(tq)
        s_terms = terminal_terms(reverse)
        rows.append(
            {
                "control": name,
                "n": tq["n"],
                "AR_arrow_graph_is_cyclic": has_directed_cycle(tq),
                "Q_count": len(q_terms),
                "S_count": len(s_terms),
                "Q_charge": sum(row["signed_charge"] for row in q_terms.values()),
                "S_charge": sum(row["signed_charge"] for row in s_terms.values()),
                "global_toggles_Q": global_toggles(q_terms, tq["n"]),
                "global_toggles_S": global_toggles(s_terms, tq["n"]),
                "colored_TQ_anti_isomorphism_count": len(
                    colored_tq_anti_isomorphisms(tq)
                ),
            }
        )
    expected = {
        "lollipop_dual": (6, 2, [0], [4], 0),
        "kx4": (0, 0, [], [], 1),
        "kx5": (0, 0, [], [], 1),
        "nak2c3": (4, 4, [], [], 2),
        "loop_two_exits": (192, 8, [1, 2], [4, 5, 6], 0),
    }
    for row in rows:
        assert row["AR_arrow_graph_is_cyclic"]
        assert row["Q_charge"] == row["S_charge"] == 0
        assert (
            row["Q_count"],
            row["S_count"],
            row["global_toggles_Q"],
            row["global_toggles_S"],
            row["colored_TQ_anti_isomorphism_count"],
        ) == expected[row["control"]]
    return rows


def directed_extension_audit() -> dict:
    """Retire the one authorized chiral extension at its global-toggle gate."""
    mesh = extract_mesh(DIRECTED_EXTENSION_CONFIG, timeout=600)
    assert mesh is not None and mesh["n"] == 16
    tq = translation_quiver(mesh)
    reverse = reverse_tq(tq)
    q_terms = terminal_terms(tq)
    s_terms = terminal_terms(reverse)
    q_matching = sign_matching(q_terms, tq["n"])
    s_matching = sign_matching(s_terms, tq["n"])
    q_matching.pop("_matching_pairs")
    s_matching.pop("_matching_pairs")
    result = {
        "config": DIRECTED_EXTENSION_CONFIG,
        "presentation": "aA=Bb=BA=Ad=0 and Aa=bB, with d:1->4",
        "indecomposable_count": mesh["n"],
        "raw_AR_mesh": mesh,
        "AR_arrows": [list(edge) for edge in tq["arrows"]],
        "exact_translation_incidence_Q": exact_translation_incidence(tq),
        "exact_translation_incidence_S": exact_translation_incidence(reverse),
        "graph_sources_Q": graph_sources(tq),
        "graph_sources_S": graph_sources(reverse),
        "Q_count": len(q_terms),
        "S_count": len(s_terms),
        "Q_charge": sum(row["signed_charge"] for row in q_terms.values()),
        "S_charge": sum(row["signed_charge"] for row in s_terms.values()),
        "terminal_family_digest_Q": terminal_digest(q_terms),
        "terminal_family_digest_S": terminal_digest(s_terms),
        "global_toggles_Q": global_toggles(q_terms, tq["n"]),
        "global_toggles_S": global_toggles(s_terms, tq["n"]),
        "colored_TQ_anti_isomorphism_count": len(
            colored_tq_anti_isomorphisms(tq)
        ),
        "all_Hamming_one_sign_matching_Q": q_matching,
        "all_Hamming_one_sign_matching_S": s_matching,
        "retirement_reason": (
            "the asymmetric extension removes colored transport but creates "
            "Q graph source/global sign-reversing coordinate 3"
        ),
    }
    assert result["exact_translation_incidence_Q"]
    assert result["exact_translation_incidence_S"]
    assert result["graph_sources_Q"] == [3]
    assert result["graph_sources_S"] == []
    assert (
        result["Q_count"],
        result["S_count"],
        result["Q_charge"],
        result["S_charge"],
        result["global_toggles_Q"],
        result["global_toggles_S"],
        result["colored_TQ_anti_isomorphism_count"],
    ) == (224, 50, 0, 0, [3], [], 0)
    assert q_matching["perfect"] and q_matching["edge_count"] == 776
    assert s_matching["perfect"] and s_matching["edge_count"] == 113
    return result


def main() -> None:
    corpus = corpus_audit()
    directed_extension = directed_extension_audit()
    mesh = extract_mesh(CONFIG, timeout=600)
    assert mesh is not None
    assert mesh["n"] == 19
    modules = module_metadata(CONFIG)
    assert len(modules) == mesh["n"]
    for module in modules:
        index = module["index"]
        assert sum(module["dimension_vector"]) == mesh["lens"][index]
        assert module["top_vector"] == mesh["tops"][index]
        module["length"] = mesh["lens"][index]
        module["projective"] = mesh["proj"][index]
        module["injective"] = mesh["inj"][index]

    tq = translation_quiver(mesh)
    reverse = reverse_tq(tq)
    assert exact_translation_incidence(tq)
    assert exact_translation_incidence(reverse)
    assert has_directed_cycle(tq)
    assert graph_sources(tq) == graph_sources(reverse) == []
    q_terms = terminal_terms(tq)
    s_terms = terminal_terms(reverse)
    assert (len(q_terms), len(s_terms)) == (3174, 3160)
    assert sum(row["signed_charge"] for row in q_terms.values()) == 0
    assert sum(row["signed_charge"] for row in s_terms.values()) == 0
    assert global_toggles(q_terms, tq["n"]) == []
    assert global_toggles(s_terms, tq["n"]) == []

    anti_isomorphisms = colored_tq_anti_isomorphisms(tq)
    assert anti_isomorphisms == []
    total_tau, nakayama_witness = nakayama_completion(mesh, modules)
    assert total_tau == {
        **mesh["tau"],
        0: 3,
        1: 4,
        2: 1,
    }
    transport = transport_audit(q_terms, s_terms, total_tau)
    assert (
        transport["source_count"],
        transport["target_count"],
        transport["image_in_target_count"],
        transport["charge_preserved_count"],
        transport["bijection"],
        transport["all_charges_preserved"],
    ) == (3174, 3160, 2865, 2865, False, False)
    anchors = relay_audit(tq, total_tau, q_terms, s_terms)
    assert anchors["positive_source_count"] == 1587
    assert anchors["charge_preserving_raw_anchor_count"] == 1433
    assert anchors["unique_second_step_relay_count"] == 0
    assert anchors["source_reserved_masks"] == []
    assert anchors["target_reserved_masks"] == []

    shore_data = {}
    for shore, current_tq, terms in (
        ("Q", tq, q_terms),
        ("S", reverse, s_terms),
    ):
        frames = bypass_frames(current_tq)
        expected_frame = {
            "Q": [(8, 3, 16, 11)],
            "S": [(8, 0, 13, 12)],
        }[shore]
        assert frames == expected_frame
        allowed = frame_edges(terms, frames)
        frame_matching = sign_matching(terms, tq["n"], allowed)
        full_matching = sign_matching(terms, tq["n"])
        frame_pairs = frame_matching.pop("_matching_pairs")
        full_pairs = full_matching.pop("_matching_pairs")
        assert all(frozenset(pair[:2]) in allowed for pair in frame_pairs)
        full_matching["matched_mandatory_frame_edge_count"] = sum(
            frozenset(pair[:2]) in allowed for pair in full_pairs
        )
        full_matching["matched_nonframe_Hamming_edge_count"] = sum(
            frozenset(pair[:2]) not in allowed for pair in full_pairs
        )
        full_matching["matching_coordinate_by_frame_status"] = {
            f"{coordinate}:{status}": multiplicity
            for (coordinate, status), multiplicity in sorted(
                Counter(
                    (
                        row[2],
                        "mandatory_frame"
                        if frozenset(row[:2]) in allowed
                        else "other",
                    )
                    for row in full_pairs
                ).items()
            )
        }
        expected_counts = {
            "Q": (1560, 1560, 27, 17625, 1587),
            "S": (1560, 1560, 20, 17609, 1580),
        }[shore]
        assert (
            len(allowed),
            frame_matching["maximum_matching_size"],
            len(frame_matching["unmatched_negative_masks"]),
            full_matching["edge_count"],
            full_matching["maximum_matching_size"],
        ) == expected_counts
        assert len(frame_matching["unmatched_positive_masks"]) == expected_counts[2]
        assert full_matching["perfect"]
        shore_data[shore] = {
            "terminal_count": len(terms),
            "terminal_charge": sum(row["signed_charge"] for row in terms.values()),
            "terminal_family_digest_sha256": terminal_digest(terms),
            "global_sign_reversing_coordinates": global_toggles(terms, tq["n"]),
            "bypass_frames_a_x_z_b": [list(frame) for frame in frames],
            "frame_edge_count": len(allowed),
            "frame_matching": frame_matching,
            "all_Hamming_one_sign_matching": full_matching,
        }

    q_profile, s_profile, error = profiles(CONFIG, want_sub=True, timeout=600)
    assert error is None, error
    op_q_profile, _, error = profiles(op_cfg(CONFIG), want_sub=False, timeout=600)
    assert error is None, error
    q_profile = list(q_profile)
    s_profile = list(s_profile)
    op_q_profile = list(op_q_profile)
    assert q_profile == s_profile == op_q_profile == EXPECTED_PROFILE

    versions = backend_versions()
    date = datetime.now().astimezone().isoformat(timespec="seconds")
    raw_mesh = {
        key: value
        for key, value in mesh.items()
    }
    payload = {
        "name": "terminal_asymmetric_boundary_truncation",
        "date": date,
        "command": COMMAND,
        "scope": (
            "one asymmetric three-vertex boundary truncation over GF(2), all "
            "2^19 packets on both exact QPA terminal shores, plus the five "
            "AR-cyclic controls in the frozen exact corpus; not a census"
        ),
        "conventions": {
            "modules": "right modules in QPA knitting order over GF(2)",
            "Q_translation": "tau maps a nonprojective AR endpoint to its translate",
            "S_translation": "reverse every AR arrow and invert tau",
            "shore_wall": "the complement of dom(tau) on that shore",
            "terminal_packet": (
                "full predecessor zone, shore-wall contact, nonempty factor-ladder "
                "death set, and exactly one death-supported sink-SCC condition"
            ),
            "terminal_charge": "(-1)^(packet size + number of sink SCCs)",
            "matching_edges": "Hamming-one terminal masks of opposite charge",
            "matching_algorithm": (
                "explicit Hopcroft-Karp with increasing left masks, increasing "
                "toggle-coordinate adjacency, and ordered BFS/DFS traversal"
            ),
        },
        "algebra": {
            "config": CONFIG,
            "presentation": "1 <-> 2 <-> 3 with aA=0, BbB=0, Aa=bB",
            "motivation": (
                "one-sided boundary truncation of the 21-module Auslander "
                "k[x]/(x^3) control, chosen to break its colored TQ "
                "anti-isomorphism"
            ),
        },
        "source_provenance": {
            "backend": "GAP/QPA AR knitting and exact Rust Horn profiler",
            "GAP_version": versions["GAP"],
            "QPA_version": versions["QPA"],
            "networkx_version": nx.__version__,
            "experiment_script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "source_hashes": {
                str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                for path in SOURCE_FILES
            },
        },
        "existing_exact_corpus_gate": {
            "controls": corpus,
            "conclusion": (
                "the empty kx4/kx5 sectors, global toggles on lollipop/loop, "
                "and two colored anti-isomorphisms on nak2c3 exclude every "
                "nonempty control from being post-global/post-special-transport"
            ),
        },
        "retired_directed_chiral_extension": directed_extension,
        "module_certificate": {
            "representation_finite_QPA_knitting_terminated": True,
            "indecomposable_count": mesh["n"],
            "modules": modules,
            "raw_AR_mesh": raw_mesh,
            "AR_arrows": [list(edge) for edge in tq["arrows"]],
            "AR_arrow_graph_is_cyclic": True,
            "exact_translation_incidence_Q": True,
            "exact_translation_incidence_S": True,
            "graph_sources_Q": [],
            "graph_sources_S": [],
        },
        "nakayama_completion": {
            "projective_top_to_injective_socle_witness": nakayama_witness,
            "completed_translation": {
                str(source): target for source, target in sorted(total_tau.items())
            },
        },
        "terminal_mechanism_audit": {
            "Q": shore_data["Q"],
            "S": shore_data["S"],
            "colored_TQ_anti_isomorphism_count": 0,
            "colored_TQ_anti_isomorphisms": anti_isomorphisms,
            "raw_completed_translation": transport,
            "positive_anchor_and_second_step_relay": anchors,
            "anchor_relative_complement_is_full_terminal_family": True,
        },
        "exact_OP_profiles": {
            "Fac_A": q_profile,
            "Sub_A": s_profile,
            "Fac_Aop": op_q_profile,
            "total": sum(q_profile),
            "graded_OP_holds_on_candidate": q_profile == op_q_profile,
            "graded_Fac_Sub_holds_on_candidate": q_profile == s_profile,
        },
        "verdict": {
            "first_nonempty_post_global_post_colored_transport_control_in_audited_set": True,
            "completed_translation_resolves_terminal_family": False,
            "canonical_anchor_relay_resolves_terminal_family": False,
            "mandatory_frame_edges_resolve_terminal_family": False,
            "frame_residual_pair_counts_Q_S": [27, 20],
            "arbitrary_Hamming_one_matching_contracts_both_shores": True,
            "genuinely_noncontractible_terminal_sector_found": False,
            "OP_or_weak_OP_mismatch_found": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    q_frame = shore_data["Q"]["frame_matching"]
    s_frame = shore_data["S"]["frame_matching"]
    lines = [
        "# Asymmetric boundary truncation: first post-global/post-transport control",
        "",
        f"Date: {date}",
        f"Command: `{COMMAND}`",
        "",
        "Scope: one mechanism-guided candidate over `GF(2)`, with every killed "
        "packet on both exact 19-object QPA shores; not a census.",
        "",
        "## Exact algebra and module certificate",
        "",
        "The bound quiver is `1 <-> 2 <-> 3` with relations `aA=0`, "
        "`BbB=0`, and `Aa=bB`. It is the one-sided length-three boundary "
        "truncation selected to break the colored anti-isomorphism of the "
        "21-module Auslander `k[x]/(x^3)` control.",
        "",
        "QPA knitting terminates with exactly 19 indecomposables. The JSON "
        "records every dimension, top, and socle vector, the full split AR "
        "mesh, all AR arrows, and the projective/injective flags. The AR arrow "
        "graph is cyclic, both shores satisfy exact translation incidence, and "
        "neither shore has a graph source. Matching projective tops to unique "
        "injective socles derives `nu={0:3,1:4,2:1}`; this is not a guessed "
        "predecessor-label completion.",
        "",
        "## Existing exact-corpus gate",
        "",
        "| control | Q/S terms | Q/S global toggles | colored anti-isomorphisms | exclusion |",
        "|---|---:|---|---:|---|",
    ]
    exclusions = {
        "lollipop_dual": "global contraction on both shores",
        "kx4": "empty terminal family",
        "kx5": "empty terminal family",
        "nak2c3": "two special colored transports",
        "loop_two_exits": "global contraction on both shores",
    }
    for row in corpus:
        lines.append(
            f"| `{row['control']}` | {row['Q_count']}/{row['S_count']} | "
            f"`{row['global_toggles_Q']}` / `{row['global_toggles_S']}` | "
            f"{row['colored_TQ_anti_isomorphism_count']} | "
            f"{exclusions[row['control']]} |"
        )
    lines += [
        "",
        "Thus none of the established nonempty cyclic controls reaches the "
        "post-global/post-special-transport gate.",
        "",
        "## Terminal mechanism audit",
        "",
        "The candidate has `3174/3160` Q/S terminal packets, charge `0/0`, no "
        "global sign-reversing coordinate, and no colored TQ anti-isomorphism. "
        "Completed translation sends 2865 Q terms to charge-preserving S terms, "
        "but is neither onto nor a terminal-family bijection. Among 1587 "
        "positive Q terms, 1433 have positive raw images; none has a unique "
        "canonical second-step relay, so the anchor-relative complement is the "
        "whole terminal family.",
        "The relay ambiguity is uniform rather than sporadic: the 1433 raw "
        "anchors have respectively `4,5,6,7` valid second steps with "
        "multiplicities `64,73,562,734`.",
        "",
        "| shore | mandatory frame `(a,x,z,b)` | frame edges/matching | unmatched signs | all Hamming edges/matching |",
        "|---|---|---:|---:|---:|",
        f"| Q | `(8,3,16,11)` | 1560/1560 | {len(q_frame['unmatched_negative_masks'])}+/{len(q_frame['unmatched_positive_masks'])}- | 17625/1587 |",
        f"| S | `(8,0,13,12)` | 1560/1560 | {len(s_frame['unmatched_negative_masks'])}+/{len(s_frame['unmatched_positive_masks'])}- | 17609/1580 |",
        "",
        "The signs in the `unmatched` column mean one list for each sign, not "
        "an orientation. The named mandatory-frame theorem therefore leaves "
        "27 Q pairs and 20 S pairs outside its frame slice. This is a genuine "
        "structural-frame residual, but not a noncontractible terminal current: "
        "the full Hamming-one sign graph has a perfect matching on each shore. "
        "Those additional edges use a mask-dependent mixture of coordinates; "
        "the certificate does not promote that arbitrary matching to a natural "
        "chain mechanism.",
        "",
        "For the explicitly ordered Hopcroft--Karp matching recorded by the verifier, the "
        f"Q toggle-frequency histogram is `{shore_data['Q']['all_Hamming_one_sign_matching']['matching_coordinate_histogram']}`; only "
        f"`{shore_data['Q']['all_Hamming_one_sign_matching']['matched_mandatory_frame_edge_count']}/1587` selected edges are certified Q-frame edges. "
        f"The S histogram is `{shore_data['S']['all_Hamming_one_sign_matching']['matching_coordinate_histogram']}`; "
        f"`{shore_data['S']['all_Hamming_one_sign_matching']['matched_mandatory_frame_edge_count']}/1580` selected edges are certified S-frame edges. "
        "The JSON further classifies every selected edge by coordinate and "
        "frame status. These frequencies depend on the chosen maximum matching; "
        "they are a priority-rule diagnostic, not a canonical invariant.",
        "",
        "## Retired directed extension",
        "",
        "The single chiral one-point extension of the charge-one `BA=0` "
        "preprojective-A3 quotient is included in the same verifier. Add "
        "`d:1->4` and impose `aA=Bb=BA=Ad=0`, `Aa=bB`. QPA knitting "
        "terminates with 16 indecomposables; its Q/S wall families have "
        "224/50 terms, charge 0/0, and no colored TQ anti-isomorphism. But "
        "module coordinate 3 is a Q graph source and globally reverses all "
        "224 Q terminal signs. The extension is therefore retired at the "
        "global-source gate.",
        "",
        "## Exact OP check",
        "",
        "Fac(A), Sub(A), and Fac(Aop) have the identical profile",
        "",
        f"`{q_profile}`",
        "",
        f"of total size `{sum(q_profile)}`. Hence this candidate is neither an "
        "OP nor a weak-OP mismatch.",
        "",
        "## Boundary reached",
        "",
        "This is the first nonempty exact control in the audited set to survive "
        "global coordinates, colored TQ transport, completed-total transport, "
        "and the canonical anchor relay. It isolates a sharp next discriminator: "
        "either make the mask-dependent Hamming matching natural, or find a "
        "chiral actual AR sector whose sign graph itself has a Hall defect or "
        "nonzero component augmentation. No such genuinely noncontractible "
        "sector is claimed here.",
    ]
    OUTPUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUTPUT_JSON.relative_to(ROOT)}")
    print(f"wrote {OUTPUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

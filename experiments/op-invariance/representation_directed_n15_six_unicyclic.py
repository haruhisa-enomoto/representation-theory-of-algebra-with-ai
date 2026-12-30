"""Exact six-simple unicyclic controls for the n=15 directed OP boundary.

The proof note reduces every non-radical case to wedge count two.  Its
radical-square-zero quotient must have exactly fourteen indecomposables, and
the unique module outside that quotient is simultaneously projective and
injective.  This script classifies the relevant orientations, performs the
weak-positive Tits-root and field-independent Hom-cycle screens, quotients the
remaining source-sink placements by graph automorphism and opposite, and
computes the direct-sum-safe symbolic profiles of the eight survivors.

Run from the repository root with

    bash tools/uv-run python \
      experiments/op-invariance/representation_directed_n15_six_unicyclic.py
"""
from __future__ import annotations

from datetime import datetime
import hashlib
import itertools
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_closure import gap_program_cfg, horn_profiles, parse_gap  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n15_six_unicyclic.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n15_six_unicyclic.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n15_six_unicyclic.py"
)
CONVENTIONS = (
    "right modules; paths are written left-to-right; binomial relations are "
    "normalized to equality of their two paths; profiles use kept-set "
    "cardinality; quotient closure uses arbitrary direct-sum traces and "
    "submodule closure uses joint kernels"
)


GRAPHS = {
    "square_same_pendants": {
        "description": "a square with two pendants at the same cycle vertex",
        "edges": [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3)],
    },
    "square_adjacent_pendants": {
        "description": "a square with pendants at adjacent cycle vertices",
        "edges": [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (3, 5)],
    },
    "square_opposite_pendants": {
        "description": "a square with pendants at opposite cycle vertices",
        "edges": [(0, 2), (1, 3), (2, 4), (2, 5), (3, 4), (3, 5)],
    },
    "square_length_two_tail": {
        "description": "a square with a length-two tail",
        "edges": [(0, 4), (0, 5), (1, 3), (1, 4), (2, 3), (2, 4)],
    },
    "pentagon_pendant": {
        "description": "a pentagon with one pendant",
        "edges": [(0, 1), (0, 4), (1, 2), (1, 5), (2, 3), (3, 4)],
    },
    "six_cycle": {
        "description": "the six-cycle",
        "edges": [(0, 1), (0, 5), (1, 2), (2, 3), (3, 4), (4, 5)],
    },
}


DENSE_GRAPHS = {
    "dense_1": [(0, 2), (1, 2), (1, 4), (2, 3), (2, 5), (3, 4), (4, 5)],
    "dense_2": [(0, 2), (1, 2), (1, 3), (1, 4), (2, 5), (3, 5), (4, 5)],
    "dense_3": [(0, 1), (0, 3), (0, 5), (1, 2), (2, 3), (3, 4), (4, 5)],
    "dense_4": [(0, 1), (0, 4), (0, 5), (1, 2), (2, 3), (3, 4), (3, 5)],
}


ALL_UNDIRECTED_EDGES = list(itertools.combinations(range(6), 2))


def connected_graph(edges):
    adjacency = {vertex: set() for vertex in range(6)}
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adjacency[u] - seen:
            seen.add(v)
            stack.append(v)
    return len(seen) == 6


def triangle_free_graph(edges):
    edge_set = {frozenset(edge) for edge in edges}
    return not any(
        frozenset((i, j)) in edge_set
        and frozenset((i, k)) in edge_set
        and frozenset((j, k)) in edge_set
        for i, j, k in itertools.combinations(range(6), 3)
    )


def canonical_graph(edges):
    return min(
        tuple(sorted(
            tuple(sorted((permutation[u], permutation[v])))
            for u, v in edges
        ))
        for permutation in itertools.permutations(range(6))
    )


def graph_shapes(edge_count):
    shapes = {}
    for edges in itertools.combinations(ALL_UNDIRECTED_EDGES, edge_count):
        if not connected_graph(edges) or not triangle_free_graph(edges):
            continue
        key = canonical_graph(edges)
        shapes.setdefault(key, [list(edge) for edge in edges])
    return shapes


BASE_ORIENTATIONS = {
    "adjacent_bad": {
        "graph": "square_adjacent_pendants",
        "arrows": [(0, 2), (0, 3), (4, 0), (2, 1), (1, 3), (3, 5)],
        "expected": (12, 15, False),
    },
    "opposite_good": {
        "graph": "square_opposite_pendants",
        "arrows": [(0, 2), (3, 1), (2, 4), (2, 5), (4, 3), (5, 3)],
        "expected": (14, 14, True),
    },
    "tail_good": {
        "graph": "square_length_two_tail",
        "arrows": [(0, 4), (5, 0), (1, 3), (4, 1), (2, 3), (4, 2)],
        "expected": (14, 14, True),
    },
    "tail_bad": {
        "graph": "square_length_two_tail",
        "arrows": [(0, 4), (5, 0), (1, 3), (4, 1), (3, 2), (4, 2)],
        "expected": (12, 15, False),
    },
    "pentagon_bad": {
        "graph": "pentagon_pendant",
        "arrows": [(0, 1), (0, 4), (2, 1), (1, 5), (3, 2), (4, 3)],
        "expected": (14, 15, False),
    },
    "pentagon_good": {
        "graph": "pentagon_pendant",
        "arrows": [(0, 1), (4, 0), (2, 1), (1, 5), (3, 2), (3, 4)],
        "expected": (14, 14, True),
    },
    "cycle_rad2_fifteen": {
        "graph": "six_cycle",
        "arrows": [(0, 1), (0, 5), (1, 2), (2, 3), (3, 4), (4, 5)],
        "expected": (15, 15, False),
    },
    "cycle_good": {
        "graph": "six_cycle",
        "arrows": [(0, 1), (0, 5), (1, 2), (2, 3), (3, 4), (5, 4)],
        "expected": (14, 14, True),
    },
    "cycle_no_endpoint_pair": {
        "graph": "six_cycle",
        "arrows": [(0, 1), (0, 5), (1, 2), (2, 3), (4, 3), (5, 4)],
        "expected": (14, 14, True),
    },
}


MONOMIAL_PROFILE = [
    1, 6, 21, 53, 105, 171, 234, 273,
    273, 234, 171, 105, 53, 21, 6, 1,
]
BINOMIAL_PROFILE = [
    1, 6, 21, 52, 100, 157, 207, 234,
    229, 195, 144, 91, 48, 20, 6, 1,
]


CANDIDATES = {
    "six_cycle_internal": {
        "base": "cycle_good",
        "source": 1,
        "target": 3,
        "expected_profile": MONOMIAL_PROFILE,
    },
    "pentagon_pendant_from_2": {
        "base": "pentagon_good",
        "source": 2,
        "target": 5,
        "expected_profile": MONOMIAL_PROFILE,
    },
    "pentagon_pendant_from_0": {
        "base": "pentagon_good",
        "source": 0,
        "target": 5,
        "expected_profile": MONOMIAL_PROFILE,
    },
    "opposite_pendants_outer": {
        "base": "opposite_good",
        "source": 0,
        "target": 4,
        "expected_profile": MONOMIAL_PROFILE,
    },
    "opposite_pendants_diamond": {
        "base": "opposite_good",
        "source": 2,
        "target": 3,
        "expected_profile": BINOMIAL_PROFILE,
    },
    "square_tail_pendant": {
        "base": "tail_good",
        "source": 5,
        "target": 4,
        "expected_profile": MONOMIAL_PROFILE,
    },
    "square_tail_diamond": {
        "base": "tail_good",
        "source": 4,
        "target": 3,
        "expected_profile": BINOMIAL_PROFILE,
    },
    "square_tail_outer": {
        "base": "tail_good",
        "source": 0,
        "target": 1,
        "expected_profile": MONOMIAL_PROFILE,
    },
}


def automorphisms(edges):
    edge_set = {frozenset(edge) for edge in edges}
    return [
        permutation
        for permutation in itertools.permutations(range(6))
        if {
            frozenset((permutation[u], permutation[v])) for u, v in edges
        } == edge_set
    ]


def orientations(edges):
    for bits in itertools.product((0, 1), repeat=len(edges)):
        arrows = tuple(
            edge if bit == 0 else (edge[1], edge[0])
            for edge, bit in zip(edges, bits)
        )
        if directed_acyclic(arrows):
            yield arrows


def directed_acyclic(arrows):
    outgoing = {vertex: set() for vertex in range(6)}
    indegree = [0] * 6
    for source, target in arrows:
        outgoing[source].add(target)
        indegree[target] += 1
    queue = [vertex for vertex in range(6) if indegree[vertex] == 0]
    seen = 0
    while queue:
        source = queue.pop()
        seen += 1
        for target in outgoing[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return seen == 6


def wedge_count(arrows):
    indegree = [0] * 6
    outdegree = [0] * 6
    for source, target in arrows:
        outdegree[source] += 1
        indegree[target] += 1
    return sum(
        a * (a - 1) // 2 + b * (b - 1) // 2
        for a, b in zip(indegree, outdegree)
    )


def canonical_orientation(arrows, autos):
    keys = []
    for reverse in (False, True):
        moved = (
            [(target, source) for source, target in arrows]
            if reverse else arrows
        )
        for permutation in autos:
            keys.append(tuple(sorted(
                (permutation[source], permutation[target])
                for source, target in moved
            )))
    return min(keys)


def orientation_classification(graph):
    autos = automorphisms(graph["edges"])
    records = {}
    for arrows in orientations(graph["edges"]):
        key = canonical_orientation(arrows, autos)
        records.setdefault(key, {
            "arrows": [list(arrow) for arrow in arrows],
            "wedge_count": wedge_count(arrows),
        })
    return [records[key] for key in sorted(records)]


def length_two_paths(arrows):
    return sorted(
        (source, middle, target)
        for source, middle in arrows
        for other, target in arrows
        if middle == other
    )


def tits_value(vector, arrows, relation_endpoints):
    value = sum(entry * entry for entry in vector)
    value -= sum(vector[source] * vector[target] for source, target in arrows)
    value += sum(
        vector[source] * vector[target]
        for source, target in relation_endpoints
    )
    return value


def additive_root_closure(arrows, relation_endpoints, limit=16):
    roots = {
        tuple(int(i == j) for i in range(6))
        for j in range(6)
    }
    queue = list(roots)
    while queue and len(roots) < limit:
        root = queue.pop()
        for index in range(6):
            extended = list(root)
            extended[index] += 1
            extended = tuple(extended)
            if extended in roots:
                continue
            if tits_value(extended, arrows, relation_endpoints) == 1:
                roots.add(extended)
                queue.append(extended)
                if len(roots) >= limit:
                    break
    return roots, not queue


def connected(vertices, edges):
    if len(vertices) == 1:
        return True
    adjacency = {vertex: set() for vertex in vertices}
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = {next(iter(vertices))}
    stack = list(seen)
    while stack:
        u = stack.pop()
        for v in adjacency[u] - seen:
            seen.add(v)
            stack.append(v)
    return seen == vertices


def radical_square_zero_modules(arrows):
    paths = [
        (first, second)
        for first, (_source, middle) in enumerate(arrows)
        for second, (other, _target) in enumerate(arrows)
        if middle == other
    ]
    modules = []
    for support_mask in range(1, 1 << 6):
        support = frozenset(
            vertex for vertex in range(6) if support_mask >> vertex & 1
        )
        available = [
            index for index, (u, v) in enumerate(arrows)
            if u in support and v in support
        ]
        for active_mask in range(1 << len(available)):
            active = frozenset(
                available[index]
                for index in range(len(available))
                if active_mask >> index & 1
            )
            if any(
                first in active and second in active
                for first, second in paths
            ):
                continue
            if not connected(
                support, [arrows[index] for index in active]
            ):
                continue
            modules.append({"support": support, "active": active})
    return sorted(
        modules,
        key=lambda module: (
            len(module["support"]),
            tuple(module["support"]),
            tuple(module["active"]),
        ),
    )


def detected_support(source, target, arrows):
    common = source["support"] & target["support"]
    forced_zero = set()
    equalities = []
    for arrow, (u, v) in enumerate(arrows):
        if u not in source["support"] or v not in target["support"]:
            continue
        left = u if u in common and arrow in target["active"] else None
        right = v if v in common and arrow in source["active"] else None
        if left is not None and right is not None:
            equalities.append((left, right))
        elif left is not None:
            forced_zero.add(left)
        elif right is not None:
            forced_zero.add(right)

    adjacency = {vertex: set() for vertex in common}
    for u, v in equalities:
        adjacency[u].add(v)
        adjacency[v].add(u)
    detected = set()
    unseen = set(common)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        stack = [seed]
        while stack:
            u = stack.pop()
            for v in adjacency[u] - component:
                component.add(v)
                unseen.discard(v)
                stack.append(v)
        if component.isdisjoint(forced_zero):
            detected.update(component)
    return frozenset(detected)


def hom_graph_cycle(modules, arrows):
    graph = {
        source: {
            target
            for target in range(len(modules))
            if source != target
            and detected_support(modules[source], modules[target], arrows)
        }
        for source in range(len(modules))
    }
    color = [0] * len(modules)
    stack = []

    def visit(source):
        color[source] = 1
        stack.append(source)
        for target in graph[source]:
            if color[target] == 1:
                return stack[stack.index(target):] + [target]
            if color[target] == 0:
                cycle = visit(target)
                if cycle:
                    return cycle
        stack.pop()
        color[source] = 2
        return None

    for source in graph:
        if color[source] == 0:
            cycle = visit(source)
            if cycle:
                return cycle
    return None


def closed_profile(modules, arrows, quotient):
    n = len(modules)
    contributions = [[frozenset() for _ in range(n)] for _ in range(n)]
    for selected in range(n):
        for target in range(n):
            contributions[selected][target] = (
                detected_support(modules[selected], modules[target], arrows)
                if quotient
                else detected_support(modules[target], modules[selected], arrows)
            )
    profile = [0] * (n + 1)
    for state in range(1 << n):
        closed = True
        for target in range(n):
            if state >> target & 1:
                continue
            covered = frozenset().union(*(
                contributions[selected][target]
                for selected in range(n)
                if state >> selected & 1
            ))
            if covered == modules[target]["support"]:
                closed = False
                break
        if closed:
            profile[state.bit_count()] += 1
    return profile


def endpoint_pairs(arrows):
    outgoing = {vertex: set() for vertex in range(6)}
    incoming = {vertex: set() for vertex in range(6)}
    for source, target in arrows:
        outgoing[source].add(target)
        incoming[target].add(source)
    return [
        (source, target, tuple(sorted(outgoing[source])))
        for source in range(6)
        for target in range(6)
        if outgoing[source]
        and outgoing[source] == incoming[target]
    ]


def relation_data(arrows, source, target):
    paths = length_two_paths(arrows)
    survivors = tuple(
        path for path in paths
        if path[0] == source and path[-1] == target
    )
    if len(survivors) not in (1, 2):
        raise AssertionError((source, target, survivors))
    mono = tuple(path for path in paths if path not in survivors)
    bi = (tuple(sorted(survivors)),) if len(survivors) == 2 else ()
    return mono, bi, survivors


def canonical_presentation(arrows, mono, bi, autos):
    keys = []
    for reverse in (False, True):
        moved_arrows = (
            [(v, u) for u, v in arrows] if reverse else list(arrows)
        )
        moved_mono = (
            [tuple(reversed(path)) for path in mono]
            if reverse else list(mono)
        )
        moved_bi = (
            [tuple(tuple(reversed(path)) for path in pair) for pair in bi]
            if reverse else list(bi)
        )
        for permutation in autos:
            keys.append((
                tuple(sorted(
                    (permutation[u], permutation[v]) for u, v in moved_arrows
                )),
                tuple(sorted(
                    tuple(permutation[x] for x in path) for path in moved_mono
                )),
                tuple(sorted(
                    tuple(sorted(
                        tuple(permutation[x] for x in path) for path in pair
                    ))
                    for pair in moved_bi
                )),
            ))
    return min(keys)


def candidate_modules(arrows, source, target):
    base = radical_square_zero_modules(arrows)
    middles = sorted(
        middle for middle in range(6)
        if (source, middle) in arrows and (middle, target) in arrows
    )
    active = frozenset(
        index for index, edge in enumerate(arrows)
        if (edge[0] == source and edge[1] in middles)
        or (edge[0] in middles and edge[1] == target)
    )
    outsider = {
        "support": frozenset({source, target, *middles}),
        "active": active,
    }
    return base + [outsider], middles


def qpa_config(arrows, mono, bi):
    names = {edge: f"a{index}" for index, edge in enumerate(arrows)}

    def word(path):
        return [names[edge] for edge in zip(path, path[1:])]

    return {
        "vertices": [str(vertex) for vertex in range(6)],
        "arrows": [
            (names[edge], str(edge[0]), str(edge[1])) for edge in arrows
        ],
        "mono": [word(path) for path in mono],
        "bi": [(word(left), word(right)) for left, right in bi],
    }


def qpa_record(arrows, mono, bi, field):
    status, output = run_gap_program(
        gap_program_cfg(qpa_config(arrows, mono, bi), p=field, cap=25), 120
    )
    if status != "ok":
        raise RuntimeError((status, output[-2000:]))
    dvs, _isproj, _tau, _mid, _radp, img = parse_gap(output)
    dimensions = [sum(dvs[index]) for index in range(len(dvs))]
    profile_q, profile_s = horn_profiles(field, img, dimensions)
    hom_rows = [f"{key}:{img[key]}" for key in sorted(img)]
    return {
        "field": field,
        "number_of_indeccomposables": len(dvs),
        "dimension_vectors": [list(dvs[index]) for index in range(len(dvs))],
        "dimension_vectors_distinct": len(set(dvs.values())) == len(dvs),
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "hom_image_hash": hashlib.sha256("\n".join(hom_rows).encode()).hexdigest(),
    }


def serialize_modules(modules):
    return [
        {
            "support": sorted(module["support"]),
            "active_arrow_indices": sorted(module["active"]),
        }
        for module in modules
    ]


def main():
    unicyclic_shapes = graph_shapes(6)
    dense_shapes = graph_shapes(7)
    assert len(unicyclic_shapes) == 6
    assert len(dense_shapes) == 4
    assert set(unicyclic_shapes) == {
        canonical_graph(graph["edges"]) for graph in GRAPHS.values()
    }
    assert set(dense_shapes) == {
        canonical_graph(edges) for edges in DENSE_GRAPHS.values()
    }

    dense_wedge_histograms = {}
    for name, edges in DENSE_GRAPHS.items():
        autos = automorphisms(edges)
        records = {}
        for arrows in orientations(edges):
            key = canonical_orientation(arrows, autos)
            records.setdefault(key, wedge_count(arrows))
        dense_wedge_histograms[name] = {
            str(wedge): sum(value == wedge for value in records.values())
            for wedge in sorted(set(records.values()))
        }
    assert [
        min(int(wedge) for wedge in histogram)
        for histogram in dense_wedge_histograms.values()
    ] == [5, 4, 4, 4]

    orientation_records = {
        name: orientation_classification(graph)
        for name, graph in GRAPHS.items()
    }
    wedge_histograms = {
        name: {
            str(wedge): sum(record["wedge_count"] == wedge for record in records)
            for wedge in sorted({record["wedge_count"] for record in records})
        }
        for name, records in orientation_records.items()
    }
    assert [
        sum(record["wedge_count"] == 2 for record in orientation_records[name])
        for name in GRAPHS
    ] == [0, 1, 1, 2, 2, 3]

    classified_w2_keys = {
        (graph_name, canonical_orientation(
            [tuple(arrow) for arrow in record["arrows"]],
            automorphisms(GRAPHS[graph_name]["edges"]),
        ))
        for graph_name, records in orientation_records.items()
        for record in records
        if record["wedge_count"] == 2
    }
    named_w2_keys = {
        (cfg["graph"], canonical_orientation(
            cfg["arrows"], automorphisms(GRAPHS[cfg["graph"]]["edges"])
        ))
        for cfg in BASE_ORIENTATIONS.values()
    }
    assert classified_w2_keys == named_w2_keys

    base_screens = {}
    for name, cfg in BASE_ORIENTATIONS.items():
        arrows = cfg["arrows"]
        paths = length_two_paths(arrows)
        relation_endpoints = [(path[0], path[-1]) for path in paths]
        roots, finished = additive_root_closure(arrows, relation_endpoints)
        if not finished:
            root_count = ">15"
        else:
            root_count = len(roots)
        modules = radical_square_zero_modules(arrows)
        cycle = hom_graph_cycle(modules, arrows)
        expected_roots, expected_thin, expected_acyclic = cfg["expected"]
        assert root_count == expected_roots
        assert len(modules) == expected_thin
        assert (cycle is None) == expected_acyclic
        base_screens[name] = {
            "graph": cfg["graph"],
            "arrows": [list(arrow) for arrow in arrows],
            "radical_square_zero_relations": [list(path) for path in paths],
            "additive_root_closure_count": root_count,
            "additive_roots": [list(root) for root in sorted(roots)],
            "explicit_thin_module_count": len(modules),
            "thin_modules": serialize_modules(modules),
            "nonzero_hom_graph_acyclic": cycle is None,
            "hom_cycle_indices": cycle,
            "endpoint_pairs": [list(pair) for pair in endpoint_pairs(arrows)],
        }

    raw_candidate_keys = set()
    raw_candidate_members = {}
    for base_name in ("opposite_good", "tail_good", "pentagon_good", "cycle_good"):
        cfg = BASE_ORIENTATIONS[base_name]
        graph = GRAPHS[cfg["graph"]]
        autos = automorphisms(graph["edges"])
        for source, target, _middles in endpoint_pairs(cfg["arrows"]):
            mono, bi, survivors = relation_data(cfg["arrows"], source, target)
            key = canonical_presentation(cfg["arrows"], mono, bi, autos)
            full_key = (cfg["graph"], key)
            raw_candidate_keys.add(full_key)
            raw_candidate_members.setdefault(str(key), []).append({
                "base": base_name,
                "source": source,
                "target": target,
                "surviving_paths": [list(path) for path in survivors],
            })
    assert len(raw_candidate_keys) == 8

    candidate_keys = set()
    candidate_records = {}
    for name, cfg in CANDIDATES.items():
        base = BASE_ORIENTATIONS[cfg["base"]]
        arrows = base["arrows"]
        graph = GRAPHS[base["graph"]]
        mono, bi, survivors = relation_data(
            arrows, cfg["source"], cfg["target"]
        )
        key = canonical_presentation(
            arrows, mono, bi, automorphisms(graph["edges"])
        )
        candidate_keys.add((base["graph"], key))

        modules, middles = candidate_modules(
            arrows, cfg["source"], cfg["target"]
        )
        assert len(modules) == 15
        assert hom_graph_cycle(modules, arrows) is None
        profile_q = closed_profile(modules, arrows, True)
        profile_s = closed_profile(modules, arrows, False)
        assert profile_q == cfg["expected_profile"]
        assert profile_s == cfg["expected_profile"]

        finite_fields = {
            str(field): qpa_record(arrows, mono, bi, field)
            for field in (2, 3)
        }
        for record in finite_fields.values():
            assert record["number_of_indeccomposables"] == 15
            assert record["dimension_vectors_distinct"]
            assert record["profile_Q"] == cfg["expected_profile"]
            assert record["profile_S"] == cfg["expected_profile"]

        candidate_records[name] = {
            "graph": base["graph"],
            "arrows": [list(arrow) for arrow in arrows],
            "source": cfg["source"],
            "target": cfg["target"],
            "intermediate_vertices": middles,
            "monomial_relations": [list(path) for path in mono],
            "binomial_relations": [
                [list(left), list(right)] for left, right in bi
            ],
            "surviving_length_two_paths": [list(path) for path in survivors],
            "thin_modules": serialize_modules(modules),
            "nonzero_hom_graph_acyclic": True,
            "symbolic_profile_Q": profile_q,
            "symbolic_profile_S": profile_s,
            "factorization": (
                "[3]_q^3 [4]_q^3"
                if not bi
                else "[2]_q [3]_q^3 [4]_q "
                "(q^5+q^4+q^3+2q^2+q+1)"
            ),
            "finite_field_checks": finite_fields,
        }
    assert candidate_keys == raw_candidate_keys

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all acyclic orientations of the four connected triangle-free "
            "seven-edge graphs and the six unicyclic graphs on six vertices, "
            "modulo graph automorphism and opposite; exact radical-square-zero "
            "Tits/Hom screens; all unique "
            "projective-injective source-sink placements; field-independent "
            "symbolic profiles and independent QPA checks over GF(2),GF(3)"
        ),
        "connected_triangle_free_graph_shape_counts": {
            "six_edges": len(unicyclic_shapes),
            "seven_edges": len(dense_shapes),
        },
        "seven_edge_wedge_histograms": dense_wedge_histograms,
        "orientation_wedge_histograms": wedge_histograms,
        "orientation_classification": orientation_records,
        "wedge_two_radical_square_zero_screens": base_screens,
        "raw_candidate_equivalence_members": raw_candidate_members,
        "fifteen_object_candidates": candidate_records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=15: six-simple unicyclic controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "## Orientation and radical-square-zero screen",
        "",
        "The four connected triangle-free seven-edge graph shapes have minimum wedge counts `5,4,4,4`, so the size bound excludes every graph with at least seven edges.",
        "",
        "The six unicyclic graph shapes have respectively `0,1,1,2,2,3` wedge-count-two orientation classes. Wedge-count-three cases are radical-square-zero equality cases. Of the nine wedge-count-two classes, four radical-square-zero quotients contain field-independent Hom cycles (one of those already has fifteen thin indecomposables), and one further acyclic fourteen-object quotient has no possible projective-injective endpoint pair. The remaining four quotient orientations yield twelve raw endpoint placements and eight presentations modulo graph automorphism and opposite.",
        "",
        "## Fifteen-object profiles",
        "",
        "| presentation | relation type | common Q/S profile | GF(2)/GF(3) |",
        "|---|---|---|---|",
    ]
    for name, record in candidate_records.items():
        relation_type = "binomial diamond" if record["binomial_relations"] else "monomial single path"
        lines.append(
            f"| `{name}` | {relation_type} | `{record['factorization']}` | exact match |"
        )
    lines += [
        "",
        f"The six monomial cases have coefficient profile `{MONOMIAL_PROFILE}`.",
        "",
        f"The two binomial-diamond cases have coefficient profile `{BINOMIAL_PROFILE}`.",
        "",
        "Each survivor consists of the fourteen thin modules of its radical-square-zero quotient plus one thin projective-injective outsider. In a binomial case the outsider is the commutative diamond; in a monomial case it is the sole live length-two path. Naturality imposes only scalar equality and zero constraints, so the Hom-cycle and arbitrary-direct-sum trace/joint-kernel calculations are field-independent. Exhausting all `2^15` kept sets gives the displayed identities. QPA over GF(2) and GF(3) independently reproduces all module counts, distinct dimension vectors, and profiles.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

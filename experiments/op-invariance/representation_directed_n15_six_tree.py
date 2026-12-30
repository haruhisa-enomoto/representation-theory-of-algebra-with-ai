"""Exact six-simple tree controls for the n=15 directed OP boundary.

The accompanying proof note reduces the non-Dynkin tree case to the
degree-four-tail and double-trivalent trees.  This script classifies every
remaining monomial presentation up to graph automorphism and opposite.  Its
root screen is exact under the representation-directed hypothesis: weak
positivity implies that every nonsimple positive 1-root can be reduced by a
standard basis vector to another positive 1-root.  The six surviving
presentations already have fifteen explicit thin indecomposables, so the
n=15 hypothesis makes their module lists exhaustive over an arbitrary
algebraically closed field.

Run from the repository root with

    bash tools/uv-run python \
      experiments/op-invariance/representation_directed_n15_six_tree.py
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


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n15_six_tree.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n15_six_tree.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n15_six_tree.py"
)
CONVENTIONS = (
    "right modules; bound-quiver paths are written left-to-right; profiles "
    "use kept-set cardinality; quotient closure uses arbitrary direct-sum "
    "traces and submodule closure uses joint kernels; a listed thin module "
    "has one-dimensional spaces on its support and identity maps on every "
    "induced arrow"
)


GRAPHS = {
    "degree4_tail": {
        "description": "degree-four center with one subdivided arm",
        "edges": [(0, 1), (1, 2), (1, 4), (1, 5), (2, 3)],
    },
    "double_trivalent": {
        "description": "two adjacent trivalent vertices",
        "edges": [(0, 1), (0, 2), (0, 3), (3, 4), (3, 5)],
    },
}


PROFILE_A = [
    1, 6, 20, 49, 95, 152, 205, 236,
    234, 200, 147, 92, 48, 20, 6, 1,
]
PROFILE_B = [
    1, 6, 20, 48, 91, 143, 191, 220,
    220, 191, 143, 91, 48, 20, 6, 1,
]
PROFILE_C = [
    1, 6, 20, 49, 95, 152, 206, 239,
    239, 206, 152, 95, 49, 20, 6, 1,
]


CANDIDATES = {
    "degree4_two_cross_paths": {
        "graph": "degree4_tail",
        "arrows": [(0, 1), (1, 2), (1, 4), (5, 1), (2, 3)],
        "relations": [(0, 1, 4), (1, 2, 3), (5, 1, 2)],
        "description": "two live length-two paths crossing the degree-four center",
        "expected_profile": PROFILE_A,
        "factorization": (
            "(q+1)^2(q^2+1)(q^2+q+1)^2"
            "(q^3+q+1)(q^4+2q^3+2q^2+q+1)"
        ),
    },
    "degree4_internal_arm": {
        "graph": "degree4_tail",
        "arrows": [(0, 1), (1, 2), (1, 4), (5, 1), (2, 3)],
        "relations": [(0, 1, 2), (0, 1, 4), (5, 1, 2), (5, 1, 4)],
        "description": "the sole live length-two path is internal to the long arm",
        "expected_profile": PROFILE_B,
        "factorization": "[2]_q [3]_q^2 [4]_q^2 [5]_q",
    },
    "degree4_radical_square_zero": {
        "graph": "degree4_tail",
        "arrows": [(0, 1), (1, 2), (1, 4), (5, 1), (3, 2)],
        "relations": [(0, 1, 2), (0, 1, 4), (5, 1, 2), (5, 1, 4)],
        "description": "the wedge-count-three radical-square-zero presentation",
        "expected_profile": PROFILE_B,
        "factorization": "[2]_q [3]_q^2 [4]_q^2 [5]_q",
    },
    "double_one_central_path": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (0, 2), (3, 0), (3, 4), (5, 3)],
        "relations": [(3, 0, 1), (5, 3, 0), (5, 3, 4)],
        "description": "one live path through one trivalent vertex",
        "expected_profile": PROFILE_B,
        "factorization": "[2]_q [3]_q^2 [4]_q^2 [5]_q",
    },
    "double_two_paths_length_three_zero": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (0, 2), (3, 0), (4, 3), (5, 3)],
        "relations": [(3, 0, 2), (4, 3, 0, 1), (5, 3, 0)],
        "description": "two live length-two paths with their composite killed",
        "expected_profile": PROFILE_C,
        "factorization": "[2]_q [3]_q [4]_q^4",
    },
    "double_balanced_outer_path": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (2, 0), (0, 3), (3, 4), (5, 3)],
        "relations": [(0, 3, 4), (2, 0, 1), (2, 0, 3)],
        "description": "the sole live path lies on an outer arm",
        "expected_profile": PROFILE_B,
        "factorization": "[2]_q [3]_q^2 [4]_q^2 [5]_q",
    },
}


def automorphisms(edges):
    edge_set = {frozenset(edge) for edge in edges}
    return [
        permutation
        for permutation in itertools.permutations(range(6))
        if {
            frozenset((permutation[u], permutation[v]))
            for u, v in edges
        } == edge_set
    ]


def orientations(edges):
    for bits in itertools.product((0, 1), repeat=len(edges)):
        yield tuple(
            edge if bit == 0 else (edge[1], edge[0])
            for edge, bit in zip(edges, bits)
        )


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


def directed_paths(arrows):
    outgoing = {}
    for source, target in arrows:
        outgoing.setdefault(source, []).append(target)
    result = []

    def extend(path):
        if len(path) >= 3:
            result.append(tuple(path))
        for target in outgoing.get(path[-1], []):
            extend(path + [target])

    for vertex in range(6):
        extend([vertex])
    return sorted(set(result))


def contains(long_path, short_path):
    return any(
        long_path[index:index + len(short_path)] == short_path
        for index in range(len(long_path) - len(short_path) + 1)
    )


def relation_antichains(paths):
    for mask in range(1 << len(paths)):
        chosen = tuple(
            paths[index] for index in range(len(paths)) if mask >> index & 1
        )
        if any(
            i != j and contains(left, right)
            for i, left in enumerate(chosen)
            for j, right in enumerate(chosen)
        ):
            continue
        yield chosen


def canonical(arrows, relations, autos):
    keys = []
    for reverse in (False, True):
        moved_arrows = (
            tuple((target, source) for source, target in arrows)
            if reverse else tuple(arrows)
        )
        moved_relations = (
            tuple(tuple(reversed(path)) for path in relations)
            if reverse else tuple(relations)
        )
        for permutation in autos:
            keys.append((
                tuple(sorted(
                    (permutation[source], permutation[target])
                    for source, target in moved_arrows
                )),
                tuple(sorted(
                    tuple(permutation[vertex] for vertex in path)
                    for path in moved_relations
                )),
            ))
    return min(keys)


def thin_supports(edges, relations):
    """All connected thin modules which satisfy the monomial relations."""
    result = []
    edge_sets = [frozenset(edge) for edge in edges]
    relation_sets = [frozenset(path) for path in relations]
    for mask in range(1, 1 << 6):
        support = frozenset(i for i in range(6) if mask >> i & 1)
        induced = [edge for edge in edge_sets if edge <= support]
        if len(induced) != len(support) - 1:
            continue
        if any(relation <= support for relation in relation_sets):
            continue
        result.append(support)
    return sorted(result, key=lambda support: (len(support), tuple(support)))


def tits_value(vector, edges, relations):
    value = sum(entry * entry for entry in vector)
    value -= sum(vector[source] * vector[target] for source, target in edges)
    value += sum(vector[path[0]] * vector[path[-1]] for path in relations)
    return value


def additive_root_closure(edges, relations, limit=16):
    """Generate roots from simples; exhaustive whenever q is weakly positive."""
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
            if tits_value(extended, edges, relations) == 1:
                roots.add(extended)
                queue.append(extended)
                if len(roots) >= limit:
                    break
    return roots, not queue


def classify_graph(graph_name, graph):
    edges = graph["edges"]
    autos = automorphisms(edges)
    presentations = {}
    for arrows in orientations(edges):
        wedges = wedge_count(arrows)
        if wedges not in (2, 3):
            continue
        for relations in relation_antichains(directed_paths(arrows)):
            key = canonical(arrows, relations, autos)
            if key in presentations:
                continue
            modules = thin_supports(edges, relations)
            if len(modules) > 15:
                root_count = ">15"
                roots = None
            else:
                roots, finished = additive_root_closure(edges, relations)
                root_count = len(roots) if finished else ">15"
            presentations[key] = {
                "graph": graph_name,
                "arrows": [list(arrow) for arrow in arrows],
                "relations": [list(relation) for relation in relations],
                "wedge_count": wedges,
                "thin_module_count": len(modules),
                "additive_root_closure_count": root_count,
                "additive_roots": (
                    [list(root) for root in sorted(roots)] if roots else None
                ),
            }
    return [presentations[key] for key in sorted(presentations)]


def detected_support(source, target, arrows):
    """Union of supports of images of all maps source -> target."""
    common = source & target
    forced_zero = set()
    equalities = []
    for u, v in arrows:
        if u not in source or v not in target:
            continue
        left = u if u in target else None
        right = v if v in source else None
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
            if covered == modules[target]:
                closed = False
                break
        if closed:
            profile[state.bit_count()] += 1
    return profile


def hom_graph_is_acyclic(modules, arrows):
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

    def visit(source):
        color[source] = 1
        for target in graph[source]:
            if color[target] == 1:
                return False
            if color[target] == 0 and not visit(target):
                return False
        color[source] = 2
        return True

    return all(color[source] or visit(source) for source in graph)


def qpa_config(cfg):
    arrows = cfg["arrows"]
    names = [f"a{index}" for index in range(len(arrows))]
    edge_to_name = {edge: names[index] for index, edge in enumerate(arrows)}
    return {
        "vertices": [str(vertex) for vertex in range(6)],
        "arrows": [
            (names[index], str(source), str(target))
            for index, (source, target) in enumerate(arrows)
        ],
        "mono": [
            [edge_to_name[(u, v)] for u, v in zip(path, path[1:])]
            for path in cfg["relations"]
        ],
        "bi": [],
    }


def qpa_record(cfg, field):
    status, output = run_gap_program(
        gap_program_cfg(qpa_config(cfg), p=field, cap=25), 120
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


def histogram(records):
    counts = {}
    for record in records:
        key = (
            record["wedge_count"],
            record["thin_module_count"],
            str(record["additive_root_closure_count"]),
        )
        counts[key] = counts.get(key, 0) + 1
    return [
        {
            "wedge_count": key[0],
            "thin_module_count": key[1],
            "additive_root_closure_count": key[2],
            "multiplicity": multiplicity,
        }
        for key, multiplicity in sorted(counts.items())
    ]


def main():
    classification = {
        name: classify_graph(name, graph) for name, graph in GRAPHS.items()
    }
    assert [len(classification[name]) for name in GRAPHS] == [70, 45]
    boundary_records = [
        record
        for records in classification.values()
        for record in records
        if record["additive_root_closure_count"] == 15
    ]
    assert len(boundary_records) == 6

    candidate_keys = set()
    candidate_records = {}
    for name, cfg in CANDIDATES.items():
        graph = GRAPHS[cfg["graph"]]
        autos = automorphisms(graph["edges"])
        key = canonical(cfg["arrows"], cfg["relations"], autos)
        candidate_keys.add((cfg["graph"], key))
        modules = thin_supports(graph["edges"], cfg["relations"])
        roots, finished = additive_root_closure(
            graph["edges"], cfg["relations"]
        )
        root_supports = {
            frozenset(index for index, entry in enumerate(root) if entry)
            for root in roots
            if max(root) == 1
        }
        assert finished and len(roots) == 15
        assert all(max(root) == 1 for root in roots)
        assert set(modules) == root_supports

        profile_q = closed_profile(modules, cfg["arrows"], True)
        profile_s = closed_profile(modules, cfg["arrows"], False)
        assert profile_q == cfg["expected_profile"]
        assert profile_s == cfg["expected_profile"]
        assert hom_graph_is_acyclic(modules, cfg["arrows"])

        finite_fields = {
            str(field): qpa_record(cfg, field) for field in (2, 3)
        }
        for field_record in finite_fields.values():
            assert field_record["number_of_indeccomposables"] == 15
            assert field_record["dimension_vectors_distinct"]
            assert field_record["profile_Q"] == cfg["expected_profile"]
            assert field_record["profile_S"] == cfg["expected_profile"]

        candidate_records[name] = {
            "description": cfg["description"],
            "graph": cfg["graph"],
            "arrows": [list(arrow) for arrow in cfg["arrows"]],
            "relations": [list(relation) for relation in cfg["relations"]],
            "thin_modules": [sorted(module) for module in modules],
            "positive_roots_under_weak_positivity": [
                list(root) for root in sorted(roots)
            ],
            "nonzero_hom_graph_acyclic": True,
            "symbolic_profile_Q": profile_q,
            "symbolic_profile_S": profile_s,
            "factorization": cfg["factorization"],
            "finite_field_checks": finite_fields,
        }

    classified_keys = set()
    for graph_name, records in classification.items():
        graph = GRAPHS[graph_name]
        autos = automorphisms(graph["edges"])
        for record in records:
            if record["additive_root_closure_count"] != 15:
                continue
            key = canonical(
                [tuple(arrow) for arrow in record["arrows"]],
                [tuple(relation) for relation in record["relations"]],
                autos,
            )
            classified_keys.add((graph_name, key))
    assert classified_keys == candidate_keys

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all monomial relation antichains on wedge-count-two or "
            "wedge-count-three orientations of the two non-Dynkin "
            "six-vertex trees, modulo graph automorphism and opposite; the "
            "additive root screen is exhaustive under the weak positivity "
            "forced by representation-directedness; symbolic profiles are "
            "field-independent and QPA over GF(2),GF(3) is an independent check"
        ),
        "classification_histograms": {
            name: histogram(records) for name, records in classification.items()
        },
        "classification": classification,
        "fifteen_object_candidates": candidate_records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=15: six-simple tree controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "## Exhaustive presentation screen",
        "",
        "| underlying tree | canonical presentations | root-closure fifteen |",
        "|---|---:|---:|",
    ]
    for graph_name, graph in GRAPHS.items():
        records = classification[graph_name]
        lines.append(
            f"| {graph['description']} | {len(records)} | "
            f"{sum(record['additive_root_closure_count'] == 15 for record in records)} |"
        )
    lines += [
        "",
        "For a weakly positive Tits form, every nonsimple positive `1`-root can be reduced by one standard basis vector to another positive `1`-root. Hence the additive root closure is exhaustive for every representation-directed candidate. Exactly six canonical presentations have fifteen roots; in each case all roots are zero-one and are realized by the fifteen displayed connected thin modules.",
        "",
        "## Fifteen-object profiles",
        "",
        "| presentation | Hom graph | common Q/S profile | GF(2)/GF(3) |",
        "|---|---|---|---|",
    ]
    for name, record in candidate_records.items():
        lines.append(
            f"| `{name}` | acyclic | `{record['factorization']}` | exact match |"
        )
    lines += [
        "",
        f"Profile A coefficients: `{PROFILE_A}`.",
        "",
        f"Profile B coefficients: `{PROFILE_B}`.",
        "",
        f"Profile C coefficients: `{PROFILE_C}`.",
        "",
        "Every candidate already has fifteen explicit thin indecomposables, so under the `|ind A|=15` hypothesis this list is exhaustive. Naturality between thin modules imposes only scalar equality and zero constraints. The resulting Hom-image supports, Hom-cycle audit, arbitrary-direct-sum trace criterion, and joint-kernel criterion are therefore field-independent. Exhausting all `2^15` kept sets gives identical quotient and submodule profiles in every case. QPA over GF(2) and GF(3) independently reproduces the counts, distinct dimension vectors, and profiles.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

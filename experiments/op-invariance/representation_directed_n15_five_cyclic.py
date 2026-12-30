"""Exact five-simple cyclic controls at the n=15 directed OP boundary.

The classification enumerates every monomial ideal and every genuinely
binomial ideal on the two triangle-free unicyclic graphs with five vertices.
The additive root screen is exhaustive for a representation-directed algebra.
Every formal monomial fifteen-root output is eliminated by an explicit thin
indecomposable whose dimension vector is not a Tits 1-root.  One binomial
presentation survives.  Its positive-definite Tits form, fifteen thin modules,
Hom equations, and quotient/submodule profiles are certified over an arbitrary
field; QPA over GF(2) and GF(3) is only an independent control.
"""
from __future__ import annotations

from datetime import datetime
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_closure import gap_program_cfg, horn_profiles, parse_gap  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n15_five_cyclic.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n15_five_cyclic.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n15_five_cyclic.py"
)
CONVENTIONS = (
    "right modules; paths are written left-to-right; presentations are taken "
    "up to graph automorphism and opposite; profiles use kept-set cardinality; "
    "quotient closure uses traces from arbitrary direct sums and submodule "
    "closure uses joint kernels"
)


GRAPHS = {
    "cycle5": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)],
    "pendant_square": [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0)],
}
EXPECTED_PROFILE = [
    1, 5, 15, 33, 58, 86, 110, 123,
    121, 105, 80, 53, 30, 14, 5, 1,
]
EXPECTED_FACTOR = (
    "[2]_q [3]_q [4]_q [5]_q "
    "(q^5+q^4+q^3+2q^2+q+1)"
)
SURVIVOR = {
    "vertices": [str(vertex) for vertex in range(5)],
    "arrows": [
        ("a", "0", "1"),
        ("b", "2", "1"),
        ("c", "3", "2"),
        ("d", "3", "0"),
        ("e", "4", "0"),
    ],
    "mono": [["e", "a"]],
    "bi": [(["d", "a"], ["c", "b"])],
}
SURVIVOR_ARROWS = [(0, 1), (2, 1), (3, 2), (3, 0), (4, 0)]
SURVIVOR_RELATION_ENDPOINTS = [(3, 1), (4, 1)]


def graph_automorphisms(edges):
    edge_set = {frozenset(edge) for edge in edges}
    return [
        permutation
        for permutation in itertools.permutations(range(5))
        if {
            frozenset((permutation[u], permutation[v])) for u, v in edges
        } == edge_set
    ]


def is_acyclic(arrows):
    outgoing = {vertex: [] for vertex in range(5)}
    indegree = [0] * 5
    for source, target in arrows:
        outgoing[source].append(target)
        indegree[target] += 1
    queue = [vertex for vertex in range(5) if indegree[vertex] == 0]
    seen = 0
    while queue:
        source = queue.pop()
        seen += 1
        for target in outgoing[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return seen == 5


def wedge_count(arrows):
    incoming = [0] * 5
    outgoing = [0] * 5
    for source, target in arrows:
        outgoing[source] += 1
        incoming[target] += 1
    return sum(
        value * (value - 1) // 2
        for degrees in (incoming, outgoing)
        for value in degrees
    )


def directed_paths(arrows, include_arrows=False):
    outgoing = {vertex: [] for vertex in range(5)}
    for source, target in arrows:
        outgoing[source].append(target)
    answer = []

    def extend(path):
        minimum = 2 if include_arrows else 3
        if len(path) >= minimum:
            answer.append(tuple(path))
        for target in outgoing[path[-1]]:
            extend(path + (target,))

    for vertex in range(5):
        extend((vertex,))
    return sorted(answer)


def contains(path, subpath):
    return any(
        path[index:index + len(subpath)] == subpath
        for index in range(len(path) - len(subpath) + 1)
    )


def path_antichains(paths):
    for mask in range(1 << len(paths)):
        chosen = tuple(
            paths[index] for index in range(len(paths)) if mask >> index & 1
        )
        if not any(
            i != j and contains(first, second)
            for i, first in enumerate(chosen)
            for j, second in enumerate(chosen)
        ):
            yield chosen


def orientation_key(arrows, automorphisms):
    keys = []
    for reverse in (False, True):
        mapped = [(v, u) for u, v in arrows] if reverse else arrows
        for permutation in automorphisms:
            keys.append(tuple(sorted(
                (permutation[u], permutation[v]) for u, v in mapped
            )))
    return min(keys)


def monomial_key(arrows, relations, automorphisms):
    keys = []
    for reverse in (False, True):
        mapped_arrows = [(v, u) for u, v in arrows] if reverse else arrows
        mapped_relations = (
            [tuple(reversed(path)) for path in relations]
            if reverse else relations
        )
        for permutation in automorphisms:
            keys.append((
                tuple(sorted(
                    (permutation[u], permutation[v])
                    for u, v in mapped_arrows
                )),
                tuple(sorted(
                    tuple(permutation[vertex] for vertex in path)
                    for path in mapped_relations
                )),
            ))
    return min(keys)


def tits_value(vector, arrows, relation_endpoints):
    value = sum(entry * entry for entry in vector)
    value -= sum(vector[source] * vector[target] for source, target in arrows)
    value += sum(
        vector[source] * vector[target]
        for source, target in relation_endpoints
    )
    return value


def additive_root_closure(arrows, relation_endpoints, limit=16):
    """Generate roots from simples; exhaustive under weak positivity."""
    roots = {
        tuple(int(index == vertex) for index in range(5))
        for vertex in range(5)
    }
    queue = list(roots)
    while queue and len(roots) < limit:
        root = queue.pop()
        for index in range(5):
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


def thin_nonroot_witness(arrows, relations):
    """Find a field-independent indecomposable with Tits value not one."""
    relation_endpoints = [(path[0], path[-1]) for path in relations]
    for vector in itertools.product((0, 1), repeat=5):
        vertices = {index for index, entry in enumerate(vector) if entry}
        if not vertices:
            continue
        available = [
            arrow for arrow in arrows
            if arrow[0] in vertices and arrow[1] in vertices
        ]
        for mask in range(1 << len(available)):
            active = {
                available[index]
                for index in range(len(available)) if mask >> index & 1
            }
            if any(
                all(arrow in active for arrow in zip(path, path[1:]))
                for path in relations
            ):
                continue
            if not connected(vertices, active):
                continue
            value = tits_value(vector, arrows, relation_endpoints)
            if value != 1:
                return {
                    "dimension_vector": list(vector),
                    "active_arrows": [list(arrow) for arrow in sorted(active)],
                    "Tits_value": value,
                }
    return None


def classify_monomial(graph_name, edges):
    automorphisms = graph_automorphisms(edges)
    orientations = {}
    for choices in itertools.product((0, 1), repeat=len(edges)):
        arrows = [
            edge if choice == 0 else (edge[1], edge[0])
            for edge, choice in zip(edges, choices)
        ]
        if is_acyclic(arrows):
            orientations.setdefault(orientation_key(arrows, automorphisms), arrows)

    presentations = {}
    for arrows in orientations.values():
        if 5 + len(edges) + wedge_count(arrows) > 15:
            continue
        for relations in path_antichains(directed_paths(arrows)):
            key = monomial_key(arrows, relations, automorphisms)
            if key in presentations:
                continue
            endpoints = [(path[0], path[-1]) for path in relations]
            roots, finished = additive_root_closure(arrows, endpoints)
            root_count = len(roots) if finished else ">15"
            witness = (
                thin_nonroot_witness(arrows, relations)
                if root_count == 15 else None
            )
            presentations[key] = {
                "graph": graph_name,
                "arrows": [list(arrow) for arrow in arrows],
                "relations": [list(path) for path in relations],
                "wedge_count": wedge_count(arrows),
                "additive_root_closure_count": root_count,
                "additive_roots": (
                    [list(root) for root in sorted(roots)] if finished else None
                ),
                "thin_nonroot_witness": witness,
            }
    return [presentations[key] for key in sorted(presentations)]


def monomial_classes(paths, pair):
    """Minimal zero-path classes modulo the one binomial relation."""
    result = {}
    for path in paths:
        if len(path) < 3:
            continue
        if any(contains(branch, path) for branch in pair):
            # Killing a subpath of a branch makes the relation coordinate.
            continue
        equivalent = {path}
        for branch_index, branch in enumerate(pair):
            if contains(path, branch):
                position = next(
                    index for index in range(len(path) - len(branch) + 1)
                    if path[index:index + len(branch)] == branch
                )
                equivalent.add(
                    path[:position]
                    + pair[1 - branch_index]
                    + path[position + len(branch):]
                )
        key = tuple(sorted(equivalent))
        result[key] = key
    return sorted(result)


def class_divides(first, second):
    return any(
        contains(longer, shorter)
        for shorter in first for longer in second
    )


def class_antichains(classes):
    for mask in range(1 << len(classes)):
        chosen = tuple(
            classes[index]
            for index in range(len(classes)) if mask >> index & 1
        )
        if not any(
            i != j and class_divides(first, second)
            for i, first in enumerate(chosen)
            for j, second in enumerate(chosen)
        ):
            yield chosen


def binomial_key(arrows, pair, classes, automorphisms):
    keys = []
    for reverse in (False, True):
        mapped_arrows = [(v, u) for u, v in arrows] if reverse else arrows
        mapped_pair = (
            [tuple(reversed(path)) for path in pair] if reverse else list(pair)
        )
        mapped_classes = (
            [[tuple(reversed(path)) for path in cls] for cls in classes]
            if reverse else [list(cls) for cls in classes]
        )
        for permutation in automorphisms:
            transform = lambda path: tuple(  # noqa: E731
                permutation[vertex] for vertex in path
            )
            keys.append((
                tuple(sorted(
                    (permutation[u], permutation[v])
                    for u, v in mapped_arrows
                )),
                tuple(sorted(transform(path) for path in mapped_pair)),
                tuple(sorted(
                    tuple(sorted(transform(path) for path in cls))
                    for cls in mapped_classes
                )),
            ))
    return min(keys)


def classify_binomial(graph_name, edges):
    automorphisms = graph_automorphisms(edges)
    orientations = {}
    for choices in itertools.product((0, 1), repeat=len(edges)):
        arrows = [
            edge if choice == 0 else (edge[1], edge[0])
            for edge, choice in zip(edges, choices)
        ]
        if is_acyclic(arrows):
            orientations.setdefault(orientation_key(arrows, automorphisms), arrows)

    presentations = {}
    for arrows in orientations.values():
        if 5 + len(edges) + wedge_count(arrows) > 15:
            continue
        paths = directed_paths(arrows, include_arrows=True)
        endpoint_groups = {}
        for path in paths:
            endpoint_groups.setdefault((path[0], path[-1]), []).append(path)
        pairs = [
            tuple(group) for group in endpoint_groups.values()
            if len(group) == 2 and all(len(path) >= 3 for path in group)
        ]
        for pair in pairs:
            classes = monomial_classes(paths, pair)
            for chosen_classes in class_antichains(classes):
                key = binomial_key(
                    arrows, pair, chosen_classes, automorphisms
                )
                if key in presentations:
                    continue
                monomial_representatives = tuple(
                    cls[0] for cls in chosen_classes
                )
                endpoints = [(pair[0][0], pair[0][-1])] + [
                    (path[0], path[-1]) for path in monomial_representatives
                ]
                roots, finished = additive_root_closure(arrows, endpoints)
                presentations[key] = {
                    "graph": graph_name,
                    "arrows": [list(arrow) for arrow in arrows],
                    "binomial_relation": [list(path) for path in pair],
                    "monomial_relation_classes": [
                        [list(path) for path in cls] for cls in chosen_classes
                    ],
                    "wedge_count": wedge_count(arrows),
                    "additive_root_closure_count": (
                        len(roots) if finished else ">15"
                    ),
                    "additive_roots": (
                        [list(root) for root in sorted(roots)] if finished else None
                    ),
                }
    return [presentations[key] for key in sorted(presentations)]


def determinant(matrix):
    work = [[Fraction(entry) for entry in row] for row in matrix]
    value = Fraction(1)
    for column in range(len(work)):
        pivot = next(
            (row for row in range(column, len(work)) if work[row][column]),
            None,
        )
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            value *= -1
        pivot_value = work[column][column]
        value *= pivot_value
        for index in range(column, len(work)):
            work[column][index] /= pivot_value
        for row in range(column + 1, len(work)):
            coefficient = work[row][column]
            for index in range(column, len(work)):
                work[row][index] -= coefficient * work[column][index]
    return value


def inverse(matrix):
    size = len(matrix)
    work = [
        [Fraction(entry) for entry in row]
        + [Fraction(int(i == j)) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for column in range(size):
        pivot = next(
            row for row in range(column, size) if work[row][column]
        )
        work[column], work[pivot] = work[pivot], work[column]
        pivot_value = work[column][column]
        work[column] = [entry / pivot_value for entry in work[column]]
        for row in range(size):
            if row == column:
                continue
            coefficient = work[row][column]
            work[row] = [
                entry - coefficient * pivot_entry
                for entry, pivot_entry in zip(work[row], work[column])
            ]
    return [row[size:] for row in work]


def symmetrized_tits_matrix(arrows, relation_endpoints):
    matrix = [[0] * 5 for _ in range(5)]
    for vertex in range(5):
        matrix[vertex][vertex] = 2
    for source, target in arrows:
        matrix[source][target] -= 1
        matrix[target][source] -= 1
    for source, target in relation_endpoints:
        matrix[source][target] += 1
        matrix[target][source] += 1
    return matrix


def survivor_modules(matrix):
    roots = []
    for vector in itertools.product((0, 1), repeat=5):
        doubled_value = sum(
            matrix[i][j] * vector[i] * vector[j]
            for i in range(5) for j in range(5)
        )
        if doubled_value == 2:
            roots.append(vector)
    return sorted(roots)


def detected_support(source, target):
    """Union of supports of all images M_source -> M_target."""
    common = source & target
    forced_zero = set()
    equalities = []
    for u, v in SURVIVOR_ARROWS:
        if u not in source or v not in target:
            continue
        left = u if u in common and v in target else None
        right = v if v in common and u in source else None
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


def symbolic_profile(modules, quotient):
    count = len(modules)
    contribution = [[frozenset() for _ in range(count)] for _ in range(count)]
    for selected in range(count):
        for target in range(count):
            contribution[selected][target] = (
                detected_support(modules[selected], modules[target])
                if quotient
                else detected_support(modules[target], modules[selected])
            )
    profile = [0] * (count + 1)
    for state in range(1 << count):
        closed = True
        for target in range(count):
            if state >> target & 1:
                continue
            covered = frozenset().union(*(
                contribution[selected][target]
                for selected in range(count) if state >> selected & 1
            ))
            if covered == modules[target]:
                closed = False
                break
        if closed:
            profile[state.bit_count()] += 1
    return profile


def hom_graph_acyclic(modules):
    graph = {
        source: {
            target for target in range(len(modules))
            if source != target
            and detected_support(modules[source], modules[target])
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


def qpa_record(field):
    status, output = run_gap_program(
        gap_program_cfg(SURVIVOR, p=field, cap=30), 120
    )
    if status != "ok":
        raise RuntimeError((status, output[-2000:]))
    dvs, _isproj, _tau, _mid, _radp, images = parse_gap(output)
    dimensions = [sum(dvs[index]) for index in range(len(dvs))]
    profile_q, profile_s = horn_profiles(field, images, dimensions)
    graph = {index: set() for index in range(len(dvs))}
    for (source, target), rows in images.items():
        if source != target and any(any(entry for entry in row) for row in rows):
            graph[source].add(target)
    color = [0] * len(dvs)

    def visit(source):
        color[source] = 1
        for target in graph[source]:
            if color[target] == 1:
                return False
            if color[target] == 0 and not visit(target):
                return False
        color[source] = 2
        return True

    directed = all(color[index] or visit(index) for index in graph)
    rows = [f"{key}:{images[key]}" for key in sorted(images)]
    return {
        "field": field,
        "number_of_indeccomposables": len(dvs),
        "dimension_vectors": [list(dvs[index]) for index in range(len(dvs))],
        "dimension_vectors_distinct": len(set(dvs.values())) == len(dvs),
        "nonzero_hom_graph_acyclic": directed,
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "hom_image_hash": hashlib.sha256("\n".join(rows).encode()).hexdigest(),
    }


def histogram(records):
    values = [record["additive_root_closure_count"] for record in records]
    return {
        str(value): values.count(value)
        for value in sorted(set(values), key=str)
    }


def main():
    monomial = {
        name: classify_monomial(name, edges) for name, edges in GRAPHS.items()
    }
    monomial_candidates = [
        record for records in monomial.values() for record in records
        if record["additive_root_closure_count"] == 15
    ]
    assert len(monomial["cycle5"]) == 20
    assert len(monomial["pendant_square"]) == 85
    assert len(monomial_candidates) == 13
    assert all(record["thin_nonroot_witness"] for record in monomial_candidates)
    assert sorted(
        record["thin_nonroot_witness"]["Tits_value"]
        for record in monomial_candidates
    ) == [0, 0] + [2] * 11

    binomial = {
        name: classify_binomial(name, edges) for name, edges in GRAPHS.items()
    }
    binomial_candidates = [
        record for records in binomial.values() for record in records
        if record["additive_root_closure_count"] == 15
    ]
    assert len(binomial["cycle5"]) == 1
    assert len(binomial["pendant_square"]) == 9
    assert len(binomial_candidates) == 1
    candidate = binomial_candidates[0]
    assert candidate["arrows"] == [list(arrow) for arrow in SURVIVOR_ARROWS]
    assert candidate["binomial_relation"] == [[3, 0, 1], [3, 2, 1]]
    assert candidate["monomial_relation_classes"] == [[[4, 0, 1]]]

    matrix = symmetrized_tits_matrix(
        SURVIVOR_ARROWS, SURVIVOR_RELATION_ENDPOINTS
    )
    leading_minors = [
        determinant([row[:size] for row in matrix[:size]])
        for size in range(1, 6)
    ]
    assert leading_minors == [2, 3, 4, 4, 4]
    matrix_inverse = inverse(matrix)
    inverse_diagonal = [matrix_inverse[index][index] for index in range(5)]
    assert inverse_diagonal == [
        Fraction(5, 4), Fraction(5, 4), Fraction(1),
        Fraction(5, 4), Fraction(1),
    ]
    roots = survivor_modules(matrix)
    assert len(roots) == 15
    root_closure, finished = additive_root_closure(
        SURVIVOR_ARROWS, SURVIVOR_RELATION_ENDPOINTS, limit=30
    )
    assert finished and set(roots) == root_closure

    modules = [frozenset(i for i, entry in enumerate(root) if entry) for root in roots]
    for module in modules:
        first_path = int({3, 0, 1} <= module)
        second_path = int({3, 2, 1} <= module)
        pendant_path = int({4, 0, 1} <= module)
        assert first_path == second_path
        assert pendant_path == 0
        assert detected_support(module, module) == module
    profile_q = symbolic_profile(modules, quotient=True)
    profile_s = symbolic_profile(modules, quotient=False)
    assert profile_q == EXPECTED_PROFILE
    assert profile_s == EXPECTED_PROFILE
    assert hom_graph_acyclic(modules)

    finite_fields = {str(field): qpa_record(field) for field in (2, 3)}
    for record in finite_fields.values():
        assert record["number_of_indeccomposables"] == 15
        assert record["dimension_vectors_distinct"]
        assert {tuple(vector) for vector in record["dimension_vectors"]} == set(roots)
        assert record["nonzero_hom_graph_acyclic"]
        assert record["profile_Q"] == EXPECTED_PROFILE
        assert record["profile_S"] == EXPECTED_PROFILE

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all monomial and genuinely binomial admissible ideals on the "
            "five-cycle and pendant-square quivers, modulo graph automorphism "
            "and opposite; representation-directed positive-root and explicit "
            "thin-nonroot screens; arbitrary-field thin-module Hom profiles; "
            "independent QPA controls over GF(2),GF(3)"
        ),
        "classification": {
            "monomial": monomial,
            "binomial": binomial,
        },
        "classification_histograms": {
            "monomial": {
                name: histogram(records) for name, records in monomial.items()
            },
            "binomial": {
                name: histogram(records) for name, records in binomial.items()
            },
        },
        "formal_monomial_fifteen_root_candidates": monomial_candidates,
        "surviving_binomial_presentation": candidate,
        "survivor_certificate": {
            "presentation": SURVIVOR,
            "symmetrized_Tits_matrix": matrix,
            "Sylvester_leading_principal_minors": [
                int(value) for value in leading_minors
            ],
            "inverse_diagonal": [str(value) for value in inverse_diagonal],
            "positive_roots": [list(root) for root in roots],
            "thin_module_supports": [sorted(module) for module in modules],
            "nonzero_hom_graph_acyclic": True,
            "symbolic_profile_Q": profile_q,
            "symbolic_profile_S": profile_s,
            "factorization": EXPECTED_FACTOR,
            "finite_field_checks": finite_fields,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=15: five-simple cyclic controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "The exact monomial enumeration has `20` five-cycle and `85` pendant-square presentations. Its `1+12` formal fifteen-root outputs are all impossible for a representation-directed algebra: each has an explicit field-independent thin indecomposable of Tits value zero or two.",
        "",
        "The genuinely binomial enumeration has one five-cycle and nine pendant-square presentations. Exactly one has fifteen roots:",
        "",
        "```text",
        "0 -> 1 <- 2 <- 3 -> 0 <- 4,",
        "(3->0->1)=(3->2->1),    (4->0->1)=0.",
        "```",
        "",
        "Its symmetrized Tits matrix has leading principal minors `2,3,4,4,4`, and inverse diagonal `5/4,5/4,1,5/4,1`. The positive-root coordinate bound therefore makes every root thin; the exact root list has fifteen elements. Their total-dimension multiplicities are `5,5,3,2` in dimensions one through four.",
        "",
        "For the thin identity models, every Hom equation is a scalar equality or scalar zero condition. The direct-sum-safe trace and joint-kernel calculation is therefore characteristic-independent and gives",
        "",
        f"`R_Q=R_S={EXPECTED_FACTOR}`",
        "",
        f"with coefficients `{EXPECTED_PROFILE}`. The nonzero-Hom graph is acyclic. QPA over GF(2) and GF(3) independently recovers the same roots, directedness, and profile.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

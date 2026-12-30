"""Exact four-simple control closing the n=15 directed OP boundary.

Trees on at most four vertices are Dynkin and handled mathematically in the
accompanying note.  This script enumerates every acyclic orientation and every
admissible relation ideal on the only remaining graph, C4, modulo graph
automorphism and opposite.  Under the weak positivity forced by
representation-directedness, additive root descent is exhaustive.  Every
root closure has at most twelve elements, so no connected four-simple algebra
can occur at n=15.
"""
from __future__ import annotations

from datetime import datetime
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/representation_directed_n15_four_simple.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n15_four_simple.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n15_four_simple.py"
)
CONVENTIONS = (
    "right modules; paths are written left-to-right; presentations are taken "
    "up to graph automorphism and opposite; root closure is exhaustive under "
    "the weak positivity forced by representation-directedness"
)


EDGES = [(0, 1), (1, 2), (2, 3), (3, 0)]


def automorphisms():
    edge_set = {frozenset(edge) for edge in EDGES}
    return [
        permutation
        for permutation in itertools.permutations(range(4))
        if {
            frozenset((permutation[u], permutation[v])) for u, v in EDGES
        } == edge_set
    ]


AUTOMORPHISMS = automorphisms()


def is_acyclic(arrows):
    outgoing = {vertex: [] for vertex in range(4)}
    indegree = [0] * 4
    for source, target in arrows:
        outgoing[source].append(target)
        indegree[target] += 1
    queue = [vertex for vertex in range(4) if indegree[vertex] == 0]
    seen = 0
    while queue:
        source = queue.pop()
        seen += 1
        for target in outgoing[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return seen == 4


def orientation_key(arrows):
    keys = []
    for reverse in (False, True):
        mapped = [(v, u) for u, v in arrows] if reverse else arrows
        for permutation in AUTOMORPHISMS:
            keys.append(tuple(sorted(
                (permutation[u], permutation[v]) for u, v in mapped
            )))
    return min(keys)


def directed_paths(arrows, include_arrows=False):
    outgoing = {vertex: [] for vertex in range(4)}
    for source, target in arrows:
        outgoing[source].append(target)
    answer = []

    def extend(path):
        minimum = 2 if include_arrows else 3
        if len(path) >= minimum:
            answer.append(tuple(path))
        for target in outgoing[path[-1]]:
            extend(path + (target,))

    for vertex in range(4):
        extend((vertex,))
    return sorted(answer)


def contains(path, subpath):
    return any(
        path[index:index + len(subpath)] == subpath
        for index in range(len(path) - len(subpath) + 1)
    )


def antichains(paths):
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


def presentation_key(arrows, relations):
    keys = []
    for reverse in (False, True):
        mapped_arrows = [(v, u) for u, v in arrows] if reverse else arrows
        mapped_relations = (
            [tuple(reversed(path)) for path in relations]
            if reverse else relations
        )
        for permutation in AUTOMORPHISMS:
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
    roots = {
        tuple(int(index == vertex) for index in range(4))
        for vertex in range(4)
    }
    queue = list(roots)
    while queue and len(roots) < limit:
        root = queue.pop()
        for index in range(4):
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


def orientations():
    records = {}
    for choices in itertools.product((0, 1), repeat=4):
        arrows = [
            edge if choice == 0 else (edge[1], edge[0])
            for edge, choice in zip(EDGES, choices)
        ]
        if is_acyclic(arrows):
            records.setdefault(orientation_key(arrows), arrows)
    return [records[key] for key in sorted(records)]


def monomial_presentations(orientation_records):
    records = {}
    for arrows in orientation_records:
        for relations in antichains(directed_paths(arrows)):
            key = presentation_key(arrows, relations)
            if key in records:
                continue
            endpoints = [(path[0], path[-1]) for path in relations]
            roots, finished = additive_root_closure(arrows, endpoints)
            assert finished
            records[key] = {
                "arrows": [list(arrow) for arrow in arrows],
                "relations": [list(path) for path in relations],
                "additive_root_closure_count": len(roots),
                "additive_roots": [list(root) for root in sorted(roots)],
            }
    return [records[key] for key in sorted(records)]


def binomial_presentations(orientation_records):
    records = []
    for arrows in orientation_records:
        groups = {}
        for path in directed_paths(arrows, include_arrows=True):
            groups.setdefault((path[0], path[-1]), []).append(path)
        for paths in groups.values():
            if len(paths) != 2 or not all(len(path) >= 3 for path in paths):
                continue
            # C4 has no proper extension of this parallel-path pair, so there
            # is no additional zero-path class in the genuinely binomial case.
            roots, finished = additive_root_closure(
                arrows, [(paths[0][0], paths[0][-1])]
            )
            assert finished
            records.append({
                "arrows": [list(arrow) for arrow in arrows],
                "binomial_relation": [list(path) for path in paths],
                "additive_root_closure_count": len(roots),
                "additive_roots": [list(root) for root in sorted(roots)],
            })
    assert len(records) == 1
    return records


def histogram(records):
    values = [record["additive_root_closure_count"] for record in records]
    return {
        str(value): values.count(value) for value in sorted(set(values))
    }


def main():
    orientation_records = orientations()
    monomial = monomial_presentations(orientation_records)
    binomial = binomial_presentations(orientation_records)
    assert len(orientation_records) == 3
    assert len(monomial) == 8
    assert histogram(monomial) == {"8": 1, "10": 2, "11": 2, "12": 3}
    assert histogram(binomial) == {"11": 1}
    assert max(
        record["additive_root_closure_count"]
        for record in monomial + binomial
    ) == 12

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all acyclic orientations and all admissible monomial or genuinely "
            "binomial relation ideals on C4, modulo graph automorphism and "
            "opposite; this is the only non-Dynkin underlying graph with at "
            "most four vertices in the representation-directed scope"
        ),
        "orientation_count": len(orientation_records),
        "orientations": [
            [list(arrow) for arrow in arrows] for arrows in orientation_records
        ],
        "monomial_histogram": histogram(monomial),
        "binomial_histogram": histogram(binomial),
        "monomial_presentations": monomial,
        "binomial_presentations": binomial,
        "maximum_additive_root_closure": 12,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=15: four-simple control",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "There are three acyclic `C4` orientations up to graph automorphism and opposite. Their admissible ideals reduce to eight monomial presentations and the one genuinely binomial commutative-diamond presentation.",
        "",
        "The monomial root-closure histogram is `8:1, 10:2, 11:2, 12:3`; the binomial presentation has eleven roots. Thus every weak-positive case has at most twelve indecomposables, and no connected four-simple representation-directed algebra occurs at `n=15`.",
        "",
        "Trees on at most four vertices are Dynkin and are handled in the proof note, not by this enumeration.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""P-74: the block-triangular step of theorem P82-1, checked on the engine.

P82-1 says: order the strongly connected components of `Q` by
reachability; then `e_j A e_i = 0` whenever `C_j` comes strictly after
`C_i`, so `A` is block triangular, and the diagonal corner `e_i A e_i`
is the algebra of the induced subquiver on `C_i` with the induced
relations.

Both halves are checkable with dimensions alone. For RIGHT modules the
indecomposable projective `P_v = e_v A` has

    dim_w P_v = dim e_v A e_w,

so one dimension vector per vertex gives the whole corner table. The
test:

  (1) every backward corner is zero;
  (2) the diagonal corner dimensions of `A` agree with the dimensions of
      the algebra built from the induced subquiver and the relations
      that survive in it.

Run over admissible ideals on two three-vertex quivers with two
components each.
"""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import time
from importlib.metadata import version
from pathlib import Path

import qpa

FIELD = qpa.Field.prime(2)

# name -> (vertices, arrows, components in reachability order)
QUIVERS = {
    # source vertex 1, then a 2-cycle: components {1}, {2,3}
    "S_C2": (3, [(1, 2, "a"), (2, 3, "b"), (3, 2, "c")], [[1], [2, 3]]),
    # a 2-cycle, then a sink: components {1,2}, {3}
    "C2_S": (3, [(1, 2, "a"), (2, 1, "b"), (2, 3, "c")], [[1, 2], [3]]),
    # C2L with an exit: components {1,2}, {3}; the block (1,1) has the
    # parallel pair (ab, xx), so NON-MONOMIAL ideals exist here
    "C2L_S": (
        3,
        [(1, 2, "a"), (2, 1, "b"), (1, 1, "x"), (1, 3, "c")],
        [[1, 2], [3]],
    ),
}


def paths_of_degree(arrows, degree):
    words = [((s, t, n),) for s, t, n in arrows]
    for _ in range(degree - 1):
        extended = []
        for word in words:
            for arrow in arrows:
                if word[-1][1] == arrow[0]:
                    extended.append(word + (arrow,))
        words = extended
    return [tuple(step[2] for step in word) for word in words]


def endpoints(arrows, word):
    by_label = {label: (s, t) for s, t, label in arrows}
    return by_label[word[0]][0], by_label[word[-1]][1]


def blocks_of_degree_two(arrows):
    """Degree-two paths grouped by (source, target)."""

    grouped = {}
    for word in paths_of_degree(arrows, 2):
        grouped.setdefault(endpoints(arrows, word), []).append(word)
    return [grouped[key] for key in sorted(grouped)]


def subspaces(size):
    """Every `GF(2)`-subspace of a space of the given dimension, as a basis
    list of 0/1 coefficient tuples."""

    vectors = list(itertools.product((0, 1), repeat=size))
    seen = {}
    for count in range(size + 1):
        for basis in itertools.combinations([v for v in vectors if any(v)], count):
            span = {tuple([0] * size)}
            for vector in basis:
                span |= {
                    tuple((a + b) % 2 for a, b in zip(vector, element))
                    for element in span
                }
            key = frozenset(span)
            if key not in seen:
                seen[key] = list(basis)
    return list(seen.values())


def build(field, vertices, arrows, relations, loewy):
    """`relations` is a list of relations, each a list of words to be summed."""

    quiver = qpa.Quiver.indexed(vertices, arrows)
    parent = qpa.PathAlgebra(field, quiver)
    generator = {label: parent.generator(label) for _s, _t, label in arrows}

    def monomial(word):
        element = generator[word[0]]
        for label in word[1:]:
            element = element * generator[label]
        return element

    ideal = []
    for relation in relations:
        element = monomial(relation[0])
        for word in relation[1:]:
            element = element + monomial(word)
        ideal.append(element)
    ideal += [monomial(word) for word in paths_of_degree(arrows, loewy)]
    return parent.quotient(ideal)


def corner_table(algebra, vertices):
    """`table[v][w] = dim e_v A e_w`, from the projective dimension vectors."""

    rows = []
    for projective in algebra.indecomposable_projectives():
        rows.append([int(value) for value in projective.dimension_vector])
    assert len(rows) == vertices
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--loewy", type=int, default=4)
    parser.add_argument(
        "--negative-control",
        action="store_true",
        help="reverse the component order; the test MUST then fail, which is "
        "what shows it is not vacuous",
    )
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    started = time.time()
    rows = []
    failures = []
    for name, (vertices, arrows, components) in QUIVERS.items():
        if arguments.negative_control:
            components = list(reversed(components))
        blocks = blocks_of_degree_two(arrows)
        lattices = [subspaces(len(block)) for block in blocks]
        # every subspace of the degree-two span, block by block; this
        # includes the NON-MONOMIAL ideals wherever a block has parallel
        # paths
        for choice in itertools.product(*lattices):
            relations = []
            for block, basis in zip(blocks, choice):
                for vector in basis:
                    relations.append(
                        [word for word, bit in zip(block, vector) if bit]
                    )
            printed = ["+".join("".join(word) for word in r) for r in relations]
            algebra = build(FIELD, vertices, arrows, relations, arguments.loewy)
            table = corner_table(algebra, vertices)
            index_of = {}
            for order, component in enumerate(components):
                for vertex in component:
                    index_of[vertex] = order
            backward = [
                (v, w)
                for v in range(1, vertices + 1)
                for w in range(1, vertices + 1)
                if index_of[v] > index_of[w] and table[v - 1][w - 1] != 0
            ]
            # the diagonal corners, compared with the induced subquiver
            diagonal_ok = True
            for component in components:
                keep = set(component)
                relabel = {v: i + 1 for i, v in enumerate(sorted(component))}
                sub_arrows = [
                    (relabel[s], relabel[t], label)
                    for s, t, label in arrows
                    if s in keep and t in keep
                ]
                labels = {label for _s, _t, label in sub_arrows}
                if not sub_arrows:
                    # a single vertex with no loop: the corner is the field
                    if len(component) != 1 or table[component[0] - 1][
                        component[0] - 1
                    ] != 1:
                        diagonal_ok = False
                    continue
                sub_relations = [
                    relation
                    for relation in relations
                    if all(label in labels for word in relation for label in word)
                ]
                block_algebra = build(
                    FIELD, len(component), sub_arrows, sub_relations, arguments.loewy
                )
                block_table = corner_table(block_algebra, len(component))
                for v in component:
                    for w in component:
                        if (
                            table[v - 1][w - 1]
                            != block_table[relabel[v] - 1][relabel[w] - 1]
                        ):
                            diagonal_ok = False
            if backward or not diagonal_ok:
                failures.append(
                    {
                        "quiver": name,
                        "relations": printed,
                        "backward_nonzero": backward,
                        "diagonal_matches": diagonal_ok,
                    }
                )
            rows.append(
                {
                    "quiver": name,
                    "relations": printed,
                    "dimension": int(algebra.dimension()),
                    "corners": table,
                    "backward_all_zero": not backward,
                    "diagonal_matches": diagonal_ok,
                    "monomial": all(len(relation) == 1 for relation in relations),
                }
            )
    elapsed = time.time() - started

    payload = {
        "schema_version": 1,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "field": "GF(2)",
            "quivers": list(QUIVERS),
            "loewy": arguments.loewy,
            "ideals": "every GF(2)-subspace of the degree-two span, plus rad^loewy",
            "test": "P82-1 block-triangular step: backward corners vanish, "
            "diagonal corners equal the induced subquiver algebra",
        },
        "counts": {
            "presentations": len(rows),
            "failures": len(failures),
        },
        "failures": failures,
        "rows": rows,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload["counts"], indent=2))
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

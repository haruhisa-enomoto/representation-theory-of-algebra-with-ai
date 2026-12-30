"""Exact census of recollement superadditivity of the magnitude surplus.

For a representation-finite algebra ``A`` and an idempotent ``e``, put
``sigma(A) = chi(mod A) - rank(A)`` and consider the recollement
``mod A/AeA -> mod A -> mod eAe``.  The census tests the inequality

    sigma(A) >= sigma(eAe) + sigma(A/AeA)                         (RS)

for every monomial quotient of every orientation of a Dynkin tree in the
existing census families and every nonempty proper idempotent ``e``
(a nonempty proper subset of the vertices).  For primitive ``e`` the
inequality is the proved deletion theorem (``sigma(eAe) = 0`` because ``eAe``
is local, hence of magnitude 1); for larger ``e`` it is strictly stronger
than Conjecture A.

Both ``eAe`` and ``A/AeA`` are constructed directly as monomial algebras.
For a tree quiver, distinct paths have distinct endpoints, so ``eAe`` is the
monomial algebra whose arrows are the nonzero paths between ``e``-vertices
with no interior ``e``-vertex and whose relations are the minimal zero
concatenations of such arrows.  ``A/AeA`` is the monomial algebra on the
full subquiver away from ``e`` with the surviving relations.  Magnitudes
come from uncapped QPA knitting via ``2N - A - n``.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "dynkin_monomial_deletion_defect",
    Path(__file__).resolve().parent / "dynkin_monomial_deletion_defect.py",
)
_census = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_census)
TREES = _census.TREES
ar_data = _census.ar_data
directed_paths = _census.directed_paths
dynkin_form_is_positive = _census.dynkin_form_is_positive
make_algebra = _census.make_algebra
orientations = _census.orientations
path_antichains = _census.path_antichains


def all_paths(vertex_count, oriented_edges):
    """Every directed path of length >= 1 as (source, target, labels)."""

    outgoing = [[] for _ in range(vertex_count)]
    for source, target, label in oriented_edges:
        outgoing[source].append((target, label))
    paths = []

    def extend(start, vertex, labels):
        for target, label in outgoing[vertex]:
            extended = (*labels, label)
            paths.append((start, target, extended))
            extend(start, target, extended)

    for vertex in range(vertex_count):
        extend(vertex, vertex, ())
    return paths


def contains_relation(labels, relations):
    for relation in relations:
        width = len(relation)
        if any(labels[offset:offset + width] == relation for offset in range(len(labels) - width + 1)):
            return True
    return False


def vertices_on_path(oriented_edges, source, labels):
    target_of = {label: target for _, target, label in oriented_edges}
    seq = [source]
    for label in labels:
        seq.append(target_of[label])
    return seq


def idempotent_subalgebra(vertex_count, oriented_edges, relations, subset):
    """Monomial presentation of eAe for a tree monomial algebra."""

    subset = sorted(subset)
    index = {vertex: position for position, vertex in enumerate(subset)}
    arrows = []
    arrow_labels = {}
    for source, target, labels in all_paths(vertex_count, oriented_edges):
        if source not in index or target not in index:
            continue
        if contains_relation(labels, relations):
            continue
        interior = vertices_on_path(oriented_edges, source, labels)[1:-1]
        if any(vertex in index for vertex in interior):
            continue
        name = f"p{len(arrows)}"
        arrows.append((index[source], index[target], name))
        arrow_labels[name] = labels
    # minimal zero concatenations of eAe-arrows
    m = len(subset)
    outgoing = [[] for _ in range(m)]
    for source, target, name in arrows:
        outgoing[source].append((target, name))
    zero_relations = []

    def nonzero(names):
        labels = tuple(label for name in names for label in arrow_labels[name])
        return not contains_relation(labels, relations)

    def extend(vertex, names):
        for target, name in outgoing[vertex]:
            extended = (*names, name)
            if not nonzero(extended):
                # minimal iff every proper subword is nonzero; since the
                # prefix is nonzero (we only extend nonzero words), check the
                # suffix of length len-1
                if len(extended) == 1 or nonzero(extended[1:]):
                    zero_relations.append(extended)
                continue
            extend(target, extended)

    for vertex in range(m):
        extend(vertex, ())
    if any(len(relation) < 2 for relation in zero_relations):
        raise RuntimeError("zero arrow in eAe presentation")
    return m, arrows, tuple(zero_relations)


def idempotent_quotient(vertex_count, oriented_edges, relations, subset):
    """Monomial presentation of A/AeA."""

    kept = [vertex for vertex in range(vertex_count) if vertex not in subset]
    index = {vertex: position for position, vertex in enumerate(kept)}
    arrows = [
        (index[source], index[target], label)
        for source, target, label in oriented_edges
        if source in index and target in index
    ]
    surviving_labels = {label for _, _, label in arrows}
    kept_relations = tuple(
        relation for relation in relations if all(label in surviving_labels for label in relation)
    )
    return len(kept), arrows, kept_relations


def surplus_of(vertex_count, arrows, relations, cache):
    key = (vertex_count, tuple(sorted(arrows)), tuple(sorted(relations)))
    if key in cache:
        return cache[key]
    if vertex_count == 0:
        cache[key] = 0
        return 0
    algebra = make_algebra(vertex_count, arrows, relations)
    algebra, modules, ar_arrows, _ = ar_data(algebra)
    rank = len(algebra.simple_modules())
    if rank != vertex_count:
        raise RuntimeError("rank mismatch")
    value = 2 * (len(modules) - rank) - sum(ar_arrows.values())
    cache[key] = value
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tree", choices=sorted(TREES))
    parser.add_argument("--max-algebras", type=int, default=None)
    parser.add_argument("--progress-every", type=int, default=10)
    args = parser.parse_args()
    vertex_count, edges = TREES[args.tree]
    if not dynkin_form_is_positive(vertex_count, edges):
        raise RuntimeError("not a Dynkin tree")
    cache = {}
    totals = Counter()
    defect_distribution = Counter()
    defect_by_size = {}
    negatives = []
    equality_examples = []
    local_distribution = Counter()
    local_negatives = []
    started = time.time()
    algebra_number = 0
    for orientation_number, oriented_edges in enumerate(orientations(edges)):
        paths = directed_paths(vertex_count, oriented_edges)
        for relations in path_antichains(paths):
            algebra_number += 1
            if args.max_algebras and algebra_number > args.max_algebras:
                break
            sigma = surplus_of(vertex_count, oriented_edges, relations, cache)
            totals["algebras"] += 1
            for size in range(1, vertex_count):
                for subset in combinations(range(vertex_count), size):
                    m, sub_arrows, sub_relations = idempotent_subalgebra(
                        vertex_count, oriented_edges, relations, subset
                    )
                    sigma_sub = surplus_of(m, sub_arrows, sub_relations, cache)
                    q, quo_arrows, quo_relations = idempotent_quotient(
                        vertex_count, oriented_edges, relations, subset
                    )
                    sigma_quo = surplus_of(q, quo_arrows, quo_relations, cache)
                    defect = sigma - sigma_sub - sigma_quo
                    totals["idempotents"] += 1
                    defect_distribution[defect] += 1
                    defect_by_size.setdefault(size, Counter())[defect] += 1
                    if defect < 0:
                        totals["negative"] += 1
                        negatives.append(
                            {
                                "orientation": orientation_number,
                                "arrows": oriented_edges,
                                "relations": relations,
                                "subset": tuple(v + 1 for v in subset),
                                "sigma": sigma,
                                "sigma_eAe": sigma_sub,
                                "sigma_quotient": sigma_quo,
                            }
                        )
                    if sigma_sub > sigma:
                        totals["sub_exceeds"] += 1
                    if defect == 0 and sigma > 0 and len(equality_examples) < 5:
                        equality_examples.append(
                            {
                                "arrows": oriented_edges,
                                "relations": relations,
                                "subset": tuple(v + 1 for v in subset),
                                "sigma": sigma,
                                "sigma_eAe": sigma_sub,
                                "sigma_quotient": sigma_quo,
                            }
                        )
            # local monotonicity: Delta_x(A) >= Delta_x(fAf) for x in f
            for size in range(2, vertex_count + 1):
                for subset in combinations(range(vertex_count), size):
                    m, sub_arrows, sub_relations = idempotent_subalgebra(
                        vertex_count, oriented_edges, relations, subset
                    )
                    sigma_sub = surplus_of(m, sub_arrows, sub_relations, cache)
                    for x in subset:
                        q, quo_arrows, quo_relations = idempotent_quotient(
                            vertex_count, oriented_edges, relations, (x,)
                        )
                        sigma_quo_x = surplus_of(q, quo_arrows, quo_relations, cache)
                        rest = tuple(v for v in subset if v != x)
                        # vertices of the quotient are re-indexed: map rest
                        kept = [v for v in range(vertex_count) if v != x]
                        rest_q = tuple(kept.index(v) for v in rest)
                        m2, sub2_arrows, sub2_relations = idempotent_subalgebra(
                            q, quo_arrows, quo_relations, rest_q
                        )
                        sigma_sub_quo = surplus_of(m2, sub2_arrows, sub2_relations, cache)
                        delta_big = sigma - sigma_quo_x
                        delta_small = sigma_sub - sigma_sub_quo
                        totals["local_tests"] += 1
                        local_distribution[delta_big - delta_small] += 1
                        if delta_big < delta_small:
                            totals["local_negative"] += 1
                            local_negatives.append(
                                {
                                    "arrows": oriented_edges,
                                    "relations": relations,
                                    "f": tuple(v + 1 for v in subset),
                                    "x": x + 1,
                                    "delta_A": delta_big,
                                    "delta_fAf": delta_small,
                                }
                            )
            if algebra_number % args.progress_every == 0:
                print(
                    f"progress {algebra_number} elapsed {time.time() - started:.0f}s totals {dict(totals)} "
                    f"defects {sorted(defect_distribution.items())}",
                    flush=True,
                )
        else:
            continue
        break
    print("tree", args.tree)
    print("totals", dict(totals))
    print("defect_distribution", sorted(defect_distribution.items()))
    for size in sorted(defect_by_size):
        print("size", size, sorted(defect_by_size[size].items()))
    print("negatives", negatives[:20])
    print("local_monotonicity_distribution", sorted(local_distribution.items()))
    print("local_negatives", local_negatives[:20])
    print("equality_examples_with_positive_sigma", equality_examples)
    print(f"elapsed {time.time() - started:.0f}s, distinct algebras knitted {len(cache)}")


if __name__ == "__main__":
    main()

"""Mutual positive Ext among the thin modules on the four-dimensional Boolean lattice."""

import argparse
import itertools
import json
from collections import Counter, defaultdict
from importlib.metadata import version
from pathlib import Path

import numpy as np
import qpa
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

RANK = 4
VERTICES = 1 << RANK
LEVEL_EDGES = [(u, u | 1 << j) for u in range(8) for j in range(3) if not u >> j & 1]
EDGES = LEVEL_EDGES + [(u + 8, v + 8) for u, v in LEVEL_EDGES] + [(u, u + 8) for u in range(8)]
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}


def squares(rank):
    for u in range(1 << rank):
        for j, k in itertools.combinations(range(rank), 2):
            if u & ((1 << j) | (1 << k)):
                continue
            v, w = u | 1 << j, u | 1 << k
            end = v | w
            yield ((u, v), (v, end)), ((u, w), (w, end))


def components(edge_mask):
    """Connected components of a nonempty edge set in one three-cube layer."""
    blocks = []
    for i, (u, v) in enumerate(LEVEL_EDGES):
        if edge_mask >> i & 1:
            block = (1 << u) | (1 << v)
            for earlier in blocks.copy():
                if earlier & block:
                    block |= earlier
                    blocks.remove(earlier)
            blocks.append(block)
    return blocks


def connected(blocks):
    reached = blocks.pop()
    while blocks:
        neighbors = [block for block in blocks if block & reached]
        if not neighbors:
            return False
        for block in neighbors:
            blocks.remove(block)
            reached |= block
    return True


def euler_matrix():
    return np.array([
        [(-1) ** (u ^ v).bit_count() if u & v == u else 0 for v in range(VERTICES)]
        for u in range(VERTICES)
    ], dtype=np.int32)


def support_vectors(masks):
    return np.array([[(int(mask) >> v) & 1 for v in range(VERTICES)] for mask in masks],
                    dtype=np.int32)


def candidates():
    """Enumerate all connected commuting 0/1 edge patterns of Euler square one."""
    diamonds = [
        tuple(sum(1 << EDGE_INDEX[e] for e in side) for side in square)
        for square in squares(3)
    ]
    layers = [
        x for x in range(1 << 12)
        if all((x & left == left) == (x & right == right) for left, right in diamonds)
    ]
    parts = {x: components(x) for x in layers}
    supports = {x: sum(values) for x, values in parts.items()}
    vectors = support_vectors(range(1 << VERTICES))
    quadratic = (vectors * (vectors @ euler_matrix())).sum(axis=1)
    counts = Counter()
    candidates = [(1 << u, 0) for u in range(VERTICES)]

    for vertical in range(1 << 8):
        low_test = sum(1 << j for j, (_, v) in enumerate(LEVEL_EDGES) if vertical >> v & 1)
        high_test = sum(1 << j for j, (u, _) in enumerate(LEVEL_EDGES) if vertical >> u & 1)
        matching_high = defaultdict(list)
        for high in layers:
            matching_high[high & high_test].append(high)
        for low in layers:
            for high in matching_high[low & low_test]:
                counts["commuting_edge_patterns"] += 1
                support = supports[low] | vertical | ((supports[high] | vertical) << 8)
                if quadratic[support] != 1:
                    continue
                counts["euler_one_edge_patterns"] += 1
                blocks = parts[low] + [b << 8 for b in parts[high]]
                blocks += [(1 << u) | (1 << (u + 8)) for u in range(8) if vertical >> u & 1]
                if connected(blocks):
                    candidates.append((support, low | (high << 12) | (vertical << 24)))
    counts["commuting_three_cube_layers"] = len(layers)
    counts["connected_euler_one_with_simples"] = len(candidates)
    return sorted(candidates), counts


def relabel(mask, permutation):
    return sum(1 << image for i, image in enumerate(permutation) if mask >> i & 1)


def symmetries(patterns):
    indices = {pattern: i for i, pattern in enumerate(patterns)}
    permutations = []
    for axes in itertools.permutations(range(RANK)):
        vertices = [relabel(u, axes) for u in range(VERTICES)]
        edges = [EDGE_INDEX[vertices[u], vertices[v]] for u, v in EDGES]
        action = [indices[relabel(s, vertices), relabel(e, edges)] for s, e in patterns]
        permutations.append(action)
    return np.asarray(permutations, dtype=np.int32)


def build_algebra(prime):
    arrows = {edge: f"a{edge[0]}x{edge[1]}" for edge in EDGES}
    vertices = [f"v{u}" for u in range(VERTICES)]
    quiver = qpa.Quiver(vertices, [(vertices[u], vertices[v], name) for (u, v), name in arrows.items()])
    field = qpa.Field.prime(prime) if prime else qpa.Field.rational()
    path = qpa.PathAlgebra(field, quiver)
    x = {edge: path.generator(name) for edge, name in arrows.items()}
    relations = [x[a] * x[b] - x[c] * x[d] for (a, b), (c, d) in squares(RANK)]
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 81
    return algebra, arrows


def make_module(algebra, arrows, pattern):
    support, active_edges = pattern
    dims = [(support >> u) & 1 for u in range(VERTICES)]
    matrices = [
        (arrows[u, v], [[(active_edges >> i) & 1]])
        for i, (u, v) in enumerate(EDGES) if dims[u] and dims[v]
    ]
    return algebra.module_from_integer_matrices(dims, matrices)


def syzygies(module):
    for degree in range(1, RANK + 1):
        if module.is_zero:
            break
        yield module
        if degree < RANK:
            module = module.first_syzygy()


def positive_perpendicular(resolution, targets, modules):
    passing = list(targets)
    for term in resolution:
        if not passing:
            break
        values = term.ext1_dimensions([modules[t] for t in passing])
        assert len(values) == len(passing)
        passing = [t for t, value in zip(passing, values) if int(value) == 0]
    return passing


def compute_rows(patterns, images, prime):
    algebra, arrows = build_algebra(prime)
    modules = [make_module(algebra, arrows, pattern) for pattern in patterns]
    representatives = np.unique(images.min(axis=0))
    rigid = []
    resolutions = {}
    for i in representatives:
        resolution = list(syzygies(modules[i]))
        if positive_perpendicular(resolution, [i], modules):
            rigid.extend(np.unique(images[:, i]).tolist())
            resolutions[int(i)] = resolution
    rigid.sort()

    rows = {}
    vanishing = np.zeros((len(patterns), len(patterns)), dtype=bool)
    for source, resolution in resolutions.items():
        stabilizer = images[images[:, source] == source]
        targets = np.unique(stabilizer[:, rigid].min(axis=0)).tolist()
        passing = positive_perpendicular(resolution, targets, modules)
        for fixed_images in images:
            vanishing[fixed_images[source], fixed_images[passing]] = True
        rows[source] = passing
    return rigid, rows, vanishing[np.ix_(rigid, rigid)], len(representatives)


def peel_directed_cycles(compatibility, hom, representatives=None, actions=None):
    """Keep vertices which can lie on a Hom cycle whose members are all compatible."""
    allowed = np.ones(len(hom), dtype=bool)
    graph = csr_matrix(hom)
    counts = [len(hom)]
    while counts[-1]:
        keep = np.zeros(len(hom), dtype=bool)
        sources = np.flatnonzero(allowed) if representatives is None else [i for i in representatives if allowed[i]]
        for source in sources:
            adjacent = (compatibility[source] & allowed).nonzero()[0]
            neighborhood = graph[adjacent][:, adjacent]
            _, labels = connected_components(neighborhood, directed=True, connection="strong")
            label = labels[np.searchsorted(adjacent, source)]
            if np.count_nonzero(labels == label) > 1:
                if actions is None:
                    keep[source] = True
                else:
                    keep[actions[:, source]] = True
        counts.append(int(np.count_nonzero(keep)))
        if counts[-1] == counts[-2]:
            break
        allowed = keep
    return counts, np.flatnonzero(allowed).tolist() if counts[-1] else []



def rename_module(algebra, arrows, module, vertices):
    dimension = module.dimension_vector
    renamed = [0] * VERTICES
    for u, v in enumerate(vertices):
        renamed[v] = dimension[u]
    matrices = [
        (arrows[vertices[u], vertices[v]], matrix)
        for (u, v), matrix in zip(EDGES, module.arrow_matrices) if dimension[u] and dimension[v]
    ]
    return algebra.module_from_matrices(renamed, matrices)


def translate(module, exponent):
    for _ in range(abs(exponent)):
        if module.is_zero:
            break
        module = module.d_tr() if exponent > 0 else module.tr_d()
    return module


def translated_catalog(patterns, images, prime):
    algebra, arrows = build_algebra(prime)
    sources = np.unique(images.min(axis=0))
    vertex_permutations = [
        [relabel(u, axes) for u in range(VERTICES)] for axes in itertools.permutations(range(RANK))
    ]
    euler = euler_matrix()
    by_dimension = defaultdict(list)
    modules, vectors, labels, representatives = [], [], [], []
    translated_images = [[] for _ in vertex_permutations]
    orbit_counts = {}
    for exponent in (0, 1, -1, 2, -2):
        for source in sources:
            module = translate(make_module(algebra, arrows, patterns[source]), exponent)
            if module.is_zero:
                continue
            vector = tuple(module.dimension_vector)
            if np.array(vector) @ euler @ np.array(vector) <= 0:
                continue
            if any(modules[i].isomorphic_to(module) for i in by_dimension[vector]):
                continue
            if not positive_perpendicular(syzygies(module), [0], [module]):
                continue

            # Nonzero AR translates are injective on their indecomposable isoclasses.
            # The stabilizer of a translated module is thus that of its original.
            variants, first_permutations = np.unique(images[:, source], return_index=True)
            orbit = {}
            representatives.append(len(modules))
            for thin_id, permutation in zip(variants, first_permutations):
                renamed = rename_module(algebra, arrows, module, vertex_permutations[permutation])
                i = len(modules)
                if exponent and i % 89 == 0:
                    direct = translate(make_module(algebra, arrows, patterns[thin_id]), exponent)
                    assert renamed.isomorphic_to(direct)
                orbit[thin_id] = i
                by_dimension[tuple(renamed.dimension_vector)].append(i)
                modules.append(renamed)
                vectors.append(renamed.dimension_vector)
                labels.append((int(thin_id), exponent))
            for permutation, action in zip(images, translated_images):
                action.extend(orbit[permutation[j]] for j in variants)
        orbit_counts[exponent] = (len(modules), len(representatives))
    actions = np.asarray(translated_images, dtype=np.int32)
    assert np.array_equal(actions[0], np.arange(len(modules)))
    return modules, np.asarray(vectors, dtype=np.int32), labels, representatives, actions, orbit_counts


def translated_rows(modules, representatives, actions):
    passing = np.zeros((len(modules), len(modules)), dtype=bool)
    rows = {}
    for source in representatives:
        stabilizer = actions[actions[:, source] == source]
        targets = np.unique(stabilizer.min(axis=0)).tolist()
        targets_passing = positive_perpendicular(syzygies(modules[source]), targets, modules)
        rows[source] = targets_passing
        for perm in actions:
            passing[perm[source], perm[targets_passing]] = True
    assert passing.diagonal().all()
    return rows, passing


def possible_block_pairs(compatibility, hom):
    """Necessary pairs in a strongly connected block of a compatible family."""
    relation = compatibility.copy()
    edge_counts = []
    while True:
        reduced = relation.copy()
        for i, j in zip(*np.triu(relation, 1).nonzero()):
            neighbors = np.flatnonzero(relation[i] & relation[j])
            graph = csr_matrix(hom[np.ix_(neighbors, neighbors)])
            _, components = connected_components(graph, directed=True, connection="strong")
            labels = components[np.searchsorted(neighbors, [i, j])]
            if labels[0] != labels[1]:
                reduced[i, j] = reduced[j, i] = False
        edge_counts.append(int(np.count_nonzero(np.triu(reduced, 1))))
        if np.array_equal(relation, reduced):
            return reduced, edge_counts
        relation = reduced


def cliques(relation, prefix, rest):
    for position, vertex in enumerate(rest):
        clique = prefix + (vertex,)
        yield clique
        neighbors = [other for other in rest[position + 1:] if relation[other, vertex]]
        yield from cliques(relation, clique, neighbors)


def translate_experiment(patterns, images, prime):
    from sympy import Matrix

    modules, vectors, labels, reps, actions, orbit_counts = translated_catalog(patterns, images, prime)
    rows, passing = translated_rows(modules, reps, actions)
    compatible = passing & passing.T
    euler = vectors @ euler_matrix() @ vectors.T
    assert (euler[compatible] >= 0).all()
    hom = compatible & (euler > 0)
    np.fill_diagonal(hom, False)
    sizes, survivors = peel_directed_cycles(compatible, hom, reps, actions)
    surviving_indices = np.ix_(survivors, survivors)
    relation, edge_counts = possible_block_pairs(compatible[surviving_indices], hom[surviving_indices])
    determinants = Counter()
    for clique in cliques(relation, (), list(range(len(survivors)))):
        block = [survivors[i] for i in clique]
        determinant = int(Matrix(euler[np.ix_(block, block)]).det())
        determinants[len(block), determinant] += 1
    counts = dict(
        self_orthogonal=len(modules), orbits=len(reps),
        compatible_pairs=int(np.count_nonzero(np.triu(compatible, 1))),
        hom_in_both_directions=int(np.count_nonzero(np.triu(hom & hom.T, 1))),
        singleton_euler_values=dict(sorted(Counter(map(int, euler.diagonal())).items())),
        cycle_peeling=sizes, suitable_block_pairs=edge_counts,
        determinants=[(k, d, n) for (k, d), n in sorted(determinants.items())]
    )
    return dict(field=f"F{prime}" if prime else "Q", qpa=version("qpa-rust"),
                numpy=version("numpy"), scipy=version("scipy"), sympy=version("sympy"),
                counts=counts, orbit_counts=orbit_counts, patterns=patterns, labels=labels,
                representatives_passing_targets=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=0, help="0 selects the rationals")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--include-ar-translates", action="store_true",
                        help="include the first two AR translates of each pattern in either direction")
    args = parser.parse_args()

    patterns, counts = candidates()
    images = symmetries(patterns)
    if args.include_ar_translates:
        result = translate_experiment(patterns, images, args.prime)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
        print(json.dumps(result["counts"]))
        return
    rigid, rows, passing, orbit_count = compute_rows(patterns, images, args.prime)
    counts["candidate_orbits"] = orbit_count
    counts["self_orthogonal"] = len(rigid)
    counts["self_orthogonal_orbits"] = len(rows)
    assert passing.diagonal().all()
    compatibility = passing & passing.T
    vectors = support_vectors([patterns[i][0] for i in rigid])
    euler = vectors @ euler_matrix() @ vectors.T
    assert np.all(euler[compatibility] >= 0) and np.all(euler.diagonal() == 1)
    hom = compatibility & (euler > 0)
    np.fill_diagonal(hom, False)
    counts["compatible_unordered_distinct_pairs"] = int(np.count_nonzero(np.triu(compatibility, 1)))
    counts["hom_in_both_directions"] = int(np.count_nonzero(np.triu(hom & hom.T, 1)))
    sizes, survivors = peel_directed_cycles(compatibility, hom)

    # The upper filters are the sixteen pairwise compatible indecomposable projectives.
    projectives = []
    for u in range(VERTICES):
        support = sum(1 << v for v in range(VERTICES) if u & v == u)
        edges = sum(1 << i for i, (v, _) in enumerate(EDGES) if u & v == u)
        projectives.append(rigid.index(patterns.index((support, edges))))
    assert compatibility[np.ix_(projectives, projectives)].all()
    result = dict(field=f"F{args.prime}" if args.prime else "Q", qpa=version("qpa-rust"),
                  numpy=version("numpy"), scipy=version("scipy"), counts=dict(counts),
                  cycle_peeling=sizes, surviving_candidate_ids=[rigid[i] for i in survivors],
                  patterns=patterns, rigid=rigid, representatives_passing_targets=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(json.dumps({"counts": dict(counts), "cycle_peeling": sizes}))


if __name__ == "__main__":
    main()

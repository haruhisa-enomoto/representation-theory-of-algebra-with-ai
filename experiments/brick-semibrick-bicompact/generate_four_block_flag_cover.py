"""Find a rational simplex cover for the explicitly derived four-block tangent problem."""

import argparse
import json
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path

import numpy as np
import sympy as sp
import networkx as nx

SEED = 1237829
rng = np.random.default_rng(SEED)


@lru_cache
def matching(d):
    counts = list(d)
    atoms = []
    while any(counts):
        i = next(j for j, n in enumerate(counts) if n)
        j = next(j for j, n in reversed(list(enumerate(counts))) if n)
        k = min(counts[i], counts[j])
        atoms.extend([(i, j) if i < j else (i,)] * k)
        counts[i] -= k
        if i < j:
            counts[j] -= k
    offsets = np.cumsum([0] + [len(a) for a in atoms]).tolist()
    return atoms, offsets


@lru_cache
def intertwiner_basis(source, target):
    """First-order field coefficients preserving two individual matched intervals."""

    def pivot(atom):
        return sp.Matrix([[0, 0], [1, 0]]) if len(atom) == 2 else sp.zeros(1)

    upper = [
        (i, j) for i, t in enumerate(target) for j, s in enumerate(source) if t <= s
    ]
    lower = [
        (i, j) for i, t in enumerate(target) for j, s in enumerate(source) if t > s
    ]
    vectors = []
    for i, j in upper:
        elem = sp.zeros(len(target), len(source))
        elem[i, j] = 1
        delta = pivot(target) * elem - elem * pivot(source)
        vectors.append([delta[x, y] for x, y in lower])
    equations = sp.Matrix(len(lower), len(upper), lambda row, col: vectors[col][row])
    return [
        [(upper[k][0], upper[k][1], int(z[k])) for k in range(len(upper)) if z[k]]
        for z in equations.nullspace()
    ]


@lru_cache
def reduced_tangent(d, e):
    source, so = matching(d)
    target, to = matching(e)
    coordinates = []
    generators = []
    for a, s in enumerate(source):
        for b, t in enumerate(target):
            coordinates.extend(
                (to[b] + i, so[a] + j)
                for i in range(len(t))
                for j in range(len(s))
                if s[j] < t[0]
            )
            nullspace = intertwiner_basis(s, t)
            nupper = sum(1 for i in t for j in s if i <= j)
            if 2 * nupper - len(nullspace) != len(s) * len(t):
                return False, None, None, None
            generators.extend(
                [[(to[b] + i, so[a] + j, z) for i, j, z in gen] for gen in nullspace]
            )
    return (
        True,
        np.array([i for i, j in coordinates]),
        np.array([j for i, j in coordinates]),
        generators,
    )


def onto_mod(matrix, p):
    mat = matrix.copy() % p
    h, w = mat.shape
    r = 0
    for j in range(w):
        possible = np.flatnonzero(mat[r:, j])
        if not len(possible):
            continue
        i = r + possible[0]
        row = mat[i].copy() * pow(int(mat[i, j]), -1, p) % p
        mat[i] = mat[r]
        mat[r + 1 :] = (mat[r + 1 :] - mat[r + 1 :, j, None] * row) % p
        r += 1
        if r == h:
            return True
    return False


def compatible_direction(d, X, e, Y, p):
    first, rows, cols, generators = reduced_tangent(d, e)
    if not first:
        return False
    if not len(rows):
        return True
    vectors = []
    for gen in generators:
        vec = np.zeros(len(rows), dtype=np.int64)
        for i, j, z in gen:
            vec += (cols == j) * Y[rows, i] * z
            vec -= (rows == i) * X[j, cols] * z
        if np.any(vec):
            vectors.append(vec)
    return bool(vectors) and onto_mod(np.array(vectors).T, p)


@lru_cache
def representative(d):
    first, rows, cols, _ = reduced_tangent(d, d)
    assert first
    for _ in range(60):
        X = np.zeros((sum(d), sum(d)), dtype=np.int64)
        if len(rows):
            X[rows, cols] = rng.choice([-1, 0, 1], len(rows))
        if compatible_direction(d, X, d, X, 1009):
            return X
    raise RuntimeError(f"No regular representative found at {d}.")


@lru_cache
def compatible(d, e):
    X = representative(d)
    Y = representative(e)
    return compatible_direction(d, X, e, Y, 1009) and compatible_direction(
        e, Y, d, X, 1009
    )


def compositions(size):
    for z in combinations_with_replacement(range(size + 1), 3):
        yield tuple(v - u for u, v in zip((0,) + z, z + (size,)))


def candidate_rays(limit):
    rays = []
    graph = nx.Graph()
    for size in range(1, limit + 1):
        for d in compositions(size):
            for e in rays:
                if e == d:
                    continue
                rest = tuple(x - y for x, y in zip(d, e))
                if min(rest) >= 0 and compatible(*sorted([e, rest])):
                    break
            else:
                representative(d)
                for e in rays:
                    if compatible(*sorted([d, e])):
                        graph.add_edge(d, e)
                rays.append(d)
                graph.add_node(d)
        tets = [tuple(c) for c in nx.find_cliques(graph) if len(c) == 4]
        # All discovered dimensions are small. The verifier recomputes determinants exactly.
        volume = sum(
            (
                Fraction(abs(int(round(np.linalg.det(c)))), prod(sum(d) for d in c))
                for c in tets
            ),
            Fraction(0),
        )
        if volume == 1:
            return rays, sorted(sorted(rays.index(d) for d in c) for c in tets)
        reduced_tangent.cache_clear()
        compatible.cache_clear()
    raise RuntimeError(f"Candidate cover incomplete through coordinate sum {limit}.")


def binary_representatives(rays):
    binary_rng = np.random.default_rng(SEED)
    result = []
    for d in rays:
        _, rows, cols, _ = reduced_tangent(d, d)
        for _ in range(10000):
            X = np.zeros((sum(d), sum(d)), dtype=np.int64)
            if len(rows):
                X[rows, cols] = binary_rng.integers(0, 2, len(rows))
            if compatible_direction(d, X, d, X, 2):
                break
        else:
            raise RuntimeError(f"No binary representative found at {d}.")
        for i, j in zip(rows, cols):
            if X[i, j]:
                X[i, j] = 0
                if not compatible_direction(d, X, d, X, 2):
                    X[i, j] = 1
        result.append({"d": d, "x": [int(X[i, j]) for i, j in zip(rows, cols)]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--sum-bound", type=int, default=15)
    args = parser.parse_args()
    rays, tets = candidate_rays(args.sum_bound)
    cert = {"rays": binary_representatives(rays), "cones": tets}
    args.output.write_text(json.dumps(cert, separators=(",", ":")) + "\n")
    print(f"Wrote {len(rays)} rays and {len(tets)} cells to {args.output}.")

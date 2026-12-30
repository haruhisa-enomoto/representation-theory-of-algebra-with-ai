"""Graph enumeration for the split radical-square-zero Nagase classification.

Run with uv run python experiments/fd-atlas-problem-resolution/nagase_graphs.py.
No algebras, modules or linear maps of representations are constructed.
"""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path

import networkx as nx
import sympy as sp


DESTINATION = Path("data/fd-atlas-problem-resolution/nagase-graphs.json")


def shapes():
    yield "triple", [(0, 1)] * 3
    yield "double-leaf", [(0, 1), (0, 1), (0, 2)]
    for arms in [(1, 1, 1, 1, 1), (1, 1, 1, 2), (1, 2, 6), (1, 3, 4), (2, 2, 3)]:
        edges = []
        n = 1
        for a in arms:
            edges.append((0, n))
            edges += [(i, i + 1) for i in range(n, n + a - 1)]
            n += a
        yield "star-" + "".join(map(str, arms)), edges
    for h in range(1, 5):
        edges = [(i, i + 1) for i in range(h)]
        edges += [(0, h + 1), (0, h + 2), (h + 2, h + 3), (h, h + 4), (h, h + 5)]
        yield f"fork-{h}", edges
    for n in [4, 6]:
        yield f"cycle-{n}", [(i, (i + 1) % n) for i in range(n)] + [(0, n)]


def positive_vectors(neighbors):
    """All nonnegative integral vectors of unit value on a positive graph."""
    size = len(neighbors)
    seen = {tuple(int(i == j) for j in range(size)) for i in range(size)}
    stack = list(sorted(seen))
    while stack:
        v = stack.pop()
        yield v
        for i, nb in enumerate(neighbors):
            if sum(v[j] for j in nb) == 2 * v[i] + 1:
                u = v[:i] + (v[i] + 1,) + v[i + 1:]
                if u not in seen:
                    stack.append(u)
                    seen.add(u)


def blocking_vector(free, graph, sources, inverse):
    """Return a unit vector proving failure, or None after exhaustive test."""
    nb = [tuple(j for j, v in enumerate(free) if graph.has_edge(u, v))
          for u in free]
    if not free:
        return None
    assert all(graph[u][v]["count"] == 1 for i, u in enumerate(free) for v in free[i + 1:]
               if graph.has_edge(u, v))
    for root in positive_vectors(nb):
        covector = [root[i] if u in sources else root[i] - sum(root[j] for j in nb[i])
                    for i, u in enumerate(free)]
        if sum(x * y * inverse[a][b] for a, x in zip(free, covector) if x
               for b, y in zip(free, covector) if y) > 0:
            return root
    return None


def graph_record(name, edges):
    g = nx.Graph()
    for (i, j), count in Counter(edges).items():
        g.add_edge(i, j, count=count)
    n = len(g)
    vertices = list(range(n))
    color = nx.bipartite.color(g)
    plus = {u for u in vertices if color[u] == color[0]}
    # Match edge multiplicities, and keep color flips to identify opposite
    # choices of source set when the graph admits such an automorphism.
    auto = list(nx.isomorphism.GraphMatcher(
        g, g, edge_match=nx.isomorphism.categorical_edge_match("count", 0)
    ).isomorphisms_iter())
    even = [p for p in auto if p[0] in plus]
    orientations = [plus] if len(even) < len(auto) else [plus, set(vertices) - plus]
    form = 2 * sp.eye(n)
    for i, j in edges:
        form[i, j] -= 1
        form[j, i] -= 1
    assert form.det() < 0
    inverse = (-form.adjugate()).tolist()
    inverse = [[int(x) for x in row] for row in inverse]
    for i, j in set(edges):
        cut = form.copy()
        cut[i, j] += 1
        cut[j, i] += 1
        assert cut.is_positive_semidefinite
    records = []
    for sources in orientations:
        left = sorted(sources)
        right = sorted(set(vertices) - sources)
        rows, tests = [], []
        for t in range(1 + min(len(left), len(right))):
            reps = {}
            fixed = Counter()
            for x in combinations(left, t):
                for y in combinations(right, t):
                    free = sorted(set(vertices) - set(x) - set(y))
                    block = blocking_vector(free, g, sources, inverse) if t else "strict"
                    if t:
                        tests.append(dict(free=free, blocking_root=block))
                    accepted = block is None
                    for z in permutations(y):
                        m = tuple(zip(x, z))
                        orbit = [tuple(sorted((f[i], f[j]) for i, j in m)) for f in even]
                        canonical = min(orbit)
                        if canonical in reps:
                            assert reps[canonical] == accepted
                        reps[canonical] = accepted
                        fixed[accepted] += orbit.count(m)
            # Independent count by the fixed point formula, separately within
            # the two invariant strata.
            for flag in (True, False):
                assert fixed[flag] == len(even) * sum(v == flag for v in reps.values())
            rows.append(dict(rank=n - t, matched=t, minimal=len(reps),
                             nagase=sum(reps.values()),
                             representatives=[dict(pairs=m, nagase=w)
                                              for m, w in sorted(reps.items())]))
        records.append(dict(sources=left, rows=rows, tests=tests))
    return dict(graph=name, edges=edges, color_preserving_automorphisms=len(even),
                orientations=records)


def main():
    output = [graph_record(name, edges) for name, edges in shapes()]
    minimal, nagase = Counter(), Counter()
    for entry in output:
        rows = [r for o in entry["orientations"] for r in o["rows"]]
        for r in rows:
            minimal[r["rank"]] += r["minimal"]
            nagase[r["rank"]] += r["nagase"]
        print(entry["graph"], len(entry["orientations"]),
              sum(r["minimal"] for r in rows), sum(r["nagase"] for r in rows))
    print("Rank minimal Nagase")
    for rank in sorted(minimal):
        print(rank, minimal[rank], nagase[rank])
    print("All", sum(minimal.values()), sum(nagase.values()))
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(json.dumps(dict(minimal=minimal, nagase=nagase,
                                           graphs=output), sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

"""Enumerate bounded-size cliques by intersecting ordered neighbor sets."""


def graph_cliques(vertices, edges, min_size, max_size):
    """Yield each clique once, in increasing vertex order, without a count cap."""
    if not 1 <= min_size <= max_size:
        raise ValueError("Require 1 <= min_size <= max_size")
    vertices = set(vertices)
    neighbors = {v: set() for v in vertices}
    for a, b in edges:
        if a == b or a not in vertices or b not in vertices:
            raise ValueError("Edges must join distinct listed vertices")
        neighbors[a].add(b)
        neighbors[b].add(a)

    def extend(prefix, candidates):
        remaining = set(candidates)
        for vertex in sorted(candidates):
            remaining.remove(vertex)
            clique = (*prefix, vertex)
            if len(clique) >= min_size:
                yield clique
            if len(clique) < max_size and len(clique) + len(remaining) >= min_size:
                yield from extend(clique, remaining & neighbors[vertex])

    yield from extend((), vertices)

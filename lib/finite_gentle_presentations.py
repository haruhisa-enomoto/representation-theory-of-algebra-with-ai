"""Finite gentle presentations, by quiver symmetry and the string automaton.

This is combinatorial candidate generation. Algebra and module calculations
remain in QPA. Paths are vertex tuples; the quivers have no parallel arrows.
"""

from collections import deque
from itertools import combinations, permutations, product


def transform_presentation(arrows, relations, permutation, sign=1):
    def change(path):
        image = tuple(permutation[i] for i in path)
        return image if sign == 1 else image[::-1]

    return tuple(sorted(map(change, arrows))), tuple(sorted(map(change, relations)))


def finite_string_count(rank, arrows, relations):
    """Count strings modulo inversion, including trivial strings, or return None.

    For quadratic monomial relations the signed-arrow automaton recognizes
    exactly the strings. A directed cycle gives arbitrarily long strings.
    A DAG gives one nonempty string per directed path (including one-state
    paths). No nonempty reduced word equals its inverse.
    """
    arrows = tuple(map(tuple, arrows))
    index = {arrow: i for i, arrow in enumerate(arrows)}
    if len(index) != len(arrows):
        raise ValueError("Parallel arrows require a different path encoding")
    forbidden = set()
    for path in relations:
        if len(path) != 3:
            raise ValueError("The automaton requires quadratic monomial relations")
        forbidden.add((index[tuple(path[:2])], index[tuple(path[1:])]))
    states = [(i, sign) for i in range(len(arrows)) for sign in (-1, 1)]
    endpoints = [arrows[i] if sign == 1 else arrows[i][::-1] for i, sign in states]
    successors = [[] for _ in states]
    indegrees = [0] * len(states)
    for i, ((a, sign), (_, target)) in enumerate(zip(states, endpoints)):
        for j, ((b, other_sign), (source, _)) in enumerate(zip(states, endpoints)):
            if target != source or (a == b and sign == -other_sign):
                continue
            pair = (a, b) if sign == 1 else (b, a)
            if sign == other_sign and pair in forbidden:
                continue
            successors[i].append(j)
            indegrees[j] += 1
    queue = deque(i for i, degree in enumerate(indegrees) if degree == 0)
    counts = [1] * len(states)
    visited = 0
    while queue:
        i = queue.popleft()
        visited += 1
        for j in successors[i]:
            counts[j] += counts[i]
            indegrees[j] -= 1
            if indegrees[j] == 0:
                queue.append(j)
    if visited != len(states):
        return None
    assert sum(counts) % 2 == 0
    return rank + sum(counts) // 2


def finite_gentle_presentations(rank):
    """Enumerate every representation-finite gentle presentation of this rank.

    Vertex permutations and reversal identify presentations. Loops are allowed.
    Parallel arrows cannot occur in a representation-finite gentle algebra:
    their alternating direct/inverse word gives infinitely many strings.
    The returned records contain arrows, quadratic zero paths, and the exact
    expected number of indecomposable modules from the string classification.
    """
    return _quadratic_string_presentations(rank, gentle=True)


def finite_quadratic_string_presentations(rank):
    """Enumerate representation-finite string presentations with quadratic relations.

    This is exhaustive only in the quadratic family, not for all string
    algebras. It allows two zero successors or predecessors of an arrow.
    """
    return _quadratic_string_presentations(rank, gentle=False)


def finite_dimensional_quadratic_string_presentations(rank):
    """Enumerate finite-dimensional quadratic string presentations without parallel arrows.

    Representation-infinite cases are included. The no-parallel-arrow
    restriction makes this a construction family, not all string algebras.
    Acyclicity of allowed direct-arrow transitions is the exact admissibility
    criterion for these quadratic monomial ideals.
    """
    return _quadratic_string_presentations(rank, gentle=False, representation_finite=False)


def quadratic_string_skeletons(rank):
    """Return all quadratic special-biserial monomial skeletons without parallel arrows.

    Some ideals are not admissible. Adding sufficiently long monomial zero
    paths produces finite-dimensional string presentations from these seeds.
    """
    return _quadratic_string_presentations(rank, gentle=False, representation_finite=False,
                                          require_finite_dimension=False)


def finite_dimensional_quadratic(rank, arrows, relations):
    """Decide finite dimensionality by acyclicity of nonzero path transitions."""
    arrows = tuple(map(tuple, arrows))
    forbidden = set(map(tuple, relations))
    if any(len(r) != 3 for r in forbidden):
        raise ValueError("This criterion requires quadratic vertex-path relations")
    successors = [[] for _ in arrows]
    indegrees = [0] * len(arrows)
    for i, (a, b) in enumerate(arrows):
        for j, (c, d) in enumerate(arrows):
            if b == c and (a, b, d) not in forbidden:
                successors[i].append(j)
                indegrees[j] += 1
    queue = deque(i for i, d in enumerate(indegrees) if d == 0)
    visited = 0
    while queue:
        i = queue.popleft()
        visited += 1
        for j in successors[i]:
            indegrees[j] -= 1
            if indegrees[j] == 0:
                queue.append(j)
    return visited == len(arrows)


def quadratic_monomial_relation_choices(rank, arrows, *, gentle=True):
    """Yield locally valid zero paths; no finiteness assumption is imposed.

    Supply a no-parallel quiver on vertices range(rank). This factors out
    local relation choices for searches with a restricted quiver family.
    """
    arrows = tuple(map(tuple, arrows))
    if len(set(arrows)) != len(arrows):
        raise ValueError("Parallel arrows require a different path encoding")
    if any(not (0 <= i < rank and 0 <= j < rank) for i, j in arrows):
        raise ValueError("Arrow endpoint outside the vertex range")
    options = []
    for vertex in range(rank):
        incoming = [a for a in arrows if a[1] == vertex]
        outgoing = [a for a in arrows if a[0] == vertex]
        if len(incoming) > 2 or len(outgoing) > 2:
            return
        pairs = set(product(incoming, outgoing))
        local = []
        for bits in product((0, 1), repeat=len(pairs)):
            zero = {p for p, bit in zip(sorted(pairs), bits) if bit}
            nonzero = pairs - zero
            restricted = (zero, nonzero) if gentle else (nonzero,)
            if any(sum(a == x for x, y in part) > 1 for a in incoming for part in restricted):
                continue
            if any(sum(a == y for x, y in part) > 1 for a in outgoing for part in restricted):
                continue
            local.append(tuple(sorted((a[0], vertex, b[1]) for a, b in zero)))
        options.append(local)
    for local in product(*options):
        yield tuple(sorted(path for part in local for path in part))


def _quadratic_string_presentations(rank, *, gentle, representation_finite=True,
                                   require_finite_dimension=True):
    if not 1 <= rank <= 4:
        raise ValueError("This enumerator is intended for ranks one through four")
    group = [(p, s) for p in permutations(range(rank)) for s in (-1, 1)]
    seen_quivers = set()
    quivers = set()
    choices = [p for size in range(min(2, rank) + 1) for p in combinations(range(rank), size)]
    for rows in product(choices, repeat=rank):
        arrows = tuple((i, j) for i, row in enumerate(rows) for j in row)
        if arrows in seen_quivers or any(sum(j == k for i, j in arrows) > 2 for k in range(rank)):
            continue
        orbit = {transform_presentation(arrows, (), p, s)[0] for p, s in group}
        seen_quivers.update(orbit)
        quivers.add(min(orbit))
    seen_presentations = set()
    finite = {}
    for arrows in sorted(quivers):
        for relations in quadratic_monomial_relation_choices(rank, arrows, gentle=gentle):
            key = min(transform_presentation(arrows, relations, p, s) for p, s in group)
            if key in seen_presentations:
                continue
            seen_presentations.add(key)
            count = finite_string_count(rank, *key)
            if (count is not None or not require_finite_dimension
                    or (not representation_finite and finite_dimensional_quadratic(rank, *key))):
                finite[key] = count
    return {
        "rank": rank,
        "quiver_orbits": len(quivers),
        "labelled_quivers": len(seen_quivers),
        ("locally_gentle_presentation_orbits" if gentle else "quadratic_string_presentation_orbits"): len(seen_presentations),
        ("presentations" if not require_finite_dimension else
         "finite" if representation_finite else "finite_dimensional"): [{"arrows": a, "relations": r, "expected_modules": count}
                   for (a, r), count in sorted(finite.items())],
    }

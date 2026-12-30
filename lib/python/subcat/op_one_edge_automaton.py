"""Uniform named states for the canonical automaton of ``K_n-e``."""

from __future__ import annotations

from itertools import combinations


def v(index):
    return ("v", index)


def e(left, right):
    return ("e", *sorted((left, right)))


def t(index):
    return ("t", index)


def named_states(rank):
    """Return the 19 uniform families of recurrent automaton states."""

    regular = range(2, rank)
    result = {}

    def add(name, parameters, roots):
        key = frozenset(roots)
        if key in result:
            raise AssertionError(
                ("duplicate state", result[key], (name, parameters))
            )
        result[key] = (name, tuple(parameters))

    for c in regular:
        add("F0", (c,), (v(0), v(1), e(0, c), e(1, c), t(c)))
        add(
            "F1",
            (c,),
            (v(0), v(1), v(c), e(0, c), e(1, c), t(c)),
        )
        add("F2", (c,), (v(c), e(0, c), e(1, c), t(c)))
        add("F3", (c,), (v(c), e(0, c), e(1, c)))
        add("F7", (c,), (v(0), v(1), t(c)))
        for p in (0, 1):
            add(
                "F10",
                (p, c),
                (v(p), v(c), e(0, c), e(1, c), t(c)),
            )
            add("F11", (p, c), (v(p), e(p, c), t(c)))
            add("F12", (p, c), (v(0), v(1), e(p, c), t(c)))
            add("F13", (p, c), (v(p), v(c), e(p, c), t(c)))
            add("F14", (p, c), (v(p), e(p, c)))
            add("F15", (p, c), (v(p), v(c), e(p, c)))
            add("F16", (p, c), (v(c), e(p, c)))
    for a, b in combinations(regular, 2):
        add("F5", (a, b), (v(a), v(b), e(a, b)))
        add("F6", (a, b), (v(0), v(1), t(a), t(b)))
        for p in (0, 1):
            add("F8", (p, a, b), (v(p), e(p, a), e(p, b)))
    for c in regular:
        others = [a for a in regular if a != c]
        for a, b in combinations(others, 2):
            add("F4", (a, b, c), (v(c), e(a, c), e(b, c)))
        for a in others:
            add(
                "F9",
                (a, c),
                (v(c), e(0, c), e(1, c), e(a, c)),
            )
            add("F17", (a, c), (v(c), e(a, c)))
            for p in (0, 1):
                add(
                    "F18",
                    (p, a, c),
                    (v(c), e(a, c), e(p, c)),
                )
    return result


def roots_from_vectors(rank):
    """Map the small-root coordinate vectors to their symbolic names."""

    result = {}
    for vertex in range(rank):
        vector = [0] * rank
        vector[vertex] = 1
        result[tuple(vector)] = v(vertex)
    for left, right in combinations(range(rank), 2):
        if (left, right) == (0, 1):
            continue
        vector = [0] * rank
        vector[left] = vector[right] = 1
        result[tuple(vector)] = e(left, right)
    for vertex in range(2, rank):
        vector = [0] * rank
        vector[0] = vector[1] = vector[vertex] = 1
        result[tuple(vector)] = t(vertex)
    return result


def transition(rank, roots, state, letter):
    """Apply one canonical automaton transition to a symbolic state."""

    if v(letter) in state:
        return None
    edges = {
        frozenset(edge)
        for edge in combinations(range(rank), 2)
        if edge != (0, 1)
    }
    cartan = [
        [
            2 if i == j else (-1 if frozenset((i, j)) in edges else 0)
            for j in range(rank)
        ]
        for i in range(rank)
    ]

    def vector(root):
        entries = [0] * rank
        if root[0] == "v":
            entries[root[1]] = 1
        elif root[0] == "e":
            entries[root[1]] = entries[root[2]] = 1
        else:
            entries[0] = entries[1] = entries[root[1]] = 1
        return entries

    image = {v(letter)}
    for root in state:
        entries = vector(root)
        pairing = sum(
            cartan[letter][coordinate] * entries[coordinate]
            for coordinate in range(rank)
        )
        entries[letter] -= pairing
        reflected = roots.get(tuple(entries))
        if reflected is not None:
            image.add(reflected)
    return frozenset(image)


def transform_root(root, permutation):
    if root[0] == "v":
        return v(permutation[root[1]])
    if root[0] == "e":
        return e(permutation[root[1]], permutation[root[2]])
    return t(permutation[root[1]])

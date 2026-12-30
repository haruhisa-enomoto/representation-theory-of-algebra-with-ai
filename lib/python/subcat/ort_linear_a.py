"""ORT coordinates for linear A_n: permutations vs subcategory codes.

The c-sorting ORT machinery (length, left_multiply_simple,
sink_first_order, sorting_positions, ort_slots) is copied verbatim from
the archived archive/2026-07-11-structural-reset/scripts/python/
residual_cambrian_fibers.py so that all pretorsion-partner experiments
share the exact conventions of the row 21 Bell analysis.  The closed-form
dictionaries beta_of_w / alpha_of_u were found and verified against the
sorting-word construction on all 870 + 870 classes for n <= 5
(2026-07-11 session; experiments/pretorsion-partner/
pretorsion_pair_criterion_probe.py).

Conventions (thread pretorsion-partner): A = k(1 -> 2 -> ... -> n);
T in L_Q <-> row-prefix vector beta (M[a,b] in T iff b <= beta_a,
beta_a in {a-1..n}); F in L_S <-> column vector alpha (M[a,b] in F iff
a >= alpha_b, alpha_b in {1..b+1}).  T side uses the direct orientation
"R"*(n-1), F side the opposite orientation "L"*(n-1), matching the
ledger's ORT convention note.
"""

from __future__ import annotations

Permutation = tuple[int, ...]


def length(w: Permutation) -> int:
    return sum(w[i] > w[j] for i in range(len(w)) for j in range(i + 1, len(w)))


def left_multiply_simple(w: Permutation, simple: int) -> Permutation:
    """Return s_simple * w; simple is one-based and swaps values i, i+1."""
    a, b = simple, simple + 1
    return tuple(b if x == a else a if x == b else x for x in w)


def sink_first_order(n: int, orientation: str) -> tuple[int, ...]:
    """Sink-first topological order, with the smaller vertex breaking ties."""
    precedence = {v: set() for v in range(1, n + 1)}
    followers = {v: set() for v in range(1, n + 1)}
    for i, direction in enumerate(orientation, start=1):
        source, target = (i, i + 1) if direction == "R" else (i + 1, i)
        precedence[source].add(target)
        followers[target].add(source)
    available = sorted(v for v in precedence if not precedence[v])
    result: list[int] = []
    while available:
        vertex = available.pop(0)
        result.append(vertex)
        for follower in sorted(followers[vertex]):
            precedence[follower].remove(vertex)
            if not precedence[follower]:
                available.append(follower)
                available.sort()
    if len(result) != n:
        raise RuntimeError("orientation is not acyclic")
    return tuple(result)


def sorting_positions(w: Permutation, c_order: tuple[int, ...]) -> set[int]:
    current = w
    selected: set[int] = set()
    position = 0
    while length(current):
        changed = False
        for simple in c_order:
            candidate = left_multiply_simple(current, simple)
            if length(candidate) < length(current):
                current = candidate
                selected.add(position)
                changed = True
            position += 1
        if not changed:
            raise RuntimeError("a full Coxeter scan found no descent")
    return selected


def ort_slots(n: int, c_order: tuple[int, ...]) -> dict[int, tuple[int, int]]:
    """Map selected positions in the c-sorting word of w0 to interval roots."""
    longest = tuple(range(n + 1, 0, -1))
    selected = sorting_positions(longest, c_order)
    prefix = list(range(n + 2))
    slots: dict[int, tuple[int, int]] = {}
    current = longest
    position = 0
    while length(current):
        changed = False
        for simple in c_order:
            candidate = left_multiply_simple(current, simple)
            if length(candidate) < length(current):
                left, right = prefix[simple], prefix[simple + 1]
                slots[position] = (min(left, right), max(left, right) - 1)
                prefix[simple], prefix[simple + 1] = (
                    prefix[simple + 1],
                    prefix[simple],
                )
                current = candidate
                changed = True
            position += 1
        if not changed:
            raise RuntimeError("w0 sorting scan stalled")
    if set(slots) != selected or len(set(slots.values())) != n * (n + 1) // 2:
        raise RuntimeError("ORT slot construction incomplete")
    return slots


# ---- closed-form dictionaries (verified n <= 5 against the above) ----

def rho(w: Permutation, a: int) -> int:
    """Position of the value a in the subword of w on values >= a."""
    sub = [v for v in w if v >= a]
    return sub.index(a) + 1


def beta_of_w(w: Permutation, n: int) -> dict[int, int]:
    """Row-prefix vector of the quotient-closed class T_w (direct orientation)."""
    return {a: n + 1 - rho(w, a) for a in range(1, n + 1)}


def alpha_of_u(u: Permutation, n: int) -> list[int]:
    """Column vector of the submodule-closed class F_u (opposite orientation):
    alpha_d = position from the right of the value d+1 among values <= d+1."""
    out = []
    for d in range(1, n + 1):
        sub = [v for v in u if v <= d + 1]
        out.append(len(sub) - sub.index(d + 1))
    return out

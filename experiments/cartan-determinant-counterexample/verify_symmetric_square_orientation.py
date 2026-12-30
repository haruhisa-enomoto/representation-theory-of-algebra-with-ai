"""Exact integral certificate for the symmetric-square descent target."""

import json
from itertools import product

from sympy import Matrix, eye, zeros
from sympy.polys.matrices import DomainMatrix


def det(m):
    return int(DomainMatrix.from_Matrix(m).det())


quaternions = [1, -1, 2, -2, 3, -3, 4, -4]
G = list(product(range(3), quaternions, range(2)))
one, i, j, b, a, z = (0, 1, 0), (0, 2, 0), (0, 3, 0), (0, 1, 1), (1, 1, 0), (0, -1, 0)


def qmul(c, d):
    s = 1 if c * d > 0 else -1
    c, d = abs(c), abs(d)
    if c == 1 or d == 1:
        return s * c * d
    if c == d:
        return -s
    return s * (9 - c - d) * (1 if (c, d) in ((2, 3), (3, 4), (4, 2)) else -1)


def mul(g, h):
    u, q, e = g
    v, r, f = h
    return ((u + (-1) ** e * v) % 3, qmul(q, r) * (-1) ** (e * f), (e + f) % 2)


def subgroup(generators):
    found = {one}
    todo = [one]
    while todo:
        g = todo.pop()
        for h in generators:
            v = mul(g, h)
            if v not in found:
                found.add(v)
                todo.append(v)
    return frozenset(found)


def cosets(sub):
    unseen, reps, lookup = set(G), [], {}
    while unseen:
        r = min(unseen)
        orbit = {mul(r, s) for s in sub}
        for k in orbit:
            lookup[k] = len(reps)
        reps.append(r)
        unseen.difference_update(orbit)
    return reps, lookup


t = mul(j, b)
ac = mul(a, a)
raw = [cosets(subgroup(gens)) for gens in ((t,), (t, a), (t, z), (t, z, a))]
dims = [len(reps) for reps, _ in raw]
assert dims == [24, 8, 12, 4]
ns = dims[2:]


def signed_projection(k):
    reps, _ = raw[k]
    plus, lookup = raw[k + 2]
    neg = raw[k][1]
    p, m = zeros(len(plus), len(reps)), zeros(len(plus), len(reps))
    for n, r in enumerate(reps):
        val = lookup[r]
        p[val, n] = 1
        m[val, n] = 1 if neg[r] == neg[plus[val]] else -1
    return p, m


px, mx = signed_projection(0)
py, my = signed_projection(1)
plus, minus = Matrix.diag(px, py), Matrix.diag(mx, my)


def right(k, terms):
    reps = raw[k + 2][0]
    lookup = raw[k][1]
    proj = (mx, my)[k]
    mat = zeros(len(reps))
    for c, r in enumerate(reps):
        for h, coef in terms:
            mat[:, c] += coef * proj[:, lookup[mul(r, h)]]
    return mat


jx, jy = [right(k, [(j, 1)]) for k in range(2)]
u = eye(ns[0]) + jx + right(0, [(mul(i, a), 1), (mul(i, ac), -1)])
pi = zeros(ns[1], ns[0])
for q, r in enumerate(raw[2][0]):
    pi[:, q] = my[:, raw[1][1][r]]
inc = pi.T
assert pi * inc == 3 * eye(ns[1])
T = (
    (u + (eye(ns[0]) + jx) * inc * pi)
    .row_join(-inc)
    .col_join((3 * pi).row_join(jy - eye(ns[1])))
)
assert det(T) == 1
D = T.applyfunc(lambda v: v % 2)
E = T.inv().applyfunc(lambda v: v % 2)
size = sum(ns)
identity = eye(size)
B = (
    (2 * D - D * E * D)
    .row_join(D * E - identity)
    .col_join((identity - E * D).row_join(E))
)

# Coordinates on L plus L+ are mapped to two plus copies then the minus copy.
change = (plus.row_join(zeros(size))).col_join(zeros(size, 2 * size).row_join(identity))
change = change.col_join(minus.row_join(zeros(size)))
A = change.inv() * Matrix.diag(B, T) * change
assert all(x.is_Integer for x in A) and det(A) == 1


def permutation(h):
    out, offset = [], 0
    for reps, lookup in raw:
        out.extend(offset + lookup[mul(h, r)] for r in reps)
        offset += len(reps)
    return out


perms = {h: permutation(h) for h in G}
assert all(A[p, p] == A for p in perms.values())


def orbits(objects, permutations, action):
    unseen = set(objects)
    out = []
    while unseen:
        x = min(unseen)
        orbit = {action(p, x) for p in permutations}
        out.append(sorted(orbit))
        unseen.difference_update(orbit)
    return out


subs = {subgroup(())}
pending = list(subs)
while pending:
    h = pending.pop()
    for g in G:
        if g in h:
            continue
        bigger = subgroup((*h, g))
        if bigger not in subs:
            pending.append(bigger)
            subs.add(bigger)
for h in subs:
    orb = orbits(range(48), [perms[g] for g in h], lambda p, x: p[x])
    restriction = Matrix([[sum(A[o[0], j] for j in v) for v in orb] for o in orb])
    assert det(restriction) == 1

pairs = [(u, v) for u in range(48) for v in range(u, 48)]
orb = orbits(
    pairs, list(perms.values()), lambda p, x: tuple(sorted((p[x[0]], p[x[1]])))
)


def restrict_entry(target, sources):
    x, y = target
    return sum(
        A[x, u] * A[y, v] + (A[x, v] * A[y, u] if u != v else 0) for u, v in sources
    )


tensor = Matrix([[restrict_entry(o[0], v) for v in orb] for o in orb])
assert det(tensor) == -1

print(
    json.dumps(
        dict(
            group_order=len(G),
            orbit_sizes=dims,
            subgroup_count=len(subs),
            all_subgroup_determinants=1,
            tensor_orbits=len(orb),
            tensor_determinant=det(tensor),
            signed_range=[int(min(A)), int(max(A))],
            matrix=[[int(x) for x in row] for row in A.tolist()],
        ),
        indent=2,
    )
)

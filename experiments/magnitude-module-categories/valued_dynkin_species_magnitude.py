"""Magnitude of module categories of representation-finite hereditary algebras
over arbitrary fields (Dynkin species), by exact valued AR knitting.

A species is encoded by a valued graph: vertex weights ``d[i] = dim_k F_i``
(division rings over the ground field ``k``), edges ``(i, j, mu)`` with
``mu = dim_k M_ij`` for the ``F_i``-``F_j``-bimodule ``M_ij``, and an
orientation.  The symmetrizable Cartan matrix is ``a_ij = -mu/d_i``,
``a_ji = -mu/d_j`` (this convention is verified against reflection functors in
the accompanying note).

For each orientation the script

1. knits the preprojective component on ``Z Q^op`` with valued meshes
   (multiplicity of ``Y`` in the left almost split sequence starting at ``X``
   is ``mu/d_Y``; multiplicity of ``X`` in the right almost split sequence
   ending at ``Y`` is ``mu/d_X``) and certifies that the resulting dimension
   vectors are exactly the positive roots of the root system;
2. computes the full Hom matrix ``H = (dim_k Hom(X, Y))`` by the additive
   function recursion along almost split sequences;
3. computes the magnitude ``chi(mod Lambda) = 1^T H^{-1} 1`` exactly, and
   compares it with the valued Auslander--Reiten count

       chi = sum_X 1/d_X - sum_{X->Y} dim_k irr(X,Y)/(d_X d_Y)
                       + sum_{X nonprojective} 1/d_X,

   with the closed form ``(h - 1) * chi(Lambda)`` where
   ``chi(Lambda) = sum_i 1/d_i - sum_edges mu/(d_i d_j)`` is the magnitude of
   the hereditary algebra itself, and with the semisimple magnitude
   ``sum_i 1/d_i`` (the generalized Conjecture A lower bound).

Everything is exact rational arithmetic; no floating point is used.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
import sys


def cartan(n, d, edges):
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        a[i][i] = 2
    for i, j, mu in edges:
        if mu % d[i] or mu % d[j]:
            raise ValueError("bimodule dimension not divisible by division ring dimension")
        a[i][j] = -(mu // d[i])
        a[j][i] = -(mu // d[j])
    return a


def positive_roots(n, a):
    """Positive roots via closure of the simple roots under simple reflections."""

    def reflect(x, i):
        y = list(x)
        y[i] = x[i] - sum(a[i][j] * x[j] for j in range(n))
        return tuple(y)

    simple = [tuple(1 if j == i else 0 for j in range(n)) for i in range(n)]
    roots = set(simple)
    frontier = list(simple)
    while frontier:
        nxt = []
        for x in frontier:
            for i in range(n):
                y = reflect(x, i)
                if all(v >= 0 for v in y) and y not in roots:
                    roots.add(y)
                    nxt.append(y)
        frontier = nxt
    return roots


def knit(n, d, edges, orientation):
    """Return (vertices, dims, arrows) of the AR quiver.

    ``orientation[e]`` is True when edge ``e=(i,j,mu)`` is oriented ``i->j`` in
    the quiver ``Q`` of the species.  Projective ``P_i`` maps to ``P_j`` for each
    arrow ``j->i`` of ``Q``; the AR quiver lives on ``Z Q^op`` with vertices
    ``(k, i)``.  Arrows are stored with ``mu`` (= dim_k irr) on each.
    """

    out_q = [[] for _ in range(n)]  # arrows i->j of Q as (j, mu)
    in_q = [[] for _ in range(n)]
    for (i, j, mu), forward in zip(edges, orientation):
        if forward:
            out_q[i].append((j, mu))
            in_q[j].append((i, mu))
        else:
            out_q[j].append((i, mu))
            in_q[i].append((j, mu))

    # topological order of Q (sinks last)
    order = []
    indeg = [len(in_q[i]) for i in range(n)]
    stack = [i for i in range(n) if indeg[i] == 0]
    while stack:
        v = stack.pop()
        order.append(v)
        for w, _ in out_q[v]:
            indeg[w] -= 1
            if indeg[w] == 0:
                stack.append(w)
    assert len(order) == n
    sinks_first = list(reversed(order))

    dims = {}
    # projectives: dim P_i = e_i + sum over arrows i->j of (mu/d_j) dim P_j ?
    # (P_i)_l = paths i -> l; as F_l-space: product over the path of mu/d_target.
    # Use recursion in sinks-first order: dim P_i = e_i + sum_{i->j} (mu/d_j) * dim P_j
    # is wrong in general (it would give dim_{F_j} then scale); correct: the
    # F_l-dimension of M_{i j1} (x) ... (x) M_{jr l} is prod (mu/d_next).
    for i in sinks_first:
        vec = [0] * n
        vec[i] = 1
        for j, mu in out_q[i]:
            for l in range(n):
                vec[l] += (mu // d[j]) * dims[(0, j)][l]
        dims[(0, i)] = tuple(vec)

    arrows = []  # (X, Y, mu)
    alive = {(0, i) for i in range(n)}
    # arrows among projectives: P_i -> P_j for arrows j->i in Q
    for j in range(n):
        for i, mu in out_q[j]:
            arrows.append(((0, i), (0, j), mu))

    k = 0
    while True:
        new_level = False
        # candidates (k+1, i) for each alive (k, i); process sinks-first order
        # so that successors (k+1, j) for i->j in Q ... wait: successors of
        # (k,i) in Z Q^op are (k, j) for j->i in Q and (k+1, j) for i->j in Q.
        # (k+1, j) with i->j: j is later in topological order, so compute
        # level k+1 in sinks-first order.
        for i in sinks_first:
            if (k, i) not in alive:
                continue
            total = [0] * n
            succ = []
            for j, mu in in_q[i]:  # j->i in Q gives (k,i)->(k,j)
                if (k, j) in alive:
                    succ.append(((k, j), mu))
            for j, mu in out_q[i]:  # i->j in Q gives (k,i)->(k+1,j)
                if (k + 1, j) in alive:
                    succ.append(((k + 1, j), mu))
            for z, mu in succ:
                m_prime = mu // d[z[1]]
                for l in range(n):
                    total[l] += m_prime * dims[z][l]
            vec = tuple(total[l] - dims[(k, i)][l] for l in range(n))
            if all(v >= 0 for v in vec) and any(v > 0 for v in vec):
                dims[(k + 1, i)] = vec
                alive.add((k + 1, i))
                new_level = True
                for z, mu in succ:
                    arrows.append((z, (k + 1, i), mu))
        if not new_level:
            break
        k += 1
    vertices = sorted(alive)
    return vertices, dims, arrows


def hom_matrix(n, d, vertices, dims, arrows):
    """dim_k Hom(X, Y) for all X, Y by additive functions."""

    preds = {v: [] for v in vertices}
    succs = {v: [] for v in vertices}
    for x, y, mu in arrows:
        preds[y].append((x, mu))
        succs[x].append((y, mu))
    # knitting order: by level then reverse topological (sinks-first) as built
    order = vertices  # sorted by (k, i); need predecessors before successors
    # ensure: for each arrow x->y, x before y in order
    pos = {v: t for t, v in enumerate(order)}
    # sorted by (k,i) may violate within a level; fix by topological sort on arrows
    indeg = {v: 0 for v in vertices}
    for x, y, _ in arrows:
        indeg[y] += 1
    stack = [v for v in vertices if indeg[v] == 0]
    order = []
    while stack:
        v = stack.pop()
        order.append(v)
        for y, _ in succs[v]:
            indeg[y] -= 1
            if indeg[y] == 0:
                stack.append(y)
    assert len(order) == len(vertices)
    tau = {}
    for v in vertices:
        k, i = v
        if k > 0:
            tau[v] = (k - 1, i)
    H = {}
    for X in vertices:
        f = {}
        for Y in order:
            k, i = Y
            dY = d[i]
            if k == 0:
                val = sum((mu // d[x[1]]) * f[x] for x, mu in preds[Y])
            else:
                W = tau[Y]
                val = sum((mu // d[z[1]]) * f[z] for z, mu in succs[W]) - f[W]
            if Y == X:
                val += dY
            f[Y] = val
        H[X] = f
    return H


def invert(matrix):
    n = len(matrix)
    a = [[Fraction(v) for v in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(matrix)]
    for c in range(n):
        p = next((r for r in range(c, n) if a[r][c] != 0), None)
        if p is None:
            raise ZeroDivisionError("singular")
        a[c], a[p] = a[p], a[c]
        piv = a[c][c]
        a[c] = [v / piv for v in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                fac = a[r][c]
                a[r] = [rv - fac * cv for rv, cv in zip(a[r], a[c])]
    return [row[n:] for row in a]


def analyse(name, n, d, edges, orientation, h):
    a = cartan(n, d, edges)
    roots = positive_roots(n, a)
    vertices, dims, arrows = knit(n, d, edges, orientation)
    dimset = {dims[v] for v in vertices}
    assert len(dimset) == len(vertices), "repeated dimension vector"
    assert dimset == roots, f"knitted dims != positive roots ({len(dimset)} vs {len(roots)})"
    assert len(roots) == n * h // 2
    H = hom_matrix(n, d, vertices, dims, arrows)
    M = [[H[X][Y] for Y in vertices] for X in vertices]
    Hinv = invert(M)
    chi = sum(sum(row) for row in Hinv)
    # valued AR count
    count = Fraction(0)
    for v in vertices:
        count += Fraction(1, d[v[1]])
        if v[0] > 0:
            count += Fraction(1, d[v[1]])
    for x, y, mu in arrows:
        count -= Fraction(mu, d[x[1]] * d[y[1]])
    chi_alg = sum(Fraction(1, di) for di in d) - sum(Fraction(mu, d[i] * d[j]) for i, j, mu in edges)
    semisimple = sum(Fraction(1, di) for di in d)
    orbit_sizes = {}
    for k, i in vertices:
        orbit_sizes[i] = orbit_sizes.get(i, 0) + 1
    # arrows between orbit pairs
    pair_arrows = {}
    for x, y, mu in arrows:
        key = tuple(sorted((x[1], y[1])))
        pair_arrows[key] = pair_arrows.get(key, 0) + 1
    # alpha with multiplicity for nonprojectives
    alpha = {}
    for x, y, mu in arrows:
        if y[0] > 0:
            alpha[y] = alpha.get(y, 0) + mu // d[x[1]]
    beta_ok = all(
        sum(mu // d[x[1]] for x, mu in [(x, mu) for x, yy, mu in arrows if yy == y] if x[0] > 0) <= 2
        for y in vertices if y[0] > 0
    )
    max_alpha = max(alpha.values()) if alpha else 0
    assert chi == count, (chi, count)
    assert chi == (h - 1) * chi_alg, (chi, (h - 1) * chi_alg)
    return {
        "name": name,
        "orientation": "".join("1" if o else "0" for o in orientation),
        "N": len(vertices),
        "chi": chi,
        "semisimple": semisimple,
        "surplus": chi - semisimple,
        "chi_alg": chi_alg,
        "orbits": tuple(orbit_sizes[i] for i in range(n)),
        "pair_arrows": pair_arrows,
        "max_alpha": max_alpha,
        "beta_le_2": beta_ok,
    }


def path_edges(n, mus):
    return [(i, i + 1, mus[i]) for i in range(n - 1)]


CASES = []
# split Dynkin (sanity against BHK)
CASES.append(("A3 split", 3, [1, 1, 1], path_edges(3, [1, 1]), 4))
CASES.append(("A4 split", 4, [1] * 4, path_edges(4, [1] * 3), 5))
CASES.append(("D4 split", 4, [1] * 4, [(0, 1, 1), (1, 2, 1), (1, 3, 1)], 6))
CASES.append(("D5 split", 5, [1] * 5, [(0, 2, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 8))
CASES.append(("E6 split", 6, [1] * 6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (2, 5, 1)], 12))
# scalar restriction of split A3 along a degree-2 extension
CASES.append(("A3 over F, [F:k]=2", 3, [2, 2, 2], path_edges(3, [2, 2]), 4))
# (F,...,F,G) with [G:F]=2: Cartan a_{n-1,n}=-2, a_{n,n-1}=-1 (Bourbaki type C_n)
for n in range(2, 7):
    CASES.append((f"(F^{n-1},G) [G:F]=2  (Bourbaki C{n})", n, [1] * (n - 1) + [2], path_edges(n, [1] * (n - 2) + [2]), 2 * n))
# (G,...,G,F) with [G:F]=2: a_{n-1,n}=-1, a_{n,n-1}=-2 (Bourbaki type B_n)
for n in range(2, 7):
    CASES.append((f"(G^{n-1},F) [G:F]=2  (Bourbaki B{n})", n, [2] * (n - 1) + [1], path_edges(n, [2] * (n - 2) + [2]), 2 * n))
# F4: (F,F,G,G) with [G:F]=2, and its dual (G,G,F,F)
CASES.append(("F4 (F,F,G,G)", 4, [1, 1, 2, 2], [(0, 1, 1), (1, 2, 2), (2, 3, 2)], 12))
CASES.append(("F4 dual (G,G,F,F)", 4, [2, 2, 1, 1], [(0, 1, 2), (1, 2, 2), (2, 3, 1)], 12))
# G2: (F,G) with [G:F]=3 and dual
CASES.append(("G2 (F,G) [G:F]=3", 2, [1, 3], [(0, 1, 3)], 6))
CASES.append(("G2 dual (G,F)", 2, [3, 1], [(0, 1, 3)], 6))
# B2 with [G:F]=2 realised by (F,G) and by scaled (G,H) with [H:G]=2, [G:k]=2
CASES.append(("(G,H) [H:G]=2,[G:k]=2", 2, [2, 4], [(0, 1, 4)], 4))


def main():
    rows = []
    for name, n, d, edges, h in CASES:
        seen = set()
        for orientation in product([True, False], repeat=len(edges)):
            r = analyse(name, n, d, edges, orientation, h)
            key = (r["chi"], r["orbits"], r["max_alpha"], r["beta_le_2"])
            rows.append(r)
        chis = {r["chi"] for r in rows if r["name"] == name}
        assert len(chis) == 1, (name, chis)
    print("| species | orientations | N | chi(mod) | chi(Lambda) | h-1 | sum 1/d_i | surplus | orbit sizes (all orientations) | max alpha | beta<=2 |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|")
    names = []
    for r in rows:
        if r["name"] not in names:
            names.append(r["name"])
    for name in names:
        rs = [r for r in rows if r["name"] == name]
        r0 = rs[0]
        orbit_sets = sorted({r["orbits"] for r in rs})
        h1 = r0["chi"] / r0["chi_alg"]
        print(
            f"| {name} | {len(rs)} | {r0['N']} | {r0['chi']} | {r0['chi_alg']} | {h1} | {r0['semisimple']} | {r0['surplus']} | "
            f"{' '.join(str(o) for o in orbit_sets)} | {max(r['max_alpha'] for r in rs)} | {all(r['beta_le_2'] for r in rs)} |"
        )
    # arrows between adjacent orbits check
    print()
    print("Arrow counts between adjacent orbits versus orbit sizes (N_i + N_j - 1 expected):")
    bad = 0
    for r in rows:
        for (i, j), cnt in r["pair_arrows"].items():
            if cnt != r["orbits"][i] + r["orbits"][j] - 1:
                bad += 1
                print("  mismatch", r["name"], r["orientation"], (i, j), cnt, r["orbits"])
    print(f"  mismatches: {bad} over {len(rows)} oriented species")


if __name__ == "__main__":
    main()

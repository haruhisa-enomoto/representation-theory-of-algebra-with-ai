"""Integral graded modules and QPA realizations on the three-sheet four-axis cover."""

import qpa

weights = (1, 1, 2, 2)


def quotient(top, active, extra=None):
    # top maps each axis to a tangent basis label or None; active squares independent.
    labs = sorted(set(top) - {None}, key=lambda v: v)
    slots = {v: i + 1 for i, v in enumerate(labs)}
    sq = {i: len(labs) + 1 + j for j, i in enumerate(active)}
    deg = (
        [0]
        + [weights[top.index(v)] for v in labs]
        + [(2 * weights[i]) % 3 for i in active]
    )
    edges = [{} for _ in weights]
    for i, r in enumerate(top):
        if r is not None:
            edges[i][0, slots[r]] = 1
        if i in active:
            edges[i][slots[r], sq[i]] = 1
    if extra is not None:
        i, j = extra
        edges[i][0, sq[j]] = 1
    return deg, edges


def swap(data):
    d, a = data
    return [(-v) % 3 for v in d], a[2:] + a[:2]


def kernel():
    d = [0, 0, 0, 1, 2, 1, 2, 2, 1]
    a = [{} for _ in weights]
    for i in (0, 1):
        a[i][0, 3] = 1
    for i in (2, 3):
        a[i][1, 4] = 1
    a[0][2, 5] = 1
    a[0][5, 6] = 1
    a[2][7, 8] = 1
    for j in range(3):
        a[2][j, 7] = -1
    return d, a


def residual_y():
    # Tops of Lp, Lq, gA minus x1 in C; then rp,rq,ra,sa and x1^2 in C.
    d = [1, 1, 1, 2, 0, 0, 2, 2]
    a = [{} for _ in weights]
    for j in range(3):
        a[0][j, 7] = -1
    a[0][0, 3] = 1
    a[1][0, 3] = 1
    a[2][1, 4] = 1
    a[3][1, 4] = 1
    a[2][2, 5] = 1
    a[2][5, 6] = 1
    return d, a


def fixed_pullback_parts():
    # U top u-v, with the two first images r and -s.
    u = quotient([0, 0, 1, 1], [])
    # P tops u-v', v-u', w,w'. Radicals R,S,h,h',t,t',t²,t'².
    d = [0, 0, 0, 0, 1, 2, 1, 2, 2, 1, 1, 2]
    a = [{} for _ in weights]
    a[0].update({(0, 4): 1, (0, 6): -1, (1, 6): -1, (2, 6): -1, (3, 9): 1, (9, 11): 1})
    a[1][0, 4] = 1
    a[2].update({(0, 7): 1, (1, 5): 1, (1, 7): 1, (2, 8): 1, (3, 7): -1, (8, 10): 1})
    a[3][1, 5] = 1
    return u, (d, a)


def modules():
    allc = [0, 1, 2, 3]
    p = quotient([0, 0, None, None], [])
    a = quotient([0, None, None, None], [0])
    b = quotient([0, 1, 2, 2], [1])
    c = quotient(allc, [0, 1])
    d = quotient([0, 1, None, None], [0, 1], (2, 1))
    return (
        [quotient(allc, []), quotient(allc, allc)]
        + [m for n in [p, a, b, c, d] for m in (n, swap(n))]
        + [kernel(), residual_y(), swap(residual_y())]
    )


def spaces(field, models):
    vs = [str(i) for i in range(3)]
    arrows = [
        (vs[v], vs[(v + w) % 3], f"x{i}_{v}")
        for v in range(3)
        for i, w in enumerate(weights)
    ]
    alg = qpa.PathAlgebra(field, qpa.Quiver(vs, arrows))
    x = lambda v, i: alg.generator(f"x{i}_{v % 3}")
    rel = [
        x(v, i) * x(v + weights[i], j)
        for v in range(3)
        for i in range(4)
        for j in range(4)
        if i != j
    ]
    rel += [
        x(v, i) * x(v + weights[i], i) * x(v + 2 * weights[i], i)
        for v in range(3)
        for i in range(4)
    ]
    A = alg.quotient(rel).as_quiver_algebra()

    def graded(model, shift):
        d, a = model
        parts = [[j for j, r in enumerate(d) if (r - shift) % 3 == v] for v in range(3)]
        mats = []
        for v in range(3):
            for i, w in enumerate(weights):
                target = parts[(v + w) % 3]
                if not parts[v] or not target:
                    continue
                mat = [
                    [field.element(a[i].get((r, t), 0)) for t in target]
                    for r in parts[v]
                ]
                mats.append((f"x{i}_{v}", mat))
        M = A.right_module_over_path_algebra_with_dimensions(
            list(map(len, parts)), mats
        )
        assert M is not None
        return M

    return [[graded(m, d) for d in range(3)] for m in models]


def integral_hom_dimension(source, target, shift):
    """Rank commuting-arrow equations by unimodular row operations."""
    d, a = source
    e, b = target
    pairs = [
        (i, j)
        for i in range(len(d))
        for j in range(len(e))
        if (e[j] - d[i] - shift) % 3 == 0
    ]
    eq = []
    for axis, w in enumerate(weights):
        for i in range(len(d)):
            for j in range(len(e)):
                if (e[j] - d[i] - shift - w) % 3:
                    continue
                row = [
                    a[axis].get((i, r), 0) * int(t == j)
                    - int(i == r) * b[axis].get((t, j), 0)
                    for r, t in pairs
                ]
                if any(row):
                    eq.append(row)
    rank = 0
    while eq:
        pivot = next(
            (
                (i, j)
                for i, row in enumerate(eq)
                for j, z in enumerate(row)
                if abs(z) == 1
            ),
            None,
        )
        if pivot is None:
            raise ValueError("nonunit residual in integer rank proof")
        i, j = pivot
        v = eq.pop(i)
        piv = v[j]
        rem = []
        for r in eq:
            if r[j]:
                mult = r[j] * piv
                r = [x - mult * y for x, y in zip(r, v)]
            if any(r):
                rem.append(r)
        eq = rem
        rank += 1
    return len(pairs) - rank

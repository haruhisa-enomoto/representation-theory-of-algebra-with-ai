"""All complex coefficients in s²a=(s+λt)d, K=k s²."""

from random import Random
import numpy as np
import sympy as sp
import flint
import engine
import certify
import qpa_bridge

arrows = [(1, 0), (0, 1), (0, 2), (2, 0)]
certify.LOOPLESS_FLINT = flint


def symbolic_family():
    aa, bb, cc, dd = range(4)
    u = (bb, aa)
    v = (cc, dd)
    rels = [
        [(1, (dd, bb))],
        [(1, (aa, bb) * 3)],
        [(1, (dd, cc) * 2)],
        [(1, u * 2), (-1, u + v)],
    ]
    A, info = qpa_bridge.build(arrows, rels)
    assert info["dim"] == 27
    F = sp.Symbol("l")
    dimensions = [5, 3, 4]
    a = sp.zeros(3, 5)
    a[:, :3] = sp.eye(3)
    b = sp.zeros(5, 3)
    b[0, 1] = b[1, 2] = 1
    c = sp.zeros(5, 4)
    c[0, 0] = c[1, 1] = c[2, 3] = c[3, 2] = 1
    d = sp.zeros(4, 5)
    d[0, 3] = 1
    d[1, 2] = 1
    d[1, 4] = -F
    d[2, 4] = 1
    arrows_mat = (a, b, c, d)

    def mat(w):
        if w[0] == "e":
            return sp.eye(dimensions[w[1]])
        R = arrows_mat[w[0]]
        for j in w[1:]:
            R = R * arrows_mat[j]
        return R

    matrices = {
        (i, j): [mat(w) for w in A.basis[i, j]] for i in range(3) for j in range(3)
    }
    solvers = {}
    for k, L in matrices.items():
        if not L:
            continue
        M = sp.Matrix.hstack(*(sp.Matrix(list(a)) for a in L))
        piv = list(M.subs(F, 0).T.rref()[1])
        P = M[piv, :]
        assert abs(P.det()) == 1
        solvers[k] = (piv, P.inv(), M)
    out = [engine.Algebra(3, A.cartan(), {}, seed=20261125) for q in (1, -1, 0)]
    for k, arr in A.M.items():
        z, y, x = k
        for ia, p in enumerate(matrices[z, y]):
            for ib, q in enumerate(matrices[y, x]):
                v = sp.Matrix(list(q * p))
                if not len(matrices[z, x]):
                    assert v == sp.zeros(v.rows, 1)
                    continue
                piv, inv, M = solvers[z, x]
                coords = inv * v[piv, :]
                assert (M * coords - v).applyfunc(sp.expand) == sp.zeros(v.rows, 1)
                for ic, u in enumerate(coords):
                    u = sp.expand(u)
                    assert sp.degree(u, F) in (0, 1, sp.S.NegativeInfinity)
                    for alg, t in zip(out, (1, -1, 0)):
                        alg.M[k][ia, ib, ic] = int(u.subs(F, t)) % engine.PR
    for k, arr in A.M.items():
        assert np.array_equal(out[-1].M[k], arr)
    return out


def regular_pencil_determinant(plus, minus):
    """Return det(C + tD) at a regular center using a smaller characteristic polynomial."""
    assert np.all((plus + minus) % 2 == 0)
    center, direction = (plus + minus) // 2, (plus - minus) // 2
    if np.count_nonzero(np.any(direction, axis=0)) < np.count_nonzero(np.any(direction, axis=1)):
        center, direction = center.T, direction.T
    center = flint.fmpz_mat(center.tolist())
    determinant = center.det()
    assert determinant
    active = np.flatnonzero(np.any(direction, axis=1))
    rank_bound = len(active)
    if rank_bound == 0:
        return [int(determinant)]
    inclusion = np.zeros((center.nrows(), rank_bound), dtype=np.int64)
    inclusion[active, np.arange(rank_bound)] = 1
    columns = flint.fmpq_mat(center).solve(flint.fmpq_mat(inclusion.tolist()))
    smaller = flint.fmpq_mat(direction[active].tolist()) * columns
    characteristic = smaller.charpoly()
    # det(C+t E D') = det(C) det(I+t D' C^(-1) E).
    values = [determinant * (-1)**i * characteristic[rank_bound-i] for i in range(rank_bound+1)]
    assert all(value.denominator == 1 for value in values)
    return list(map(int, values))


def parameter_cover(plus, minus, base, *, trials=48, excluded=(), stop_at_excluded=False, regular_center=False):
    fan = engine.close_fan(base, max_ch=180, K=10, norm_cap=24)
    assert fan["closed"]
    rays = sorted(fan["rays"])
    cones = sorted(tuple(sorted(rays.index(g) for g in c)) for c in fan["chamber_list"])
    certify.check_cover(rays, cones)
    normals = set()
    for cone in cones:
        dual = sp.Matrix([rays[j] for j in cone]).inv()
        for i in range(3):
            normals.add(tuple(abs(int(v)) for v in dual[:, i]))
    pairs = certify.pairs_for(cones)
    witnesses = []
    for idx, (i, j) in enumerate(pairs):
        g, h = rays[i], rays[j]
        rng = Random(83100 + idx)
        greatest = None
        pair_witness = []
        for _ in range(trials):
            points = [
                [rng.randint(-2, 2) for _ in range(certify.layout(base, ray)[1])]
                for ray in ([g] if g == h else [g, h])
            ]
            positive, width = certify.tangent_matrix(plus, g, h, points)
            negative, _ = certify.tangent_matrix(minus, g, h, points)
            if width == 0:
                greatest = flint.fmpz_poly([1])
                break
            middle = (positive + negative) // 2
            if regular_center:
                order = np.argsort(np.count_nonzero(positive != negative, axis=1), kind="stable")
                indices = order[certify.independent_rows(middle[order], 101)]
            else:
                indices = certify.independent_rows(middle, 101)
            if len(indices) < width:
                continue
            determinant = regular_pencil_determinant if regular_center else certify.linear_pencil_determinant
            coefficients = determinant(positive[indices], negative[indices])
            poly = flint.fmpz_poly(coefficients)
            assert poly
            new = poly if greatest is None else greatest.gcd(poly)
            if greatest is None or new.degree() < greatest.degree():
                pair_witness.append(
                    {
                        "points": points,
                        "rows": [int(i) for i in indices],
                        "coefficients": coefficients,
                    }
                )
            greatest = new
            if stop_at_excluded:
                for value in excluded:
                    factor = flint.fmpz_poly([-value, 1])
                    while greatest.degree() and greatest(value) == 0:
                        greatest = greatest // factor
            if greatest.degree() == 0:
                break
        assert greatest, (g, h)
        for value in excluded:
            factor = flint.fmpz_poly([-value, 1])
            while greatest.degree() and greatest(value) == 0:
                greatest = greatest // factor
        assert greatest.degree() == 0, (g, h)
        witnesses.append(pair_witness)
    return {
        "result": "finite",
        "rays": rays,
        "cones": cones,
        "ordered_pairs": pairs,
        "normals": sorted(normals),
        "polynomial_minors": witnesses,
    }


def run():
    from certify_residual_endpoint_tables import emit

    record = parameter_cover(*symbolic_family(), trials=42)
    assert (
        len(record["rays"]),
        len(record["cones"]),
        len(record["ordered_pairs"]),
        len(record["normals"]),
    ) == (24, 44, 156, 13)
    assert not any(y >= x >= 4 and z >= 2 for y, x, z in record["normals"])
    emit(
        "one-turn-endpoint-overlap",
        [{"label": "all coefficients", "dimension": 27, **record}],
    )


if __name__ == "__main__":
    run()

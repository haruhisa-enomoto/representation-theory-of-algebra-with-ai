"""Worker for Klein-four-corner two-vertex algebras over GF(2).

Quiver: loop x at 1; loops s,t at 2; a: 1->2; b: 2->1 (paths left-to-right).
Base relations: s^2, t^2, st+ts (corner k[s,t]/(s^2,t^2)), a s (U = Gamma/(s)),
t b (V = Gamma/(t)), b a (corner purity).
argv[1] = comma-separated option names; argv[2] = N (syzygy depth).
Output: JSON line with dim, corner dims, Ext^i(S1,S_j), returns, periodicity.
"""
import json
import sys

import qpa

OPTIONS = {
    "x2": lambda x, s, t, a, b: x * x,
    "x2+atb": lambda x, s, t, a, b: x * x + a * t * b,
    "x2+ab": lambda x, s, t, a, b: x * x + a * b,
    "xa": lambda x, s, t, a, b: x * a,
    "bx": lambda x, s, t, a, b: b * x,
    "x3": lambda x, s, t, a, b: x * x * x,
    "xat": lambda x, s, t, a, b: x * a * t,
    "sbx": lambda x, s, t, a, b: s * b * x,
    "atb": lambda x, s, t, a, b: a * t * b,
    "bxa": lambda x, s, t, a, b: b * x * a,
    "bxa+st": lambda x, s, t, a, b: b * x * a + s * t,
    "x2+asb": lambda x, s, t, a, b: x * x + a * s * b,
}
BASE = [
    lambda x, s, t, a, b: s * s,
    lambda x, s, t, a, b: t * t,
    lambda x, s, t, a, b: s * t + t * s,
    lambda x, s, t, a, b: a * s,
    lambda x, s, t, a, b: t * b,
]


def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))


def dim_vec(m):
    dv = m.dimension_vector
    dv = dv() if callable(dv) else dv
    return [int(str(t)) for t in dv]


def main():
    opts = [o for o in sys.argv[1].split(",") if o]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    base_ba = "noba" not in opts
    opts = [o for o in opts if o != "noba"]
    res = {"opts": opts, "ba": base_ba}
    try:
        field = qpa.Field.prime(2)
        quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (2, 2, "s"), (2, 2, "t"), (1, 2, "a"), (2, 1, "b")])
        parent = qpa.PathAlgebra(field, quiver)
        x, s, t, a, b = (parent.generator(n) for n in "xstab")
        rels = [r(x, s, t, a, b) for r in BASE]
        if base_ba:
            rels.append(b * a)
        rels += [OPTIONS[o](x, s, t, a, b) for o in opts]
        A = parent.quotient(rels)
        fd = A.is_finite_dimensional
        fd = fd() if callable(fd) else fd
        if not bool(fd):
            res["finite"] = False
            print(json.dumps(res), flush=True)
            return
        res["finite"] = True
        res["dim"] = as_int(A.dimension)
        # nilpotency of x
        n = 1
        cur = x
        while n <= 12:
            z = A.element(cur).is_zero
            z = z() if callable(z) else z
            if bool(z):
                break
            n += 1
            cur = cur * x
        res["nilp"] = n if n <= 12 else None
        simples = list(A.simple_modules())
        S1 = simples[0]
        M = S1
        rows, ret, syz = [], [], [S1]
        for i in range(N + 1):
            tp = M.top()
            tp = tp() if callable(tp) else tp
            rows.append(dim_vec(tp))
            if i >= 1:
                try:
                    r = S1.is_direct_summand_of(M)
                    r = bool(r() if callable(r) else r)
                except Exception:
                    r = None
                if r:
                    ret.append(i)
            M = M.first_syzygy()
            syz.append(M)
        res["ext11"] = [r[0] for r in rows]
        res["ext12"] = [r[1] for r in rows]
        res["syzdims"] = [sum(dim_vec(m)) for m in syz]
        res["return_degrees"] = ret
        per = None
        for p_ in range(1, N + 1):
            for q in range(1, N + 1 - p_):
                try:
                    iso = syz[p_].isomorphic_to(syz[p_ + q])
                    iso = iso() if callable(iso) else iso
                except Exception:
                    iso = False
                if bool(iso):
                    per = [p_, q]
                    break
            if per:
                break
        res["eventual_period"] = per
    except Exception as exc:
        res["error"] = str(exc)[:200]
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()

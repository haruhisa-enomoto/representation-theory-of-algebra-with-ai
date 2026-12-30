"""Worker for rank-three-corner two-vertex algebras over GF(2).

Quiver: loop x at 1; loops s,t,w at 2; a: 1->2; b: 2->1 (paths left-to-right).
Base: s^2, t^2, w^2, st+ts, sw+ws, tw+wt (corner k[s,t,w]/(s^2,t^2,w^2)),
      a s (U = Gamma/(s)),  s b (V = Gamma/(s)): both bridges on the same plane,
      so Tor_i^Gamma(U,V) grows linearly and U is Tor-blind.
argv[1] = comma-separated options (may include 'noba'); argv[2] = N.
"""
import json
import sys

import qpa

OPTIONS = {
    "x2": lambda x, s, t, w, a, b: x * x,
    "x2+ab": lambda x, s, t, w, a, b: x * x + a * b,
    "x2+atb": lambda x, s, t, w, a, b: x * x + a * t * b,
    "x2+awb": lambda x, s, t, w, a, b: x * x + a * w * b,
    "xa": lambda x, s, t, w, a, b: x * a,
    "bx": lambda x, s, t, w, a, b: b * x,
    "x3": lambda x, s, t, w, a, b: x * x * x,
    "xat": lambda x, s, t, w, a, b: x * a * t,
    "xaw": lambda x, s, t, w, a, b: x * a * w,
    "tbx": lambda x, s, t, w, a, b: t * b * x,
    "wbx": lambda x, s, t, w, a, b: w * b * x,
    "bxa": lambda x, s, t, w, a, b: b * x * a,
    "bxa+tw": lambda x, s, t, w, a, b: b * x * a + t * w,
    "atwb": lambda x, s, t, w, a, b: a * t * w * b,
}
BASE = [
    lambda x, s, t, w, a, b: s * s,
    lambda x, s, t, w, a, b: t * t,
    lambda x, s, t, w, a, b: w * w,
    lambda x, s, t, w, a, b: s * t + t * s,
    lambda x, s, t, w, a, b: s * w + w * s,
    lambda x, s, t, w, a, b: t * w + w * t,
    lambda x, s, t, w, a, b: a * s,
    lambda x, s, t, w, a, b: s * b,
]


def call(f):
    return f() if callable(f) else f


def as_int(v):
    return int(str(call(v)))


def dim_vec(m):
    return [int(str(t)) for t in call(m.dimension_vector)]


def build(opts):
    ba = "noba" not in opts
    opts = [o for o in opts if o != "noba"]
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (2, 2, "s"), (2, 2, "t"), (2, 2, "w"), (1, 2, "a"), (2, 1, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    g = {n: parent.generator(n) for n in "xstwab"}
    args = (g["x"], g["s"], g["t"], g["w"], g["a"], g["b"])
    rels = [r(*args) for r in BASE] + ([g["b"] * g["a"]] if ba else []) + [OPTIONS[o](*args) for o in opts]
    return parent.quotient(rels), args


def main():
    opts = [o for o in sys.argv[1].split(",") if o]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    res = {"opts": [o for o in opts if o != "noba"], "ba": "noba" not in opts}
    try:
        A, (x, s, t, w, a, b) = build(opts)
        fd = bool(call(A.is_finite_dimensional))
        res["finite"] = fd
        if not fd:
            print(json.dumps(res), flush=True)
            return
        res["dim"] = as_int(A.dimension)
        n = 1
        cur = x
        while n <= 12:
            if bool(call(A.element(cur).is_zero)):
                break
            n += 1
            cur = cur * x
        res["nilp"] = n if n <= 12 else None
        S1 = list(A.simple_modules())[0]
        M = S1
        rows, ret, syz = [], [], [S1]
        for i in range(N + 1):
            rows.append(dim_vec(call(M.top)))
            if i >= 1:
                try:
                    r = bool(call(S1.is_direct_summand_of(M)))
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
                    if bool(call(syz[p_].isomorphic_to(syz[p_ + q]))):
                        per = [p_, q]
                        break
                except Exception:
                    pass
            if per:
                break
        res["eventual_period"] = per
    except Exception as exc:
        res["error"] = str(exc)[:200]
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()

"""Return-modulo-orthogonal probe: for p = 1..P, is there a surjection
Omega^p S1 -> S1 whose kernel K has Ext^j(K,S1)=0 for j < D (proxy for ^perp S)?"""
import itertools
import os
import sys

import qpa

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klein_worker import OPTIONS, BASE  # noqa: E402


def call(f):
    return f() if callable(f) else f


def dim_vec(m):
    dv = call(m.dimension_vector)
    return [int(str(t)) for t in dv]


opts = [o for o in sys.argv[1].split(",") if o]
P = int(sys.argv[2]) if len(sys.argv) > 2 else 8
D = int(sys.argv[3]) if len(sys.argv) > 3 else 8
ba = "noba" not in opts
opts = [o for o in opts if o != "noba"]
field = qpa.Field.prime(2)
quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (2, 2, "s"), (2, 2, "t"), (1, 2, "a"), (2, 1, "b")])
parent = qpa.PathAlgebra(field, quiver)
x, s, t, a, b = (parent.generator(n) for n in "xstab")
A = parent.quotient([r(x, s, t, a, b) for r in BASE] + ([b * a] if ba else []) + [OPTIONS[o](x, s, t, a, b) for o in opts])
print("dim A =", int(str(call(A.dimension))))
S1 = list(A.simple_modules())[0]
M = S1
for p in range(1, P + 1):
    M = M.first_syzygy()
    hb = call(M.hom_basis_to(S1))
    basis = list(call(hb.basis)) if hasattr(hb, "basis") else list(hb)
    hit = None
    for r in range(1, len(basis) + 1):
        for combo in itertools.combinations(basis, r):
            f = combo[0]
            for g in combo[1:]:
                f = f.add(g)
            if not bool(call(f.is_surjective)):
                continue
            K = call(f.kernel)
            marked = []
            KK = K
            for j in range(D):
                marked.append(dim_vec(call(KK.top))[0])
                KK = KK.first_syzygy()
            if all(m == 0 for m in marked):
                hit = (dim_vec(K), dim_vec(call(K.top)), marked)
                break
        if hit:
            break
    print(f"p={p}: dim Omega^p S={dim_vec(M)}, top={dim_vec(call(M.top))}, dim Hom={len(basis)}, return mod perp: {hit is not None}", hit if hit else "")

"""Machine control for the graded two-walk nerve proposition (note
2026-07-13-1250-claude-graded-twowalk-nerve-proved.md): for the two-walk
string algebra glued over an all-L overlap of length e (quiver
y -> z1 <- z2 <- ... <- ze with exit z1 -> w and dead turn a*c = 0),

    R_Q = R_S = R_Q(A^op) = [e+2]!_q^2 / [e+1]!_q

— the graded bilinear/nerve identity (two-walk instance of row 24),
proved by q-transfer closed by the identity
[j][j+2] = [j-1][j+3] + q^(j-1)[3].  Verified here at e = 2, 3, 4
against the census engine.

Run: uv run python experiments/op-invariance/graded_twowalk_nerve_check.py
"""
import sys
sys.path.insert(0, "lib/python")
from subcat.nonsb_op_test import profiles, op_cfg

def qfact(m):
    poly = [1]
    for d in range(1, m+1):
        poly = [sum(poly[i-k] for k in range(d) if 0 <= i-k < len(poly)) for i in range(len(poly)+d-1)]
    return poly

def polymul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def polydiv(a, b):
    # exact division
    a = a[:]; q = [0]*(len(a)-len(b)+1)
    for i in range(len(q)-1, -1, -1):
        c = a[i+len(b)-1] // b[-1]
        q[i] = c
        for j,y in enumerate(b):
            a[i+j] -= c*y
    assert not any(a), a
    return q

for e in (2, 3, 4):
    verts = ["y"] + [f"z{i}" for i in range(1, e+1)] + ["w"]
    arrows = [("a", "y", "z1"), ("c", "z1", "w")] + \
             [(f"b{i}", f"z{i+1}", f"z{i}") for i in range(1, e)]
    cfg = {"vertices": verts, "arrows": arrows, "mono": [["a", "c"]], "bi": []}
    pq, ps, err = profiles(cfg)
    assert not err, err
    pq_op, _, e2 = profiles(op_cfg(cfg))
    pred = polydiv(polymul(qfact(e+2), qfact(e+2)), qfact(e+1))
    ok = pq == pred == ps == pq_op
    print(f"e={e}: n={len(pq)-1} engine==prediction=={ok}")
    if not ok:
        print("  engine Q:", pq)
        print("  pred    :", pred)
        print("  S/Qop   :", ps, pq_op)


# Extended verification (same session): longer arms all match the general
# two-walk prediction [|W1|+1]!q [|W2|+1]!q / [overlap+1]!q —
# inverse arms m=2,3 (n=13,18,19,25) and direct arm k=2 (n=13,19).
# Proof of the general-arm case: finite-memory transfer, queued.

"""Corner/stratifying data for the two pincer variants: dims of
e2*A*e2, A*e2, e2*A, A*e2*A by canonical-basis filtering."""
import qpa


def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))


def build(with_ba_zero):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (1, 2, "a"), (2, 1, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    x = parent.generator("x")
    a = parent.generator("a")
    b = parent.generator("b")
    rels = [x * x - a * b, x * a, b * x]
    if with_ba_zero:
        rels.append(b * a)
    return parent, parent.quotient(rels)


for name, ba_zero in [("variant-1 (ba=0)", True), ("variant-2 (ba free)", False)]:
    parent, A = build(ba_zero)
    basis = A.canonical_basis
    basis = basis() if callable(basis) else basis
    basis = list(basis)
    print(f"== {name}: dim A = {len(basis)}")
    # find the two vertex idempotents among generators/one-decomposition
    gens = A.generators
    gens = gens() if callable(gens) else gens
    gens = list(gens)
    print("   generators:", [str(g) for g in gens])

import math

for name, ba_zero in [("variant-1 (ba=0)", True), ("variant-2 (ba free)", False)]:
    parent, A = build(ba_zero)
    basis = A.canonical_basis
    basis = basis() if callable(basis) else basis
    basis = [A.element(b) if not hasattr(b, "__mul__") else b for b in list(basis)]
    gens = A.generators
    gens = gens() if callable(gens) else gens
    gens = list(gens)
    e1 = next(g for g in gens if "v1" in str(g))
    e2 = next(g for g in gens if "v2" in str(g))

    def span_dim(elems):
        # GF(2): closure under addition; |span| = 2^dim
        seen = {str(A.zero() if callable(A.zero) else A.zero)}
        frontier = []
        for e in elems:
            if str(e) not in seen:
                seen.add(str(e))
                frontier.append(e)
        changed = True
        pool = list(frontier)
        while changed:
            changed = False
            new = []
            for i in range(len(pool)):
                for j in range(i + 1, len(pool)):
                    s = pool[i] + pool[j]
                    if str(s) not in seen:
                        seen.add(str(s))
                        new.append(s)
                        changed = True
            pool.extend(new)
        return int(math.log2(len(seen)))

    corner = [e2 * z * e2 for z in basis]
    Af = [z * e2 for z in basis]
    fA = [e2 * z for z in basis]
    AfA = [z * e2 * w for z in basis for w in basis]
    print(f"== {name}")
    print(f"   dim e2*A*e2 = {span_dim(corner)}")
    print(f"   dim A*e2    = {span_dim(Af)}")
    print(f"   dim e2*A    = {span_dim(fA)}")
    print(f"   dim A*e2*A  = {span_dim(AfA)}")
    print(f"   dim (A*e2 tensor_{{corner}} e2*A) = dim Af * dim fA / ... (hand: see note)")
    # nilpotency of the corner radical generator (ba) when present
    t = e2 * (A.element(parent.generator("b")) * A.element(parent.generator("a")) if False else gens[4] * gens[3]) * e2
    print(f"   corner element b*a = {t}, (b*a)^2 = {t * t}")

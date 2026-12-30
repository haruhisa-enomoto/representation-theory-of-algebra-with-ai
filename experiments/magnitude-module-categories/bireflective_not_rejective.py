"""add(P_1) inside mod k(1->2) is bireflective but not rejective.

Iyama, "Rejective subcategories of artin algebras and orders", 1.5(1), remarks
that a coreflective subcategory need not be right rejective, and 1.6.1 explains
why: bireflective corresponds to a ring epimorphism, rejective to a surjective
ring morphism.  This is an explicit witness.
"""
import sys
from pathlib import Path
sys.path.insert(0, "<local-path>")
import qpa
from ar_knitting_qpa import knit_indecomposables

field = qpa.Field.prime(5)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "a")])
A = qpa.PathAlgebra(field, quiver)
res = knit_indecomposables(A)
assert res.exhausted, "no completeness certificate"
mods = {tuple(m.dimension_vector): m for m in res.modules}
S1, S2, P = mods[(1, 0)], mods[(0, 1)], mods[(1, 1)]
nm = {(1, 0): "S1", (0, 1): "S2", (1, 1): "P"}
hom = lambda X, Y: len(X.hom_basis_to(Y))

print("ind(mod A):", [nm[k] for k in sorted(mods)])
print("\nHom dimensions (rows = source):")
for X in (S1, S2, P):
    print("  %-3s" % nm[tuple(X.dimension_vector)],
          "  ".join(f"{nm[tuple(Y.dimension_vector)]}:{hom(X, Y)}" for Y in (S1, S2, P)))

assert hom(P, P) == 1, "End(P) must be k"
assert hom(P, S1) == 1 and hom(S2, P) == 1
assert hom(S1, P) == 0 and hom(P, S2) == 0
assert hom(S2, S1) == 0

# End(P) = k, so for U = add(P) the functors X |-> P^{dim Hom(P,X)} and
# X |-> P^{dim Hom(X,P)} are right and left adjoint to the inclusion.
print("\nU = add(P).  End(P) = k, so R(X) = P^dim Hom(P,X) and L(X) = P^dim Hom(X,P).")
print("  R(S1) = P^%d   counit  P -> S1 spans a 1-dimensional Hom" % hom(P, S1))
print("  L(S2) = P^%d   unit    S2 -> P spans a 1-dimensional Hom" % hom(S2, P))
print("  Hom(S2,S1) = %d, so counit o unit = 0 with both factors nonzero." % hom(S2, S1))
print("  => counit P -> S1 is not monic, unit S2 -> P is not epic.")

# QPA's own minimal approximations exhibit the two failures directly.
eps = P.minimal_right_add_approximation(S1)   # right add(P)-approximation of S1
eta = S2.minimal_left_add_approximation(P)    # left  add(P)-approximation of S2
print("\nQPA minimal right add(P)-approximation of S1: %s -> %s  injective=%s"
      % (tuple(eps.source.dimension_vector), tuple(eps.range.dimension_vector), eps.is_injective))
print("QPA minimal left  add(P)-approximation of S2: %s -> %s  surjective=%s"
      % (tuple(eta.source.dimension_vector), tuple(eta.range.dimension_vector), eta.is_surjective))
assert not eps.is_injective, "the right approximation should fail injectivity"
assert not eta.is_surjective, "the left approximation should fail surjectivity"
# These are the adjunction counit and unit: Hom(P,P) -> Hom(P,S1) and
# Hom(P,P) -> Hom(S2,P) are maps k -> k sending a generator to a nonzero
# element, hence bijective, which is exactly the universal property.

# Cross-check with Iyama 1.6.1(1)(iii): rejective <=> closed under subs and quotients.
print("\nIyama 1.6.1(1)(iii) cross-check:")
print("  S2 is a submodule of P, S2 not in add(P) -> not left rejective")
print("  S1 is a quotient  of P, S1 not in add(P) -> not right rejective")
print("\nadd(P) is bireflective but not rejective.  The two definitions differ.")

# When products, projectives and the least definable category coincide

Date: 2026-12-22T09:16:20+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Take a maximal interval I=[u,s] avoiding functorially finite
classes at a finite-dimensional E-finite algebra A over
any field k. Use the [operator ring epimorphism](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md)
A→F, K its [least nonzero ideal](2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md),
R=eFe for any nonzero idempotent e∈K, and the
[hereditary categories](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
B_s(t) at t∈I. Write ℳ for the [least definable category](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
𝓜_I. All products below are ordinary module products.

## The equivalences

For **any** t∈I the following are equivalent.

1. B_s(t) has a nonzero projective, equivalently a nonzero
   finitely presented object, equivalently it is a module
   category.
2. B_s(t) contains an infinite product of its nonzero objects.
3. B_s(t) is closed under products.
4. F is von Neumann regular.
5. R is von Neumann regular.
6. B_s(t) is definable in Mod A.
7. B_s(t)=ℳ.
8. Some nonzero member of B_s(u) has a nonzero map to F.
9. Some nonzero member of B_s(u) is a submodule of F.

When these hold, K=F. All the B_s(t) are **literally**
the same restriction image F-Mod, their simple types
are unchanged throughout I and F_t=F as algebras over A
for every t. Every small simple at either endpoint has
bounded multiplicity by the [visibility theorem](2026-12-22-091445-the-finite-simple-modules-visible-from-one-infinite-brick.md).

If the conditions fail then every infinite product as in 2
is outside B_s(t), even a power of one infinite almost torsion
brick. And every nonzero source in B_s(t) has at least
|k|^{ℵ₀} independent pure first extensions by **each**
nonzero countably dimensional target there by the
[projectivity dichotomy](2026-12-22-024052-projective-objects-in-the-category-with-pure-heart-subquotients.md).
When W=s∩u^⊥ is nonzero and the least wide support is the
whole of mod A, we are necessarily in this second case.

## Proof

For 2⇒1 use the large tilted heart H_t and the small heart
h_t. Take a countably infinite subproduct with factors Y_i.
It still belongs to B_s(t) by closure under summands.
The [common kernel](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
on U=(A/τ_t A)[1] tested by maps into Y_i[1] is the same
for each i. Its quotient is F_t[1]. This quotient embeds
into the subproduct of shifts. Indeed take the countable
[generating family](2026-12-22-084755-countable-generators-and-products-in-the-wide-category-of-a-torsion-pair.md) X_j. For each j the space
of maps from X_j to U modulo those landing in the common
kernel is finite-dimensional. Every nonzero class is detected
by a map to **any** Y_i[1]. Choose finitely many fresh
coordinates to separate that space, then move to the next j.
The resulting map has exactly the specified kernel. Taking
subobjects gives F_t∈B_s(t), a nonzero projective by its
pointed property and the purity of the sequences. The
internal equivalences in 1 are the projectivity dichotomy.

Now assume 1 and transport to u by [the exact equivalence](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).
There is a nonzero projective P_u(V) for some finite
A-module V by the same dichotomy. Thus V∉s. The module
F contains all negative labels at s by the [finite stage
argument](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md) and hence receives a nonzero map
from V: take its s-free quotient and a shortest nonzero
s-free quotient thereof. Formula (1) for P_u(V) in that
argument gives a nonzero map P_u(V)→F, proving 8. Every
object of B_s(u) is an F-module and all F-subquotients
are its heart subquotients after shifting. Thus 8 implies
9 by taking the image.

If 9 holds, write L⊆F for such a left ideal in B_s(u).
The ideal LF is a sum of images of L, hence belongs to
B_s(u). Therefore so does its submodule K. Since K is
finitely generated as a **right** ideal by the [corner
argument](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md), say by x₁,…,x_m, we have a
monomorphism of left F-modules

    F → K^m,             y ↦ (y x₁,…,y x_m).

Indeed yK=0 would make yF finite-dimensional by cofiniteness
of K, impossible for y≠0. This proves F∈B_s(u), and then
F-Mod=B_s(u) by sums and quotients. All F-sequences are
pure. For example each F/Fx is finitely presented so the
quotient map splits, proving 4.

If 4 holds, the finite-dimensional module F/K is projective
since it is finitely presented. It must vanish since F has
no nonzero finite-dimensional left ideal. Thus F is simple.
Every F-module is regular and has only infinite simple
subquotients. The [regular module description](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md)
again gives B_s(u)=F-Mod.

In fact whenever F is simple, F_s/F belongs to Ind W by
the [variation formula](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
and is an F-module by ring inclusion. This forces it to
be zero. Indeed any nonzero F-module in Ind W would have
a nonzero finite-dimensional F-submodule by the stability
of W-submodules. Hence F_t=F at every point. The same
argument applies to the universal extension with quotient
in Ind W of a member of B_s(u): both ends of the inclusion
have F-actions and the inclusion is F-linear. The intermediate
radicals agree as well. This proves the literal assertion
about B_s(t) and simples when 4 holds.

If F is simple von Neumann regular, its restriction image
is minimal nonzero definable. Indeed restrict any ordinary
coherent test presented by Hom from finite modules. The
induced finitely presented F-modules are projective, and
the map between them splits onto a projective direct
summand by regularity. Thus the restricted test is Hom
from a finitely generated projective, either zero or a
generator since F is simple. All nonzero modules therefore
generate the same definable category. The restriction
image is definable by the operator theorem and contains ℳ
by the least category theorem applied to B_s(u).
This proves 4⇒7⇒6⇒3⇒2.

Finally 4 implies 5 by cutting down generalized inverses.
Conversely if R is von Neumann regular then Reg R=R-Mod.
The [corner equivalence](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md) preserves products
in ordinary modules, giving 3 at u and hence 4 by the
proved implications. For the final case in the statement
apply the full-support assertion of the visibility theorem.

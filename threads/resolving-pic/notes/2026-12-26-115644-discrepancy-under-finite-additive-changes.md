# Counting after finite changes of the additive category

Date: 2026-12-26T11:56:44+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Work over a field k with Hom-finite idempotent-complete k-linear exact
categories whose underlying categories are dualizing k-varieties and
which have a finite projective generator. These are precisely the exact
categories admitting a contravariantly finite resolving realization over
a finite-dimensional k-algebra, by the
[dualizing realization](2026-10-08-201702-dualizing-exact-equivalences.md).
In particular there is also a finite injective cogenerator. Let
δ(E) be the injective count minus the projective count, always counting
distinct indecomposable isomorphism types.

**Theorem.** The following assertions hold.

1. The number δ(E) depends only on the underlying additive category.
2. Delete any finite set of indecomposables from E, keeping the full
   additive subcategory on all the other ones. This subcategory admits
   an exact structure as above with the same discrepancy δ.
3. Suppose E is a functorially finite full additive subcategory of
   finite modules over some finite-dimensional algebra. Adjoin any
   finite set of modules to E, taking additive and summand closure.
   The resulting full subcategory also admits an exact structure as
   above with the same discrepancy.

The operations need not preserve the original exact structure. In
particular, two such additive categories which become equivalent
after deleting finitely many indecomposables from each side have
the same discrepancy.

## The additive invariant

Use [relative AR duality](2026-10-21-021726-ar-boundary-kernel-and-heart-brick.md#relative-ar-duality-and-a-heart-object)
and the resolving realization. The AR translation is a bijection
from the nonprojectives to the noninjectives. At every nonprojective X
its value is the kernel of the minimal right almost split map ending in X.
This map and its categorical kernel are determined by the underlying
additive category. For two exact structures of the indicated kind, the
two bijections therefore agree on the complement of the union of the
projective sets. The size of this finite union minus the size of the
complement of its common translation image is the projective count
minus the injective count for both structures. This proves part 1.

We can make any finite set of indecomposables projective-injective
without changing the additive category. Indeed in a resolving realization
take H to contain all projectives, the desired objects and the inverse
AR translates of the desired noninjectives. Use the conflations preserved
by Hom(H,−). As in the
[relative approximation construction](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md#relative-injective-tests),
this gives an exact category with finite projective generator H.
The injectives include the old injectives and the translates of
the nonprojective summands of H. For the latter inclusion one can
also use the pullback description of proper conflations and AR duality.
Indeed Hom(H,−) properness for X→Y→Z is injectivity of
Ext¹(H,X)→Ext¹(H,Y), equivalently surjectivity on maps to τH
modulo the old injectives. Maps through the old injectives already
extend across X→Y. The resolving realization applies anew, and part 1
gives the same discrepancy.

## Removing common objects

Write E for the resulting category and U for the sum of the
projective-injectives to be removed. Let F be the full additive
subcategory of objects without summands of U. It is functorially finite.
To see this, take a right almost split map ending in each indecomposable
summand of U. Group their domains by summands in F and in add U.
Any map from F to a summand of U factors through its right almost
split map. Iterate the factorization on the components still coming from
add U. A string of sufficiently many radical maps in add U vanishes
by nilpotence of the radical of End(U), so this gives right approximations
by F. The dual argument gives left approximations. Consequently F is
again dualizing by inheritance under functorially finite inclusion.

Use on F the conflations of E all of whose terms belong to F.
Every admissible subobject and every admissible quotient of an F-object
belongs to F, since an inflation from a summand of U or a deflation
onto such a summand splits. These two closure properties suffice
for the exact axioms. For compositions use the kernel or cokernel
of the composite. A pushout of an inflation along an F-map is a
cokernel of an inflation into the direct sum of two F-objects,
hence belongs to F. Pullbacks of deflations work dually.

For each indecomposable summand Q of U take minimal approximations

    Q → L_Q,        R_Q → Q,           L_Q,R_Q in F.

The projectives of F are generated additively by the old projectives
remaining in F and the L_Q. Indeed, for a deflation Y→L_Q in F,
lift Q→L_Q over Y by projectivity of Q. The lift factors through
Q→L_Q, giving an endomorphism of L_Q fixing that approximation.
This endomorphism is invertible by minimality, so the deflation splits.
To get a deflation onto X in F, start with one from the old projectives
and factor each deleted summand through its L_Q. The resulting map to X
is still a deflation. In a resolving realization it is epic, and its
kernel belongs to the resolving category. Its kernel belongs to F by
the admissible subobject property. Dually the old remaining injectives
and the R_Q generate the injectives. This also proves that F has the
required realization.

The new projective and new injective types occur in pairs. If X is
a projective of F which was nonprojective in E, consider its AR
conflation in E,

    τX → Y → X.

The first term is noninjective in E, hence belongs to F. The middle
term has to contain a deleted summand Q, since otherwise this would be
a nonsplit F-conflation. The component τX→Q is irreducible. It factors
through R_Q→Q, which is not a retraction, so τX is a summand of R_Q.
Thus it is a new injective. Dually the inverse translate of each new
injective is a new projective. Equal numbers of old projectives and
old injectives were removed, proving part 2.

## Adjoining arbitrary objects

Assume E is as in part 3 and let U now denote the sum of the added
indecomposables, chosen disjoint from E. Take a left E-approximation
U→L and a right E-approximation R→U. We modify the exact structure
on E so that every conflation remains exact on applying either
ambient Hom(U,−) or Hom(−,U).

Both restricted Hom functors on E are finitely presented, by
functorial finiteness in the module category. Explicitly for
Hom(U,−)|E start with the representable at L surjecting onto it.
Maps out of L killing U→L factor through the ambient cokernel,
so a left E-approximation of that cokernel supplies a relation object
L'. Dually for Hom(−,U)|E obtain a relation object R' by a right
approximation of the ambient kernel. Since E is dualizing, the
pointwise duals of the two restricted Hom functors are finitely
presented as well. Make every representing object in these four finite
presentations projective-injective in E by the earlier construction.
For each of the four functors its value on a conflation is now right
exact by its presentation, since the representables are exact there.
The same right exactness for its dual gives left exactness. This proves
the required two exactness statements even when the original inclusion
of E into the module category was only additive.

Set G=add(E∪{U}) and let P be a projective generator of the modified E.
Consider the functor

    F=Hom(P⊕U,−): G → mod End(P⊕U)ᵒᵖ.

It is fully faithful. For a deflation P₀→X in E, choose a deflation
from P₁ onto its kernel, with P₀,P₁ in add P. This yields a projective
presentation after applying F, by exactness of Hom(U,−). Moreover
the original presentation is a categorical cokernel in G by the
exactness of Hom(−,U). Computing maps by these presentations and
using Yoneda on add(P⊕U) gives full faithfulness, with the U summands
handled by their identity presentations.

The image is resolving. The first projective syzygy of each F X,
for X in E, may be taken to be the image of its E-syzygy. Computing
Ext¹ from this presentation and using full faithfulness identifies
Ext¹(F X,F Y) for X,Y in E with Ext¹_E(X,Y), via the map on
extensions. The same computation with target F U gives zero since
Hom(−,U) is exact on E. Thus extensions in the image are sums of
E-conflations and split sequences up to isomorphism. It contains
the projectives and is summand-closed, so closure under syzygies and
extensions gives closure under epimorphism kernels by pulling back
along projective covers. Finally G is functorially finite in the
ambient module category, hence dualizing. This gives the required
resolving realization. Its exact structure adds only the same finite
list U to both boundaries of the modified E, proving part 3.

## Canonical implications

The discrepancy is unchanged under finite additive modifications.
A finite change of the object list alone cannot obstruct counting or
repair a count difference. No assertion is made for removing an
infinite family or quotienting morphism spaces.

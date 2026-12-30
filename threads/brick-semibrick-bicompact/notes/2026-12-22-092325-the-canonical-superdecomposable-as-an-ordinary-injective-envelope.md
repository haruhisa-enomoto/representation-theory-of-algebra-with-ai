# The canonical superdecomposable as an ordinary injective envelope

Date: 2026-12-22T09:23:25+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [operator algebra F](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md) of a maximal
interval I avoiding functorially finite classes for an E-finite
finite-dimensional algebra A over any field k. Let K=FeF be
its least nonzero ideal with 0≠e=e², R=eFe and J the
[intermediate extension](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md). Write ℳ=𝓜_I
for the [least definable category](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
of the finite submodule and quotient lists. For Λ=F or R
write E_l(Λ), E_r(Λ) for the injective envelopes of the
left and right regular modules and Q_l(Λ), Q_r(Λ) for the
maximal left and right rings of quotients. Put H=K or R
respectively. Use unscripted Def over the indicated ring.

## Results

1. In F-Mod the definable subcategories which contain
   a module Y with KY≠0 have **least member ℳ**, using
   restriction to identify the categories. All other
   definable subcategories lie in (F/K)-Mod. More precisely
   for Λ=F or R the corresponding least member is

       ℳ_Λ = Def E_l(Λ) = Def({}_Λ Q_l(Λ)) = Def({}_Λ Q_r(Λ)).

   We have ℳ_F=ℳ and J(ℳ_R)=ℳ. These identifications also
   apply on the right by elementary duality.
2. In ordinary A-modules the [common superdecomposable](2026-12-22-081210-one-envelope-for-all-coherent-tests-of-the-least-definable-category.md)
   of ℳ, obtained from the injective envelopes of **all**
   nonzero finitely presented objects of Ind(pp(ℳ)ᵒᵖ), is

       E_l(F) ≅ J(E_l(R)).

   Thus it is an **ordinary injective envelope over F**.
   In particular it is isomorphic to every nonzero summand
   of itself, and its endomorphism ring is already simple
   von Neumann regular, with zero radical. The opposite of
   this endomorphism ring is Q_l(F)≅Q_l(R).
3. If Φ is a coherent test on F-Mod given by finitely
   presented modules and a:V→W,

       Hom(W,−) → Hom(V,−) → Φ → 0,

   the following are equivalent:

   * Φ is nonzero on ℳ.
   * Φ is nonzero at every Y with KY≠0.
   * ker a contains an element not singular in V.
   * Some finite sum of Φ has the functor Y↦eY as a
     natural direct summand.
   * The right F-module Φ(F) is not singular.

   This applies to ordinary A-tests by inducing the two
   modules. For R the analogous statement holds with the
   underlying group functor and all nonzero modules.

## Singular elements and splittings

For both Λ use [the finite presentation theorem](2026-12-22-092157-the-two-kernels-of-a-finite-presentation-over-an-operator-algebra.md)
and the [proof for a simple target](2026-12-22-075658-a-least-nonzero-definable-category-for-the-simple-operator-algebra.md).
Here are details for the change to a possibly proper K.
Put E=E_l(Λ) and p=e for F, p=1 for R. Since Λ is
nonsingular, E is nonsingular by essentiality. On the finite
presentation V, precisely the singular elements are killed
by all maps to E: those that survive some map to Λ already
survive a map to E, and singular elements can never survive.
By injectivity Φ(E)≠0 iff some map V→Λ is nonzero on ker a.

Given v∈ker a and g:V→Λ with g(v)≠0, evaluation at v
gives Φ→U for the underlying space functor U, and g induces
U→Φ by composing with maps Λ→Y. Their composite acts
by g(v) on Y. Express p=Σ b_i g(v)c_i by minimality of
H. Pre- and post-compose with these coefficients, restrict
the source to pY and project onto pY. This splits pU off
a finite sum of Φ. Now pY≠0 exactly when HY≠0, and HE≠0.
This proves the first four tests using Def E for ℳ_Λ.
It also proves the least member assertion: any test
vanishing at a module with HY≠0 vanishes at E.

For the last test the presentation gives a natural embedding
Φ→D₀⊗_Λ− with D₀ finitely presented on the right. Indeed
prescribing extendibility of a map V→Y across a is a finite
linear system for the images of generators of W. Its right
hand side modulo the matrix image gives exactly this embedding,
with D₀ the right-module cokernel for that matrix. A nonsingular
element of Φ(Λ) survives a map D₀→Λ by the opposite finite
presentation theorem, since singularity of an element does not
depend on the ambient module. Thus we have U→Φ→U with
nonzero composite at 1 and the same splitting works. Conversely
the splitting gives pΛ as a summand of a sum of copies of
Φ(Λ), so Φ(Λ) cannot be singular. This proves 3.

For the rings of quotients, E=Q_l(Λ) on the left via evaluation
of endomorphisms on 1, with opposite multiplication. Indeed
extensions of maps out of Λ exist and are unique since E/Λ
is singular and E nonsingular. An endomorphism of E has a
split kernel, by taking the injective envelope of that kernel
and again using nonsingularity. Its image then also splits.
This proves regularity. The same applies on the right.
At either of the two regular rings Q the test on the left
and its elementary dual on the right vanish simultaneously.
Inducing a to Q gives a map of finite projectives with split
kernel and image, and the two evaluations are the dual of
the kernel and the kernel. Apply the least member assertion
on the right to Q_l and on the left to Q_r. This proves
both equalities of definable categories, as well as the
elementary dual assertion.

## Identifications with ℳ

Every F-test can also be expressed by an A-test on the
restriction image. For finitely many coefficients use one
finite stage C and substitute the finite equations specifying
the A-map C→Y with prescribed value on 1. The solution on
F-modules is unique. Conversely A-tests restrict to F-tests
by induction. The restriction image is definable by the
operator theorem. Since it contains the infinite simples at
the lower endpoint it contains ℳ. This is minimal nonzero
definable, and contains modules not annihilated by K, since
every nonzero member is in D(I) and a module over F/K
has finite simple submodules. Thus ℳ_F=ℳ.

The equivalence J and its inverse on the image transfer
definable subcategories onto each other. Indeed their
images are definable and coherent tests pull back to coherent
tests by the finite matrix formula for J and by evaluation
at e in the other direction. For the matrix formula,
elements of J(X) are represented by a finite tuple modulo
a matrix kernel, and each required F-operation lifts on
representatives by writing the products with generators
of Fe in those generators. This gives finite linear systems
for every test. Here ℳ lies in the image since it is a
subcategory of D(I). By minimality on both sides we have
J(ℳ_R)=ℳ.

## The particular envelope

In the abelian category ℙ=pp(ℳ) of coherent tests modulo
the vanishing tests write U for the ordinary underlying
space test. View E=E_l(F) as an injective of Ind(ℙᵒᵖ)
via the [pure-injective identification](2026-12-22-081210-one-envelope-for-all-coherent-tests-of-the-least-definable-category.md#pure-injectives).
The element 1∈U(E) gives a map from Uᵒᵖ into this injective.
It is monic. Indeed for every object Φ of ℙ the map on
Hom from Φᵒᵖ is

    Hom_ℙ(U,Φ) → Φ(E),           a ↦ a_E(1).

If a_E(1)=0 then a_E=0: every element of E is the image
of 1 under some endomorphism of E. Thus the image test
vanishes on E, hence on ℳ, giving a=0. These finitely
presented objects generate the Ind-category. An endomorphism
of E fixing the displayed inclusion must fix 1, hence the
regular module F, so is the identity. In particular this
is an injective envelope. The [common envelope theorem](2026-12-22-081210-one-envelope-for-all-coherent-tests-of-the-least-definable-category.md)
now gives 2 for E_l(F), with zero endomorphism radical by
the regularity proved above. Full faithfulness makes these
statements valid also on restriction.

Finally apply the same argument over R to E_l(R), using
the underlying R-space test. Under the equivalence of
coherent tests for the definably equivalent categories,
this test is the nonzero test eU on ℳ. Indeed substitution
in the two directions just described also transports the
arrows, which are the definable maps between the corresponding
quotients of systems of equations. Alternatively the same
monicity argument works directly on ℳ using J(E_l(R))
and the element 1 in eJ(E_l(R))=E_l(R), since e(−) induces
the isomorphism on endomorphism rings. This is again an
injective of Ind(ℙᵒᵖ). To see pure-injectivity without
the equivalence of test categories, substitute the finite
matrix representation into any finitely solvable system
with constants, choosing representatives of the constants
and using matrix equations for equality. A solution over
E_l(R) gives one in J(E_l(R)). The common envelope theorem
therefore gives E_l(F)≅J(E_l(R)) and the assertion on the
two maximal left rings of quotients.

# Simultaneous realization and ordinary modules over every field

Date: 2026-12-22T07:13:21+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over a field k.
Let R be the [rank completion of the dyadic matrices](2026-12-21-235652-one-differential-for-all-real-weights.md#linear-algebra-in-the-completion)
over k. Use the conventions of that note, including the Euler
identification of real projective multiplicities with weights
on composition classes.

## Arbitrary fields

The simultaneous interval compression theorem of
[Claim 149](2026-12-21-235652-one-differential-for-all-real-weights.md)
holds over every k. So does the exact realization of every size
on the corresponding heart quotient in
[Claim 150, Evaluation](2026-12-21-235945-exact-realizations-and-splitting-of-finite-complexes-in-rank.md#evaluation).
Only the realization assertion is used or extended here.

Suppose k is finite. Use a grid of mesh 2^{−j} inside a dyadic
matrix of size 2^j b, where b itself is a power of two and
each elementary grid interval occupies b coordinates. At
each step require every grid interval compression at all
vertices to be presilting. In refining, tensor with 1₂, so
each new cell initially still occupies b coordinates. As in
[the grid proof](2026-12-21-235652-one-differential-for-all-real-weights.md#refining-a-finite-grid),
the open conditions on perturbations of rank at most 4b per
coefficient have a common solution over the algebraic closure.
Indeed rounding inward loses at most 2b rows and 2b columns,
and the orbit argument applies to the amplified old inner
block. Every rectangle separately admits a presilting map
over k by E-finiteness. This also gives the starting open
conditions for the one-cell grid with b initially one.

Choose the parameters in a finite extension of k of degree
2^m for a sufficiently large m. Indeed the common nonempty
open set in affine parameters is defined over k and contains
a principal open set given by a nonzero polynomial over k.
Use extension fields larger than its degree in every variable.
Restrict scalars by adding m tensor positions **after** the
current positions, representing a scalar by its multiplication
matrix. The old entries get amplified by the identity. The
grid now has multiplicity b 2^m, and the normalized perturbation
cost is still at most 4/2^{j+1} per coefficient.

Every selected compression remains presilting on restriction.
Over the algebraic closure it becomes the sum of the Galois
conjugate compressions. Each belongs to the unique open orbit
on the specified terms there, so the sum is presilting.
Surjectivity of the defining linear map descends to k.
The same restriction gives the initial grid. The costs are
summable, so one takes the limit and tests on finite modules
exactly as in Claim 149. This proves the simultaneous assertion.
The homological functor, amplitude, kernel and Serre quotient
argument in the Evaluation section of Claim 150 uses no
splitting hypothesis on k. Alternatively at a coatom one
can restrict evaluation directly to the small tilted heart,
as described next.

## A module at a maximal interval

Let I=[u,s] be a maximal interval avoiding functorially finite
points and W=s∩u^⊥. Take a nonzero size λ on h_s/W and
let θ be its real separator in ordinary coordinates by the
[ordinary test calculation](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md). Choose a canonical
presentation at θ. The degree-zero evaluation of Claim 150
on h_s is exact with dimension λ after quotient by W.
Indeed on F[1] for F∈s^⊥ and on T for T∈s all its cohomology
except degree zero vanishes by the two canonical formulas
and their signs. Thus the canonical two-term sequences in
the heart give the assertion on all objects. Dualize finite
projectives over R to get an exact contravariant functor to
proj R. Restrict it along the embedding

    ℬ = pp(ℰ(I))ᵒᵖ ↪ h_s/W,

where ℰ(I) is the definable class of modules Y with

    Hom_A(s,Y)=0=Ext¹_A(u^⊥,Y)                                (1)

on finite tests. This embedding preserves all sizes in both
directions by the ordered K₀ computation. Recall that ℬ
itself is such a heart quotient for a quotient algebra.

The resulting functor on ℬ is evaluation on a module Y_λ
with a commuting right action of R, finite projective over
R. Indeed use the equivalence for [relative injectives](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md)
and the action on the value at H_A=Hom_A(A,−). Equivalently
lift the functor to the coherent functors on mod A. Its
restriction to representables is left exact contravariantly
in the presenting module, so free presentations identify
this restriction with Hom_A(−,Y_λ) as right R-modules.
Cokernels of presentations then recover all tests. Thus

    dim_R Hom_A(X,Y_λ) = −θ[X/sX]       for every X∈mod A.

It is also useful to allow any realization of this size,
meaning any exact functor ℬᵒᵖ→proj R giving it. In module
terms this means exactly a module satisfying (1), finite
projective over R with this dimension formula. For the
converse all coherent test values are finite projectives
by regularity of R and their sizes are determined by the
representables using projective resolutions. The maps of
realizations are exactly the bimodule maps, by the same
presentation argument.

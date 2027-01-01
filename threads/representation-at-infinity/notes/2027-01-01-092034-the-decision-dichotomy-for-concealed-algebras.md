# The decision dichotomy for concealed algebras

Date: 2027-01-01T09:20:34+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let H=kQ for a connected finite acyclic quiver and
T a tilting module consisting of preprojectives or
consisting of preinjectives. Write A=End_H(T). All fields
are allowed. Here a tilting module has no positive self-Ext
and generates the bounded derived category as a thick
subcategory. Use preprojective and preinjective in the
usual reflection sense, with sinks and sources respectively.

In Dynkin and Euclidean types every finite list of
A-modules belongs to add G for a generator-cogenerator G
with gl.dim End G≤3, and findim End_A(U) has the linear
bound of
[the derived Euclidean theorem](2027-01-01-091953-endomorphism-finitistic-bounds-and-completions-over-derived-euclidean-and-tubular-algebras.md)
on all modules U. In every other type we have all of the
following.

* The three tests of
  [the acyclic dichotomy](2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md)
  are Σ⁰₁-complete, including the same fixed exceptional
  target version, the version on varying Hom-orthogonal
  bricks for a fixed generator-cogenerator, and the
  bounds on growth. The two questions of
  [the right approximation theorem](2027-01-01-091402-right-approximations-of-one-fixed-module-by-modules-of-finite-relative-projective-dimension.md)
  are undecidable.
* A single fixed generator-cogenerator can have infinite
  relative finitistic dimension. Every finite algebra B
  has its module category fully faithfully and exactly
  realized with proper relative syzygies, and its
  singularity category realized over a generator-cogenerator
  endomorphism algebra.
* Single prescribed indecomposables force arbitrarily
  high global dimension of every endomorphism algebra
  containing them among the labels.

Use any fixed field for the structural conclusions. For
the algorithms one may realize the preprojectives or
preinjectives over the prime field by reflection and use
prime-field inputs with any fixed extension, as in the
acyclic result. The term concealed is often defined using
only preprojective T. Compare the introductory definition
in Happel–Unger, *Factors of wild, concealed algebras*,
Math. Z. 201 (1989), p. 477, using left modules over an
algebraically closed field.

## The equivalence

Take T basic, without changing the conclusion by Morita
equivalence. Its endomorphism algebra has finite global
dimension by directedness in the killing order (also in
Dynkin type). Hence the functor on perfect complexes

    −⊗ᴸ_A T : Dᵇ(mod A) → Dᵇ(mod H)

is an equivalence. Indeed it is fully faithful on shifts
of A by the tilting property and thus on their thick
closure by exactness, with image containing T. Its
inverse is RHom_H(T,−). This proves the Dynkin and
Euclidean claims. Henceforth Q is wild.

We need a few elementary reflection facts in the wild case.
Fix a source order and the reverse sink order as in §§1,4
of the acyclic dichotomy. Call modules whose indecomposable
summands survive in both directions regular. Negative values
of the Euler quadratic form on indecomposables ensure
survival. In **every** orientation of Q there is a sincere
such indecomposable. Indeed use the negative-q construction
of §4 on its connected subquiver, taking B=k. To extend it
to the remaining vertices, choose a spanning tree attaching
them successively to the support, copying a nonzero
neighboring space on each new vertex and taking the
identity for one edge to that neighbor. Put any extra
arrows zero. One may start on the connected support
of the original indecomposable if necessary. This
preserves the endomorphism ring and does not increase q.

Hence no source simple can be killed by repeated sink
steps, since it receives a nonzero map from a regular
object, whereas the sink killing order forbids such a
map. Dually the sink simple survives all source steps.
The same is true after any initial segment of reflections,
with the cyclically changed order. Thus the objects killed
in the two directions are disjoint. For example, to test
a source-killed object, undo the steps preceding its
killing from the resulting source simple. It survives
those inverse steps and every subsequent sink step. As
in the acyclic proof we have the permitted order

    preprojective,     regular,     preinjective,

and within the preinjectives no maps from earlier to later
source killing steps. The projectives are killed in the
first sink round and the injectives in the first source
round, directly by the path bases. For a projective on
a different vertex the incoming map at a sink is a bijection
by the last arrow of each path, giving the reflected
projective.

Write S for the derived Serre functor, given by derived
tensor with DH by projective duality. On a nonprojective
indecomposable L, we have

    S(L) = L′[1],      dim L′ = C⁻¹ dim L,

where C is the source round. Indeed Hom(L,H)=0 and
Euler duality gives the stated vector. With Euler matrix
D in source order, C=−D⁻ᵗD by the reflection formula,
and the Euler identity gives dim L′=−D⁻¹Dᵗ dim L.
In particular if L is preinjective then L′ too is
preinjective. The vector is that after a sink round,
which shifts the source killing step by a round, and
the vectors alone determine killing. For a projective
the Serre image is an ordinary injective.

## A fixed preinjective as the test

Use the fully faithful exact functor F:mod B→mod H of §4
of the acyclic dichotomy and put M=F(B). Every nonzero
indecomposable image is regular by negative q. The vectors
of the FZ are dimₖ Z times a common vector, before and
after any fixed number of source steps. This vector
can depend on B by a positive scalar only. Indeed the
matrix pair there uses a fixed number of copies of Z
once B is fixed, all further dimension operations are
linear, and no summand is killed.

At infinitely many steps the coordinate of the current
source in this vector is nonzero. Otherwise in any full
round after those steps each coordinate would be zero
just before changing, so the starting vector of the
round would be zero. Choose such a step arbitrarily
late. Take the source simple at it and undo the preceding
reflections. This gives a fixed preinjective X killed
at that step, by the survival just proved. It is
exceptional. Moreover

    Hom_H(M,X) ≅ (DB)^t             for some t>0                    (1)

as right B-modules. Indeed, after the preceding reflections
Hom to the source simple is the dual of the current
source space. Evaluation of the reflected F at this source
is an exact functor on mod B, since all reflection steps
are exact on these images. Thus it tensors with a projective
left B-module W. Its dimension on every Z is t dimₖ Z for
a positive integer t. Testing on simples gives W≅Bᵗ by
the multiplicities of indecomposable projectives, proving
(1).

## The three blocks

Use d=0 for preprojective T and d=1 for preinjective T.
Take the step defining X later than all ordinary
injectives and all preinjectives occurring as Tᵢ or
as Serre translates S(Tᵢ) with the shift removed.

In the derived equivalence all FZ[d] and X[d] become
ordinary A-modules. For d=0 we need Ext¹(T,−)=0 on
regulars and preinjectives. This follows by the sink
steps to each summand of T, since first Ext is preserved
on surviving objects by the Euler form and Hom equivalence,
and the last sink simple is projective. For d=1 we need
Hom(T,−)=0, which follows from the source order. Call the
ordinary A-modules obtained F₁Z and X₁. Then F₁ remains
fully faithful and exact, by triangles of short exact
sequences with all three objects in the heart. X₁ remains
exceptional and (1) holds for M₁=F₁(B), X₁.

The projectives and injectives of A correspond to Tᵢ
and S(Tᵢ), respectively, by Serre duality. We have

    Hom_A(DA,A)=0,     Hom_A(DA,F₁Z)=Hom_A(DA,X₁)=0,
    Hom_A(F₁Z,A)=0.

For d=0 these follow from the absence of maps from a
shift by one to an ordinary H-module, the preinjective
ordering, and the absence of maps from regulars to
preprojectives. For d=1 all S(Tᵢ)=Tᵢ′[1] have Tᵢ′
preinjective, so the same vanishing follows by the
choice of X and by shifts.

Consequently for G=DA⊕M₁⊕A the algebra End_A G is upper
triangular with middle block B and both outer blocks
of finite global dimension gl.dim A. All calculations
of §5 of the acyclic dichotomy now apply, with g+4 in
its (4) replaced by g+2 gl.dim A+2. Indeed the test Hom
module vanishes at DA and restricts to (DB)^t, and
Hom_A(G,F₁Z) is the induction of Z from the middle
block by evaluation, full faithfulness and the displayed
vanishings. Thus relative resolutions, the singularity
category and the reductions there follow unchanged.
The basic summand count in the first two tests is
2n(A)+36. The dimension growth in F₁ is bounded by a
fixed multiple for fixed B, using Hom or first Ext
from the fixed T.

For the right approximation reduction, we justify the
one change needed when the host is not hereditary. If
Y→X₁ is a right approximation by modules of finite
relative pd, maps from Y need not vanish on the injective
labels before discarding summands. But any indecomposable
A-module Y has image L[s] with L indecomposable over H.
If d=0, maps from S(Tᵢ) into L[s] and from L[s] to X
can both exist only for s=0 and S(Tᵢ) an ordinary
injective. A nonzero map from that injective forces L
injective by hereditariness, and then no map to X exists.
If d=1 then both maps require s=1 and L preinjective
killed no later than Tᵢ′, since it receives a map from
Tᵢ′. Again there can be no map to X. Thus after discarding
summands with zero maps to X₁, the approximation source
vanishes under Hom_A(DA,−). Its Hom from M₁ has finite
B-pd by triangular restriction. The ordinary tensor–Hom
adjunction for F₁ therefore transfers the approximation
exactly as in the right approximation theorem, proving
the remaining reductions.

Finally End_A(M₁)=B for arbitrary B. Taking the local B of
[the prescribed-summand lower bound](../../corner-global-dimension/notes/2027-01-01-090115-one-prescribed-indecomposable-can-force-arbitrarily-high-global-dimension.md)
gives the last assertion there verbatim.

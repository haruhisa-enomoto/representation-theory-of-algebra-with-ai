# Undecidable existence of exceptional objects and recognition of whole presilting classes

Date: 2027-01-01T10:32:52+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## 1. Statements

Use ordinary finite-dimensional algebras A over k
and left modules. Write per A=Kᵇ(proj A) and
Dᵇ A=Dᵇ(A-mod). An exceptional object has
endomorphism ring k and no self-maps in any other
degree. A presilting object in per A has no positive
degree self-maps, and a pretilting object has none
in any nonzero degree.

**Theorem 1.** Over every field, both of the
following questions are undecidable.

* Does per A contain any exceptional object?
* Does Dᵇ A contain any exceptional object?

There are no support, orthogonality, class or
other conditions on the object. On one computable
family the two predicates agree and are Σ⁰₁-complete.
In the positive cases there are exactly

* one exceptional object up to shift in per A,
* two up to shift in Dᵇ A, the perfect one and
  one of finite injective dimension.

The two objects in the second assertion are
distinct. There is no computable bound on the
cohomological width of the least witness. In
a different version one can require a witness
in a **fixed** interval of projective degrees,
with no computable bound on its total size.

**Theorem 2.** Over every field it is undecidable
whether a given element of K₀(per A) occurs as
the class of an indecomposable presilting object.
We give two restrictions on this statement,
each still Σ⁰₁-complete on a computable family.

1. The class is the class of a specified simple
   module of finite projective dimension. One can
   ask for a presilting, pretilting or exceptional
   object of the given class, with or without the
   indecomposability condition.
2. The class is **zero**. Thus the question about
   A alone is whether an indecomposable presilting
   object of class zero exists. The same holds
   asking for any **nonzero** presilting object
   of class zero.

For both restrictions one may use either the
full projective class, i.e. the alternating sum
of multiplicities in a projective complex, or the
full class in K₀(Dᵇ A), i.e. the alternating sum
of dimension vectors. In each case one can
require a witness in a fixed interval of projective
degrees. This is a different problem from
[projected classes over a fixed hereditary algebra](2027-01-01-101209-hereditary-exceptional-classes-and-orthogonal-projections.md).
Here the entire class is specified and the algebra
can vary.

In all these results the input algebras are split
basic connected, with a fixed number of simples
and uniformly bounded Loewy length. The tables
over each prime field work over every extension
of it. Throughout, the fixed input families can
be chosen separately for the prime fields.

The main tool is an ordinary square-zero extension.
It excludes every perfect exceptional object with
nonzero cohomology at the wrong vertices. With
two copies of the ideal it also excludes every
presilting object whose numerical class vanishes
there, unless its cohomology actually vanishes
there. A separate argument with projective
resolutions controls nonperfect exceptional objects.

## 2. A square-zero extension and a class test

Use H for derived Hom complexes, D for k-duality,
and derived tensor products unless otherwise
specified. Let B have finite global dimension
and R be a finite right B-module. Put L=DR, and
for an integer q≥1 form the ordinary algebra

    A = B ⋉ J,           J = L ⊗_k k^q ⊗_k R,          J²=0.

Write j for inflation along A→B. For U∈per A set

    X = B⊗_A U,               W = R⊗_B X.

Thus W is a bounded finite complex of vector spaces.
We establish the following facts.

* If U is exceptional, then W=0.
* If q≥2 and U is presilting with Euler characteristic
  χ(W)=0, then W=0.
* Reduction induces an equivalence from the region
  W=0 in per A to ker(R⊗_B −) in per B, with inverse
  both induction A⊗_B − and inflation j.

These are unshifted applications of the argument of
[the square-zero dg extension](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md#3-restricting-presilting-by-a-square-zero-extension).
We give the details as the numerical conclusion
is different.

From the ideal sequence obtain a triangle

    j(L⊗_k k^q ⊗_k W) → U → jX → .                                    (1)

Apply Hom out of U and use the reduction adjunction
and H_B(X,L)≃DW. The triangle becomes

    H_k(W,W)^q → H_A(U,U) → H_B(X,X) → H_k(W,W)^q[1].                (2)

The connecting map in any degree has the following
kernel property

    a class b on X with R⊗_B b=0 maps to zero.                         (3)

Indeed represent U by a bounded projective complex.
Its terms can be lifted from those of X by induction
since the section lifts primitive idempotents and
the quotient preserves projective multiplicities.
On the graded modules the differential is then
the lift of that of X plus a radical part α with
coefficients in J. It is a closed degree-one map
X→J⊗_B X since J²=0. Lift a degree-m cycle for b
using the section B→A. The differential of its
lift is represented by

    αb − (−1)^m (J⊗_B b) α.

The Hom complexes used in (2) come from a degreewise
split sequence of vector spaces, so this computes
the connecting map up to sign. Under the tensor
identification of the first term in (2) both
actions on its cohomology factor through the
corresponding map on W. This proves (3). The
identities also lift, so the connecting map
kills the identity on X.

If W≠0 has width r, its graded endomorphism
space is nonzero in degree −r and zero in degrees
below −r. By (3) the nonzero space from the first
term of (2) in degree −r injects into H^{−r}H_A(U,U).
For r>0 this rules out exceptionality. For r=0
the identity on U maps to the nonzero identity
on X, so the same injection gives at least two
linearly independent endomorphisms. This proves
the first assertion.

Suppose W≠0 and U is presilting. Put

    d_i = dim H^i H_k(W,W).

In (2) the connecting map onto the first term
in degree i must be surjective for all i>0.
By (3) its rank is at most d_{i−1}, and at
most d₀−1 for i=1 because the identity survives
on W and maps to zero. Thus

    q d_i ≤ d_{i−1}                 for i>0,
    q d₁ ≤ d₀−1.

For q≥2 this implies

    χ(W)² = d₀ − 2d₁ + 2d₂ − 2d₃ + … ≥ 1,                            (4)

using d_{−i}=d_i and the decreasing tail. In
particular the Euler characteristic cannot be
zero. Finally if W=0, triangle (1) identifies
U with jX. Likewise A⊗_B X→jX is invertible by
the ideal sequence. Reduction of induction is
the identity and induction is fully faithful
on the kernel by adjunction. This proves all
three assertions.

### A choice of R

For the rest of the proof take R=eB for a nonzero
idempotent e, so L=D(eB). The test is W=eX.
Applying e in (1) gives

    χ(eU) = (1+q dim eL) χ(W).                                         (5)

We call the vertices outside e the marked vertices,
taking e to be the sum of the other primitive
idempotents of a split basic B. Thus for q≥2
every presilting object of per A whose class
in K₀(Dᵇ A) is supported on the marked set lies
in the image of j on

    C = {X∈per B : eX=0 in the derived category}.

This applies in particular to a zero class in
either Grothendieck group. The equivalence of §2
also identifies **all** perfect exceptional objects
of A with the exceptional objects of C, without
a class hypothesis.

## 3. Nonperfect exceptional objects

Here keep R=eB. The following argument deals
also with arbitrary bounded finite complexes.
Call an object of Dᵇ A coperfect if its k-dual
is perfect over the opposite algebra.

**Dichotomy.** If Z,Z′∈Dᵇ A and

    Hom_A(Z,Z′[i])=0             for all i≫0,

then Z is perfect or Z′ is coperfect.

### A local algebra

Inside eAe use the unital local subalgebra with
unit e given by

    H₀ = k e ⊕ (eL ⊗_k k^q ⊗_k k e).

Its radical has square zero. The left H₀-module
eA is free. Indeed as a right B-module

    eA = eB ⊕ (eL ⊗_k k^q ⊗_k eB),

and multiplying the first summand by the radical
of H₀ gives exactly the other summand freely.
If k denotes the simple right H₀-module, then
k⊗_{H₀} eA is R as a right A-module, inflated
from B. Hence

    R⊗_A Z ≃ k⊗_{H₀} eZ.

If eZ is perfect over H₀, the left side is
bounded, so B⊗_A Z is bounded by (1), valid
on bounded-above resolutions as well. Then

    (A/rad A)⊗_A Z ≃ (B/rad B)⊗_B (B⊗_A Z)

is bounded because B has finite global dimension.
Consequently Z is perfect. Indeed in a bounded-above
minimal projective resolution, reduction modulo
the radical gives zero differentials, so a
bounded reduction forces only finitely many
nonzero projectives. This also proves the
implication we need for the opposite algebra. For
Z′ a bounded finite complex, boundedness of
DZ′⊗_A L implies that Z′ is coperfect.
Use (1) on the right, with L now the right test
over B^{op}.

### A syzygy with a specified summand

Suppose Z is nonperfect. On a bounded-above
finite projective resolution P take

    M = coker(P^{−m−1} → P^{−m})

with −m strictly below the cohomology of Z.
Thus M embeds into P^{−m+1}, and Z is an
extension of M[m] by a bounded projective
complex, using the truncation of P in degrees
>−m. All eP^i are free over H₀ since they are
projective over this local algebra. By the
previous paragraph eM must be nonprojective
over H₀. It is a submodule of a free module.
It therefore has k as a direct summand.
Indeed choose elements lifting a basis of its
image in the top of that free module, and
extend to a free basis by Nakayama's lemma.
The chosen elements span a free summand
contained in eM, and the remainder is contained
in the radical of the complementary free
module, hence semisimple.

For an ordinary A-module M use the exact sequence
of A-modules

    0 → K(M) → A⊗_B M → M → 0,                                        (6)

where the tensor uses restriction along B→A.
As a right B-module A is projective, so the
middle term has finite projective dimension.
Identify the kernel with L⊗_k k^q ⊗_k eM as a
B-module by sending v in J⊗_B M to (−μ(v),v)
using the action
μ on M. For elements of J the action on this
kernel is

    (l′⊗c′⊗r) · (l⊗c⊗x) = −l′⊗c′⊗((r l ⊗ c ⊗ e) x).

Here l,l′∈L, c,c′∈k^q, r∈eB and x∈eM.
This follows by multiplication in (6) and
the identification R⊗_B M=eM. In particular
it uses the action of H₀ on eM, since r l∈eL.
Every H₀-direct summand of eM therefore yields
an A-direct summand of K(M). A summand k
gives L^{⊕q}, with L inflated from B.

### Dimension shifting

Under the vanishing hypothesized in the
dichotomy, the bounded projective part of Z
gives Hom_A(M,Z′[i])=0 for i≫0. Applying (6)
and using the stated summand of K(M) then
gives Hom_A(L,Z′[i])=0 for i≫0. Consequently

    DZ′⊗_A L ≃ D H_A(L,Z′)

is bounded, so Z′ is coperfect. This proves
the dichotomy.

### Applying the dichotomy to exceptional objects

Put ν=DB⊗_B − on per B. This is the Serre
autoequivalence since termwise projective-injective
duality gives the Serre pairing and is an
equivalence of their bounded homotopy categories,
both equal to Dᵇ B by finite global dimension.
In particular ν(B e)=L.

The full set of exceptional objects of Dᵇ A
consists exactly of

    jY   and   jνY          for Y exceptional in C.                    (7)

Indeed every exceptional object is perfect or
coperfect by the dichotomy. The perfect case was
proved in §2. In the coperfect case apply §2 to
the dual over A^{op}. The resulting objects are
the inflations of exceptional Y′ over B with
DY′⊗_B L=0, or equivalently H_B(L,Y′)=0. This
is precisely Y′∈νC, by ν(B e)=L. Conversely
the same equivalences give exceptional objects
in both cases of (7).

For distinctness of the two cases we can impose
the following simple feature on B. Start from
a split basic algebra B₀ of finite global
dimension with its marked set and add a fresh
unmarked source with an arrow to each old
vertex, retaining all old relations. Denote
its projective by P_*. This leaves the category
C unchanged up to the embedding on the old
vertices. For each nonzero Y in C,

    H_B(Y,P_*) ≃ H_{B₀}(Y,B₀) ≠ 0.

Indeed the old projective resolutions are
unchanged and P_* restricts to the old regular
module. The nonvanishing follows by projective
duality. By Serre duality eνY≠0 since P_* is
an unmarked projective. Thus jνY in (7) cannot
be isomorphic to any jY′ with Y′∈C.

## 4. The reductions

We use the [marked-simple construction](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md),
§§2,5–7, at proved/agent status. Here is what
it supplies. Over each prime field there are
computable split basic algebras B₀ of bounded
finite global dimension with fixed numbers of
vertices, together with marked subsets of the
vertices. For a fixed machine on input n let
t_n be its halting time, or ∞. The halting set
is computably enumerable complete. The ordinary
subcategory C of §2 for B₀ satisfies the following.

* For t_n=∞ it contains no nonzero presilting
  object.
* For finite t_n every nonzero presilting object
  in it is a sum of copies of a common shift of
  one exceptional object Y. In one version every
  such witness has cohomological width at least
  h t_n−c, for fixed h>0,c.
* In the bounded-length version Y may be chosen
  in a fixed interval of projective degrees with
  class the class in K₀(per B₀) of one designated
  marked simple S. Even in that version the least
  total cohomology dimension has no computable
  upper bound in terms of the input length.

This uses actual vertex support within the old
finite-global-dimension category. Add the fresh
source of §3 to obtain B, and form A of §2 with
q=2. These operations are effective, preserve
the fixed vertex count up to the one source, and
give connected split basic algebras. The Loewy
length is bounded. Indeed the B₀ in the construction
is directed apart from one additional vertex, with
all products passing from an old vertex through
that vertex back to the old block zero, and
its own corner k. Thus paths in its radical have
bounded length in terms of the number of vertices.
The fresh source adds at most one. If (rad B)^h=0
then (rad A)^{2h}=0 by J²=0.

By (7) this proves the existence and counting
assertions of Theorem 1. The width bound holds
for jY unchanged and for jνY up to a fixed
additive constant, by applying the inverse Serre functor
H_B(DB,−), with a projective resolution of DB
of length ≤gl.dim B. Its effect on cohomological
width is bounded by that length. Likewise the
total cohomology dimension of Y is bounded by that
of νY times the computable sum of dimensions of
terms of that resolution. And jY≃A⊗_B Y has a
projective representation in the same interval
as Y by taking the induced complex. These facts
give the width and size assertions.

For Theorem 2(1) take the bounded-length version
and use the simple jS of A. It is perfect by
eS=0, since jS≃A⊗_B S and B has finite global
dimension. Its whole projective class is computable
by this presentation. If t_n<∞, jY has exactly
the class of jS by induction and is exceptional.
Conversely any presilting object of this class
even in K₀(Dᵇ A) has χ(eU)=0, so by (4)–(5) and
the equivalence of §2 gives a nonzero presilting
object of C. This forces t_n<∞. The parameter
n thus reduces halting to each stated test.

### The zero class

For Theorem 2(2) make one modification **before**
constructing B₀. Instead of the scalar k block
in the [kernel construction](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md#2-an-orthogonal-containing-only-one-exceptional-direction)
take a fixed finite directed dg algebra D₀
admitting a nonzero indecomposable presilting
object Z₀ of class zero. One explicit such pair
is [the eleven-vertex category W and its marked object](../../auslander-reiten-counterexample/notes/2026-12-12-120644-an-eleven-vertex-auxiliary-removes-class-tests-from-the-returning-lift.md),
proved/agent. Its object has k as endomorphisms
and only a further self-map space in degree −1.
It is zero in K₀ by its vertex Euler characteristics.

To spell out the modification, use the same
counter object E_n and functor F=P⊕P as in §7
of the marked-simple construction. A diagram now
has first endpoint V∈per D₀ and the other two
endpoints Y,Z as there, with arrows

    Y → Z,       (E_n⊗_k |V|) ⊕ F(Y) → Z,

where |V| means the underlying complex over k.
The first crossing is the bimodule E_n⊗_k D₀.
Impose the same test that both arrows are
invertible. As before an object in the kernel
has Y≅E_n⊗|V| ⊕ F(Y). If V=0 this implies Y=0
by divisibility of the total cohomology dimension
by all powers of two. If V≠0 and t_n=∞ the
summands F^j(E_n)⊗|V| have unbounded dimensions,
an impossibility. For finite t_n the kernel is
equivalent to per D₀ by projection to V. Indeed

    Y ≅ ⊕_{j=0}^{t_n} F^j(E_n)⊗|V|,

and the fiber formula for maps reduces as in
§2 of the marked-simple construction. Its first
summand now reads H_{D₀}(V,V′), and the other
summand still maps by identity minus a nilpotent
operator, because F^{t_n+1}Y=0. Hence projection
is fully faithful and the displayed sum proves
essential surjectivity.

In particular for finite t_n the object over Z₀
is nonzero indecomposable presilting of class zero
by the inverse exact equivalence from per D₀ and
the kernel inclusion. All cohomological ranges
remain uniformly bounded for this choice of V,
though the dimensions can grow. The [realization
by simples and the one additional vertex](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md#5-realizing-a-directed-dg-category-on-ordinary-simples)
in §§5–6 there work on this directed diagram
without change. On the kernel the functors used
to realize the presilting objects are fully
faithful and exact. Consequently the class-zero
object still has class zero and is indecomposable
presilting in the marked subcategory of B₀.
Its projective range is uniformly bounded by
the same cell argument as in §7 there. In the
nonterminating case the marked subcategory
still has no nonzero presilting object.

Now form B and A as before. In the terminating
case induction gives a nonzero indecomposable
presilting object of class zero in per A in a
fixed interval of projective degrees. Conversely
any nonzero presilting object of class zero,
even tested only in K₀(Dᵇ A), belongs to the image
of C by (4)–(5), hence forces termination. This
proves Theorem 2(2).

All equivalences on the chosen families hold
over every field extension of the specified
prime field, by the same proofs and the scalar
extension assertions of the inputs. They identify
the positive indices exactly with halting. The
completeness claims concern those families and
do not require an upper complexity classification
on unrestricted field presentations.

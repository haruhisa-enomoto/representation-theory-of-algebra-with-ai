# Canonical two-term profiles and their abelian categories

Date: 2026-12-21T23:40:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field. No finiteness of its
fan is assumed in this note. Write D=Dᵇ(mod A) for finite left
modules, and ℱ for finitely presented contravariant k-linear functors
on D. Use H_X=D(−,X). A size means a nonnegative real additive
function on an abelian category, additive on short exact sequences.
Its kernel consists of objects of size zero. Use the strict and
weak numerical classes T_x,F_x,T_x⁺,F_x⁺ for a weight x and the
functions

    h_x(M)=max_{U⊆M} x[U],      b_x(M)=h_x(M)−x[M].

This is the support function notation of the
[TF shape theorem](2026-11-28-124002-the-shape-of-real-tf-equivalence-classes.md).
Our use of D incorporates degree −1 projectives in the same
calculation as ordinary modules. It also connects the
[Auslander functor construction](2026-11-28-123022-auslander-functors-at-a-limit-of-tau-rigid-modules.md)
directly to the [tilted heart quotient](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md).
For overlapping results see [Yan–Zhu, A Decomposition Theory for
TF equivalence](https://arxiv.org/abs/2612.19547v1), main.tex
lines 365–373 and 719–747 on compatibility, 1229–1254 on positive
sizes of the heart quotient and 1384–1415 on simpliciality.
Here the coherent functors on D give the quotient directly from
evaluation on complexes, with all the faces in one ambient cone.
This is the variance for *source* complexes, evaluated by maps out
of them. For the target convention compare the
[derived profiles](../../representation-at-infinity/CLAIMS.md#29-the-ordinary-module-face-in-derived-ranks).

## A minimum on representables

Consider the cone of sizes λ on ℱ such that

    λ(H_{M[j]})=0 for modules M and j outside {0,1}.

Put c(M)=λ(H_M), b(M)=λ(H_{M[1]}). Then x=c−b is a weight,
and λ is determined by c,b. For every real weight x there is
a unique such size λ_x with

    λ_x(H_M)=h_x(M),         λ_x(H_{M[1]})=b_x(M).

It is least on *every representable* among sizes of this amplitude
and weight. It is characterized by equality c=h_x, or equivalently
by the existence of a torsion pair (t,f) with c(f)=0 and b(t)=0.

Here are the functor details. The category ℱ is abelian since
D has weak kernels, furnished by triangles. A homological functor
from D to an abelian category extends to an exact functor from
ℱ by taking cokernels on presentations. Indeed this construction
first gives a right exact extension by projective presentations.
The projective resolution of a presented functor is obtained by
continuing its presenting map of representables to the left
along a triangle. It stays exact in positive resolution degrees
by the homological property. Thus the extension is exact.
These same resolutions determine λ from representable values.
In detail, a short exact sequence of modules gives, after taking
images of the long Yoneda sequence modulo zero sizes, an exact
six-term sequence in degrees 0,1 with zero at both ends. Its
alternating sum gives additivity of c−b. Truncation triangles give

    λ(H_X)=c(H⁰X)+b(H⁻¹X).

For this equality discard degrees ≤−2 and ≥1 using vanishing
also at the adjoining end of the long sequence, then use the
triangle from H⁻¹X[1] to X in the remaining two degrees. The
two adjacent terms H⁰X[−1], H⁻¹X[2] have size zero. For a fixed
presentation the triangle resolution consequently has zero
sizes far to the left, with a cutoff depending only on the
complexes, so a finite alternating sum computes the size. All
coordinates are continuous in c,b for the pointwise topology.

For U⊆M one has c(M)≥c(U)≥x[U] by the two degrees of the exact
sequence. This proves minimality once existence is shown. If
c(f)=b(t)=0, the torsion sequence gives c(M)=x[tM]=h_x(M).

## One quotient for all choices on the wall

Take any t with T_x⊆t⊆T_x⁺, and f=t^⊥. Use the HRS heart
ℋ=f[1]*t with tilted cohomology H⁰_t. On ℋ the ordinary Euler
weight x is a nonnegative size. Its zero objects form a Serre
subcategory S. For the maximal choice t=T_x⁺ it is exactly
W_x=T_x⁺∩F_x⁺ in degree zero. The functor H⁰_t is homological.
On M and M[1] it gives tM and (M/tM)[1], respectively, and the
other module shifts give zero. The radical tM maximizes x since
it lies in T_x⁺ with quotient in F_x⁺. Thus extension of H⁰_t
followed by the size on ℋ constructs λ_x.

There is a natural equivalence

    ℱ / ker λ_x   ≃   ℋ / S.                                   (1)

In particular the quotient is independent of the choice of t.
Write L_x for this category. To prove (1), extend H⁰_t as above
and pass to the quotient on both sides. In the reverse direction
send a heart object Y to the class of H_Y. Heart short exact
sequences give exact sequences there since the bordering terms
are nonzero shifts of heart objects and hence killed. Thus this
functor is exact and kills S. The first composite on the heart
quotient is the identity. For the other composite use the natural
zigzag

    H_X ← H_{τ^{≤0}_t X} → H_{H⁰_t X}.

Both arrows become isomorphisms, since their kernels and cokernels
are killed by the exact extension of tilted cohomology. The
isomorphism extends naturally to all cokernels of presentations
and descends. This proves (1).

For each fixed coherent functor the value λ_x is continuous,
positively homogeneous and piecewise linear with integral pieces
in composition-dual coordinates. This follows from the finite
alternating sum. When A is E-finite, λ_x for a real x is therefore
the pointwise limit of scaled evaluations dim_k F(R_g) on actual
two-term presilting complexes with scaled weights tending to x.
Indeed for a finite two-term projective complex P, evaluation
has c(M)=hom(H⁰P,M) and b(M)=hom(M,H⁻¹νP). It is canonical
if and only if P is presilting. The trace proof gives one
direction. In the other take U⊆H⁰P attaining h_{[P]}. Equality
of the two Hom dimensions forces the identity of H⁰P to factor
through U. Hence U=H⁰P, giving b(H⁰P)=0, exactly rigidity. See
the [fixed-test note](2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md) for
the stronger convergence on moving tests.

## Faces

Let C_x denote the closure of the TF class of x, equivalently
the weights retaining all x-maximizers. Inside the ambient cone
of sizes of the indicated amplitude,

    { μ : ker λ_x ⊆ ker μ } = { λ_y : y∈C_x }.                  (2)

Indeed any such μ satisfies c(F_x⁺)=b(T_x⁺)=0. These tests alone
force equality with λ_y for its weight y and imply every x-maximizer
is a y-maximizer. Conversely y∈C_x is nonnegative on T_x⁺,
nonpositive on F_x⁺, and zero on W_x. The construction with
t=T_x⁺ gives the same extension of H⁰_t, now followed by y.
Consequently μ=λ_y kills ker λ_x. This also proves that (2) is
the full cone of sizes of L_x and that the correspondence is
integral in both directions for the lattice dual to composition
classes. The extra orthant in the ordinary Auslander calculation
is already present in this quotient.

Formula (2) is a face, and the weight projection on it is a linear
isomorphism of cones. Thus C_x∩C_y is a common face, since the
canonical lift is unique. By [Claim 73](../CLAIMS.md#73-real-tf-equivalence-classes)
the C_x are simplicial. Taking all of their faces gives a complete
simplicial fan, allowing infinitely many cones without a local
finiteness assumption. In this statement faces are included
explicitly. It does not assert that each TF class is the relative
interior of its closure.

Two canonical sizes add to the canonical size of the sum precisely
when the weights have a common maximizing submodule for every
module, by the support maximum. This is equivalent to the two
inclusions T_x⊆T_y⁺, T_y⊆T_x⁺. In one direction test modules
in the strict classes. For the converse the torsion class generated
by both strict classes lies inside both weak classes and its radical
maximizes both weights. The same join argument works for any family
of pairwise compatible weights. Summing a basis drawn from the
family then puts them all in one TF closure, by comparing any
maximizer of that sum with a common maximizer. In particular this
fan is flag, in the sense that pairwise compatible rays lie in
one cone and generate a face there. At E-finiteness these tests
are precisely mutual vanishing for the
[continuous E-pairing](2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md).

## An interpretation by exact sequences

For any real x and any torsion pair fitting x, a short exact
sequence in ℋ has its ordinary class relation preserved in L_x,
with all zero-size subquotients erased. In particular for a point
in the limit of a sequence of presilting rays, (1) identifies
the full quotient of coherent tests by those of sublinear value.
No hereditary or finite global dimension hypothesis enters.
The quotient uses leading sizes only. Exact vanishing on the
approximating sequence can carry additional information.

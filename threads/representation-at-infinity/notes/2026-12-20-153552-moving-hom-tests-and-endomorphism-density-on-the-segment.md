# Moving Hom tests and endomorphism density on the segment

Date: 2026-12-20T15:35:52+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [wild quiver and segment notation](./2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md).
In particular p_s=(1−s)h₋+s h₊, D=⟨v₋,v₊⟩, α(y)=⟨y,v₊⟩ and
β(y)=⟨v₋,y⟩.

**Theorem.** If h_X tends pointwise to p_s, then

    sup_{M≠0} |h_X(M)−p_s(M)|/|M| → 0.                               (1)

Here X may be decomposable and 0≤s≤1. If simultaneously h_Y→g
for any g in the closed convex hull B of the boundary, with
limiting dimension vector y, then

    hom(Y,X)/(|Y||X|) → s α(y),
    hom(X,Y)/(|X||Y|) → (1−s) β(y).

In particular the normalized endomorphism dimension tends to
s(1−s)D, independently of approximation. Thus the only limits
of bricks on this segment are the two endpoints.

**For long regular indecomposables** there is a relative estimate
even when the proportions are very close to zero or one. If X
has quasi-length l and vector x, then

    dim End(X) = α(x)β(x)/D · (1+O_Q(c^l))                           (2)

for a fixed 0<c<1. The implied constant is independent of the
component and the position in it. The corresponding absolute
estimate for Hom with any regular Y is

    |hom(Y,X) − α(y)β(x)/D| ≤ C c^l |Y||X|,                          (3)

and dually when Y is the long module.

## 1. Separating the two contributions by a fixed submodule functor

Use (3) of the [arrow category note](./2026-12-20-153410-the-category-on-the-open-segment-is-a-category-of-arrows.md)
to fix a sequence

    0→A→R₀→R₁→0

with R₀,R₁ regular. Here A is the left regular module of the
algebra, a sum of projectives. Set U(X) equal to the trace of R₀
in X, the sum of all images of maps R₀→X, and W(X)=X/U(X).
These are module-valued functors with coherent underlying spaces.
Indeed the trace is the image of evaluation from R₀⊗Hom(R₀,X).
Every coherent test on either functor pulls back to a coherent test
by expressing Hom as a kernel on the underlying spaces and then
using a presentation.

On modules tending to h₋, the trace has negligible dimension
since h₋(R₀)=0. On modules tending to h₊, the quotient has
negligible dimension. Indeed under Hom(A,X)=X the image from
Hom(R₀,X) lies in U(X), with cokernel bounded in dimension by
Ext¹(R₁,X), whose normalized dimension tends to zero.
A submodule of negligible codimension or a quotient by a negligible
submodule has the same pointwise limiting profile as the original
module by the Hom sequence. By linearity of all these evaluations
at p_s, with H_0=0 we get

    H_{U(X)}/|X| → s h₊,       H_{W(X)}/|X| → (1−s)h₋.              (4)

Thus the plus part is realized on the submodule side and the minus
part on the quotient side even for an arbitrary approximating net.

## 2. From pointwise to uniform

First consider either endpoint. On regular indecomposables of
normalized vector x' the distance in (1) to h_± is bounded by a
constant times |x'−v_±|, by the inequalities (6) in the
[wild estimates](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).
For a transjective indecomposable the Hom dimension from each
indecomposable is exactly the positive part of the Euler pairing.
This follows from directedness in the same transjective component,
and the trisection and AR formula otherwise. Hence the distance
bound follows from the Lipschitz property of positive part also
in this case.

Each h_± is an extreme point of C(A) by the face result in the
arrow note. If finite sums approach an endpoint, the total
dimension proportion of their summands outside each neighborhood
of that endpoint tends to zero. Indeed the dimension-weighted
probability measures on the compact closure of the indecomposable
profiles have cluster measures with barycenter that endpoint.
Any such measure is concentrated at the endpoint by extremality.
For instance a coordinate taking different values on the support
would split the measure into two parts with different barycenters.
This argument uses regular Borel measures, or equivalently positive
functionals on continuous functions on the compact space. The
uniform distance bound on indecomposables near the endpoint
therefore gives (1) there, since the distance is bounded everywhere.

Apply this endpoint result to (4). If a coefficient is zero use the
trivial bound by the total mass instead. We now have (4) uniformly
over tests divided by their dimensions. On an indecomposable M,

    hom(M,U(X)) ≤ hom(M,X) ≤ hom(M,U(X))+hom(M,W(X)).

This gives the desired upper bound and both bounds when M is
regular or preinjective, since h₋ vanishes there. For preprojective
M the lower bound follows from the Euler pairing, which is exact
on both endpoint profiles. The dimension vector of X divided by
|X| already converges. Summing over test summands proves (1).

## 3. Two moving arguments

On regular M of vector m one has p_s(M)=s α(m).
For transjective indecomposables the difference from s α(m),
divided by |M|, tends to zero outside finite lists. On preprojectives
the extra term is (1−s)⟨m,v₋⟩ with normalized direction tending
to v₋. On preinjectives the difference is −s α(m) with normalized
direction tending to v₊. Both self-pairings vanish. For h_Y→g in
B the mass in any fixed finite summand list tends to zero.
Consequently p_s(Y)/|Y|→s α(y), giving the first limit by (1).
Apply duality and the opposite quiver to get the other limit.
Duality exchanges the endpoints by the transjective orbits and
is continuous on all profiles by the outgoing Hom formulas.

Taking Y=X yields the assertion for endomorphisms. The two
endpoints are realized by transjective bricks. No interior point
is a brick limit by [§2 of the face theorem](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md),
including the case of a bounded-dimensional escaping family.
For h_Y→p_t the first limit becomes (1−t)sD. Subtracting the
Euler pairing also gives the corresponding Ext¹ limits.

## 4. Relative error along a regular component

Before normalization the proof of (1) in the segment note gives

    ‖H_X − (α(x)h₋+β(x)h₊)/D‖ ≤ C c^l |X|.

Evaluate on a regular Y to obtain (3). Use the opposite quiver
for the other argument. To obtain (2), translate X until
1≤β(x)/α(x)<ρ². This preserves the quasi-length, endomorphisms
and α(x)β(x). At the new position |X|²≤C' α(x)β(x) by the
regular size bound. Now apply (3) with Y=X.

In particular the endomorphism dimension grows at least as a
positive constant times ρ^l for all sufficiently large l, by the
middle-index lower bound in the segment note. The exclusion of
bricks of large quasi-length alone is classical. In fact
Happel–Hartlieb–Kerner–Unger, *On perpendicular categories of
stones over quiver algebras*, Comment. Math. Helv. 71 (1996),
Corollary 4.5 on p. 471, prove finiteness up to translation of
bricks of quasi-length at least three. Here the estimates concern
the entire endomorphism space, including the nonbrick range.

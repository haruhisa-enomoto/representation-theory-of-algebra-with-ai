# The segment of limits of long regular modules

Date: 2026-12-20T15:32:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be finite, connected, acyclic and wild over an algebraically
closed field. Use [the wild estimates and notation](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).
In particular α(x)=⟨x,v₊⟩, β(x)=⟨v₋,x⟩, D=⟨v₋,v₊⟩>0.
Write H_X(M)=hom(M,X), h_X=H_X/|X|, and
‖f‖=sup_{M≠0}|f(M)|/|M| for additive functions on test modules.
Write

    p_s = (1−s)h₋ + s h₊,              0≤s≤1,
    π(x) = β(x)/(α(x)+β(x)).

On the convex hull B of boundary profiles the vector x is read
from projective tests and the denominator is strictly positive.
The same holds for each nonzero regular module.

**Theorem.** The set of limits as quasi-length tends to infinity,
allowing the regular component to vary, is exactly the closed segment
of the p_s. In fact for constants C>0 and 0<c<1 depending only on Q,
every indecomposable regular X of quasi-length l satisfies

    ‖h_X − p_{π(x)}‖ ≤ C c^l.                                        (1)

Thus h ↦ p_{π(x)} retracts the indecomposable boundary onto this
segment, commutes with projectivized translation and works also on
B. The segment modulo translation, after removing its endpoints,
is a circle. One regular component contributes just two orbits
and the two endpoints. Together the orbits supplied by all
components are dense.

## 1. A mesh identity with one possible correction

The regular components have shape ℤA∞ by the classical wild
hereditary theorem, see Lenzing, [Hereditary categories, Theorem
8.3(ii)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/tilting.pdf#page=133),
printed p. 124. Use the opposite quiver for right module conventions.
Fix a quasi-simple S in one component and label the modules by intervals
X[a,b], with X[j,j]=S_j=τʲS. The translate adds one to both endpoints.
The mesh ending at X[a,b] has middle term

    X[a,b+1] ⊕ X[a+1,b],

where the empty interval gives zero. Quasi-length is b−a+1.
For an indecomposable M one has

    H_{X[a,b]}(M)
      = Σ_{a≤j≤b} H_{S_j}(M) − Σ_{a≤u≤v<b} 1_{M≅X[u,v]}.             (2)

Indeed application of Hom(M,−) to the almost split sequence gives
additivity with a deficit of one in the middle precisely at its
right-hand end term. Induction on length gives (2), since the
correction sets for [a,b] and [a+1,b+1] overlap in that for [a+1,b]
and the new mesh adds [a,b]. In particular the deficit is at most
one, uniformly in M, the length and the component. For projective
tests there is no deficit, so the vector of X[a,b] is the sum
of those of S_j.

## 2. A uniform estimate including moving components

For a nonzero regular S of vector z and j≥0 one has

    ‖H_{τʲS} − ρʲ β(z) h₊/D‖ ≤ C (ρq)ʲ |S|,

for some q<1. On regular tests this is the uniform Hom estimate.
On preprojectives the Euler pairing is exact, so use the Coxeter
spectral gap. Both terms vanish on preinjectives. Backwards one has

    ‖H_{τ^(−j)S} − ρʲ α(z) h₋/D‖ ≤ C (ρq)ʲ |S|.

On regular tests use hom(M,τ^(−j)S)≤C α(M)ρ^(−j)β(z);
the transjective tests again use the Euler pairing or vanish.
Increase q so that 1/ρ<q<1. We may therefore subtract the sum of
*both* principal terms at any integer j with error at most
C (ρq)^|j| |S|. One of the two subtracted terms decays in each
direction.

Choose S at a middle index of X, so the interval contains
[−m,m] and lies in [−m−1,m+1], for m=floor((l−1)/2).
Sum the estimates, then apply (2). The result is

    ‖H_X − (α(x)h₋ + β(x)h₊)/D‖ ≤ C' (ρq)^m |S|.

The additive defect in (2) is absorbed into the constant. On the
other hand |X|≥c₀ρ^m(α(z)+β(z))≥c₁ρ^m|S| by the two extreme
summands and the regular size bound. The principal term has mass
(α(x)+β(x))/D on the regular module kQ used as test. Evaluating
the error on kQ controls the change of normalization and gives (1).

The same calculation applies to any finitely presented covariant
functor as test, by taking the fixed finite linear combination of Hom
coordinates in a representable resolution. The error constant in
that formulation can depend on the functor.

## 3. All proportions occur

Along the component of S the exact ratio is

    β(x)/α(x) = ρ^(a+b) β(z)/α(z)             for X=X[a,b].

Every integral value of a+b can be kept constant while increasing
the length. This gives two orbits under translation, which
increments a+b by two. If a+b tends to either infinity we get
the corresponding endpoint. These exhaust the limits in a fixed
component by (1). In particular, starting at *any* regular
indecomposable with vector x we obtain p_{π(x)} by extending its
interval at both ends equally.

We show that log(β(x)/α(x))/(2 log ρ) for regular indecomposable
vectors is dense modulo one. Here is a direct way around the
possible gaps between dimension vectors in individual components.
Let E be the matrix of the Euler form and B₀=E+Eᵗ. Take a strictly
positive integral z with B₀z strictly negative as in §2 of the wild
estimates. In the fundamental region the segment from z to

    z − (B₀z)_i e_i/2

has positive coordinates and B₀ nonpositive on it, since only
coordinate i increases and its own inequality reaches equality.
It has strictly negative Euler square throughout. Its reflection
at i completes a path from z to the simple reflection s_i z.
Every rational point on the two segments, after positive integral
scaling, is an imaginary root. We use the fundamental-region
description and Kac's dimension-vector theorem as recalled by
[Hubery](https://arxiv.org/abs/math/0203195v2), arxiv-source.tex
lines 93–109 and 125–129.

The Coxeter transformation Φ=−E⁻¹Eᵗ is a product of these simple
reflections. Indeed order vertices with arrows going from smaller
to larger. Applying reflections from last to first solves
E x'=−Eᵗ x one row at a time. Concatenate the preceding paths
after applying the successive prefixes of this product, obtaining
a path from z to Φz. The rational points still scale to imaginary
roots, all positive. A simple reflection cannot turn a positive
imaginary root negative as it leaves all but one coordinate fixed
and the support has at least two vertices. These vectors therefore
come from regular indecomposables. Both α and β are positive along
the entire path by linearity on each segment and positivity at
its rational endpoints. The logarithmic height changes by one,
so the rational points have dense heights modulo one. Translate
to obtain density on the real line.

By (1) the set of limits in question lies on the segment. The
density just proved and symmetric lengthening realize all of it,
even by sequences converging in ‖−‖. Since the mass of these
modules tends to infinity, these are boundary points. On the
segment π recovers s, and β/α is multiplied by ρ² under translation
on all profiles. This proves the equivariance, retraction and
circle assertions.

## 4. Fixed quasi-length retains finer data

Let K₁ be the set of limits of quasi-simples escaping finite lists.
Denote the analogous set for fixed quasi-length l by K_l. With
T the unnormalized translation, put P_l=1+T+⋯+T^(l−1). Then

    K_l = { P_l h / (P_l h)(kQ) : h∈K₁ }.

In (2), each fixed test eventually has no correction, even if the
escaping quasi-simples stay bounded in dimension. Starting at the
left endpoint is a bijection of the two sets of finite isoclasses.
This proves the formula by compactness.

This map is a homeomorphism onto K_l. In fact the normalized map
is injective on B. If P_l f=0 for the difference f of two positively
scaled points of B, then T^l f=f. On a regular test M, inequality
(6) in the wild estimates gives (T^(−nl) f)(M)→0. Thus f(M)=0
there. In the forward direction the same inequality now gives
⟨m,x_f⟩=0 for all regular M, since Φ^l x_f=x_f. Regular vectors
span the whole space by the open cone B₀z<0, z>0 and the argument
above. So x_f=0. The formulas on transjective tests then give
f=0. Compactness finishes the proof.

Consequently every boundary point outside the segment is obtained
from a quasi-simple limit by a finite sum of consecutive translates,
followed by normalization. On a closed subset of B disjoint from
the segment, only boundedly many lengths can occur. Indeed (1)
passes to fixed-length limits coordinatewise with the same constant.
No disjointness of the sets K_l is asserted.

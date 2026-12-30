# The graded Cartan exponent and a circle of bar comparisons

Date: 2026-12-14T15:24:12+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ. Let D be a split basic finite-dimensional ℤ-graded algebra
of finite global dimension g, with vertex algebra S in degree zero
mapping isomorphically to the semisimple quotient. Write J for the
radical, m for its multiplication and

    C(u) = 1+J(u),          det C(u)=±u^e,

where J(u) records Laurent polynomials of graded dimensions in the
vertex corners. The determinant is a unit by graded simple resolutions.
The [generator algebra from an unequal pair](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md)
has these hypotheses and e equal to half the positive count difference.
The idempotents are given by the graded summands.

We give a winding formula for e and a necessary spectral condition
in total weight zero. We use the [two bar reductions](../../cartan-determinant-proof/notes/2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md)
and the [one-sided trace theorem](../../cartan-determinant-proof/notes/2026-12-12-213346-hochschild-traces-with-one-sided-projective-coefficients.md),
both at proved/agent level. The distinction from a sign test matters
even for a positive ordinary determinant.

## The twisted cyclic complexes

Use Vₙ=J^{⊗_S n} and let Uₙ be the weight-zero part of the sum of
diagonal corners of Vₙ. Here weight means internal degree. The open
bar differential d merges successive pairs, starting with +m. Put
Bₙ=im d_{n+1} in Vₙ and choose a graded S-bimodule complement Xₙ.
Give J inner products orthogonal by corner and weight and Vₙ the
product metric. We use Xₙ=Bₙ^⊥ for the spectral conclusion.

For |z|=1 let φ act on weight a by z^a. On Uₙ use

    t(x₁⋯xₙ) = (−1)^{n−1} φ(xₙ) x₁⋯x_{n−1},

with juxtaposition denoting tensor product. This is unitary, tⁿ=1.
Set b=d plus the face (−1)^{n−1} merging φ(xₙ) with x₁ in that
order and putting the product first. Take b=d=0 at length one.
For N=1+t+⋯+t^{n−1} we have

    b(1−t)=(1−t)d,        dN=Nb.

Indeed the internal faces rotate with the letters and a product
passing the cut picks up φ on both its factors. A full turn has
trivial weight factor. This also gives b²=0 by associativity.

The cone of 1−t from (U,d) to (U,b) in positive lengths is acyclic.
In the normalized relative Hochschild complex with coefficients
in D twisted by φ on the left, the rightmost face uses precisely
this left action. In homological degree j, the weight-zero chains
are Uⱼ ⊕ U_{j+1}, with diagonal differentials −d,b and off-diagonal
term 1−t from Uⱼ to Uⱼ. Removing S in degree zero therefore gives
the cone up to the indexing shift. The right module of coefficients
is free, with right top S carrying the usual vertex action, so the
one-sided trace theorem gives zero higher homology and HH₀ of
dimension dim S. Projection to S splits the vertex inclusion.
Taking weight zero preserves exactness.

In particular the d- and b-boundaries have the same dimensions,
by successive ranks. Also W=ker(1−t) under d is exact in positive
lengths. Indeed N identifies the cokernel complex with W, and removing
the shifted kernel subcomplex from the cone leaves a complex
quasi-isomorphic to the cokernel. This makes the homology of W
two-periodic and bounded below, hence zero. The ranks of W in
each length are constant around the circle by the projection N/n.
The ranks of its boundaries are therefore constant too.

## A marked letter

Fix n>g with n≥2. For a graded S-bimodule M write [M] for the
weight-zero diagonal part. Use the following maps from I=[J Xₙ]
to Uₙ, where a is the first letter, x the remaining n letters,
and Z acts by φ on the first letter of I.

    L(a,x)=d(a x),             R(a,x)=(−1)^{n−1} d(x a),
    H(a,x)=b(a x),             L'=−t R Z⁻¹.

The maps L and R are isomorphisms onto B=[Bₙ] by the two bar
reductions, which respect the weights. In particular, on the full
graded bimodules Bₙ has matrix J(u) Xₙ(u), so

    Xₙ(u)=J(u)^n C(u)⁻¹.

Write wind for winding about zero on the positively oriented unit circle.
Marking the first letter computes

    wind det Z = [u⁰] tr( u J'(u) J(u)^n C(u)⁻¹ ) = (−1)^n e.   (1)

Here [u⁰] means constant coefficient. The first equality sums the
weights on the marked letter. For the second divide J^n by 1+J,
with remainder (−1)^n. Each polynomial term paired with uJ' under
trace is a multiple of the logarithmic derivative operator u d/du
applied to tr(J^k) for some k>0, hence has zero constant coefficient.
The remainder gives the logarithmic derivative of the determinant.

Put F=−1_J⊗d on I. The end products give

    L=F+P,             L'=F+Q,            H=F+P+Q.

P merges a with the first letter of x. Q merges the φ-twisted last
letter of x with a, with sign (−1)^n. In L' the factor Z⁻¹ removes
the action on a even in this last merged product. Both P and Q
have norm at most ||m||. Filtering the first letter by radical
powers, both raise the power, since φ preserves the radical. The
leading map F is injective on the associated graded since ker dₙ=Bₙ
by Tor vanishing. Thus H maps isomorphically to Y=im b_{n+1} in Uₙ,
using equality of boundary dimensions.

## Winding

We claim both determinants below are everywhere nonzero, with

    wind ( det(H* L) / det(H* L') ) = (−1)^n e.                (2)

In Uₙ put K=B∩W. We have (1−t)B⊆Y and the orthogonal projection
of Y to W lands in K by dN=Nb. Its kernel in Y is exactly (1−t)B
and its image K, by counting dimensions. K is the space of boundaries
in W, so has constant rank.

Compare the pairings of Y with B and with tB, rotating the same basis
of B. Locally choose orthonormal frames K₀ of K and A₀ of its orthogonal
complement in B. In Y start with any lifts of K₀ and finish with
(1−t)A₀. Both pairing matrices are upper triangular in blocks, with
identity first block. Their last blocks are respectively

    M=((1−t)A₀)* A₀,              −M*.

The Hermitian part of M is positive definite, by
2 Re ⟨(1−t)v,v⟩=||v−t v||² and the choice of complement.
The determinants of these blocks are independent of the orthonormal
frames. The quotient is nonzero with winding zero by deforming M
linearly to the identity, a deformation compatible with frame changes.
The quotient of pairing determinants is unchanged when the two
frames are replaced by H,L and the rotated frame tL. Replacing tL by
−t R Z⁻¹ now adds wind det Z to the winding of the quotient, since
the change from L to R is constant. This proves (2).

## Consequences

If e≠0, then for **every** n>g, n≥2, the least nonzero singular value
of 1_J⊗dₙ on [J Vₙ] is at most 2||m||, with the empty minimum infinite.
Otherwise on I with the orthogonal choice of Xₙ we have
||Fv||>2||m||·||v|| for v≠0. Then ||Lv|| and ||L'v|| are both
greater than ||m||·||v||. From H=L+Q=L'+P both matrices in (2)
have positive definite Hermitian part. Each determinant has winding
zero by straight-line deformation, a contradiction.

In particular the open bar Laplacian

    Δₙ=dₙ* dₙ+d_{n+1} d_{n+1}*

has a unit vector of energy at most 4||m||² in a corner and weight
of Vₙ closed to total weight zero by a single homogeneous radical
letter. Indeed the marked letter factor is untouched in the singular
value test and d_{n+1}* kills Xₙ. Consequently the translation-invariant
states from [local averaging](../../cartan-determinant-proof/notes/2026-12-12-201556-local-contractions-and-cyclic-rotation.md)
can be taken invariant under the grading circle and with mean
single-letter weight zero. Each tensor is homogeneous of bounded
total weight and the sum of the single-letter weights on it acts
by that weight. All the restrictions of the [fixed vector argument](../../cartan-determinant-proof/notes/2026-12-12-205312-fixed-vectors-and-bar-correlations.md)
and the [finite matrix product state exclusion](../../cartan-determinant-proof/notes/2026-12-13-012704-positive-bar-energy-density-for-finite-matrix-product-states.md)
apply. These results are proved/agent.

## Canonical implications

This detects a discrepancy of either parity in resolving PIC over ℂ.
It does not yet exclude the required low-energy vectors in the
specified corners and weights.

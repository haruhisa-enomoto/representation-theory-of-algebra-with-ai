# Positive quadratic values tending to zero on the interval images

Date: 2026-12-12T21:04:51+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [dichotomy](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md)
for the minimum-rank model over an algebraically closed field. Use its
notation B,K,(t,f),θ and R=colim S_i for the limit of the interval
algebras. Write e_a for the primitive vertex idempotents of the basic
algebra B. No escape assumption is made.

**Theorem.** The [tangent formula of Claim 89](2026-12-12-164738-the-limiting-weights-of-the-two-regular-modules-and-the-tangent-of-shifted-hom.md)
holds in both alternatives. In particular the two vectors of negative
limiting weights b_l(R e_a), b_r(e_a R) agree. Denote their common
vector by b. It is the largest point coordinatewise of the tangent
support set P_θ. Writing J for the intersection of the closures
of the dimension-normalized composition vectors from t and f, one has

    0,b ∈ P_θ ⊆ cone(J) ∩ (b − cone(J)).

If b=0 the simple sizes escape. In the stationary alternative let M have
as columns the ordinary composition vectors of the stabilized simples.
Then, coordinatewise,

    M⁻¹ b ≥ |Mᵀ θ|.

The limit R is always infinite-dimensional. In fact set A_i=im(S_i→R)
and let L_i be the matrix with entries dim e_a A_i e_c in row a and
column c. Then

    L_i θ ↓ b,        −L_iᵀ θ ↓ b,       θᵀ L_i θ > 0,       θᵀ L_i θ → 0.

The first two limits are coordinatewise nonincreasing. The last
assertion about the quadratic forms does not claim monotonicity.

## The limiting weights without absorption

By the dichotomy R∈t^⊥ on the left and R/B is a directed union of
finite t-submodules, since each image A_i/B belongs to t. The dual
facts hold on the right. Thus the
[finite slope filtration](2026-11-28-135727-finite-slope-filtrations-of-modules-at-an-irrational-cut.md)
and its additive limiting weight apply to both regular modules and
their projective summands, with θ on the left and −θ on the right.
Explicitly,

    b_l(R e_a) = −sup θ[Y]       over finite B e_a ⊆ Y ⊆ R e_a.

For any such Y choose i with Y⊆A_i e_a. The quotient A_i e_a/Y
belongs to t, so θ[A_i e_a]≥θ[Y]. The quotients along the sequence
also belong to t. Thus −L_iᵀθ decreases to the left vector. Use the
opposite calculation on the right for L_iθ. For a finite projective
summand of a finite free module, project a finite generating
B-submodule onto it. The quotient by that image is still a directed
union of finite torsion modules. Hence the two limiting weights are
additive under finite sums and give functions on projective K₀.

We explain why the proof in the cited tangent formula applies here.
Let E be the first shifted Hom dimension as a function of the two
projective weights, extended by homogeneity and continuity near
(θ,θ) using local integral coverage. The separate convexity argument
produces a compact convex set P_θ⊆ℝⁿ_≥0 containing zero with

    lim_{s↓0} E(θ+s x,θ+s y)/s = max_{z∈P_θ} (y−x)·z.

The formula with one endpoint fixed uses the matrices of the actual
interval algebras before passage to images. As there, stabilize the
lower endpoint at each fixed upper chamber, choosing a cofinal diagonal
with left modules S_j∈f. For each vertex the gradient coordinate of
E(θ,−) on that chamber is −θ[S_j e_a]. These converge to b_l(R e_a).
Indeed in the finite tilted heart the maps on S_j e_a[1] are epic by
the t-cokernel test. Their colimit in the large heart is R e_a[1].
This uses only the f condition and filtered colimits. The images
A_j e_a in R give the lower bound on the negative weights, since the
kernels are in f. For the upper bound take any A_m e_a. Its inclusion
into R e_a induces an epimorphism of shifted objects in the large
heart since R/A_m is a directed union of t-modules. By finite
presentation it factors through a stage and is epic at a sufficiently
late stage. Indeed the cokernels after that factorization form an
epimorphic system with zero colimit whose first term is finitely
presented. This gives the upper bound −θ[A_m e_a], as desired.

The same proof with fixed lower chambers gives the right vector
for the negative of the first gradient. Any cofinal systems used in
the argument have the same direct limit by interleaving. In
particular no assertion about an epimorphism B→R is needed.
On approaching θ from a strictly positive direction u, the
one-variable convexity argument of the tangent formula now gives
the support function at u as the pairing with each of these two
vectors. This identifies them, and the common vector is the largest
point of P_θ by linearity on that open orthant.

For the cone assertion let P(t) and P(f) be the two closed sets
defining J. We have

    P(t)∩θ^⊥ = P(f)∩θ^⊥ = J.

In fact normalized limits of growing labels of either sign belong
to both sets. A long negative label contains a fixed negative label
in K, with quotient in t. A long positive one maps onto a fixed
positive label, with kernel in f. Use the fixed-label tests of the
dichotomy. These changes of bounded dimension leave normalized limits
unchanged. For arbitrary finite modules of either half, take
filtrations by labels of that sign. When the normalized θ-value
tends to zero the total fraction of the dimension contributed by
labels of any bounded size tends to zero, by strictness. Convexity
and compactness therefore give the two equalities. The last section
of the tangent formula now applies verbatim using just these
equalities, proving the order interval assertion. More explicitly,
one can approach θ along any u strictly positive on J from above,
since θ+s u is positive on t for small s by compactness, and along
−u from below. The support function is b·u at u and zero at −u.
Separation proves the assertion. In particular θ·b=0.

## Strict positivity at each finite image

More generally take any finite subalgebra B⊆A⊆R such that A/B∈t
as a left module. Write L for its corner matrix as above. We show

    xᵀ L x ≥ 1

for every integral weight x≠0 with direction sufficiently close to
that of θ, with the neighborhood allowed to depend on A. Indeed
D(A_B)∈t by the right-hand perpendicular test on R. In this
neighborhood the two finite modules D(A_B) and A/B are strictly
positive on all nonzero quotients. Use local integral coverage
to choose a two-term presilting P over B of class x. Thus

    Hom(P,D(A_B)[1]) = Hom(P,(A/B)[1]) = 0

in the derived category, by the numerical torsion class test at
a presilting weight. Extend P termwise to P'=A⊗_B P. Its differential
is monic by the first vanishing, dualizing the extended differential.
It is presilting as well. Indeed the second vanishing kills maps
from P to ((A/B)⊗_B P)[1] by the two terms in degrees −1,0 and
projectivity in these degrees. Now use the triangle with first map
P→A⊗_B P over B and adjunction. The extended class is nonzero since
its further image over R is nonzero on projective K₀ by the
dichotomy. Since P' is a module in degree zero up to quasi-isomorphism,
its Euler self-pairing is its endomorphism dimension. That pairing
is exactly xᵀ L x by the projective terms. This proves the bound.

By homogeneity and density the quadratic form is nonnegative on
a neighborhood of θ. If zero at θ, its gradient vanishes there.
But ker(L+Lᵀ) is a rational subspace, so would contain nonzero
rational vectors arbitrarily near θ. Scaling contradicts the
integral bound. Thus θᵀ L θ>0. Apply this to A_i. The convergence
proved above gives the limit θ·b=0. If R were finite the images
would eventually equal R, a contradiction.

## The stationary lower bound

In the stationary alternative the primitive projective bases
over the images A_i on a tail are compatible and identify with a
basis of projective K₀ over R. Indeed the semisimple quotients at
these stages agree with R/rad R. Simplicity is unchanged, hence a
primitive idempotent stays primitive. The projective coordinates
of a class x over B become Mᵀx, by pairing against the stabilized
simples. The corresponding weights of the primitive projectives over
R are M⁻¹b on both sides by additivity and the same multiplicity
calculation for the opposite algebra.

Choose such an idempotent e at a finite stage with associated
simple W of negative sign. The map R e→W takes each sufficiently
late A_i e onto W. Its finite kernel on A_i e is in f so
−θ[A_i e]≥−θ[W]. As in the first section the left sides converge
to b_l(R e). For this use A_m e as a finite generator at any
stage containing e, since A_i e/A_m e is a summand of A_i/A_m.
Dually at a positive simple b_r(e R)≥θ[W]. This proves the
coordinatewise inequality. In particular vanishing of the tangent
forces the escape alternative.

## Canonical implications

Claim 89 is unconditional in the minimum-rank model. The
[correction](2026-12-12-202328-correction-to-the-short-extension-argument-for-torsion-intervals.md)
still applies to conclusions requiring the epimorphism or full
description of its restriction image. Claim 94 now forces an
infinite-dimensional radical in the stationary alternative.

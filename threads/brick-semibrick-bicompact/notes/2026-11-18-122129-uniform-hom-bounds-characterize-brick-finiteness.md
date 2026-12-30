# Uniform Hom bounds characterize brick-finiteness

Date: 2026-11-18T12:21:29+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed field k.
Write ℓ(M) for composition length and v(M)=[M]/ℓ(M) for the normalized
composition-factor vector of a nonzero finite left module. The following
are equivalent.

1. A is brick-finite.
2. There exist c,ε>0 such that every two nonzero finite modules Y,X with
   ‖v(Y)−v(X)‖₁<ε satisfy dimₖ Hom_A(Y,X)≥c ℓ(Y)ℓ(X).
3. There is a c>0 such that dimₖ Hom_A(Y,X)≥c ℓ(X)² whenever
   [Y]=[X]≠0.
4. There is a c>0 such that dimₖ End_A(X)≥c ℓ(X)² for every finite X.

In particular the [all-wide criterion](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md)
asks whether pointwise positivity in condition 3 always implies its
uniform quadratic bound. A single algebra with pointwise positivity and
unbounded bricks would disprove the criterion. We prove the equivalences,
including the uniformity, without assuming the conjecture. We use Morita
equivalence to take A basic, so length equals k-dimension.

## Modules with subquadratic Hom

Suppose first that A is brick-discrete, meaning that the bricks of
every bounded dimension form a finite set of isomorphism classes.
Let Yᵢ,Xᵢ be nonzero finite modules of dimensions yᵢ,xᵢ tending to
infinity with

    dim Hom_A(Yᵢ,Xᵢ)/(yᵢxᵢ) → 0.

Pass to a subsequence along which both of the following quantities
converge for each fixed brick B:

    dim Hom_A(B,Xᵢ)/xᵢ,        dim Hom_A(Yᵢ,B)/yᵢ.

There are countably many bricks, and the quantities are bounded for
each B. For arbitrary finite L denote the corresponding upper limits
by f(L),g(L). The class t={L:f(L)=0} is a torsion class, and
F={L:g(L)=0} is a torsion-free class, by left exactness of Hom,
closure under quotients or submodules on the indicated side, and
finite sums. We claim

    t-perp ⊆ F,                                                (1)

where t-perp means the modules receiving no nonzero maps from t.

Every finite object of t-perp is filtered by bricks in t-perp.
Indeed, the kernel and image of a nonzero noninvertible endomorphism
both lie in this submodule-closed class and have smaller length.
If (1) fails, left exactness along such a filtration gives a brick B
in t-perp with g(B)>0. Choose one of least dimension b. Every proper
submodule U of B then satisfies

    dim Hom_A(Yᵢ,U) ≤ b max_C dim Hom_A(Yᵢ,C) = o(yᵢ),

using its brick filtration. The maximum is over bricks C in t-perp of
dimension less than b, with an empty maximum taken as zero.
Brick-discreteness and the minimal choice of B make this a uniform
estimate, also when U varies with i.

The space Vᵢ=Hom_A(Yᵢ,B) has dimension at least a fixed positive
multiple of yᵢ for large i, since the limit at B exists. The affine
cone of nonsurjections in Vᵢ has dimension o(yᵢ). To see this,
parameterize proper submodules of B by closed subvarieties of the
finitely many Grassmannians of its underlying vector space. The base
has dimension at most b², and the fibre of maps landing in a particular
U has the uniform bound just proved. Projectivizing the cone and
choosing a general linear space disjoint from it gives a subspace
V′ᵢ of dimension at least a fixed positive multiple of yᵢ whose every
nonzero element surjects onto B. This is ordinary avoidance by
dimension over the algebraically closed field.

In fact there is a simultaneous surjection Yᵢ → Bʳ with
r≥floor(dim V′ᵢ/b). Suppose r₀ maps already give a surjection onto
r₀ copies of B. Their dual images span a subspace K of dimension r₀b in Yᵢ*.
For each nonzero λ in B*, evaluation v ↦ v*λ is injective on V′ᵢ,
because every nonzero v is onto. Thus the incidence of v*λ in K,
over [λ] in the projective space of B*, has dimension at most r₀b+b−1.
When this is less than dim V′ᵢ some v has dual image disjoint from K.
Adjoining it preserves simultaneous surjectivity by duality. Iteration
gives the claimed bound.

Now f(B)>0, since a nonzero B in t-perp cannot belong to t, and the
limit at B exists. Composition with the surjection just constructed
embeds Hom_A(B,Xᵢ)ʳ in Hom_A(Yᵢ,Xᵢ). Its dimension is bounded below
by a fixed positive multiple of yᵢxᵢ, a contradiction. This proves
(1).

## Brick-finite algebras

If condition 2 fails, choose pairs with v(Yᵢ)−v(Xᵢ) tending to zero
and normalized Hom tending to zero. Replacing each module by a large
finite sum of its copies makes yᵢ and xᵢ tend to infinity without
changing either normalized quantity. For a brick-finite algebra the
torsion pair (t,t-perp) from (1) is functorially finite. Take its
finite generator P and cogenerator N, so t=Fac P and t-perp=Sub N.
The torsion submodule of Xᵢ has dimension at most

    (dim P) dim Hom_A(P,Xᵢ) = o(xᵢ),

and the torsion-free quotient of Yᵢ has dimension at most

    (dim N) dim Hom_A(Yᵢ,N) = o(yᵢ).

The second estimate uses (1). Each bound follows by evaluation or
coevaluation on a basis of the indicated Hom space. Thus nearly all
of Yᵢ is on the torsion side and nearly all of Xᵢ is on the torsion-free
side in the precise sense of these estimates.

A weight θ in the interior of the silting chamber is strictly positive
on nonzero objects of t and strictly negative on nonzero objects of
t-perp. The sign statement is [Asai's chamber description](https://arxiv.org/abs/2604.04505v2).
The absolute values after dividing by length have a positive lower
bound on each nonzero side. One proof uses the finite brick lists:
objects of t-perp have the brick filtrations above, and for t use
image and cokernel of a nonzero noninvertible endomorphism. The
minimum of |θ[B]|/ℓ(B) over the lists is positive. Consequently the
normalized weights of Yᵢ and Xᵢ stay separated by a positive gap,
contrary to v(Yᵢ)−v(Xᵢ) tending to zero. If either side is zero,
the size estimates themselves give the contradiction. This proves 1
implies 2.

Taking equal composition classes gives 3 from 2, and taking Y=X gives 4.
Under 4 every brick has bounded length since its endomorphism ring is k.
The [first brick Brauer–Thrall theorem of Schroll and Treffinger](https://arxiv.org/abs/2004.14221v3)
then gives brick-finiteness. This completes the equivalences.

## The limiting torsion classes in a putative counterexample

For the brick-discrete version of (1), assume the normalized composition
vectors of Yᵢ and Xᵢ also approach each other. Every torsion class u
satisfying left-perp F ⊆ u ⊆ t fails to be functorially finite. If u
were functorially finite, its finite generator would be in t and its
finite cogenerator in F. The two size estimates above would apply to u.
Its chamber signs are uniform even without brick-finiteness of A.
Indeed a chamber weight is the positive combination of the g-vectors
of a support τ-tilting pair, giving on each nonzero side a positive
multiple of the sum of the generator Hom dimensions or of the
cogenerator Hom dimensions in absolute value. Evaluation as above
bounds the length by a fixed constant times that sum. This yields
the same contradiction. The interval is nonempty by (1).

For a least rank-three counterexample to all-wide, take Yᵢ=Xᵢ to be
unbounded finite bricks. The endpoint torsion classes of this interval
must coincide. Otherwise the [rank-three interpolation theorem](2026-11-18-120645-missing-directions-and-finite-rank-maps-between-infinite-bricks.md)
would put a functorially finite class strictly between them. Thus
t and F really are partners, and their common cut corresponds to a
missing real ray. Its weight vanishes on every limit d of the
normalized vectors of the chosen subsequence. To see this, approximate
t from below by the functorially finite torsion classes generated by
finite selections from t, and F similarly from below on the torsion-free
side. There are countably many such classes, since they have finite
sets of brick generators and A is brick-discrete. Choose increasing
exhaustions on both sides. Chamber unit weights for the lower
approximations are weakly negative on d in the limit: the torsion part
of Xᵢ is o(xᵢ) at each fixed approximating class. For the upper
approximations the torsion-free quotient of Yᵢ is o(yᵢ), giving weak
positivity. Every cluster point of either sequence of chamber weights
is a weak separator for (t,F), by the exhaustions and sign on the
opposite side. The rank-three interpolation theorem identifies the
unique such unit direction. Both inequalities therefore hold at it.
This still allows a missing irrational ray.

## Canonical implications

Brick-finiteness is equivalent to the uniform normalized Hom bound,
and to the quadratic endomorphism bound on all finite modules. In
particular the latter holds for every brick-finite corner, improving
the hypotheses of the [corner dimension estimate](../../brick-conjectures/notes/2026-09-29-032206-corner-endomorphisms-and-top-socle-boundaries.md).
The all-wide problem still requires passing from individual nonzero
Hom spaces of equal-class modules to a uniform bound.

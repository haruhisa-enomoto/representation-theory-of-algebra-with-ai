# One finite count without ambient AR–Serre duality

Date: 2026-12-29T09:33:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be an essentially small idempotent-complete extriangulated
category, linear and Hom-finite over a commutative Artinian ring
with bilinear extensions. Count full replete additive subcategories
by the number of present indecomposable isoclasses. Let aₙ,bₙ count
those of size n closed under deflation targets and inflation sources,
respectively. Write Q,S for the two closures, H for the closure
both ways, called the hull, and

    Z=Q(0),       Z′=S(0),       r=|ind Z|=|ind Z′|,

using [partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).

**Theorem.** Suppose C has enough projectives and enough injectives.
For each finite n, if either aₙ or bₙ is finite, both are finite and

    aₙ = bₙ.

If moreover n>r, each hull arising on either side from a finite
closed family of *any* size is functorially finite in C, has
enough projectives and injectives and carries AR–Serre duality.
There is a hull-preserving bijection at all finite sizes.

For this latter conclusion it suffices that only finitely many
hulls admit closed generators of size n on both sides. When r=0,
in particular for exact categories, it even suffices that only
finitely many families of size n be closed both ways.

The first two assertions, including the hull conclusion under
a finite count, only require the following local tests. For each
finite Q-closed T there is a finite contravariant T-module W with

    f a deflation in T    iff    W(f) injective.                    (1)

Require the dual for S-closed families. Enough projectives gives
(1) by taking W=D C(p,−)|T with p projective deflating onto a
generator of T. Lift a projective deflation onto the target of f
and cancel. D denotes Artin duality. A single projective deflation
onto that generator suffices. There is no global finiteness
hypothesis on either boundary.

## The two cases for a hull

Take T finite and Q-closed. Work in mod T, the finite contravariant
modules. Its torsion class of defects is

    V = {coker T(−,f) | f a deflation in T} = {}^⊥W

by (1), with Hom-perpendicular. There are two cases.

**V is functorially finite.** The [theorem on deflations and
first terms](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md) gives the asserted
properties of B=H(T) and a bijection between the closed families
generating B at each finite size, by applying the
[full-hull recursion](2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md)
inside B. In fact this case is equivalent to B having some
finite S-closed generator. That equivalence needs no test (1).

**V fails functorial finiteness.** We prove the following form
of Lemma 2. There are infinitely many pairwise nonisomorphic
indecomposables Xᵢ in B outside Z′ such that

    add(Z′, Xᵢ for i in J) is S-closed for every subset J.          (2)

Work over a local factor of the base where the failure occurs.
Indeed split the finitely many central idempotents on all objects.
Mixed Hom and extension groups vanish, so closures, the test
and functorial finiteness are componentwise. Keep only Z′ in
the other factors. The module W vanishes exactly on Z in T,
by testing 0→a. Hence it is sincere on A=T/[Z], viewed as the
category of projectives of a basic Artin algebra. Its perpendicular
still fails functorial finiteness over A by [removing Z](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra).

Over an algebraically closed field the remaining argument uses
ordinary module quotients. Form the class X of finite left
A-modules N satisfying

    Tor₁ᴬ(Y,N)=0       for every right submodule Y of W.

By [lifting projections on the projective tops](2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md)
there are infinitely many pairwise nonisomorphic indecomposable
Nᵢ in X such that every quotient in X of a sum of them splits.
Use one indecomposable summand of each of the pairwise disjoint
nonzero cokernels there. The argument uses [the two endpoint
weights](2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md)
and the [cogenerator in the Asai argument](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md).
Neither silting theory nor a splitting theorem for triangles is
needed for this route.

**Shorter for the finite-count conclusion.** It suffices to have
arbitrarily long finite lists, while retaining all repetitions
within a list. The [pencil of extensions and trace](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md)
proves this by the snake lemma on ordinary modules, a dimension
count, a determinant and one trace per coordinate. For the weight
and passage to quotients use [one test of the prescribed composition
vector](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md). The [product
argument with flags](2026-12-29-093740-arbitrary-powers-from-one-quotient-over-the-function-field.md)
gives another proof. In either argument the fixed
bound on the dimensions of the Nᵢ bounds the number of repetitions
of any first term in each list. Thus one still gets arbitrarily
long lists after passing to first terms.

By [ordinary quotients for inflation sources](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
the Nᵢ give (2). To spell out the use of (1), view Nᵢ as a
covariant T-module. Realize its minimal presentation by

    Xᵢ ─i→ a ─f→ b,        Nᵢ = im(C(a,−)|T → C(Xᵢ,−)|T).

The Tor condition is exactly injectivity after testing the
minimal differential over A on W. The presentation over T
reduces to the minimal one over A, so (1) makes f a deflation.
Precomposing i by an inflation gives an ordinary quotient still
in X. This proves (2) on sums. The summand and diagonal arguments
in the same note give indecomposability and finite fibers. All
uses of projectives in that note for the ambient category concern
only (1).

Over a general local Artinian ring take the residue algebra
and the central socle of W by the [same two reductions](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra).
Apply the [missing-weight theorem](2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md)
and [splitting and descent](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
to obtain the splitting family of presentations over A. Taking
covariant cokernels gives the needed quotient property by the
[last paragraph of the quotient proof](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#application-to-the-finite-count-problem).
This version gives at least max(ℵ₀, |k|) choices in (2) over
a local base of residue field k. Only infinitude matters here.

## Counting

For n<r both counts vanish and for n=r finite each count is one.
Let n>r. If bₙ is finite, selecting n−r indices in (2) excludes
the second case for every finite Q-closed input. Thus the first
case injects the size-n Q-side into the size-n S-side, making
aₙ finite. Reverse the argument. Now only the first case occurs
on either side, so the bijections in individual hulls give the
result for all sizes. Start dually if aₙ is finite.

With enough projectives and injectives,
[matching the subsets](2026-12-29-080151-matching-families-for-which-every-subset-is-closed.md)
turns (2) into infinitely many distinct shared hulls with both
generator sizes n, after discarding at most r indices. When r=0
these subsets themselves are closed both ways. This proves the
refinements.

The [Kronecker preprojectives](2026-12-27-154317-kronecker-preprojective-finite-size-failure.md)
still rule out dropping all hypotheses beyond the ambient
additive and extriangulated ones, even in an exact category.

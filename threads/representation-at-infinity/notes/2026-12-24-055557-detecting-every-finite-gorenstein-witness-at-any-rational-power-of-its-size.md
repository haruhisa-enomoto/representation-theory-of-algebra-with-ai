# A single object can detect every finite witness with any rational power of its size

Date: 2026-12-24T05:55:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use finite left modules over k, where k is any field. Put

    D=Dᵇ(A-mod),     q:D→T=D/thick(A⊕DA).

Write H for a k-linear covariant homological functor on T with
finite-dimensional values. For objects G,X in T define

    m(N) = min { dim H(X) : dim H(G)=N }        (N≥1),

with value ∞ if there is no such H. Equivalently use
H=Hom_T(qU,−) for finite Gorenstein-projectives U, by the
[finite-value theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md). Thus m is
intrinsic to the ordinary triangulated category with the indicated
pair. For shifted module representatives on the target, these
are ordinary stable Hom tests. Every object of T has a module
representative.

## 1. The result

**Theorem.** For every rational 0≤α≤1 there exist a connected split
basic finite-dimensional A with three simples and objects G,X as
above such that G generates T, G≅G[1], X≅X[1], and

    2 N^α ≤ m(N) ≤ C N^α              for every positive integer N.     (1)

Both little and big finitistic dimensions on both sides are ≤2
and the radical has sixth power zero.

In fact the same minimum bounds hold uniformly on sufficiently
long **exact finite windows**. Fix lifts G₀,X₀ to D. Use bounded
minimal complexes P of finite projectives with

    H^i(P)=H^{−i}(Hom_A(P,A))=0       for |i|≤b.

In the definition of m replace the two dimensions by those of
Hom_D(P,G₀) and Hom_D(P,X₀). For all b≥b₀ and every N≥1 the
minimum so obtained satisfies (1), with b₀ independent of N.
We can even arrange equality of this minimum with m(N).

Consequently if α<1 then X detects every nonzero finite-valued
homological functor, while X does not generate T. There is a
normalized limit with value one at G and zero at all shifts of X.
It comes from actual finite Gorenstein-projectives. At integer
resolution, by contrast, even tests of order o(N^α) at X are
impossible within exact windows. The
[integer record](2026-12-24-055354-exact-windows-and-ranks-with-prescribed-error-in-a-dg-quotient.md) retains this distinction.
In the quotient T/thick(X) there is no nonzero finite-valued
homological functor and no nonzero exact-window rank, although the
face measuring small relative error is nonzero. For this last
comparison the windows in D require exactness also at the shifts
of X₀.

## 2. A general way to prescribe the two dimensions

Let R be a finitely presented unital k-algebra with idempotent p,
admitting a nonzero finite-dimensional module. Apply the
[three-simple construction](2026-12-24-042029-three-simples-arbitrary-relations-and-failure-of-both-numerical-approximation-tests.md). In its
notation take G=P, the common image of the three inflated stalk
projectives after inverting the marks. There is a unital map

    Rᵒᵖ → End_T(G).

Use p also for its image. The periodicity G→G[1] intertwines p
with p[1]. Indeed in the differential presentation the isomorphism
on each stalk projective comes from the disk sequence, natural for
all maps of stalk projectives. It therefore respects products,
sums and the inverted marks. Put X=cone(1−p), so X too is periodic
by the triangle axiom. Exactness then gives

    dim H(X) = 2 rank H(p).                                             (2)

The same formula holds for contravariant functors. In fact
the possible dimension pairs for H are **exactly**

    (dim V, 2 dim pV)             for finite left R-modules V.          (3)

The forward implication follows by dualizing H(G). For the reverse,
give the extra free generators of the construction value zero
and take the local diagram Z on V, with identity marks. Fold its
finite injective resolution over the three-level algebra Γ into
a differential module Y over E=Γ[ε]/(ε²). The
[differential calculation](2026-12-24-022738-three-ways-that-projectives-and-injectives-can-fail-to-generate.md#3-differential-modules)
gives an object in W^{⊥₁}, W=thick(E⊕DE⊕L), with homology Z.
In T≃Dᵇ(E-mod)/thick(W) the functor Hom_T(−,qY) is pointwise
finite and on the stalk projectives is exactly evaluation on Z.
Indeed the [approximation formula](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md)
gives maps into Y modulo injectives. These are homotopy classes,
so give its homology at the corresponding vertices, naturally for
the arrows. Dualizing this functor gives (3). This argument uses
the [comparison without new vertices](2026-12-24-041804-building-the-approximation-problem-into-the-algebra-without-a-new-vertex.md)
for T and the size assertions on A.

We justify the uniform window assertion for any such R,p.
Every pair (3) occurs on a bounded P in every radius by truncating
a totally acyclic finite-term projective complex representing H
as in the finite-value theorem. Preserve the window for each test
as well as the requested exactness on both sides. Conversely,
if pairs outside (3) occurred for unbounded b, take a sequence of
those P with b tending to infinity. The ordinary ultraproduct
of the Hom_D(P,−) gives a homological functor on T to families
of finite spaces modulo equality on a large set as in the
[four tests](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md#4-exact-finite-diagrams-and-examples).
Arbitrary growth of the spaces is allowed here. The action of
Rᵒᵖ at G satisfies its finite presentation simultaneously on a
large set, and (2) is an ordinary integer equality there by
exactness and periodicity. A word expression, allowing sums,
for p also agrees there. Duality on the components therefore
gives (3) on a large set, a contradiction. No bound on the
dimension of a potential counterexample was used.

## 3. A projector of bounded positive rank

Use the two polynomials on units x,y and a further letter z

    D₁=yx²y⁻¹−x³,         D₂=([x,yxy⁻¹]−1)z−1,

where [a,b]=aba⁻¹b⁻¹. By the
[bounded error construction](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#1-forcing-a-nonzero-subspace-with-a-bounded-error),
using the permutation argument of serre_proof, these cannot
both vanish on a nonzero finite-dimensional space over **any**
field. But on every such space one can choose the letters so
both ranks are ≤32. This uses the finite group obstruction after
reduction to a finite field, and two permutations with respectively
two and three cycles whose cube and square agree before joining
the cycles.

Define the finitely presented algebra B by adjoining to these
letters, with inverses for x,y, an idempotent e and expressions

    D_i=r_i e l_i           (i=1,2)

using four new letters. On any nonzero finite B-module e has
positive rank. Conversely in every dimension m≥1 we can make it
have rank at most 32. Choose a projection of rank min(32,m)
and factor both errors through it. This also gives an immediate
proof of (1) at α=0 with R=B and p=e. For α=1 use p=1.

## 4. Commuting copies give all rational exponents

Write α=1−t/d with integers 1≤t<d. Use R=B^{⊗d} over k and
let e_j be e in the j-th place. Take the idempotent

    p=1−∏_{|I|=t} (1−∏_{j∈I} e_j),

where I runs through subsets of {1,…,d}. It projects onto the
sum of the images of the indicated products of commuting idempotents.

Pass to an algebraic closure for a lower bound and take a composition
series of the finite-dimensional module. Taking the image of an
idempotent is exact as a vector space functor. Each simple factor
is a tensor of finite-dimensional simples for the d copies of B.
Indeed choose a simple submodule for the first copy. The other
copies generate the entire module from it, so it is isotypic
semisimple over the first copy. The endomorphism division algebra
of that simple is the field by algebraic closedness. Its multiplicity
space carries a simple action of the remaining copies, and one
iterates.

On such a factor of dimension n=∏ m_j, choose I of size t with
the smallest m_j. Then ∏_{j∈I} m_j ≤ n^{t/d}. The image of
the corresponding product has dimension at least

    ∏_{j∉I} m_j ≥ n^{1−t/d},

by the positive ranks of Section 3. Summing on the composition
series gives at least N^α by subadditivity of the power. Thus (2)
gives the lower bound.

For the upper bound take a tensor of d modules of common
dimension m with e-rank ≤32. The required rank is at most

    binom(d,t) 32^t m^{d−t}.

This proves the upper bound for N=m^d. For arbitrary N use the
base 2^d expansion. Take at most 2^d−1 copies of the construction
with m=2^j at each place j. The sum of the upper bounds is
O(N^α) by the geometric series since α>0. All these modules
are defined over k. This proves (1) in every dimension.

Finally scale the attaining ranks by 1/N. Sizes at each fixed
object are bounded by a fixed multiple of the size at G since it
is a periodic generator. Taking an ultralimit as N→∞ for α<1
gives the claimed rank vanishing on X. A zero on X propagates
through thick(X) by periodicity, so G cannot belong to it. Actual
vanishing in a sufficiently long exact window forces value zero
on G by (3), hence zero limiting rank everywhere by generation.
This proves the last assertions of Section 1.

# Relative self-extensions as the self-extensions of one module

Date: 2026-12-26T16:23:15+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let P be an exact functor on modules. A deformation of M can become
trivial under P. Consider the relative groups measuring both the
kernel and the failure of surjectivity of

    Ext*(M,M) → Ext*(P M,P M).

Can these groups be realized as the positive self-extensions of
a brick? We give such a realization, with any prescribed positive
suspension. An automorphism of the algebra fixing the brick multiplies
all the relative classes by the same chosen scalar. There is also a
formula for lifting extensions of functors, and a bound on the regular
dual. Each is relevant to the application in §5.

Forgetting to a line gives a suspension of the reduced self-Ext. For
earlier suspensions and their different behavior in the singularity
category see [ordinary mapping cones and suspensions](2026-12-10-094016-smash-products-mapping-cones-and-cofibration-fibration-koszul-duality-on-module-pairs.md).
[Two evaluations](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#1-remove-the-identity)
already used the case of a line to remove the scalar identity in a
mixed Ext group. The additional structure here is a weight on a
whole self-extension algebra, with control over the degree cost to
the regular module. We do not assert a suspension formula for the
whole singular category.

## 1. The relative groups

Use finite left modules over finite-dimensional algebras over any
field k. Write [U,V] for the graded Ext groups, O(U,V) for RHom,
and top for the greatest degree of nonzero cohomology, −∞ on zero.
Fix a k-linear exact P:R-mod→S-mod, an R-module M and n≥1. Put

    K_P(M) = fib( O_R(M,M) → O_S(P M,P M) ).

One model uses a projective resolution of M. For the second Hom,
precompose with a comparison from a resolution of P M to the image
of the first resolution. Choices are homotopic. In particular

    0 → coker [P]^{j−1} → Hʲ K_P(M) → ker [P]ʲ → 0,

where [P] denotes the map on self-Ext. Taking P to be evaluation
at an idempotent e with dim eM=1 gives the reduced groups
[M,M]/k·1. This follows since [P] is then a surjection onto k.

**Theorem.** There is an ordinary diagram algebra Γ with a module
X satisfying

    [X,X] = k ⊕ (H* K_P(M))[−n]                                        (1)

as graded algebras, with square-zero second summand. Here [−n]
raises degrees by n. For every λ∈k* there is an automorphism
of the diagram category, given by rescaling one arrow summand,
fixing X and acting by λ on the second summand. For the bounds

    a ≥ top [M,M],               h ≥ top [M,R],
    b ≥ top [P M,S⊕P R],

all chosen nonnegative, we have

    top [X,Γ] ≤ max( a+1, h+n, b+n+1 ).                                 (2)

The formula (1) requires no bounds. For any p>0, a p-extension
of the identity functor on R-mod whose image under composition
with P is zero in Extᵖ(P,P) gives a (p+n−1)-extension between
the two arrow summands of Γ. Its contribution to (1) maps to
the value of the original p-extension at M in ker [P]ᵖ. All
functor extensions here are in the category of exact functors.

## 2. The two terms of the relative calculation

We spell out the algebras. First consider modules over B given by

    V₀ → V₁ → ⋯ → V_{n−1},      P V_{n−1} → W,

with consecutive composites zero, applying P to the preceding map
at the last step. The V_i are R-modules and W is an S-module.
This is an ordinary algebra, with diagonal R,…,R,S, copies of R
on the first subdiagonal up to the last arrow and P R there, all
products of two off-diagonal entries zero. Denote stalks by S_i
and disks by D_i. For i=n−1 the disk on V has terms V and P V
with last comparison the identity. Set

    H(V)=S₀ V,                 G(V)=D_{n−1} V.

The reason for these choices is the calculation

    O_B(H M, G N) ≃ fib( O_R(M,N) → O_S(P M,P N) )[1−n].                (3)

Indeed S₀ M has the exact resolution by disks and the last stalk

    0 → S_n(P M) → D_{n−1} M → ⋯ → D₀ M → H M → 0.                       (4)

Each disk functor and S_n is exact and preserves projectives, by
the adjunctions to evaluation. Mapping into G N has just two
contributing columns, at n−1 and n. They give the indicated
map induced by P. To see the map even when P does not preserve
projectives, take first the short sequence at n−1 and lift the
last inclusion using the same comparison of resolutions as in §1.
Every earlier short sequence has zero disk contribution, shifting
the fibre up by one. This proves (3).

The same argument on the target S_{n−1} N gives O_R(M,N)[1−n],
with the map induced by G N→S_{n−1} N the projection of the fibre.
The earlier target disks D_i N for i<n−1 give zero since the
two adjacent contributions are identical with identity differential.
Into S_n W one gets O_S(P M,W)[−n]. Into H N one gets O_R(M,N).
In particular

    top [H M,B] ≤ max(h+n−1,b+n).

### Classes on the functors themselves

The calculation also applies to functors in place of modules.
Equivalently use B–R, R–R and S–R bimodules with their extra
right action. Under the exact functor and bimodule correspondence
the same Ext groups are computed in the whole bimodule category,
by [the right-projective resolution argument](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#proof-of-1-2-and-4).
Apply (3) with M=N the regular bimodule and P acting on the left.
The induced map between the two columns is composition with P,
because it applies P to the terms and maps of any representing
extension. This proves the asserted lifting to Ext^{p+n−1}(H,G).
After evaluation at M the image in [M,M]ᵖ is the original
extension evaluated at M. For instance project to S_{n−1} and
use the first n−1 steps of (4) to identify the extension with the
one before lifting. These steps and this projection commute with
evaluation, which is exact on sequences in the exact functor category.

For the important case P(V)=eV valued in vector spaces, every
positive-degree extension lifts. Here is a direct prescription.
Write a given p-extension of the identity as

    0 → Id → E_{p−1} → ⋯ → E₀ → Id → 0.

Apply S_{n−1}. At the left end replace S_{n−1} Id by G. At the
adjacent term put E_{p−1} in position n−1, P in position n, and
use a retraction P E_{p−1}→P of the given inclusion as the arrow.
There is such a natural retraction. The cokernel of P→P E_{p−1} is itself an exact
vector-space-valued functor, represented by a projective right
R-module. Use zero at position n for all later terms. This gives
an extension from S_{n−1} to G, exact at each position. Splice
with the first n−1 steps of (4). For p>1 any choice gives the
same class, since Ext^{>0}(P,P)=0 in this case. Indeed the term
preceding the kernel in the fibre sequence is Ext^{p−1}(P,P),
so for p=1 different splittings can still differ by a degree-zero
term before evaluation. We need only the prescribed image. At a
module on which P reads a line the image determines the relative
class uniquely also for p=1.

## 3. Realizing the fibre as self-extensions

For use as the source take the ordinary one-point coextension A
of R by the k-dual of M. Write its modules as

    (V,U, v:V→M⊗ₖU),      U a vector space.

Let r be restriction to V and L=(M,k,1). The functor of maps
into L is dual evaluation at U. Hence L is an exceptional
injective with r L=M. We use the one-point coextension to give M
an exceptional source for (3).

For the bound on L let T be the simple projective at the new
sink. We have 0→T→L→(M,0)→0. A projective resolution Q of M
gives a termwise exact sequence of complexes

    0 → T⊗ₖ(Dₖ M⊗_R Q) → A f⊗_R Q → (Q,0) → 0.

Here f is the idempotent of the original R-block. The middle
term is induction by the old projective columns of A, with entries Q and Dₖ M⊗_R Q. The first two terms are
bounded above complexes of projectives. Mapping the resulting
triangle to the regular module tests O_R(M,R) and copies of
Dₖ(Dₖ M⊗_R Q)=O_R(M,M), the latter shifted up by one for the
bound. Thus top [L,A]≤max(h,a+1).

Take Γ to be the algebra of one arrow with functor

    F = G r ⊕ H r : A-mod → B-mod.

Let X be (L, G M, (1,0)). Its defining exact sequence is

    0 → J_B H M → J_A L → X → 0,                                        (5)

where J denotes induction at the indicated block. Indeed the
structure map projects G M⊕H M onto G M. Mapping (5) to X gives
the map from [L,L]=k to [H M,G M], which is zero since X ignores
the second summand. This gives (1) by (3). The extra classes all
factor through X→J_B H M[1] followed by maps through J_B G M→X.
This last map lifts to J_A L by inclusion of the first summand.
Thus every product of two extra classes vanishes. Replacing the
second comparison by λ times itself acts on these extensions by
precomposing on H M with λ, as can also be read from (5).

For the regular bound use the same sequence. The first test is
[L,A]. The other term, costing one degree, tests H M against B,
G R and H R, since r A=R. Section 2 gives (2). The functor class
of §2 can now be precomposed with r. At L it gives the same
value, so its connecting class through (5) is the stated
relative self-extension.

## 4. Odd spheres and fields with a unit of infinite order

Assume henceforth that dim eM=1, that [M,M] has just two lines
in degrees 0 and a≥2, and that top [M,R]≤a−1. Suppose also
that a self-extension of the identity functor in degree a
evaluates nontrivially on M. Use P(V)=eV. Choose n≥2 so that

    d=a+n−1  is even.

The least choice is two for a odd and three for a even. By (1)
the suspended diagram X is a (d+1)-sphere. Since b=0, (2)
gives top [X,Γ]≤d. Here each of a+1, (a−1)+n and n+1 is at
most d. This is the reason for using at least two suspensions.

The arrow is G r⊕H r. Let A_λ act as 1 on G r and λ on H r.
Use the extension of §2 in the off-diagonal from H r to G r
to define c in Extᵈ(F,F). Its evaluation gives precisely the
nonzero class in (1). Now replace the module categories by
d-periodic complexes on the two sides. Use the exact functor
with the cycle property given by

    t ↦ A_λ t + c

in the [construction by disks](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#2-constructing-a-lift).
In the [affine criterion](2026-12-26-162315-affine-changes-of-a-period-and-the-action-on-the-last-extension.md#5-scalar-and-nonscalar-changes)
the isomorphism u is the identity. Thus the stalk of X is
exceptional if and only if all the quantum integers

    1+λ+⋯+λ^{m−1},     m≥1,

are nonzero. This holds over every field with a unit λ of infinite
order and also for λ=1 in characteristic zero. Its d-th syzygy
violates ARC by the same criterion and the regular bound just
proved. All categories are ordinary module categories. The proof
of this application needs only the elementary bound on the first
d projectives, not the calculation on the whole singular category.

This uses a lift as a self-extension of the identity. The earlier
[two-evaluation result](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md)
does not require that hypothesis and gives the same syzygy index
when a is odd. The present conclusion identifies a general operation
and an action on the resulting self-extensions.

## 5. Getting the lift from the diagram, including for two circles

There is a direct way to meet the extension hypothesis. For a
quiver of exact functors write R for its diagram algebra, r_i for
restriction and J_i for induction. The presentation of a diagram
by its entries is natural. It gives a short exact sequence of
exact endofunctors

    0 → ⊕_{f:i→j} J_j F_f r_i → ⊕_i J_i r_i → Id → 0.                   (6)

Given a p-extension of F_f by itself, precompose it with r_i and
postcompose with J_j. Pull back at the right end by projection
from the first sum of (6) onto that arrow. Push out at the left
end by the natural transformation J_j F_f r_i→Id given by the
structure map at f. Splice with (6). This gives a (p+1)-extension
of the identity. Pullbacks and pushouts here remain exact functors
since the relevant terms are extensions of exact functors.
Evaluation on a diagram gives exactly the connecting class from
the arrow in (6). Thus *any* top class supplied by the arrow
construction of [the period criterion](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#5-when-does-changing-periods-give-an-exceptional-object)
is lifted by this recipe. For the join this is also a consequence
of [the earlier characteristic map theorem](../CLAIMS.md#28-the-exact-hochschild-characteristic-image-on-a-join).

In particular take the ordinary diagram of the two exterior tensor
functors on two circle modules M₁,M₂ with positive regular Ext zero.
Suppose one first extension comes from a self-extension of the
identity and M₁ has a line. The calculation in
[§7](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#7-tensor-products-and-the-characteristic-zero-arc-example)
before passing to periodic complexes works in every characteristic.
It gives a module M over the diagram algebra R with

    [M,M]=k in degrees 0 and 3 only,       top [M,R]≤2.

Take the line at the first end. The exterior product on the arrow
lifts the top class by (6). Now §4 applies with a=3,n=2,d=4.
For the Kronecker module over any field with an infinite-order
unit q use the twist b↦q b at the point (1,1), and the derivation
b↦b, a↦0. The sequence in [the input calculation](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#starting-with-two-arrows)
now advances s to qs, so the points starting at s=1 remain distinct.
The derivation gives a nonsplit extension since a is unchanged
and b varies on the two equal lines. This provides both circles.
The same proof works on [an acyclic orientation of a cycle](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#any-acyclic-orientation-of-a-cycle).

To compare the two proofs, in characteristic zero one can translate
the period directly on the original diagram, with d=2. In positive
characteristic that fails at the p-th power. The extra construction
in §§1–4 gives the fundamental class its own scalar action and
raises its degree from three to five, so that the new even period
is four. The top regular degree is at most four. This separation
of degrees, together with the scalar action, is what the application
uses from relative self-extensions.

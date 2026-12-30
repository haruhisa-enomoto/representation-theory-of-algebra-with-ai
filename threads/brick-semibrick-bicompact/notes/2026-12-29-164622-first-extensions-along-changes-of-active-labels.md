# The first extension graph along changes of maximal active lists

Date: 2026-12-29T16:46:22+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the constant-size sequence](2026-12-29-164622-orienting-changes-of-active-labels-at-the-two-slopes.md). At a positive
change denote the two maximal lists before and after by 𝒫,𝒩 and
𝒫′,𝒩. Write C for the wide category at this change with ordinary
simples P_i∈𝒫 and R∈f. Its restricted pair is denoted by (t₀,f₀).
In the tilted heart at t₀ the simples are P′_j∈𝒫′ and M[1],
with M∈f₀. The dual results hold at a negative change.

## A matrix comparison

Use [P_i],[R] and [P′_j],[M] in that order as bases in C.
The two change-of-basis matrices, with columns giving the
new basis elements, have the forms

    G = (D  c),          G⁻¹ = (K  −a),
        (b  e)                 (−m  ℓ)

where all letters denote nonnegative integer matrices, including
the scalars e,ℓ. In fact e,ℓ are positive, and

    |det D|=ℓ,          |det K|=e,          DK=1+c m.

These assertions follow from composition multiplicities in C and
in the tilted heart, the latter using the negative class −[M]
and the fact that R[1] belongs to the tilted heart. The module
M has R as a submodule, by the simple list in C and Hom(t,f)=0.
The object R[1] has M[1] as a simple quotient. The determinant
formulas use complementary minors and unimodularity.

In particular one can match the P′_j bijectively with ordinary
simple factors P_i of them. Independently one can match the P_i
bijectively with tilted simple factors P′_j of them. The
unmodified objects are matched with themselves in both cases.
The entry m_i is positive exactly when P_i changes, since
otherwise a filtration by the P′_j alone in the tilted heart
would be an ordinary filtration and P_i is simple in C.

Any changed P_i is the target of a proper epimorphism from
some P′_j. For such an epimorphism the kernel belongs to f₀.
Indeed it is a proper submodule of a positive label. In
particular there is a nonzero element of Ext¹_C(P_i,M), since
every nonzero object of f₀ maps to M by taking a simple
quotient after shifting. The epimorphism kills this product
under pullback since Ext¹_C(P′_j,M)=0 by the tilted simple list.

## Maps to an unchanged opposite label

For U∈𝒩 let L∈C represent Hom(−,U) on C with evaluation
h:L→U. Existence uses left exactness and the finite module
description of C. Then L∈f₀ since Hom(t,U)=0. Also L≠0 iff
Hom(R,U)≠0, since any simple subobject of L must be R.

For Z∈C the map

    Ext¹_C(Z,L) → Ext¹(Z,U)

is injective. A splitting after pushout along h gives an
extension of h to the original middle term, hence a retraction
onto L by representability. In particular for Z a member of
𝒫 or 𝒫′, the source has dimension at most one since Z,U are
orthogonal bricks. This last bound follows immediately by
comparing nonzero extension classes by the oriented equal-class
test, or from the
[mixed-products theorem](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md).

For every nonzero summand L₀ of L, one has Ext¹_C(P_i,L₀)≠0
for at least one i. To see this, take a t₀-object T of smallest
ordinary length in C with R as a simple factor. Such an object
exists by the definition of C. It has a submodule R, since
quotienting by any different simple submodule would preserve
both conditions. Now every simple factor of T/R belongs to 𝒫.
The embedding R→L₀ cannot extend to T by the signs at the
strict cut, proving Ext¹_C(T/R,L₀)≠0, as required.

Thus L is multiplicity free, with distinct indecomposable
summands using disjoint nonempty sets of adjacent P_i in the
graph of Ext¹(P_i,U). If Hom(M,U)=0 these summands also use
disjoint nonempty sets of adjacent P′_j in the new graph.
Indeed a simple subobject of L₀[1] in the tilted heart must be
ordinary in this case. In particular if |𝒫|+|𝒩|=n−1 then
at least one U has L≠0: otherwise R,𝒫,𝒩 would give a
semibrick of size n in K since Hom(U,R)=0 by slopes. This is
impossible by [simultaneous stability](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md#preliminaries)
as the labels are long.

## Disjoint kernels of restriction and pushout

Independently of how the list changes, take an opposite orthogonal
pair P,U at any mixed point. Suppose X is a positive and Y a
negative with ordinary exact sequences

    0 → D → X → P → 0,        0 → U → Y → E → 0.

Inside Ext¹(P,U) the two subspaces

    ker(Ext¹(P,U)→Ext¹(X,U)) ≅ Hom(D,U),
    ker(Ext¹(P,U)→Ext¹(P,Y)) ≅ Hom(P,E)

have zero intersection. Indeed a common class gives a pushout
along D→U equal to a pullback along P→E. The resulting morphism
of extensions gives a map X→Y extending the first arrow and
inducing the second. This map must be zero by the strict pair.

Thus if Ext¹(P,U) is nonzero, at least one of the two operations
preserves its generator. In the proper case a nonzero Hom(D,U)
requires p(P)>p(X)+p(U) unless D≅U. In fact D belongs to f
and a nonzero map to the negative U has f-image of absolute
weight at least p(U), strictly greater if proper. Dually
Hom(P,E)≠0 requires p(U)>p(Y)+p(P) unless E≅P.

If Hom(U,X)=Hom(Y,P)=0 then Hom(Y,X)=0 too. Any such map
would factor from E in t to D in f. In particular enlargements
on opposite sides, each separately compatible with the old
maxima on the other side, remain compatible with each other.

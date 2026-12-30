# A tied square-zero source action with a scalar low target

Date: 2026-11-18T15:16:38+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

In an E-finite raw (3,2) projective orthant the common source must
generate the whole three-dimensional spoke from a general vector
if the orthant is to contain unbounded indecomposable presiltings.
Here E-finite means full integral coverage over an algebraically
closed field. This result concerns all effective actions at all
endpoints and between the leaves.

By the [source-radical reduction](2026-11-18-151420-source-radical-actions-on-three-maps-and-two-maps.md),
a remaining two-dimensional cyclic span at the high spoke has
a single square-zero source operator tied to the low spoke,
ineffective high-to-low changes and a scalar low target. Write
the high maps A,D,F:V→Y and low maps C,G:V→Z. The source adds
A t,C t to F,G simultaneously for arbitrary t∈Endₖ(V).
The high basis h₁,h₂,h₃ is adapted so the source radical sends
h₁ to h₃. The remote radical on H/k h₃ carries the top layer
to the second one. At the high target take T with T h₁=h₂ and
T h₂=η h₃, T h₃=0, choosing T with η≠0 whenever any radical
operator is nonzero on h₂. Adjusting h₂ and scaling the high
and low coordinates gives these forms. Write W for the effective
maps from the low to the high coefficient space.

We give all remaining normal forms. The available basis changes
are actual projective term changes. They can be restricted to the
generic rank strata inside an open presilting orbit. Independent
bases on the surviving spaces preserve the displayed identity,
inclusion and quotient maps. The reconstructions use integral
linear sums of the auxiliary dimensions and send every nonzero
block to a nonzero original projective class. Hence a Dynkin
normal form bounds sizes directly and an affine normal form does
so under coverage by the [null-root argument](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md).

## A regular nilpotent at the high target

Scale so η=1. The exact high changes include

    D ↦ D+sA,       F ↦ F+sD+t'A

with independent s,t'∈Endₖ(Y). When A is injective they kill
both D and F. The low pair alone with the tied source nilpotent
is finite in generic sizes: for surjective C it removes G, and
for injective C only a single map to Z/im C remains. Any change
to F in this low reduction is re-zeroed at the high target.

Suppose A is surjective and C injective. Write Z=V⊕Z' using C
and kill the V-component of G by the tied source change. Denote
the remaining map by g:V→Z'. A target shear Z'→V creates a
component u g in G. Re-zeroing it by the tied source change
adds −A u g to F, leaving g and all other rows fixed. Since
A is surjective this adds any multiple of g to the bottom high
row. Thus the reduced data admit the cyclic high Jordan changes
and one ordinary low map with an effective low-to-high bottom
change. These are precisely the changes in the [(3,1) cyclic
normal form](2026-11-18-145847-three-projective-maps-on-one-arm-and-one-on-the-other.md).
They preserve the surjective rank of A. Restore Z=V⊕Z' in each
auxiliary summand.

It remains to take A and C both surjective. If a=(A,C) is
surjective onto Y⊕Z, the tied source change kills b=(F,G).
The remaining D↦D+sA can be used freely by re-zeroing b.
We have two kernels and one map ker A→V/ker A, which is the
finite [two-subspace calculation](2026-11-18-145656-two-double-edges-at-three-projective-labels.md).
Otherwise a is generically injective. Identify its image as

    S=X₁⊕X₂⊕U_diagonal,        Y=X₁⊕U,       Z=X₂⊕U.

The tied change leaves β:S→(Y⊕Z)/S=U, using high minus low
on the two U components. Normalize D to zero on X₁⊕U by sA.
It remains d:X₂→Y with components d₁:X₂→X₁ and dᵤ:X₂→U.
The independent t'A clears β on X₁⊕U. On X₂ write its remaining
component as f:X₂→U.

For arbitrary p:U→X₂ change the source by adding p(u) to x₂,
and undo its effect on a by the low basis shear subtracting
p(u) from the low X₂-coordinate. This low shear acts trivially
on the quotient U. The complementary high middle entries on U
are now d p. Kill them with the high s supported on U and equal
to −d p there. On X₂, D still equals d, and the corresponding
sD change to F projects to −dᵤ p dᵤ. Re-zero β on X₁⊕U with t'A.
Thus the available changes include

    f ↦ f−dᵤ p dᵤ,

fixing d₁,dᵤ. On the generic rank locus dᵤ has maximal rank.
For injective dᵤ split U=X₂⊕U' and remove the X₂ component
of f. Only maps X₂→U', X₂→X₁ remain. For surjective dᵤ split
X₂=X₂'⊕U and remove f on U. The remaining maps are X₂'→U,
X₂'→X₁ and U→X₁. These give a Dynkin graph or a simple affine
triangle, as required.

## A radical that kills the middle high layer

Assume η=0 for every choice. The effective high radical consists
of the maps from the top high line into a subspace of span(h₂,h₃)
containing h₂. Thus it supplies either the single change D↦D+sA
or both independent changes D↦D+sA, F↦F+t'A.

We record the shape of W. For the low basis u₁,u₂ with n u₁=u₂,
an intertwiner sends u₁ to a h₁+b h₂+c h₃ and u₂ to a h₃.
If some a≠0, composition with T gives a pure nonzero change
from the top low coefficient to h₂. If all a vanish, every
available change already has the pure form from the top low
coefficient to b h₂+c h₃.

There must be a nonzero W. Indeed take dim V=dim Z=2 and dim Y=1,
with C invertible. Normalize C to the identity and G to zero
using the tied change. When W=0, a chart equivalence after this
normalization allows only the ordinary source bases on the high
entries, since any effective nilpotent source part would produce a
nonzero G and the low target is scalar. The high target radical kills
its whole lower plane. A generic high plane meets this plane in a
varying line fixed by all remote changes, so the normalized chart
has no open orbit. This contradicts coverage.

First suppose the high radical has two independent changes. Choose
a pure nonzero W-change, adding b uC,c uC to D,F, with (b,c)≠(0,0).
For injective C normalize G to have values in Z' as above. The pure
change kills freely the high component along the line (b,c) on all
of V. On the other component a high radical change still adds sA
freely, re-zeroing the deleted component when needed. Thus one
ordinary high map A with a second high row modulo sA and one ordinary
low map to Z' remain. They are the two-subspace calculation. For
surjective C and injective A, the two high changes kill D,F;
kill G and re-zero F.

If A,C are surjective use the preceding joint-rank split. For
surjective joint a the same two-subspace bound applies. Otherwise
use X₁,X₂,U,d,β as before, with β on X₁⊕U cleared by t'A.
The pure change from W with u zero on the low U and arbitrary
on X₂ adds b u to d and c pr_U u to f=β|X₂. For b≠0 remove
all of d; only X₂→U remains. For b=0 remove f; only
X₂→X₁⊕U remains. This proves the bound for a two-dimensional
high radical.

Finally suppose the only high radical change is D↦D+sA, fixing F.
If W contains a pure change (b,c) with c≠0, injective C again
permits free removal of the F component, leaving D−(b/c)F as a
single second high row with change sA. For surjective C, first
consider injective A. Kill G by the tied source change and D
at the high target. Put P=ker C and V=P⊕Z by a section of C.
The pure W-change kills F on the complementary Z, re-zeroing D.
Source changes with image in P remove the A(P) component of F
on P and keep G zero. Thus only maps P→Z and P→Y/im A remain
besides the prescribed identities, giving a Dynkin graph.

For surjective A,C the surjective joint case again gives the
two-subspace bound. In the injective joint case use the same
X₁,X₂,U, normalize D to d on X₂ and retain β:S→U. A pure W
change supported on the low U kills β on U, using c≠0. Correct
its effect on the complementary entries of D by sA, which fixes
β. A W change supported on X₂ removes all of d if b≠0, or all
of β|X₂ if b=0. In the first case there remain X₁→U and X₂→U.
In the second there remain X₂→X₁, X₂→U and X₁→U. Again all
graphs are Dynkin or affine.

If no pure W change has c≠0 and all W maps have a=0, the only
changes between leaves add multiples of C to D. At one copy of
each label A,C are generically nonzero. The scalar expression
F/A−G/C is invariant under every effective change and is
nonconstant, contradicting coverage. In the remaining case take
an intertwiner j with a≠0. Use j(u₁),T j(u₁),j(u₂) as the
three high basis vectors. They are independent and preserve the
two specified nilpotent forms. The change j adds the pair (C,G)
to (A,F) with one arbitrary matrix, fixes D, and induces the
parabolic group on the two target multiplicity spaces. The
composition Tj also adds arbitrary multiples of C to D alone.
Together with sA these changes kill all of D when a=(A,C)
is injective. Only the [two identified double spokes with tied
source Jordan](2026-11-18-145656-two-double-edges-at-three-projective-labels.md) remain. At surjective a the tied change kills F,G,
and one may kill D on a complement of ker a by sA and the pure
C change. Only an ordinary map ker a→Y remains after restoring
the joint identities. This finishes the last scalar-low-target
case and proves the theorem.

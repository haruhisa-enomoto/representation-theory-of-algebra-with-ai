# A finite partial order between the two maximal lists

Date: 2026-12-29T13:57:25+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the nonempty lists 𝒩, 𝒫=𝒫(𝒩), 𝒱=𝒩(𝒫) of
[the maximal lists note](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md).
Keep the notation D,D₀,H′,W of
[the exact simples](2026-12-29-131434-the-exact-simples-after-removing-the-isolated-positive-list.md).
Write ℬ for the finite list of nonzero U∈D₀ satisfying
[(i) of the decomposition test](2026-12-29-135725-intrinsic-decompositions-retaining-both-orthogonal-endpoints.md), up to isomorphism, and put

    𝒞 = Filt(ℬ ∪ 𝒫)

using ordinary filtrations. No assumption is made on W besides
those in the cited notes.

## An order and ordinary filtrations

On ℬ define U≤V by Hom(U,V)≠0. This is a partial order, and every
composite of nonzero maps along such a chain is nonzero. Indeed
the cokernel of each map lies in t by (ii) of the decomposition
test. A following nonzero map to a member of f cannot kill the
image. The strict θ-increase on proper arrows gives antisymmetry.

Every member of D₀ belongs to 𝒞. Induct on ordinary dimension and
use an intrinsic decomposition A→U→B from (i) with both endpoints
nonzero when U is outside the list. Its ordinary middle homology
is in W, giving the required filtration. Thus every sufficiently
long label of either sign belongs to 𝒞. Indeed such a label is
an extension of a W-object by a member of D₀. Consequently the
classes of ℬ∪𝒫 generate the integral lattice by the
[tail theorem](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md).
In particular there is a proper arrow in ℬ, since otherwise the
list with 𝒫 adjoined would be a semibrick filtering a tail, ruled
out in the maximal lists note.

For each P∈𝒫, the subposet of U with Ext¹(P,U) nonzero has width
at most three. The four-line argument at the end of the decomposition
test works without change for any four incomparable such U. Each
space Ext¹(P,U) is one-dimensional by the distributive lattice
of J_U, and Hom(U,P)=Hom(P,U)=0. Every U on the list has J_U≠0
and hence occurs in at least one of these subposets.

## The two ends of the order

Write ℐ for the minimal elements of ℬ and 𝒪 for its maximal ones.
Both ℐ∪𝒫 and 𝒪∪𝒫 are semibricks. The corresponding ordinary
wide subcategories have the following properties.

* Every map from 𝒞 to Filt(ℐ∪𝒫) has image in Filt(ℐ∪𝒫)
  and kernel in 𝒞.
* Every map from Filt(𝒪∪𝒫) to 𝒞 has image in Filt(𝒪∪𝒫)
  and cokernel in 𝒞.

For the first, restrict a nonzero map to the first term of a
chosen source filtration where the restriction is nonzero.
The factor inducing this restriction must admit a nonzero map to
a simple of the target wide subcategory, by a target filtration.
By minimality in the order and orthogonality to 𝒫 it is itself
such a simple. Thus its image is a simple subobject in this wide
subcategory. Divide out by that image in the target and by the
entire chosen term in the source. Induction gives the image
claim and the kernel claim, since the kernel in the chosen term
is exactly the preceding term of the source filtration. Dualize
for the other assertion.

The set 𝒪 consists precisely of the V∈𝒱 with Ṽ∈t. Indeed a negative
label in D₀ belongs to ℬ by (ii), and a member of 𝒪 is negative
because any nonzero f-quotient belongs to D₀ and must be monic by
the second assertion. For the f-quotient property see
[image closure](2026-12-29-131434-comparing-the-two-subobjects-attached-to-a-label.md).
If V∈𝒪 embeds in a negative L orthogonal to 𝒫, then L belongs to
D₀ by [upward closure](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md)
and because L/V lies in d. The second assertion gives L/V∈𝒞⊆d^⊥,
so L=V. Conversely a proper arrow V→U from such a maximal active
negative V to another member of ℬ would be monic with cokernel
in d, by (ii) and Hom(U,𝒫)=0. A shortest nonzero f-quotient of
U is a negative orthogonal to 𝒫 and contains V strictly, since
an isomorphism on V would split the arrow V→U between distinct
bricks. This is impossible.

## Positive and negative labels obtained from the order

For U∈ℐ every nonzero t-submodule T⊆Ũ contains U. Indeed T belongs
to H′ and its core A_T lies in U since Hom(A_T,W)=0. In particular
A_T lies in f, and its completion lies in t since T does. The first
assertion of the preceding section gives an epimorphism A_T→U,
as A_T is nonzero and contained in U. Thus T contains U as claimed.

It follows that every inclusion-minimal R⊆J_U in W with p(R)>p(U)
gives a positive label E_R(U). For V∈𝒪 every S⊆J_V with p(S)<p(V)
gives a negative label E_S(V) by the
[sign dichotomy](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md).
Both choices can be made simultaneously as follows.

* For each U∈ℐ∖𝒪 take all those positive labels.
* For each V∈𝒪∖ℐ take the negative labels from all inclusion-maximal
  S of the indicated kind.
* For each isolated vertex choose either one of the two rules.

The combined list is a semibrick. On one vertex use the subobject
order. Between distinct vertices of the same sign use the Hom
vanishing between the cores. From a negative to a positive the
same argument works since a maximal vertex has no proper arrow
to a minimal one. The other direction vanishes by the signs.
In particular the total number is at most n−1 for sufficiently long
initial lists. For this last assertion the members belong to 𝒦
and are not ordinary simples, so use the
[oriented semibrick theorem](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
To see the length assertion one may note that all members contain
a nonzero module in d^⊥∩f, and hence have unbounded minimum size
as the initial lengths increase. Indeed a bounded f-module has a
negative quotient of bounded length. For a member of d^⊥∩f with
no maps to 𝒫, this quotient is orthogonal to 𝒫, and all such
negatives have unbounded minimum size.

Finally every positive label T surjecting properly onto some P∈𝒫
receives a nonzero map from a member of ℐ. Such T belongs to H′
since Hom(d,T)=Hom(𝒫,T)=0 by positivity and the antichain
condition. Its nonzero core A_T is proper in T, hence lies in f,
and its completion lies in t. A filtration of A_T by ℬ∪𝒫 starts
with a member of ℬ since Hom(𝒫,A_T)=0. This member receives a
nonzero map from a minimal element by the partial order result.

## A smaller interval with exactly this list

Put

    g₀ = t ∨ tors ℐ.

Then g₀=d∨tors(ℐ∪𝒫) is functorially finite. Indeed every nonzero
member of t receives a nonzero map from d, ℐ or 𝒫. In the absence
of a map from d, take a positive sublabel T, necessarily mapping
onto some member of 𝒫, and apply the preceding result. Induction
by ordinary quotients proves the formula for g₀. Now use finite
generation of d and the oriented test in 𝒦.

We have

    𝒞 = g₀ ∩ d^⊥,                ℬ∪𝒫 = exact simples of 𝒞.        (1)

Indeed g₀⊆g, and every member of ℬ receives a nonzero map from
ℐ with cokernel in t. Thus 𝒞⊆g₀∩d^⊥. Every nonzero f-object Y
in this intersection receives a nonzero map from a member of ℐ,
by the generating formula and Hom(t,Y)=0. If Y is a nonzero
subobject of U∈ℬ in the intersection, this gives a quotient U/Y
in t by (ii). But U/Y has no maps to 𝒫, so U/Y∈d. Thus U is an
exact simple of the intersection.

Conversely let U be an exact simple of the intersection. Its
t-radical and f-quotient belong to the intersection, so U has
one sign. If it lies in t then it belongs to 𝒫. In fact every
map to a member of 𝒫 from any object in the intersection has
kernel in g₀ and image in W. The proof in the maximal lists note
still works since d,ℐ,𝒫 generate g₀ and have no maps to the
chosen member except scalar endomorphisms. Also every member of
𝒫 remains an exact simple in the smaller intersection.

Thus if U lies in f it has no maps to W and belongs to D. Take
a nonzero map from ℐ into U with image Z∈D₀. Necessarily U/Z
belongs to d, since otherwise the preimage of its d-radical and
the corresponding quotient would give a nontrivial decomposition
in the intersection. The image of Ẑ→Ũ contains Z and belongs to
t, and Ũ/Z belongs to t since U/Z and J_U do. Hence Ũ∈t and
U∈D₀. A nontrivial intrinsic decomposition in (i) with endpoints
in D₀ would give a nontrivial ordinary decomposition in the
intersection, since the possible middle homology belongs to W.
This proves U∈ℬ and hence (1) by induction on dimension.

In particular increasing the lower endpoint to d′=d∨tors 𝒫
gives an interval g₀∩(d′)^⊥ whose exact simples are precisely
the E_R(U) with U∈ℬ and R⊆J_U. This follows by the same argument
as in the exact simples note, using (1) and the two image and
kernel tests for W. Over every vertex U both signs occur, since
U∈f and Ũ∈t. Thus every negative-weight exact simple has a
nonzero map to a positive-weight exact simple, and conversely
each positive-weight one receives such a map.

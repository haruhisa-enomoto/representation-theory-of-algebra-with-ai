# A projection of full rank when the opposite extensions vanish

Date: 2026-12-29T17:51:43+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use a sufficiently long supported negative antichain 𝒩 in the
[one-sided support tests](2026-12-29-173736-independent-support-and-a-finite-walk-to-the-compatible-maxima.md), and the nonempty
list 𝒫=𝒫(𝒩) of maximal compatible positives. Here a positive
label R is compatible if Hom(𝒩,R)=0. Put

    T=tors 𝒩,      F=𝒩^⊥,       g=t∨T=tors(𝒩∪𝒫),
    A=t∩F,         D=f∩T=Filt 𝒩,        e=g∩{}^⊥𝒩.

Use n for the ordinary rank and q for the size of 𝒩. Assume

    Ext¹(U,R)=0 for all U∈𝒩 and all compatible positive labels R.     (1)

In particular (1) concerns the direction opposite to the extension
forced by a first negative change. This note is conditional on it.

## Stability of the two intersections

Then A=g∩F and Ext¹(𝒩,A)=0. In fact, every nonzero object in A
contains a positive label R, which is compatible. Its quotient
still belongs to A by (1). This gives a filtration by the
finite list of compatible positive labels and the asserted
Ext vanishing. For X∈g∩F, the t-radical belongs to A, so fX∈F
by that vanishing. But fX belongs to g∩f. If nonzero it receives
a map from 𝒩 by g=t∨T. This proves equality. Conversely the
equality A=g∩F implies (1): a nonsplit extension of U by R
as in (1) lies in g∩F by the negative semibrick, but has a
nonzero f-quotient.

For all weights sufficiently close in direction to θ, both
strict and weak positive classes intersect F precisely in A
and both strict and weak negative classes intersect T precisely
in D. Indeed A stays strictly positive by its finite filtration
list and its strictly positive quotient weights at θ. Likewise
D stays strictly negative. Also T∩{}^⊥𝒩 is functorially finite
and contained in t by support. Hence the nearby weak negative
classes have zero Hom from that category. Inside T this puts
them in D, using the filtration of the interval by 𝒩, or
successively mapping to members of 𝒩 with kernels still in T.

On the other side let X lie in F and in the nearby weak
positive class. As before fX belongs to F. If nonzero it
would have nonnegative weight, impossible by the
[uniform fixed-object estimate](2026-12-29-135725-linear-growth-for-fixed-tests-in-the-tilted-heart.md): for any one U∈𝒩
the inequality hom(U,Y)=0 on Y∈f gives a uniform positive
lower bound on p(Y)/dim Y. This proves both equalities.

Finally A,D together generate the ordinary composition lattice.
Every sufficiently long label X of either sign has nonzero
T-radical by the fixed-label estimates. It does not belong to
T, since it maps to 𝒫. Thus its radical belongs to D and the
quotient to A by the signs of proper subobjects and quotients.
Use the tail lattice statement in the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).

## The rank and the ordinary positive labels

Apply the [triangular comparison](2026-12-29-171105-a-local-comparison-with-a-triangular-algebra-by-extension-classes.md).
Use P for the basic generator of relative projectives of A and
I for the basic generator of relative injectives of D. Thus I
has q indecomposable summands. Write L=End(P). Then

    #ind(P)=n−q,

so the triangular algebra has exactly rank n. In the notation
of [the common perpendicular](2026-12-29-171105-the-common-perpendicular-as-a-category-of-isomorphisms.md)
the perpendicular is zero. The two exact functors in that
note have the following special forms.

* Φ identifies its source with D[1], by the injective cogenerator
  and the finite module description of D.
* For every right L-module X the ordinary degree zero cohomology
  of Ψ(X) belongs to A and the degree minus one cohomology
  belongs to g^⊥=f∩F.

For the second assertion take a projective resolution of X and
write P₂→P₁→P₀ for its first terms tensored with P over L.
Each of the two images is in A since A is closed under images.
Thus the degree zero cohomology belongs to A by (1). The
degree minus one cohomology is a quotient of a submodule of
P₁ by an object of A, so has zero Hom from 𝒩, again by (1).
It belongs to f by the heart calculation for Ψ. The common
perpendicular vanishes since D∩F=0. This proves the rank
formula as well by the common perpendicular theorem.

The images of the simple right L-modules under Ψ are exactly
the ordinary members of 𝒫 and n−q−|𝒫| shifted modules K_j[1],
with K_j∈g^⊥ nonzero. Indeed if Ψ(X) for a simple has nonzero
ordinary quotient Y in A, the canonical map Ψ(X)→Y gives a
nonzero map X→Hom(P,Y) by tensor adjunction. Write H=Hom(P,Y).
The isomorphism Ψ(H)≅Y identifies the image of this map
under Ψ with the canonical epimorphism in the strict heart.
Since X is simple the map is monic, so the epimorphism is an
isomorphism by exactness. Faithfulness then gives X≅H.

When H=Hom(P,Y) is simple, Y in A must be an ordinary positive
label, by its filtration above and exactness and faithfulness
of Hom(P,−) on A. An epimorphism from a different compatible
positive label onto Y does not directly contradict this
simplicity. Instead, for every Pᵢ∈𝒫 the module Hom(P,Pᵢ) is
simple. A simple submodule gives a monomorphism in the strict
heart upon applying Ψ, with target Pᵢ. Its ordinary degree
minus one cohomology vanishes by left exactness. Hence its
source in the heart is an ordinary compatible positive label
by the preceding argument, necessarily Pᵢ by maximality.
Conversely for any compatible Y choose such a Pᵢ mapping onto
it. The resulting map Hom(P,Pᵢ)→Hom(P,Y) is nonzero, using
a relative projective cover of Pᵢ. Thus when the latter
module is simple the map is invertible and Y≅Pᵢ.

## Reading off the shifted modules at the upper chamber

In the finite tilted heart H_g at g the ordinary simples are
𝒫∪𝒩, by the
[upper generators](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md).
Write its other simples as J_j[1]. After reordering the shifted
modules above there are ordinary sequences

    0 → K_j → J_j → U_j → 0,           U_j∈Filt 𝒩.                (2)

In particular each shifted simple image has exactly one
composition factor outside 𝒩 when calculated in H_g.

Here are the details. Take the presilting summands for the face
of this chamber killing 𝒩, and no other simple, in H_g. Use
their ordinary degree zero modules M_i, i=1,…,n−q. These are
classical projectives of the heart in the derived equivalence.
Indeed the weight w₋ of (1) of the support note for S=𝒩∪𝒫
has weak torsion class g and belongs to the positive support
cone for t. The weak torsion assertion follows from the signs
there on quotients of S and on S^⊥. Thus its direction is
arbitrarily close to the cone of nonzero strict separators
for sufficiently long initial lists. Both regular sign tests
are strict uniformly on the compact section of that cone.
Hence a nearby chamber point for the weak torsion class g
has the same tests, making its presilting a classical tilting
resolution by the [regular signs](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Pass to its summands. The indicated face has strict and weak
torsion classes e and g, since its zero category in H_g is the
Serre subcategory generated by the indicated ordinary simples.

The projections F M_i form a projective generator of A by the
projective argument of the triangular comparison at this
face: both e and g intersect F in A, so the argument on the
projective side applies. Each F M_i is indecomposable or zero.
Indeed every endomorphism lifts to M_i because
Ext¹(M_i,T M_i)=0: the latter module T M_i belongs to g.
Thus the endomorphism ring of the projection is a quotient
of a local ring. The rank just proved shows that there are
no zero terms or repetitions.

For any right L-module X, testing Ψ(X) by a summand M_i gives
the following formula with all shifted groups zero.

    Hom_D(M_i,Ψ(X)) = X⊗_L Hom(F M_i,P)

This is obtained by testing a
projective resolution and using Hom(M_i,P)=Hom(F M_i,P) and
Ext¹(M_i,P)=0. The left L-module Hom(F M_i,P) is projective.
For a simple X the resulting dimensions thus give one entry
one and all other entries zero. The images of Ψ belong to H_g
by their ordinary cohomologies. Since the ordinary types 𝒫
were already accounted for, the shifted modules K_j[1] have
the indicated single shifted composition factor outside 𝒩.
There are no maps K_j[1]→𝒩, so their top in H_g consists of
that one shifted factor. The kernel of the corresponding
epimorphism lies in Filt 𝒩. Ordinary cohomology gives (2).

## The shifts are the original ones

In fact all U_j in (2) vanish. More generally **no** object
of A has a composition factor in 𝒩 when calculated in H_g.
Every H_g-subobject of such an object is an ordinary g-object
by the ordinary cohomology sequence. It receives no map from
𝒩 by the same vanishing on the ambient object, hence belongs
to g∩F=A. No such subobject has a quotient in 𝒩 by signs.
This proves the composition-factor assertion. Now each simple
image under Ψ is a quotient of a relative projective in A
in H_g, proving the claim about (2). Here Ψ is exact also into
H_g, since all its values are in H_g and the short exact
sequences come from triangles.

For every U∈𝒩 let M_U denote its H_g-projective cover. Then
M_U lies in T. Indeed F M_U belongs to g∩F=A. The projection
M_U→F M_U is an epimorphism in H_g, since its ordinary kernel
is in T⊆g. If the target were nonzero its top would be U,
which is impossible.

## After passing to the largest stage

Use the [upper chamber at the largest stage](2026-12-29-175143-the-tilt-at-a-supported-list-on-its-largest-stage.md) S
of 𝒩. Condition (1) passes to S even though the compatible
positive labels may change. Indeed the equality g∩F=A passes
by restriction of g and of the strict cut and by fullness for
the perpendicular to 𝒩, so use the converse proved above.

Write Γ for the basic algebra of the upper heart over S,
and u for the sum of the primitive idempotents at 𝒩. By the
stage calculation all the projectives of this heart belong to
f_S. For U∈𝒩 its projective cover again lies in tors_S 𝒩 by
the projection argument above, which uses only g_S∩F_S=A_S.
Hence it lies in Filt_S 𝒩 by support. In particular

    (1−u)Γu=0.

Thus the heart is triangular, with the entire negative simple
block at a sink. Its diagonal negative algebra presents Filt_S 𝒩.
In the singleton case the only negative vertex is a sink up to
loops. This last conclusion is conditional on (1). The assertion
that the projectives have only negative simple socles at this
stage does not require (1).

Over S the equivalence works in both directions: the displayed
triangular condition is equivalent to (1) for the compatible
labels over S. Indeed if the condition holds then the projective
cover of every U∈𝒩 in G has kernel filtered by 𝒩. Any compatible
positive R has Hom(𝒩,R)=0. Thus Ext¹_G(U,R)=0 by the projective
cover. Both endpoints are ordinary, so this is Ext¹_S(U,R).

This also detects the rank in a second triangular comparison made
**in G** whenever its hypotheses hold for the pair with positive
class Fac Γu. The first block of that comparison has rank n−q,
since all modules supported away from u are positive. The
second has rank at least q, with equality exactly in the
triangular case. In fact D here means the intersection of
Fac Γu with f′. It contains all q negative simples and
the entire projective Γu by the stage signs. Hence if
(1−u)Γu≠0 its ordinary classes span dimension at least q+1.
The comparison's evaluation formula (4) bounds this dimension
by the number of relative injectives, since it holds on a full
neighborhood of weights. If (1−u)Γu=0 then D is simply the
module category supported at u, giving equality.

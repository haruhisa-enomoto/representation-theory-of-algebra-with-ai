# The corner at a common weight and the two opposite slope orders

Date: 2026-12-29T16:46:22+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the maxima 𝒫,𝒩 at a [mixed point](2026-12-29-161257-unbounded-vertices-with-two-separated-sets-of-labels.md)
and the [common direction](2026-12-29-164622-orienting-changes-of-active-labels-at-the-two-slopes.md) w annihilating
them. Work at an interior point of its initial segment, so
𝒫 and 𝒩 are now exactly the active labels and their members
are stable for z and z−d, respectively. For example, a nonzero
proper submodule K of P∈𝒫 with zero z-value would give a
quotient P/K filtered by active positive labels. A simple
quotient in that filtration contradicts the positive antichain.
Dually every U∈𝒩 is stable.

Write S=𝒫∪𝒩. We can and do take w rational, strict on all
nonzero objects in

    d₀=t∩{}^⊥𝒫,             f₁=f∩𝒩^⊥.

Both endpoint classes are functorially finite by the
[finite endpoint formulas](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md#two-finite-orders).
Every S-member is w-stable by the strict signs on proper
submodules of the P and proper quotients of the U. The
direction can be chosen so that the semistable category
at w is exactly W=Filt S.

All nonzero submodules of the fixed N in K={}^⊥N belong to
f₁ for sufficiently long negative maxima, since maps from these
labels to f are monic if nonzero. Thus w is strictly negative on
them, all its semistables lie in K and w is covered. A possible
additional stable brick would be among the finitely many
K-bricks orthogonal to S by the
[minimum model](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
Its class is independent of S by the equal-class test, so we
avoid its vanishing hyperplane in the open cone of directions.
This also applies to real directions in the iteration. For
real directions the existence of a rational point with all the
same signs in a neighborhood of the given semistable list
follows from the
[covered locus at a semistable in K](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md#consequences-of-the-two-hypotheses).

Write e for the strict positive torsion class at w and hₑ for
its finite tilted heart. Put

    A=f∩e,                  B=t∩F_{<w},

where F_{<w} means strict negativity of w on all nonzero
submodules. Here A,B denote categories. Their objects are
mutually Hom-orthogonal by signs and by slopes. The objects
of A are also orthogonal to 𝒫, and those of B to 𝒩. All
objects of these categories are in K and each category has only
finitely many bricks by finite orthogonal partners.

Every sufficiently long label X of either sign has its three
successive w-slope factors in A,W,B in that order, allowing
zero factors. Indeed X receives a map from 𝒩 and has a map to
𝒫 by the [fixed-label bounds](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
Its strictly positive subobject cannot be all of X and its
strictly negative quotient cannot be all of X. Thus the former
is in f and the latter in t by the label conditions.

## A test in rank n−|S|

The category W[1] is Serre in hₑ, as the zero category of the
nonnegative w-weight on hₑ. Delete these simple types by the
exact functor q to the complementary corner, a module category
of rank n−|S|. Use the
[corner adjoints](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md#two-passages-to-a-corner).

For X∈A, let C_X∈W represent Hom(−,X) on W, with evaluation
c:C_X→X. Such an object exists since W is a finite module
category and the functor is left exact. For every Y∈B one has

    Hom_corner(q(Y[1]),qX) ≅ Hom(Y,C_X).                         (2)

Indeed the triangle of c gives in hₑ

    0 → X → X* → C_X[1] → 0.

The object X* has neither Hom nor first extensions from W[1].
To check this, Hom(W[1],X)=0, and the first connecting map
on Hom from W[1] is bijective by representability.
The map Ext¹(W[1],C_X[1])→Hom_D(W[1],X[2]) is also injective:
an ordinary extension in W of an object of W by C_X whose
pushout along c splits admits a lift of c from its middle
term. That lift corresponds to a retraction onto C_X by
representability. This proves injectivity, and suffices by the
long exact sequence in the derived category. Thus X* is the
right adjoint image of qX. Apply Hom from Y[1] using
Hom(Y,X)=0 and vanishing of negative ordinary extensions.

In particular the following are equivalent.

1. The torsion pair restricts to W, meaning that every member's
   ordinary t-radical and f-quotient again belong to W.
2. Hom_corner(q(Y[1]),qX)=0 for every X∈A and Y∈B.
3. No Z∈W admits an ordinary exact sequence

       0 → Y → Z → X → 0,          0≠Y∈B,   0≠X∈A.             (3)

For 1⇒2 the t-radical of C_X would belong to W and map to
zero under c, so it vanishes by representability. This gives
Hom(Y,C_X)=0. For 2⇒3 a sequence (3) makes q(Y[1]) and qX
isomorphic nonzero objects: in hₑ the sequence reads

       0 → X → Y[1] → Z[1] → 0.

For 3⇒1 take Z of minimum W-length violating restriction.
Every proper W-subobject lies in f and every proper W-quotient
in t. Otherwise, for example, the nonzero t-radical of a
proper subobject belongs to W by minimality and quotienting
it out preserves the failure. Dually use a proper quotient.
The t-radical Y of Z has all nonzero submodules of strictly
negative w-value: a submodule of zero value would be a
W-subobject of Y. Quotienting Z by it gives a proper W-quotient
with nonzero f-quotient X, impossible. Dually every nonzero
quotient of X has strictly positive w-value, so X∈A and Y∈B.
This gives (3).

## An obstruction from a composition series

If restriction fails, the shortest Z just used has the following
property. Every W-composition series of Z has, in order from
bottom to top, a negative simple, then a positive, then a negative,
then a positive, with other factors possibly interspersed.
In particular

    Ext¹(U,P)≠0 for some U∈𝒩 and P∈𝒫.

To prove this, write the simple factors as S_i, the intersections
with Y from (3) as K_i⊆S_i, and the images in X as L_i=S_i/K_i.
The first factor belongs to f, and maps nontrivially to X since Hom(W,Y)=0.
This map is monic by the negative label property, so K_1=0.
Dually the last belongs to t with L_m=0. For every index
cut one has

    Σ_{i≤j} (z−d)[L_i] ≤ 0,             Σ_{i≥j} z[K_i] ≥ 0,

because these are the weights of a subobject of X in f and a
quotient of Y in t. At least one cut factor has both K_i,L_i
nonzero: otherwise Y and X are both in W by their induced
filtrations.

If a negative S_i has both parts nonzero then (z−d)[L_i]>0
by stability. The first inequality requires a strictly earlier
positive factor with L_j≠0. If a positive S_i has both parts
nonzero then z[K_i]<0. The second inequality requires a
strictly later negative factor with K_j≠0. This proves the
order assertion. If all the indicated Ext¹ groups were zero
one could reorder any W-composition series to have all negatives
first and then all positives by splitting adjacent opposite
pairs, which is impossible.

In particular if all Ext¹(U,P) vanish and the maxima total n−1,
at most one of A and B can be nonzero. Indeed the complementary
corner then has one simple, so any two nonzero modules have
a nonzero map through that simple. Neither qX nor q(Y[1]) can
vanish for nonzero X∈A,Y∈B. Equivalently one of the classes
of w at the two sides of W is comparable to t.

## Shortest objects at the two ends

When A is nonzero let X be one of its shortest nonzero objects.
It is a negative label, since any ordinary f-quotient would
still be in A. Dually a shortest nonzero Y in B is a positive
label. The natural W-approximation c:C_X→X from (2) has no
nonzero W-subobject of C_X mapped to zero by c. Dually let
b:Y→D_Y represent maps from Y to W. No nonzero W-quotient
of D_Y kills b.

For every nonzero corner map in (2), its expression as a map
D_Y→C_X has image Z in W satisfying

    Y ↪ Z ↠ X

with zero composite. In particular Z has ordinary dimension at least
dim X+dim Y, and each of these maps is nonzero on the W-top or
W-socle respectively in the following sense: Y maps onto every
W-simple quotient of Z and every W-simple subobject of Z embeds in X.

Indeed for the given nonzero morphism D_Y→C_X, both induced maps through
Z are nonzero by the two representing properties. Its composite from Y
to X is zero by signs. Let I be the ordinary image of Y→Z; it belongs
to t and to e^⊥ by the inclusion in C_X. If its strictly negative
w-quotient vanishes then I is in W, impossible since I maps to zero
under c. Thus this strictly negative quotient belongs to B and the
minimality of Y forces Y→I to be an isomorphism. Dually the image J
of Z→X lies in f and in the nonnegative torsion class at w. If its
strictly positive subobject vanishes, then J lies in W, but the
surjection D_Y→Z→J kills b. Thus this positive subobject belongs to A
and the minimality of X forces J=X. The assertions at the W-top
and W-socle now follow by the representing properties. For example
any simple quotient of Z receives a nonzero map from Y, so it is
one of the positive labels and the map is epic.

When |S|=n−1 and both ends are nonzero, these conclusions apply
also to a corner map factoring through the sole simple of the
complementary corner.

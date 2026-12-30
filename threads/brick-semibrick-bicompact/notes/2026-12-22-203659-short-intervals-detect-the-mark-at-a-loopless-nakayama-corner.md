# Short intervals detect the mark at a loopless Nakayama corner

Date: 2026-12-22T20:36:59+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let A be a basic split algebra over any field, i a
loopless vertex and B=eAe for e=1−eᵢ. Suppose B is Nakayama,
possibly disconnected. If A is E-finite then it is brick-finite.
In particular this holds for the one-point extension or coextension
of any split Nakayama algebra by an arbitrary module. No source
or sink condition on i is needed.

We prove a version for additive functors that isolates the role
of the vertex. Use finite left modules over a basic split Nakayama
algebra B over algebraically closed k. Consider

    F(Y) = coker(Hom_B(P,Y) → Hom_B(D,Y)),                       (1)

where P is projective and the map is composition with a fixed
t:D→P with image in rad P. Consider all pairs (Y,H) for subspaces
H⊆F(Y), with morphisms the B-maps carrying H into H′ under F.

**Functor version.** If the pairs have finitely many bricks for
each bounded dim Y, then they have just finitely many bricks in
all. The bounded-dimension hypothesis is used for every pair,
including on intervals not occurring in a given brick.

For the application, take D=eAeᵢ and a basis a_j of eᵢAe.
Let t:D→B^s have coordinates d↦d a_j. The image lies in the
radical since i is omitted. This realizes on the deleted vertex
the quotient of coinduction by the submodule generated at e:
the i-component of coinduction is Hom_B(D,Y), and elements
a_j y for y∈Y give the maps d↦(d a_j)y. Since A/AeA=k, its
submodules are just subspaces. By the
[corner fibre calculation](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner)
the pairs form exactly the full subcategory of modules with no
Sᵢ in their socle. Their dimensions are bounded with dim Y.
E-finiteness gives the hypothesis by [Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
Dualize for modules with no Sᵢ in their top. The two classes
contain every brick apart from Sᵢ since a common simple top and
socle gives an endomorphism through that simple. Over any field
use ascent of E-finiteness and descent of brick-finiteness for
split algebras by the same claim, noting that the interval
description of split Nakayama algebras persists after extension.
This proves the theorem from the functor version.

## A unique vertex on a short interval

We prove the functor version. Use intervals as in the
[one-vertex calculation](2026-12-22-201126-a-subspace-at-one-vertex-of-a-nakayama-module.md),
with n the number of vertices of the relevant component.
For a line component the same cyclic convention with a missing
arrow applies. Write z for shift by n. An interval V of length
(h−1)n+r with 1≤r≤n has height h, and its endomorphism algebra
is k[z]/(zʰ). Short means h=1. The module V is called faithful
here if its endomorphism algebra acts faithfully on F(V).

If F(Y)=0 the pairs in question give at most the finitely many
B-bricks. For any brick with F(Y)≠0, the representation of
End_B(Y) on F(Y) is injective, since its kernel preserves H and
only the zero scalar acts by zero. Thus each summand is faithful,
and F detects every nonzero map between summands.

For *every* faithful interval V we have

    h≤3,            F(V) ≅ k[z]/(zʰ) as an End_B(V)-module.       (2)

Indeed each vector w with zʰ⁻¹w≠0 spans a line giving a brick,
since evaluation on w is injective on the multiplier algebra.
These lines form a nonempty open set, and their orbits have
dimension h−1. Finiteness at this V forces dim F(V)=h.
When h≥4 the planes on w,(z+λz³)w contradict the hypothesis
as in the one-vertex calculation. Compare the
[two-simple corner proof](2026-11-18-171626-stable-brick-brauer-thrall-at-a-two-simple-nakayama-corner.md#an-arbitrary-cyclic-nakayama-corner),
where the stronger stable-family requirement needed an induction.

Because t has radical image, F(S_q)=Hom_B(D,S_q) at any ordinary
simple q. By (2) each is at most one-dimensional. Thus D is a
sum of intervals D_q with distinct top labels q. A basic map
from D to an interval sends the generator of one D_q to a single
occurrence of q and is zero on the other summands.

On a short interval C with F(C)≠0 there is exactly one basic
map with nonzero class. Call its top label the **mark** of C.
Indeed take the earliest occurrence admitting a basic map,
at q. The suffix starting at q has nonzero coefficient since
the map from D_q to this suffix projects nontrivially to F(S_q).
Hence its coefficient is one-dimensional. Every later basic
map factors through this suffix with zero class there, by
projection to F(S_q). This proves the assertion including the
uniqueness of the basic map. In particular an F-nonzero map
between two short intervals with nonzero coefficients makes
their marks agree, by composing with the surviving basic map.

## Reading the mark on all turns

Take a faithful interval V. Choose a basic map w with zʰ⁻¹w
nonzero in F(V), writing w also for its class. It must hit the
first occurrence of some label p in the first r positions.
Number p by 0 in this component and write

    V=[−a,(h−1)n+e],    a+e=r−1<n,    length D_p>(h−1)n+e.

All h visits to p support basic maps, whose classes w,...,zʰ⁻¹w
form a basis. The terminal min(n,length V) layers give a short
suffix T(V) with mark p: the last basic map factors through it
with nonzero class. Thus p is intrinsic. Likewise the length-r
top quotient and length-r bottom submodule have mark p by the
factorization of zʰ⁻¹ through them.

If a nonzero map V→V′ between summands of the brick has image
of length at most n, the marks agree. Indeed the map factors
through T(V′), and takes the generator w to a nonzero class
there by faithfulness on maps and commutation with z. The
composite from D_p has nonzero class, forcing the mark of
T(V′) to be p. All maps involving a short summand have such
image. Also, between two long summands in the same component,
there exists such a nonzero map: send the top generator to
the last occurrence of its label in the target. Thus different
marks in the support give zero maps both ways, and two long
summands in one component have the same mark.

For each fixed mark p on the support,

    max a + max e < n.                                          (3)

Otherwise send the top from a summand of maximal a to the
occurrence after the last p in one of maximal e, at h′n−a.
The suffix there has length ≤a, so this gives a nonzero map
killing all the basic maps in the displayed basis. On all
intervals with mark p satisfying (3), the action on the basis is
therefore exactly (3) of the one-vertex calculation: a basis of
maps from (a,e,h) to (a′,e′,h′) acts by shifts by j visits, with

    max(0, [a>a′], h′−h+[e<e′]) ≤ j < h′.

This follows by sending the top to index jn−a, as there.
In particular (1) can impose no further conditions on these
matrix entries.

## The available intervals

We need replacement intervals for the critical families. The
following detail is important since F is a quotient functor.

For 0→X→Y→Z→0 the sequence F(X)→F(Y)→F(Z) is exact in the
middle. Indeed if the image of a representative D→Y in Z
comes from P, lift the map out of P to Y and subtract. Thus
if we shorten the right end e of a faithful V retaining the
last visit to p, the map on F is injective: the removed suffix
lies in T(V) and contains no p, so its map to F(T(V)) is zero
by uniqueness of the basic map. Consequently all h surviving
visits still give a regular coefficient by (2). Shortening a
while retaining the first visit is allowed as well. All h
basic maps already factor through the smaller suffix, and
remain independent there. Removing a whole turn on the left
retains h−1 visits by that same argument. Removing a whole
turn on the right retains a regular coefficient of height h−1
by the factorization of z through the shorter top quotient
and its inclusion as a suffix of V.

In particular the list of available (a,e,h) for a fixed p is
downward closed, including in height. A double (a,e,2)
makes any short (a′,e′) with a′+e′<n available if a′≤a or
e′≤e. For a′≤a use the first visit, first shortening the left
end. Quotient up to e′, using that the class survives on the
still shorter quotient ending at the first p, as proved above.
For e′≤e use the last visit, first shortening the right end
and then taking the suffix starting a′ positions before that
visit. A triple also makes a double by using its last two
visits with the same end and any allowed enlarged left extent
a′ with a′+e<n. Use the two surviving basic maps on the suffix.
The reflected rule for the first two visits follows by taking
the longer quotient and then projecting to the double with
unchanged ends. These rules justify the use of transposition
in the one-vertex calculation.

## Combining the marks

With short summands alone the map spaces form a poset of rows,
a disjoint union of the lists for the marks. Use the
[critical poset calculation](2026-12-22-200919-critical-subspace-systems-with-a-common-flag-and-opposite-matrices.md).
A noninjective joint row map would split off a summand supported
on its domain alone, so the infinite alternative would give
bricks among pairs in bounded dimensions, impossible.

With just one mark use the one-vertex calculation and its
[three-visit continuation](2026-12-22-201540-three-visits-and-one-point-extensions-of-nakayama-algebras.md).
To specify exactly the reduction, use as allowed intervals all
faithful intervals of this mark within the fixed coordinate
bounds (3). The proofs there after the interval description
use the shift formula, arbitrary multiplicities, the shortening
and rectangle rules just checked and the exclusion of bounded
families of bricks. The last-two-visit construction above
covers also the enlargement used in the last case of the
three-visit proof. Each inverse construction of a subspace
therefore gives a pair for (1) with the indicated Hom spaces.
Those proofs give finiteness.

It remains to consider a long summand with mark p together with
a different mark. A triple is impossible: any extra short line
gives the graph family on a plane in a triple used in (4) of
the one-vertex calculation. An extra long would have to be in
another component and can be replaced by its marked short
quotient in this test. For two doubles in different components,
take graphs of isomorphisms between their planes with matrices

    ( 0  λ )
    ( 1  0 )       for λ≠0

in the visit bases. A pair of lower triangular multipliers with
equal diagonal entries intertwining two such matrices must be
a common scalar, zero for distinct parameters. This too gives
an impossible bounded family.

Hence all longs are doubles of the one mark p. All summands of
different marks together form a chain of short labels. Otherwise
two incomparable short lines and one double give the graph of
two forms in (4) of the one-vertex calculation. Denote this
extra chain by O.

Every member of O avoids the vertex p. To see this within the
same component, fix any long [−a,n+e] with mark p. The extra
short interval contains neither its top nor its socle, since
either occurrence would give a nonzero map from or to the
long. If it contained p it would therefore be inside the short
interval [−a,e]. By the shortening rules it would have mark p,
a contradiction. Thus the extra chain is also orthogonal to
the simple at p. This forces every double to have a=0 or e=0:
a double with both positive would have two orthogonal short
lines, from this simple and one member of O.

Finally short replacements in the p grid on the *occurring*
coordinates remain orthogonal to O. Indeed write a member of O
in this component as [u,v] in [1,n−1]. A map to a p interval
exists exactly when u≤e≤v, and a map from it to O exactly when
u≤n−a≤v. Here the latter condition concerns a map from the
p interval; at a=0 it fails. These criteria follow by matching
the top and checking the suffix length, for both heights.
They are false for all occurring ends, also at the added zeros.
Together with the preceding availability results, these give
exactly the family tests of the
[extra chain calculation](2026-12-22-203249-a-chain-orthogonal-to-the-repeated-vertex-coefficients.md).
Its lemma proves finiteness on the fixed support. There are
finitely many supports since B is representation-finite.
This proves the functor version and the theorem.

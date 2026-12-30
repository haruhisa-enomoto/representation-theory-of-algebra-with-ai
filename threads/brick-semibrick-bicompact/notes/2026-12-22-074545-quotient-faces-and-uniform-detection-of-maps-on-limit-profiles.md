# Quotient faces and uniform detection of maps on limit profiles

Date: 2026-12-22T07:45:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over k. Use the compact
convex space C(A) obtained as the closure of the normalized
profiles h_M(X)=hom(X,M)/|M|, where |−| and hom are dimensions
over k. Write hᵒ for the outgoing profile, and h(Φ) for the
value of a coherent functor normalized in the same way. For
a maximal interval I=[u,s] of tors A avoiding all functorially
finite classes write

    C_I = {h∈C(A) : h(s)=0=hᵒ(u^⊥)}.

The zero classes are exact on this nonempty compact face by
[the two-sided classification](2026-12-22-062053-orthogonal-products-and-convex-joins-of-profiles-at-infinity.md). Recall
the [annihilator ideal J_I](2026-12-22-073844-annihilator-ideals-of-infinite-labels-and-corank-under-algebra-quotients.md) of its infinite
almost torsion label, which is also the annihilator of all
its negative labels N(s), or of all its positive labels P(u).

## Testing algebra elements and taking a quotient

Let J be any two-sided ideal, B=A/J, q restriction on torsion
classes. Put r_h(x)=h(im(x:−→−)), the normalized rank of the
action of x∈A as a k-linear operator. For h∈C_I one has

    J(h)={x∈A:r_h(x)=0} ⊆ J_I.

The left side is a two-sided ideal by the usual rank inequalities.
More precisely C(B) embeds as the closed face of C(A) given by
h(B)=1. Its intersection with C_I is

    {h∈C_I : J⊆J(h)} = C_{qI}(B)    if I is retained,
                        ∅           otherwise.                  (1)

I is retained precisely when J⊆J_I. In the retained case the
inclusion reflects and preserves the pointwise order of profiles,
and the two sets of **maximal members** agree, as do the two
lists of **maximal extreme profiles**. In particular all those
maximal members have J(h)=J_I.

Indeed the B-profile g maps to h(X)=g(X/JX) with
hᵒ(X)=gᵒ(0:_X J). This is continuous affine, an order
embedding, and its image has h(B)=1. Conversely if h_M→h
and h(B)=1 then the codimension of 0:_M J is o(|M|).
Using a fixed basis of J this is equivalent to zero normalized
rank on J and also to |JM|=o(|M|). Thus M/JM gives the same
profile limit, by the Hom and Ext¹ bounds for each fixed test.
This proves the assertion on C(B). The two formulas identify
the two vanishing tests with those at [qu,qs], by taking
quotients on the torsion side and subobjects on the free side.
If the intersection is nonempty this interval avoids every
functorially finite class. Hence it is contained in a maximal
one, whose inverse image is I by maximality and the
[lifting theorem](2026-12-22-073659-surjections-of-torsion-lattices-and-canonical-semibricks.md). This proves (1), including
the ideal bound by taking J=J(h).

By the [finite list theorem](2026-12-22-063443-finite-lists-of-brick-profiles-for-every-torsion-pair.md) every maximal member
is a convex combination of maximal extreme profiles, all of
which are limits of long negative labels annihilated by J_I.
This proves the maximality assertions since every member of
the larger face is dominated by such a mixture, and extremality
is unchanged on a face.

## Detecting a map

For a map α:X→V between finite modules write

    L_h(α) = h(im Hom(α,−)),       R_h(α) = hᵒ(im Hom(−,α)),

where in both cases we take normalized dimension, using the
continuous outgoing formula for the second. Consider the ideals
of maps

    L_I = {α : Hom(α,N)=0 for all N∈N(s)},
    R_I = {α : Hom(P,α)=0 for all P∈P(u)}.

Then

    {α : L_h(α)=0} ⊆ L_I,         {α : R_h(α)=0} ⊆ R_I          (2)

for h∈C_I. **Both are equalities simultaneously** on all
maximal members, since each maximal extreme profile is a
limit of labels of either sign. The first equality also holds
on every limit of long negative labels and the second on
every limit of long positive labels.

There is a uniform lower bound in (2). For fixed V there
exist c>0 and a neighborhood of C_I in C(A) such that
throughout the neighborhood

    L_h(α) ≥ c    for every α with target V outside L_I.

Dually one can fix the source for R_h. In particular there is
a common c>0 such that for every M sufficiently close in profile
to C_I,

    rankₖ(x on M) ≥ c |M|      for all x∉J_I.                  (3)

This last assertion uses V=A and right multiplication by x.

To prove the lower bound take finitely many maps g:V→N to
negative labels whose common kernel is the common kernel of
all of them, possible by finite dimension. For α outside L_I
some gα is nonzero. Any map N→M vanishing on gα factors through
a proper quotient of N. All these quotients belong to s and
have dimension bounded by |N|. Thus

    |M| L_{h_M}(α) ≥ hom(N,M) − |N| Σ_T hom(T,M),

where T runs through the positive labels at s of size ≤|N|.
This is a finite sum by E-finiteness. Indeed every finite
s-module has a filtration by those labels up to its dimension.
All summands after normalization vanish on C_I, while h(N)
has a strictly positive minimum there. Apply continuity and
take the minimum of the resulting bounds for the finitely
many g. The same proof works by duality.

## Meaning for ordinary infinite modules

For any h∈C_I impose on Mod A all coherent vanishings of h.
In the resulting definable category 𝒵_h, **each nonzero
object** Y detects every map outside L_I on input and every
map outside R_I on output. Indeed Y lies in the common core
and hence contains every N and surjects onto every P by
[the simultaneous tests](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md).
On output use the coherent dual, equivalently the tensor
test, for the vanishing of the map on ordinary Hom.

When h is maximal these are exactly the two annihilator
ideals on all nonzero Y. Equivalently the finite submodules
of Y up to isomorphism are precisely the submodules of finite
sums of the N, and its finite quotients precisely the quotients
of finite sums of the P. For a submodule V⊆Y take the common
kernel of the finite family g above. Its inclusion in V is
in L_I so the kernel vanishes. The quotient assertion follows
by the same argument using the sum of the images from P.
The converse realizations use the simultaneous tests again.
On the submodule side the finite sums can in fact be omitted:
they all embed in a single N by interpolation inside an infinite
almost torsion brick. Dually one P suffices on the quotient side.

These two descriptions hold together on the common closed
face defined inside C_I by zero values on L_I and R_I. They
do not identify arbitrary coherent functors with images of maps
on one of the two kinds of ordinary Hom.

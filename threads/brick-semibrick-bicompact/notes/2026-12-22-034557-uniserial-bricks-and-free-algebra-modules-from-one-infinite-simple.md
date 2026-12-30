# Uniserial bricks and free algebra modules from one infinite simple

Date: 2026-12-22T03:45:57+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k. Fix a
finite-module torsion class t and **one** infinite almost
torsion brick G, so G[1] is simple in the large tilted heart.
Use L for the [finite center field](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)
of its group by finite annihilator, and put κ=|k|^{ℵ₀}.
No finiteness hypothesis on End_A(G) is needed.

Write C(G), P(G) for ordinary and pure transfinite filtrations
by copies of G alone. These [full categories](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)
are wide and exact respectively, P(G) with all its sequences
pure in Mod A. The subobjects of an object of P(G) agree
in both categories and after shift in the heart. Length
and uniseriality refer to this lattice of subobjects, not
the ordinary Loewy series in Mod A.

## A single repeated factor

For every nonzero limit ordinal α≤ω₁ there is a semibrick
in P(G) of uniserial modules of length α and endomorphism
ring **exactly L**, with all factors equal to G. For countable
α it has κ members of countably infinite dimension. For
α=ω₁ it has |k|^{ℵ₁} members of dimension ℵ₁. Every such
module has zero Hom to G. No successor length greater than
one works for uniserial bricks with this repeated factor,
since compositing the simple quotient with the socle
inclusion gives a nonzero noninvertible endomorphism.

Here is the construction. By [the free bimodule theorem](2026-12-22-034456-free-bimodules-in-pure-extension-spaces-between-infinite-bricks.md)
choose κ classes in PExt¹_A(G,G) in pairwise distinct
double orbits under the division ring D=End(G), each with

    d ξ = ξ e    ⇔    d=e∈L.                                  (1)

Use one of them only at the first position in a word
(ξ_β)_{β<α}, and the remaining ones arbitrarily at every
later position. Build a continuous chain X_β up to X_α
with simple increments G and with X_{β+2}/X_β representing
ξ_β for each β. Put X₀=0 and X₁=G.

At any successor index β+1, lift ξ_β to an extension of
G by X_{β+1}. This is possible by hereditary vanishing
in P(G), or by the [pure filtration argument](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)
and the countable projective dimension bound there,
since X_{β+1}→G is the top quotient. The class stays
nonzero modulo every earlier term since it does so on
this top. At any nonzero countable limit λ take the union,
then extend by G with a class nonzero modulo every earlier
term. This is the [simultaneous telescope argument](2026-12-22-010510-uniserial-bricks-through-the-first-uncountable-ordinal.md#passing-a-countable-limit)
with every S_β equal to G and pure first extension dimension
κ by (1) and the free bimodule theorem. Both steps produce
the asserted subobject chain. Indeed a subobject reaching
the new top but failing to contain the previous object would
split the extension modulo its intersection with that object.
At limits any subobject is the union of the intersections.

A nonzero map between two final objects has kernel X_β for
some β<α. Its image is an initial segment of the target
and is isomorphic to the tail of the source after β.
Since α is a limit, this tail has at least two steps. Thus
its first two-step class must be in the orbit of the first
class in the target. The reserved initial position forces
β=0. A monomorphism is an isomorphism since an initial
segment of the same ordinal length is the entire chain.
Reading off all two-step classes now gives the same word.
An automorphism acts on the socle by a scalar in L by (1).
Subtract the corresponding endomorphism from the center
action on the whole pure filtration. The difference kills
the socle and must be zero by the kernel argument. This
proves the endomorphism and semibrick assertions. No such
object maps nontrivially to G since it has no last step.

The number of words is κ^{|α|}, which is as stated. The
dimension follows by counting increments. These cardinalities
are also upper bounds on isomorphism types from action
matrices over k in the given dimensions.

## An exact embedding using only that factor

There is an L-linear fully faithful colimit-preserving exact
embedding

    Mod L⟨x,y⟩ → P(G)

where L-linearity uses the central action in the target.
All nonzero images have no nonzero maps to G and admit
a pure filtration by G of internal Loewy length at most
ω+ω. Their underlying k-dimension on input V≠0 is
max(ℵ₀,dimₖ V). Composing with the ordinary module inclusion
sends all exact sequences to pure ones.

Indeed choose two distinct uniserial bricks X,Y of length
ω as above. Then dim_L PExt¹_A(X,Y)=κ by
[the extension formula for a source containing a simple](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md).
One can also see the lower bound directly. By heredity
pushout gives a surjection PExt¹(G,Y)→PExt¹(G,Y/Y₁)
and the map from PExt¹(G,Y₁) into PExt¹(G,Y) has at most
countably dimensional kernel, coming from Hom(G,Y/Y₁).
The latter bound follows by restriction to any finite
nonzero submodule of G. Now pull back to the socle of X,
using the surjection PExt¹(X,Y)→PExt¹(G,Y) by heredity.
The upper bound follows from countable presentations.

Choose three L-independent classes. They are central over
L on both sides by naturality on the middle terms, since
all the extensions are pure. Apply the
[matrix construction for extensions](2026-12-22-004706-exact-embeddings-from-pure-extensions-with-division-endomorphisms.md#matrices-of-extension-classes)
over L using the three maps 1,x,y of a left module V.
Explicitly take the common pullback of the three extensions
tensored with V over L, then push out from the three copies
of Y⊗_L V along the row (1,x,y). The resulting ordinary
module Z(V) fits in a pure sequence

    0 → Y⊗_L V → Z(V) → X⊗_L V → 0.

The L-actions on the representatives make the construction
functorial. For a map of middle objects the induced maps on
the two ends exist and determine it uniquely by both Hom
vanishings. In bases these are column-finite L-matrices by
the brick property. Comparing the extension classes on each
source and target coordinate forces the two matrices to
agree and to commute with both actions. Conversely the
construction lifts every such matrix. Exactness follows
from exactness on the two ends, and preservation of sums
then gives all colimits. The socle-filtration bound follows
from the two layers of sums of length-ω objects. The Hom
vanishing into G and the dimension formula follow from the
same sequence.

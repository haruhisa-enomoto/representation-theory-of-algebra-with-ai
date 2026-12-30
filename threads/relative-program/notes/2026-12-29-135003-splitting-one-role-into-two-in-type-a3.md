# Splitting one role into two in type A₃

Date: 2026-12-29T13:50:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take representations of 1→2→3 over a field, writing ij for
an interval from i to j and i for a simple. The full category B
has six indecomposables. Let

    T = all except 3,         U = all except 1.

T is quotient-closed and U submodule-closed. Indeed 3 is simple
projective and 1 simple injective. Both have full hull by the
presence of all injectives and projectives respectively.

## Recognition

Inside B(U,T) keep every map except for the component from 2
to 2, which must be zero. This is a subbifunctor K since a
composite through a different indecomposable cannot be a unit
of End(2)=k. For the [symmetric matching criterion](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md)
take precisely the following nonsplit sequences, used as shown.

    u → aᵤ → bᵤ                 cₜ → dₜ → t

    3 → 23 → 2                 3 → 23 → 2
    2 → 12 → 1                 2 → 12 → 1

For the other u use the identity first map and for the other t
the identity last map. At 3 all maps to T extend across 3→23.
At 1 all maps from U lift through 12→1. At 2 the only omitted
maps in either test are the prescribed component. Indeed for
intervals one has

    dim Hom([i,j],[r,s]) = 1 if r≤i≤s≤j, and 0 otherwise,

by commutation on the common string. The only nonzero spaces
K(u,2) for indecomposable u have u=23, and the only nonzero
K(2,t) have t=12. Thus the maps to 2 lift across 23→2 inside K,
and those from 2 extend across 2→12 inside K. The maps to 1
from U all lift across 12→1 and those from 3 into T all extend
across 3→23 inside K as well. This proves the two surjectivities.
Hence the families match.

In fact K is the only possible choice. Every choice contains all
maps from projectives and into injectives, leaving just the entry
at (2,2) undecided by the Hom formula. For the whole Hom bimodule
a left approximation of 3 must include the component 3→23 and
up to redundancy this is the entire approximation. The map
Hom(2,23)→Hom(2,2) fails surjectivity. Adding an identity pair
cannot fix this. Thus the omitted entry is necessary.

## The hereditary category

In [the hereditary category over the hull](2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md), specifying
an object above X amounts exactly to specifying a subspace of
the multiplicity space of 2. Indeed take

    V_X = B(2,X)/rad(2,X).

The opposite space of maps from X to 2 modulo the radical is
its dual, by composition. All other tests are automatic. On
these two spaces the two maximal compatible lists are exactly
a subspace W⊆V_X of allowed inputs and its annihilator of allowed
outputs. Morphisms preserve W on the induced multiplicity spaces.

Choosing a basis adapted to W gives seven indecomposables, the
old six with 2 replaced by two objects

    2⁺     W=k      projective,
    2⁻     W=0      injective.

There is no nonzero map 2⁺→2⁻, and the identity of 2 gives a
map in the reverse direction. In the two systems of conflations
one reads

    3 → 23 → 2⁻,              2⁺ → 12 → 1.

The remaining three objects 13,12,23 are projective-injective.
Together these give exactly five projective and five injective
types, whose images in the original category are U and T.
In particular the two systems in the first table coincide over
B even though they resolve objects in opposite directions.

The basis change from T to U sends [2] to [23]−[3], [1] to
[12]−[2], and fixes the other three generators. Its inverse
sends [3] to [23]−[2] and [2] to [12]−[1]. The indices refer
to the categories on the respective sides.

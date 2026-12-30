# Observable persistence after every Gabriel step

Date: 2026-12-22T10:10:22+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [Gabriel filtration and subcategory argument](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md)
with D⁰=0 and 𝒢(α)=𝒢/D^α. Let L be a field and suppose
𝒢 contains U_L-Mod via a fully faithful exact embedding
preserving colimits with image closed under subquotients.
This applies to each infinite family for an E-finite algebra
as specified there.

## The category that remains

For **any** L-algebra B of at most countable dimension,
consider diagrams of left B-modules on the rational line,
with arrows going from smaller to larger indices. Call
a diagram ephemeral if all its strict transitions are zero.
Put

    Obs(B) = Fun(ℚ,B-Mod) / {ephemeral diagrams}.

We follow [Chazal–Crawley-Boevey–de Silva](https://arxiv.org/abs/1405.5644v1),
who study the observable category over a field (source lines
378–395, 581 ff. and 1155). Their colimit over earlier indices
also occurs in our proof. We include the argument for arbitrary
coefficient algebras.

Every 𝒢(α) with α≥1 contains a full exact copy of Obs(B)
preserving colimits and closed under subobjects and quotients.
These copies survive unchanged under all subsequent
localizations, including the final one. In particular
the Gabriel filtration stabilizes **strictly below** 𝒢.
Its final quotient, though it has no simple objects, has

* a fully faithful exact colimit-preserving embedding of
  every such B-Mod by constant diagrams,
* uniserial bricks with subobjects indexed by all cuts
  of a dense countable order, modulo changes at endpoints,
* a semibrick of cardinality |L|^ℵ₀ and bricks with every
  division endomorphism ring of at most countable dimension
  over L having L in the center.

We claim subquotient closure for observable diagrams.
The constant diagrams have additional subobjects there.
One can arrange that every member of the displayed
semibrick be uniserial.

## Removing the diagonal action

Use the countable L-linear category with vertices the
rationals, scalar endomorphisms and arrow space B for
every i<j, composed by multiplication. As in the preceding
note its L-linear diagram category 𝒜 embeds into 𝒢 with
all the stated closure properties, by the algebra of
finite matrices and its unitization. Call a diagram here
ephemeral if all strict arrows act by zero.

In both diagram categories the ephemeral diagrams form
a localizing subcategory. Indeed for extension closure,
a strict arrow factors into two strict arrows by density,
so kills every extension of ephemeral diagrams. The
remaining closure properties are pointwise. In 𝒜
the ephemeral diagrams are sums of simple vertex
objects. An object with a nonzero strict arrow remains
nonsimple even modulo these diagrams. Given such an
arrow from i to j, cut at two intermediate indices
i<s<t<j and use the subdiagram on the final segment
starting at t. Both it and the quotient have a nonzero
strict arrow by factorization through s and t. Thus
D¹ in 𝒜 consists precisely of the ephemeral diagrams,
and the quotient has no simple objects. The entire
filtration of 𝒜 has stopped.

For clarity, the quotient just obtained is Obs(B).
Restriction from B-module diagrams to 𝒜 forgets the
diagonal B-action except for scalars and gives the arrow
b from i to j by multiplying the transition by b.
In the other direction take

    X⁻_j = colim_{i<j} X_i,

using arrows 1. There is a B-action, by using any
intermediate index i<h<j and acting with the arrow b
to h on a representative from i. The action is independent
of the choices and respects products by using strictly
increasing intermediate indices. The functor is exact
and preserves colimits. Its values are ordinary diagrams
of B-modules.

On composing in either order the maps X⁻_j→X_j give
a natural comparison into the identity functor, in the
appropriate diagram category. The kernel and cokernel
are ephemeral. A vector in the kernel dies by the index j,
so all strict arrows from j kill its class, using a
factorization through j. Every strict arrow into j
has image in the comparison by an intermediate index,
giving the cokernel assertion. This proves the equivalence
of quotients, and the subcategory argument proves survival
in every subsequent 𝒢(α).

## Explicit objects

A constant diagram has no nonzero ephemeral subobject or
quotient since it has invertible transitions and the order
has neither a first nor a last index. Thus its Hom spaces
with other constant diagrams are unchanged by fractions.
This proves the full exact embedding of B-Mod. It preserves
colimits, and its closure under subquotients and sums is
the whole Obs(B): every diagram is a quotient of a sum
of diagrams constant on a final segment, by using the
values at all possible starting indices.

A constant simple gives a uniserial brick. Its subobjects
before localization are final segments, and two distinct
ones have the same image precisely when they differ by
a single point. The uniserial assertion holds in 𝒢(α)
by subquotient closure of the observable image. For the
semibrick take B the free associative algebra on countably
many generators and the one-dimensional characters, giving
all the stated types at once. For a prescribed division
algebra take its opposite for B and the regular module.

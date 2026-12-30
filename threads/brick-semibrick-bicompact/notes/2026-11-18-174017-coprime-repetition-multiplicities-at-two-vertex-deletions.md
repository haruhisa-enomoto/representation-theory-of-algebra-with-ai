# Coprime repetition multiplicities at two vertex deletions

Date: 2026-11-18T17:40:17+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.
Updated: 2026-11-18T17:41:51+09:00 (detection at the original brick's vector and stability weight).

Let A be a finite-dimensional basic algebra over an algebraically
closed field. Put eⁱ=1−eᵢ, Bᵢ=eⁱAeⁱ, Rᵢ=A/AeⁱA and xᵢ=dim eᵢX.
For a nonsimple brick X write eⁱX as a direct sum of mᵢ copies
of Mᵢ, where mᵢ is the greatest common divisor of its Krull–Schmidt
multiplicities. This restriction is nonzero, since the deleted quotient is
local and its only brick is its simple. Mᵢ can be decomposable.
Let |Y| denote ordinary module dimension.

**Theorem.** If A is brick-discrete, mᵢ and mⱼ are coprime whenever
i≠j and either vertex is loopless, or there is no ordinary arrow
between the two vertices in either direction. In either case a brick
having a third support vertex satisfies

    |Mᵢ| |Mⱼ| ≥ |X|/(dimₖ A)².                                     (1)

Consequently, if infinitely many bricks have restrictions at two
such deletions that are powers of modules of uniformly bounded
dimension, A has an infinite semibrick of one ordinary vector.
The modules whose powers occur may vary, and their endomorphism
algebras and numbers of indecomposable summands are unrestricted.
If the input bricks are individually stable at integral weights,
the conclusion is a common-weight stable family. In fact a single
brick violating the indicated coprimality yields a family at its
own ordinary vector, stable at any prescribed weight stabilizing it.

## A congruence at a single vertex

Suppose first X has no Sᵢ in its socle. Write M=eⁱX=M₀ᵐ, and
I(M) for its intermediate extension. Then X is the preimage of
an Rᵢ-submodule U of F(M), the quotient of coinduction by I(M).
In particular U=X/AeⁱX. Its ordinary dimension at i is congruent
to xᵢ modulo m. [The coinduction description and its Hom formula](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

Fix both the corner M and the isomorphism type of the Rᵢ-module U.
Its embeddings into F(M) form a nonempty open subset of the
linear space Hom_Rᵢ(U,F(M)). Isomorphisms act by Aut_Bᵢ(M) on
the target and Aut_Rᵢ(U) on the source. The stabilizer for a brick
is the common scalars, since a corner endomorphism preserving the
image gives an endomorphism of X and the embedding determines the
map on the source uniquely. The brick locus is open by these
linear morphism equations. All its modules have one ordinary
vector. In a brick-discrete A its finitely many orbits have equal
dimension and hence the dimension of the full embedding space.
This gives the exact equality

    1 = m² dim End_Bᵢ(M₀) + dim End_Rᵢ(U) − m dim Hom_Rᵢ(U,F(M₀)).  (2)

In particular dim End_Rᵢ(U)≡1 (mod m), and U=0 forces m=1.
The quotient C=F(M)/U also has dim End_Rᵢ(C)≡1 (mod m).
Indeed the same orbit argument on the open space of epimorphisms
F(M)→C replaces the last two terms of (2) by dim End_Rᵢ(C)
and −m dim Hom_Rᵢ(F(M₀),C). For a loopless i the local quotient
Rᵢ is k. Thus

    xᵢ² ≡ 1 (mod mᵢ),       gcd(xᵢ,mᵢ)=1.                        (3)

If X has Sᵢ in its socle, it has none in its top since X is a
nonsimple brick. Apply (2) to DX over Aᵒᵖ; duality preserves
xᵢ and all repetition multiplicities. More generally at a looped
i, (2) gives gcd(mᵢ,t)=1 whenever the entire U is a t-fold
direct sum in the relevant orientation.

For an arbitrary A, the codimension c of the orbit of the given
brick in the embedding space is nonnegative and satisfies

    c ≡ 1−dim End_Rᵢ(U) (mod m).

If this residue is nonzero, all brick orbits in that fibre have the
same positive codimension. Their open locus then has infinitely many
orbits. Moreover if X is stable at θ, the θ-stable locus is also a
nonempty open in the embedding space. Indeed the universal images
and their preimages in the fixed coinduced module are subbundles of
constant vertex ranks; on a local choice of bases one can use
openness of stability in the ordinary representation variety.
Consequently the family has vector [X] and can preserve any one
specified stability weight of X. The epimorphism chart has the
same conclusion with C instead of U. For the dual orientation
use the negative weight on DX and dualize the family back.

## Comparing two deletions

For i≠j the multiplicity mⱼ divides xᵢ, since the i-space belongs
to the restriction deleting j. Thus (3) gives the assertion for
a loopless i, regardless of the loops or arrows at j.

There is a directed test even when both vertices have loops. In the
cogenerated orientation at i, it suffices that no arrow points from
j to i. Put e'=1−eᵢ−eⱼ. Every path from j to i then passes through
a vertex of e', so eᵢAeⱼ⊆eᵢAe'Aeⱼ. It follows that

    U = eᵢX / eᵢAe'X.

Both the space and its eᵢAeᵢ-action on the right depend additively
on eʲX. The two-sided ideal through eⁱ acts by zero. The displayed
module is therefore an mⱼ-fold power as an Rᵢ-module. Any prime
dividing mⱼ would divide dim End_Rᵢ(U) if it also divided mᵢ,
contrary to (2). The dual test at a generated X excludes a common
prime when no arrow points from i to j. In particular nonadjacency
suffices without knowing either orientation. If mᵢ and mⱼ share
a prime, both vertices must have loops. Also, when i and j both
occur in the top of X or both in its socle, there must be arrows
in both directions. When i occurs in the top and j in the socle
there must be an arrow from j to i.

The same tests detect a family at an individual brick even over an
algebra already having other families. Suppose a prime divides both
mᵢ and mⱼ and one of the two indicated coprimality conditions
holds. At a loopless vertex the prime divides xᵢ and hence
dim End_Rᵢ(U)=(dim U)². In the directed test the prime divides
dim End_Rᵢ(U) since U is an mⱼ-fold sum. In either case the orbit
codimension is one modulo this prime. The preceding argument
therefore gives the family at [X].

For h different from i and j, both multiplicities divide xₕ.
If they are coprime and xₕ>0 then mᵢmⱼ≤xₕ≤|X|. A nonsimple brick
is induced onto or embeds into coinduction from each single
deletion, according as it has no deleted simple in the top or
socle. Thus |X|≤(dimₖ A)|eⁱX|, and the same holds for j.
Substituting |Mᵢ|=|eⁱX|/mᵢ and |Mⱼ|=|eʲX|/mⱼ proves (1).

If |Mᵢ| and |Mⱼ| are bounded, (1) bounds all bricks with a third
support vertex. The others come from the quotient supported on
i,j. If this quotient is brick-infinite, the [two-simple
theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md#consequences-for-the-network-in-rank-two) gives a stable fixed-vector family which inflates to A.
Otherwise only finitely many bricks have this support. This proves
the theorem by contradiction, using [Mousavand–Paquette's
fixed-vector semibrick equivalence](https://arxiv.org/abs/2407.20877v2).
The same proof needs only |Mᵢ| |Mⱼ| / |X| tending to zero on an
unbounded sequence.

For infinitely many individually stable input bricks of bounded
ordinary dimension, some vector and some set of dimension vectors
of proper submodules occur infinitely often. A stability weight
of one such brick works for all of them. For unbounded stable
input with a third support vertex, eventually (1) fails if
|Mᵢ||Mⱼ|/|X| tends to zero. Its proof then forces a common prime
and gives a family at the chosen input weight. The two-vertex
support case already gives a stable family by the rank-two
theorem.

For a set of s≥3 positive support vertices with pairwise coprime
mᵢ (in particular a set of loopless vertices), the product of
the other s−1 multiplicities divides xᵢ at each member i.
Hence (∏mᵢ)ˢ⁻¹≤∏xᵢ≤(|X|/s)ˢ. Some mᵢ≤(|X|/s)¹⁄⁽ˢ⁻¹⁾, and the
dimension of the corresponding Mᵢ is at least
s¹⁄⁽ˢ⁻¹⁾ |X|⁽ˢ⁻²⁾⁄⁽ˢ⁻¹⁾ /(dimₖ A). This bound concerns
actual direct-sum multiplicities. Large isomorphic submodules
and quotients of a restriction need not give a large mᵢ.

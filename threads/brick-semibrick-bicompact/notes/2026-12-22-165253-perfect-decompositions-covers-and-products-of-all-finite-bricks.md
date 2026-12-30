# Perfect decompositions, covers and products of all finite bricks

Date: 2026-12-22T16:52:53+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field. Write

    B=⊕_C C,               P=∏_C C,

with one representative of each isomorphism class of finite
bricks. Add B consists of the summands of arbitrary sums of
copies of B. For a class 𝒞, a cover of M is a map U→M from
an object in 𝒞 through which every map from 𝒞 factors and
on which every endomorphism of U preserving the map is
invertible. A module has a perfect decomposition if every
local direct summand of each member of its Add class is a
direct summand.

## One-sided tests

The following are equivalent, each on the **given side**
of the algebra.

1. There are finitely many finite brick types.
2. There is no infinite chain of proper embeddings between
   finite bricks.
3. There is no sequence of nonisomorphisms of finite bricks
   with all initial composites nonzero.
4. B has a perfect decomposition.
5. Add B is closed under filtered colimits.
6. Add B is covering in all modules.
7. B is pure-injective.
8. P is pure-projective.
9. The inclusion B→P splits.

Thus each test characterizes τ-tilting finiteness. In 5
and 6 it suffices to test countable direct limits of single
finite bricks along proper embeddings. In 7–9 one can
equally well require the assertion for all countable lists
of distinct finite bricks.

For the standard equivalence involving perfect decompositions
see [Angeleri Hügel–Saorín, Theorem 1.1 and Examples 1.5(3)](https://www.mscand.dk/article/download/14981/12976)
(Math. Scand. 98 (2006), pp. 21 and 24, local derivative
angeleri-saorin-2006-perfect-decompositions, lines 69–116,
300–309). In particular for sums of finitely presented
modules the perfect decomposition condition is equivalent
to 5. Its criterion by locally T-nilpotent families gives
3⇒4 since the source of a composite is finite. The product
proof below is a form of Chase's argument, compare
[Breaz–Rafiliu, §2, source lines 195–249](https://arxiv.org/abs/2501.08993v2).
We give the elementary arguments to make the countable
witnesses explicit.

### Covers and direct limits

Brick-infinitude implies failure of 2 by
[the construction at a maximal torsion class](2026-12-22-163709-infinite-bricks-as-maximal-directed-unions-of-finite-bricks.md).
In a nonzero composite of nonisomorphisms no type of
brick can occur twice. Otherwise the intervening part is
an automorphism, forcing its first arrow to be split
monic, hence an isomorphism. Thus 1⇒3⇒2.

For clarity here is the cover argument for an arbitrary
list ℬ of finite brick types in place of all of them. Write
Rad(C,D) for all morphisms for distinct types, zero when
C=D. Assume 3 on this list. For each C∈ℬ take lifts of
a right End(C)-basis of

    Hom(C,M) / Σ_{D∈ℬ} Hom(D,M) Rad(C,D).

The resulting family defines a cover p:U→M from a direct
sum of members of ℬ. Indeed express any map via the basis
and finitely many terms through radical arrows. Repeat
on the latter terms. If the tree of nonzero composites
did not terminate, finite branching would give an infinite
branch contradicting 3. This proves factorization on each
member and hence on the Add class. For any endomorphism
a of U preserving p, the matrix of 1−a has only radical
entries by independence of the basis. It is locally
nilpotent on each finite subsum by the same finite branching
argument, since maps from each finite summand have finite
support. The geometric series gives the inverse of a.

Conversely if 3 fails take the colimit M of a violating
sequence. It is nonzero and has no nonzero finite-rank
endomorphism by [Claim 338](2026-12-22-161853-descending-chains-nonzero-composites-and-filtered-colimits-of-individual-bricks.md), whose argument
for this implication does not require image closure.
In particular M is outside Add ℬ, since a nonzero summand
of a sum of finite modules admits a nonzero endomorphism
factoring through a single summand, by inserting the
projections one at a time.

In fact every nonzero summand U of a sum of these bricks
contains a direct summand C∈ℬ. Write the idempotent of U
on the sum. If it has a nonzero entry between copies of the
same type then this entry factors an isomorphism through U.
Otherwise take a nonzero fixed vector of the idempotent
and compress to its finite support. The compressed matrix
still fixes the vector but is nilpotent, since a nonzero
path through radical entries cannot repeat a type. This
is impossible.

If p:U→M were a cover from Add ℬ then U≠0, by the
structure maps. Split off C as above. The component from
C factors through a stage D≄C by finite presentation
and absence of repetitions. Lift D→M back to U through
the cover. Replace the identity on the summand C by the
resulting map C→D→U and keep the identity on its
complement. The resulting endomorphism preserves p and
has zero component to C everywhere, since the composite
C→D→C vanishes. This contradicts minimality.

This proves the assertions about 3–6, including the
countable witnesses by using the chain of embeddings in
the case of all finite bricks. For any image-closed H
without infinite semibricks, 3 on its list, equivalently
the cover property or closure under filtered colimits,
is exactly the descending chain condition on L(H) by
Claim 338.

### Sums and products

If the list is finite the tests are immediate. For a
countable chain C₁↪C₂↪⋯ of proper embeddings of bricks
there are no nonzero maps from C_j to C_i when j>i.
Indeed composition with the inclusion would contradict
the brick property at C_j. The following works for **any**
sequence of nonzero finite modules with this vanishing.

There can be no retraction of their product onto their
sum fixing the sum. Each component to C_i kills the full
tail product after i. In fact vanishing of Hom(−,C_i)
persists under products by k-duality and tensoring with
the finitely presented right module D C_i. Thus the
retraction would have to give all coordinate projections
on every element, an impossibility. This excludes pure
injectivity of the sum by the pure inclusion in the product.

Nor is the product pure-projective. Define subfunctors
of the underlying space of a module Z by

    P_j(Z)=⋂_{i<j} ⋂_{f:Z→C_i} ker f.

They commute with products and direct sums, by the same
tensor test or by testing the elements killed by all tensors
from each D C_i. They decrease in j, and P_j(C_j)=C_j,
P_{j+1}(C_j)=0. If the product were pure-projective, it
would be a summand of a direct sum of finite modules. For
a brief explanation take the pure epimorphism given by
all maps from finite modules and split it. Use i for the
inclusion in such a direct sum. At position j put a nonzero
vector x_j supported there in the product. Then i(x_j)
belongs to P_j but not to P_{j+1} by the retraction.

Choose a subsequence recursively, after each step going
far enough that the P filtration has stabilized on the
finite supports of all earlier images. Each new i(x_j)
has a coordinate outside these supports detecting its drop
from P_j to P_{j+1}. The image of the product vector with
all chosen x_j has nonzero projection to each such new
coordinate. Indeed the earlier terms give zero there and
the whole later tail lies in P_{j+1}. This contradicts
finite support.

Finally a pure-injective sum or pure-projective product
on the full brick list would pass to each sublist by
direct summands. A splitting for the full list would
restrict to one on the sublist by projection. This proves
the remaining claims.

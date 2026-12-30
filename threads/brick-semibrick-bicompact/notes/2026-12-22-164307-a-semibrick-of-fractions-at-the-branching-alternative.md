# A semibrick of fractions at the branching alternative

Date: 2026-12-22T16:43:07+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [tree of negatives](2026-12-22-163937-simultaneous-control-of-extensions-in-a-tree-of-relative-simples.md). In particular
𝒩 is any nonempty list of negative labels for one torsion
pair (t,f) in finite modules over A satisfying the hypothesis
on independent tuples there. Write κ=|k|^ℵ₀ and
δ=max(|k|,ℵ₀). A union will always mean a directed union.
Each union of these negatives receives no maps from t,
every proper quotient belongs to Gen t, and maps to a
module in ℱ=t^⊥ are determined on any nonzero submodule.
Every infinite union also has zero Hom into f. Thus it
is in D(t), the common core.

## The semibrick

There is a semibrick of κ infinite modules G in D(t),
all directed unions of the indicated finite bricks.
They satisfy

* F=End(G) is a **commutative field** countably generated
  over k as a field,
* dim_F G = ℵ₀, and dimₖ G≤δ,
* all have the same finite submodule types, precisely
  submodules of the U_i in the preceding note.

If F is algebraic over k then the construction already
works with a countable chain and dimₖ G=ℵ₀. In general
G is a union of copies of a countably infinite-dimensional
module X along its own injective endomorphisms. For t
maximal non-functorially finite with the **second**
alternative of the [generic brick test](2026-12-22-163800-the-common-extension-test-for-a-generic-brick-at-a-maximal-torsion-class.md),
take the full list of negatives. The finite submodule
types are then exactly Sub N(t), and t is recovered as
the finite left annihilator of any one G.

### Passage to fractions

For each infinite word ω take X=X_ω along the indicated
chain. Write E=U₀, R=End(X), F=Frac R and

    G=G_ω=F⊗_R X.

Indeed R is a commutative domain by the preceding note.
Restriction to E embeds R as a vector space in Hom(E,X),
so dimₖ R≤ℵ₀. Each nonzero endomorphism is monic, hence
X embeds in G. The directed union of the copies r⁻¹X for
0≠r∈R is all of G. It is still a directed union of the
given finite negatives. In particular the finite submodule
types are unchanged.

Restriction gives

    End(G)  →  Hom(X,G),           c ↦ c|X,

and both sides consist exactly of multiplications by F,
with restriction understood on the right. Indeed any
map X→G takes E inside one r⁻¹X. On multiplying it by r
we get a map into G taking E inside X, so its image lies
in X by the second property of the tree. Thus the original
map is multiplication by a fraction. These multiplications
extend, and restriction is injective by uniqueness on E.
If X′ is from a word differing infinitely often, the same
argument and the third property of the tree give

    Hom(X′,G)=0,                   Hom(G′,G)=0.

Take κ words with pairwise infinitely many differences,
for example by repeating every coordinate infinitely
often on disjoint infinite sets. This proves the asserted
orthogonality.

The k-size bound follows from that on R. When F is algebraic
over k, R is a field since its nonzero elements have inverses
given by polynomials, so G=X. In all cases dim_F G≤ℵ₀.
To see that the dimension is infinite one can use just
the chosen arrows. At every level U_i one can take two
components of the independent tuple into U_{i+1}, with
the fixed preliminary and final embeddings attached.
Thus

    Hom(U_{i+1},G)² → Hom(U_i,G)

is an injective map of F-spaces at every step, with all
these spaces nonzero. Consequently Hom(E,G) has infinite
F-dimension, which suffices.

## Persistence under changing the tail

We record an extra property needed to compute extensions.
For each r∈R, all words τ agreeing with ω up to a sufficiently
late level have a unique endomorphism r_τ of X_τ agreeing
on E with r via the common prefix. Here the prefix contains
the image rE. If τ agrees through i and U_j⊆U_i is an
earlier stage with r(U_j)⊆U_i, then r_τ also agrees with
r on U_j using this prefix.

Indeed take the combined step for a level containing rE
in the tree construction. By equation (2) there, whenever
the new union shares this step and the prefix leading to
it, at each subsequent stage U_l the map on the common
E extends over U_l in some further negative target
containing that stage. Take that target after the
preliminary maximization at U_l by first going to a
later stage, applying (2), then restricting the source
to U_l. The preliminary maximization therefore supplies
the extension over U_l inside X_τ. Uniqueness on E gives
compatibility and proves the assertion.

In particular for any fixed r,s∈R their sums and products
are transported to the corresponding sums and products
for **every** sufficiently long common prefix. For products
include sE and the r-image of a stage containing sE and
use agreement there. A nonzero endomorphism stays nonzero.
No single prefix working simultaneously for all elements
of the ring is claimed.

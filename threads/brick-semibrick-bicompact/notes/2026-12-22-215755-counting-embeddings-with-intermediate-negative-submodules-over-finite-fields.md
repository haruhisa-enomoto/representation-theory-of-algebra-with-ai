# Counting embeddings with intermediate negative submodules over finite fields

Date: 2026-12-22T21:57:55+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [general embedding theorem](2026-12-22-215616-a-general-embedding-into-a-long-negative-label-determines-the-target.md)
with k now **finite**, of order q. Keep splitting, E-finiteness,
I, N, D, M, and a ≼-maximal source U in M. Existence and cofinality
of these choices, (2)–(7) of that note and both linear codimension
estimates use no infinitude of k.

## Result

Fix K>0. For V∈D and a placement V⊆Y as there, among all maps
a:U→V the proportion of nonzero maps satisfying

    aU ⊊ Z ⊆ Y,   Z of type in M,   |Z|≤K|V|   ⇒   V⊆Z         (1)

tends to one uniformly as |V|→∞. In particular the full assertion
inside V itself holds by taking K=1. For any fixed r there are
r-dimensional spaces of maps all of whose nonzero elements have
(1). A uniformly random such r-plane in Hom(U,V) works with
probability tending to one, by the union bound on its nonzero
vectors. We do not require the same r-plane for different Y.

## Counting one type

Write H=Hom(U,V), h=dim H≥c|V| on a tail. For one contributing
type Z the bad nonzero maps for that type are the decomposable
tensors in H under the composition injection (5) of the cited note.
Recall that types having a copy through V can be dropped entirely.
Let S be that set of bad maps for Z. Suppose the two sorts of linear
spaces in S∪{0} given by fixing one factor have dimensions at most l.
Then

    |S| ≤ 2q^l + q^(h/2+2),                                     (2)

where here |S| means cardinality. Indeed ordered pairs sharing
a factor up to scalar contribute at most 2|S|q^l. Any other
pair has sum of tensor rank two. For a specified sum both
summands belong to the tensor product of its two-dimensional
row and column spaces, giving at most q⁴ choices of the first
summand. There are at most q^h sums. This proves (2).

There are at most nK|V| types under consideration since each
fixed dimension gives a semibrick of at most n simple types of
a wide category, by E-finiteness. Thus any fixed linear drop
l≤(1−ε)h suffices for all those types together. Such a drop is
automatic when fixing U→Z. It remains to count the cases where
a particular copy Z⊂Y has

    L_Z=Hom(U,Z) ∩ H,         dim L_Z>3h/4.                    (3)

The intersection is taken inside Hom(U,Y). For a type with such
a copy, at most q^(h/4+1) further bad maps arise outside L_Z.
Indeed any of them must have a second factor independent of the
one defining this copy. In each coset modulo L_Z two of them
differ by a tensor with that fixed second factor. If their first
factors were independent, projecting modulo the fixed second
factor would contradict equality of their nonzero images. Thus
in any nonzero coset they have proportional first factors and
their differences vary in at most a line of L_Z.

## Compressing the exceptional subspaces

Divide the range of hom(U,Z) into consecutive half-open bins of
width h/2. The number of bins is bounded independently of V and Y
since hom(U,Z)≤|U|K|V|. Within a bin, two copies satisfying (3)
whose types are comparable by embedding must be nested in Y.

Indeed let j:Z→Z′ be an embedding of those types. Inside
Hom(U,Z′) the image of Hom(U,j) has codimension less than h/2.
But dim(L_Z∩L_Z′)>h/2. Thus some nonzero U-image in Z⊂Y is
also in jZ⊂Z′⊂Y. Joint evaluation forces jZ=Z as submodules
of Y. This includes uniqueness for a single type.

Consequently in each bin the copies in (3) have at most n
maximal members, since incomparable types are Hom-orthogonal.
All their spaces L_Z are covered by those for the maximal
members. Each of the latter has codimension tending uniformly
to infinity by (7) and (2) of the cited note. The resulting
bounded number of spaces contributes a vanishing proportion.
Together with (2) here and the coset estimate, this proves (1).

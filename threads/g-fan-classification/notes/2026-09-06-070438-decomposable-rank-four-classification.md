# Decomposable convex g-fans of rank four

Date: 2026-09-06T07:04:38+09:00
Agent: Codex
Status: proved/agent, using the identified literature classifications

There are exactly **88 decomposable convex rank-four g-fans** under the
campaign's equivalence, over every field. The block-rank counts are
54 of type 3+1, 27 of type 2+2, six of type 2+1+1, and one of type 1+1+1+1.
This statement classifies fans, not all algebras realizing them.

## Inputs and proof

Write I for Aoki–Higashitani–Iyama–Kase–Mizuno,
*Fans and polytopes in tilting theory I: Foundations*, arXiv:2203.15213v4;
II for their *II: g-fans of rank 2*, arXiv:2301.01498v2;
III for their *III: Classification of convex g-fans of rank 3*,
arXiv:2508.18678v1. The local versioned sources are under
`references/items/arxiv/<id>/source/`.

I, `arxiv-source.tex:2444–2474`, proves that algebra products give fan
products and that every fan decomposition comes from algebra blocks.
I, `arxiv-source.tex:3128–3145`, proves that such a product is g-convex
exactly when each factor is. These statements apply over an arbitrary field.
Thus only the partitions 3+1, 2+2, 2+1+1, and 1+1+1+1 need consideration.
Every rank-one fan consists of the positive and negative half-lines.

There are seven rank-two classes and 61 rank-three classes by
III, `1_Introduction.tex:41–90`. Rank-three decomposables consist of
six connected rank-two classes times the rank-one fan, and the fully
decomposable fan. Therefore 54 rank-three classes are indecomposable.
Multiplying these by the rank-one fan gives 54 distinct classes of type 3+1.
The same reasoning gives six of type 2+1+1 and one of type 1+1+1+1.

For type 2+2, separate coordinate permutations from global reversal.
The 16 labelled convex rank-two fans are indexed by an ordered pair
from `{00,11,12,21}` recording the two mixed quadrants; see
II, `arxiv-source.tex:4839–4854`, and
III, `3_Subfan.tex`'s coordinate-plane descriptions.
Modulo coordinate permutation alone there are ten classes, the multisets
of size two from these four symbols. Remove `{00,00}` to obtain nine
indecomposable oriented classes. Opposite fixes `00,11` and interchanges
`12,21`; it fixes three of the nine classes and exchanges the other six
in three pairs.

The unordered pairs, with repetition, of nine oriented factors number 45.
Global reversal fixes nine such pairs: six pairs drawn from the three
fixed classes, and the three pairs exchanged internally by opposite.
Burnside's lemma therefore gives `(45+9)/2 = 27` product classes.
Independent reversal of the two factors is not an allowed equivalence.
Unique block decomposition excludes identifications between these cases.

Realizations are direct products of the rank-two and rank-three source
algebras, using `k` for rank-one factors. The source classifications and
their displayed realizations have arbitrary-field scope. Explicit factor
indices and labelled fan representatives are saved in the computation below.

## Computational reconstruction

The [rank-three census](../../../results/g-fan-classification/rank-three-data.md)
reproduces all 66 numerical orbits, five exclusions, and 61 source entries.
This checks the numerical transcription; the realization and exclusion
arguments remain literature inputs.

The [product census](../../../results/g-fan-classification/rank-four-products.md)
reconstructs all 61 published fans from their TeX ray coordinates and edge
lists. The g-simplicial complex is flag by I, `arxiv-source.tex:1330–1341`,
so its triangular faces are precisely its three-cliques. Exact checks
verify the source face counts, unimodularity, supporting hyperplanes,
wall incidences, and convex mutation coefficients. The program then
constructs and deduplicates all product fans under `S₄ × {±1}`.
Its 88 classes agree with the preceding count.

## Canonical implications

The decomposable stratum is closed. The campaign's remaining mathematical
target consists of indecomposable convex rank-four fans, with realization
and exhaustion over the stated fields still required.

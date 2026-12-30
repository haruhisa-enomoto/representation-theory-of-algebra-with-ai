# Independent audit of the multinomial filtration bound

Date: 2026-09-06T21:50:11+09:00
Agent: codex, manuscript-writing session; independent of the authoring session
Evidence: proved/agent; no owner-check or publication-novelty certification

## Conclusion and scope

The proof of Claim 23 in the [original note](2026-09-06-205026-tau-tilting-finite-multinomial-filtration-bound.md)
passes this independent audit. For a tau-tilting-finite finite-dimensional
algebra A over any field and a finite module M with simple composition
multiplicities d_i and length m=sum_i d_i, it proves

```text
b_A(M) <= m! / product_i(d_i!) <= m!.
```

The count is of actual submodule flags. In particular the factorial bound
holds for representation-finite algebras. Neither basicness nor splitness
nor algebraic closure is required. The argument can be written directly
for right modules, as in the current manuscript: the Aoki et al. source
already uses right modules, and Ringel's torsion-class argument is valid
on either side. The left-module statement follows by using the opposite
algebra; tau-tilting finiteness is invariant under this passage.

The audit read the entire proof, checked both imported results in their
local TeX sources, and checked the combinatorial injection independently.
No numerical experiment or QPA calculation is used.

## Filtrations and polytope edges

Let P(M) be the convex hull of the simple-multiplicity vectors of
submodules of M. For a brick chain filtration with bricks B_1,...,B_t,
put T_i=T(B_1,...,B_i) and U_i=T_i intersect {}^perp B_i.
The earlier bricks belong to {}^perp B_i, so Ringel's Proposition 7.3
gives the cover U_i<T_i.

The identifications t_{T_i}(M)=M_i and t_{U_i}(M)=M_{i-1} in the
original proof are valid. In the first, Hom-vanishing propagates through
source quotients and extensions and through target extensions. In the
second, the inclusion of t_{U_i}(M) into M_i has zero composite with
M_i/M_{i-1}, since this quotient is filtered by B_i. This realizes an
entire homogeneous filtration factor by one torsion-class cover.

Aoki et al.'s contraction theorem applies to all these torsion classes:
tau-tilting finiteness makes them all functorially finite. A cover either
contracts to one vertex or gives an edge of P(M). Here its torsion parts
are distinct, so it gives an edge. Reversing the source's downward
Hasse-quiver orientation gives the required increasing path.

There is a useful elementary replacement for the cited vertex-uniqueness
lemma. If U and V have the same class x and U is not V, set
delta=[U/(U intersect V)]. Equality of their classes implies delta is
nonzero. Then

```text
[U intersect V]=x-delta,    [U+V]=x+delta.
```

Thus x is the midpoint of two distinct points of P(M), and cannot be a
vertex. Consequently a vertex class determines the actual submodule.
This proves that the map from filtrations to edge paths is injective.

## Counting increasing paths

The original integral-polytope lemma is valid also for polytopes of
smaller dimension and for edges parallel to a coordinate axis.
For an increasing non-axis edge with difference delta, its normal cone
spans delta-perp and has dimension r-1. The relative interior therefore
contains an exposing functional not vanishing on the entire support of
delta: otherwise its span would have dimension at most r-2.

Its supported coordinate values have both signs. Ordering positive
unit steps first, zero steps next, and negative steps last makes every
proper intermediate point lie strictly beyond the supporting hyperplane.
For an axis edge the intermediate points lie in its relative interior.
In both cases no intermediate lattice point is a polytope vertex.

Fixing one such replacement for each edge makes concatenation injective:
the polytope vertices visited by the unit-step path recover precisely
the original edge-path vertices. This also handles paths of different
lengths. The number of unit-step paths is the stated multinomial
coefficient. The zero module has one empty filtration and causes no
exception. Arbitrary refinements of comparable lattice points would
not prove injectivity; the vertex-avoidance argument is essential.

## Source checks and publication position

- Ringel, *Brick chain filtrations*, local source
  `references/items/arxiv/2411.18427v4/source/bricks5.tex`, lines
  1069–1086: Proposition 7.3 and its proof match the required cover.
- Aoki–Higashitani–Iyama–Kase–Mizuno, *Fans and polytopes in tilting
  theory I: Foundations*, local source
  `references/items/arxiv/2203.15213v4/source/arxiv-source.tex`, lines
  1019–1021 (right modules and arbitrary field), 1248–1263 (g-finiteness
  and all torsion classes being functorially finite), 3339–3365
  (contraction convention), and 3370–3428 (contraction theorem and proof).
  [Higashitani's publication list](https://sv2-mat.ist.osaka-u.ac.jp/~higashitani/papers.html),
  checked on the date above, lists this paper as forthcoming in
  *Compositio Mathematica*. A manuscript citation should reflect this
  journal status; no volume, pages, or DOI were verified here.
- Asai–Iyama–Mousavand–Paquette, *Brick-splitting Torsion Pairs and
  Trim Lattices*, local source
  `references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex`,
  lines 1375–1425: increasing Newton-polytope paths are already used
  for the sum of all bricks of a brick-finite algebra and the
  characterization of brick-directed algebras. This is a relevant
  antecedent for the interpretation, but this passage does not give
  the multinomial bound for arbitrary M.

Focused public searches did not locate the same counting statement.
This is limited comparison, not a certification of novelty. The
polytope interpretation and contraction theorem must be credited to
their sources; the argument to present here is their application to
arbitrary brick chain filtrations together with the path-counting lemma.

## Manuscript assessment

Recommend including Claim 23 as a main positive result, in a short
section after the general uniform bound and before the Kronecker
counterexamples. It explains a substantial class on which the factorial
bound holds and gives a reason tied to torsion theory. State the needed
consequence of the contraction theorem explicitly; there is no need to
develop g-fans or schemes to use it. Prove the elementary counting lemma
and the filtration-to-edge argument in full.

Claims 20–22 and their notes were also read, but their literature inputs
were not independently audited to the same depth. They are not needed
for this theorem. The rigid-hereditary estimates are more specialized;
the family theorem needs a separate geometric development; the global
counting identity needs complete brick chains. Recommend leaving these
in the research thread for now rather than expanding the present paper
in all three directions. No manuscript edit is part of this audit.

# Finite Cohen–Macaulay type in the ICM question

Date: 2026-12-23T15:22:21+09:00
Agent: Codex
Status: proved/literature

## Scope and attribution

[AUS-060](../status/AUS-060.md) comes from [Auslander's ICM paper](../CORPUS.md#aus-f098),
printed p. 340, PDF p. 3. For the complete Cohen–Macaulay quotients of
power series rings there, over an algebraically closed field k, one now
has necessary and sufficient criteria in every dimension. This includes
characteristics two, three and five.

The source is [*Finite Cohen-Macaulay type in arbitrary characteristic*,
hexagon:2612.01446v1](https://hexagonmath.org/2612.01446v1),
local source,
lines 95–164, especially the theorems labelled `main` and `all-dims`.
Bernhard Boehmler is the contributor. The submission declares no human
author, primarily AI-generated text and partial human understanding.
This is preprint evidence. The assessment here is for the intrinsic
criteria and the two exceptional complete local rings. It does not
require the later equation tables or their external classification
inputs. There is no claim of independent priority or owner verification.

## Answer

Write S for the ring, m for its maximal ideal, d for its dimension, μ
for minimal number of generators and L for a canonical module. Count
ordinary finitely generated maximal Cohen–Macaulay (MCM) modules,
including S. Regular rings always have finite type. For a singular
ring use the following list.

* In dimension zero, m must be principal and this suffices.
* In dimension one, require reducedness. For the normalization B in
  the total quotient ring the two remaining conditions are μ(B)≤3
  and μ((mB+S)/S)≤1.
* In dimension two, require normality. The remaining condition is the
  absence of an indecomposable MCM of rank seven. Equivalently do this
  finite test. Set X₀=S and take X₁ the middle term of the nonsplit
  extension of m by L. If Xᵢ is indecomposable for 1≤i≤5, take the
  actual almost split sequence ending at Xᵢ. Delete one summand
  (L⊗Xᵢ₋₁)** from its middle term to obtain Xᵢ₊₁. Here the double dual
  is over S. Accept as soon as a decomposable module occurs among
  X₁,…,X₆. Reject if all six are indecomposable.
* For d≥3 in the Gorenstein case, require an isolated hypersurface
  singularity of multiplicity two. Put c=3·2^(d−1). The remaining
  condition is that every vertex at undirected distance at most c
  from S in the ordinary MCM Auslander–Reiten quiver has rank at most
  c. Thus one needs a bounded exploration with decompositions and
  almost split maps. The distance and the threshold use the same c.
* For d≥3 in the non-Gorenstein case, require d=3 and one of exactly
  the following two k-algebra isomorphism types.

      k[[x,y,z,u,v]] / (xz−y², xv−yu, yv−zu)
      k[[x²,xy,xz,y²,yz,z²]]  inside k[[x,y,z]]

These are equivalences. They classify by ring invariants and finite
module constructions. No a priori list of the MCM modules, algorithm
for comparing arbitrary formal power series, or choice of a quotient
by a group action is presupposed.

## Source and proof checks

The original question is in equal characteristic. The preprint also
handles complete rings of mixed characteristic under its residue field
hypothesis. Its statements about a chosen coefficient field in lines
133–145 give exactly the two k-algebras above in the ICM scope. In
particular the even subring has the same meaning in characteristic two.

The following are the checks used for this status.

1. In dimension zero a principal maximal ideal gives an artinian chain
   ring. In the ICM setting this is k[[t]]/(tⁿ), so Jordan blocks suffice.
   Otherwise hyperplanes in m/m² give pairwise distinct colength-two
   ideals, hence nonisomorphic indecomposable cyclic quotients by
   their annihilators. In positive dimension finite CM type implies
   regularity on the punctured spectrum. In dimensions one and two
   this implies the required reducedness and normality by the depth
   conditions. The dimension-one conditions are exactly DR1 and DR2
   for complete reduced curves.
2. Lines 992–1060 and 1165–1247 give the surface test. The canonical
   twist σ on reflexives preserves ranks and is the translate away
   from S. The fundamental middle term is self-dual for Hom(−,L)
   by its rank and determinant off m. This supplies the missing mesh
   at S. On the separated graph twice the rank equals the neighboring
   sum, with multiplicities. Delete one back edge and the ranks
   increase by one until a split. At a first split of weight a, the
   new weights sum to a+1 and are at least a/2. Applying the same
   equation up to the ends bounds a to 1,2,3,4,6, with first
   decomposable ranks 2,3,4,5,7. All the continuations in a splitting
   case have weights at most six. In the absence of a split the walk
   gives every rank. This explains why the ordinary component
   containing S suffices. The tensor product of the fundamental
   sequence can split when the characteristic divides a rank. The
   construction uses almost split sequences at the successive ends.
3. For the Gorenstein case use Herzog's hypersurface theorem. The
   multiplicity exclusion in lines 1253–1291 uses Koszul matrix
   factorizations, varying a line of the cubic zero set and detecting
   it from the linear parts. For d≥3 that parameter set is infinite.
   One can alternatively omit the multiplicity check by using the
   generator version of the preprint's hypersurface criterion, with
   radius and generator bound 3·2^d. In lines 1324–1398, for nonfree
   indecomposables h=μ is the sum of the ranks of X and ΩX. The
   separated graph defect 2h minus the neighboring sum is the sum of
   the free multiplicities in the two meshes at X and ΩX. At positive
   defect h≤2^d, by the Betti number bound for k. On a finite connected
   graph with nonnegative and somewhere positive defect, a cycle, a
   four-pronged star or two trivalent vertices contradict the equation
   on a subgraph with a positive additive weight. The possible three
   arms have lengths (1,1,t) or (1,2,t) with t≤4. Concavity bounds the
   maximum by three times the maximum weight at positive defect.
   Conversely along a simple path to an excessive weight the
   differences are nonincreasing and hence at least one until the
   threshold is crossed. This gives the stated radius. Multiplicity
   two gives μ(X)=2 rank X for nonfree indecomposables by applying the
   generator bound to X and ΩX.
4. For necessity in the non-Gorenstein case, lines 230–991 use
   isomorphism classes of cokernels of columns, a simultaneous rank
   test for a general section of a divisorial ideal, and the pencil
   bound when the ideal has two generators. These isolate the scroll
   in the factorized case. In the other case the section of L is
   indecomposable as a module modulo the chosen generator. The
   universal extension argument gives Ext¹(L,S)=0, the hyperplane
   argument forces d=3, and the surface calculation gives a regular
   parity cover. The accompanying [bounded-rank argument](2026-12-23-152221-finiteness-by-rank-in-the-non-gorenstein-classification.md)
   details the finiteness hypotheses in this part.
5. Lines 1060–1164 check sufficiency. For the scroll the finite list
   closes under neighboring maps using the rank-one fractional ideals
   generated by 1,t and by 1,t,t² (t=y/x), the dual canonical ideal
   and its first syzygy. For the even subring the reflexive pullback
   to the regular cover recovers the given module in its even part.
   It has projective dimension at most one. The parameter ideal
   upstairs kills its first Ext into the regular cover, by the parity
   of the second local cohomology. The minimal graded presentation
   then only needs shifts of free modules and the cokernel of the
   parameter column. This uses grading in every characteristic.

For independent identification of the standard inputs, in the Benson
copy of [Leuschke–Wiegand, *Cohen–Macaulay Representations*](https://leuschke.org/mcmbook.html)
(SHA-256 `34a33fcd02a375404b283b28fb15bc20f9ca5ca2b35a37add231e292c7ecb300`,
379 PDF pages), see DR1 and DR2 at printed p. 41 and Theorem 4.10
at p. 49, Theorem 7.12 on isolatedness, Theorem 9.15 on hypersurfaces
(PDF pp. 164–165), Proposition 13.7 and Theorem 13.8 on the translate
(PDF pp. 234–235), and Propositions 13.16 and 13.18 on arrows.
In equal characteristic the bounded-component step also follows
directly from Theorem 15.21, PDF pp. 288 and 291. Multiplicity is rank
times the ring multiplicity for the positive-dimensional domains in
that step. These locators refer to the book copy, whose numbering
differs from the earlier draft. Repository derivatives used were
`leuschke-wiegand-cm-type-and-ar.txt`, `leuschke-wiegand-type-criteria.txt`
and `leuschke-wiegand-bounded-cm-and-gorenstein.txt` under
`references/derived/text/`.

Forward searches on 2026-12-23 for the ICM title and the Hexagon
identifier returned no matching OpenAlex records and failed at
Semantic Scholar. The local source and Hexagon version are the basis
for this match. No exhaustive forward coverage is claimed.

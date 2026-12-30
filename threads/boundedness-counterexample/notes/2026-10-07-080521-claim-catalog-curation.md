# Claim catalog curation (2026-10-07)

Date: 2026-10-07T08:05:21+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

The owner asked to refactor threads whose records had grown too long. This
checkpoint curates the claim catalog of this parked thread. No statement,
evidence status, or owner direction changes. The catalog goes from 116
chronological entries to 74 entries in eight subject groups.

## Curation decisions

- Closed finite `GF(2)` searches stay only where their exact scope is a live
  boundary for a future search: the smallest open local algebras (new 69,
  70), the small rank-two radical-cube-zero families (new 71), the
  projective–injective rectangle mechanism (new 72), the two-by-two
  Loewy-four stratum that defines the sixteen rank-two hosts (new 73), and
  the presilting searches over those hosts (new 74). Related searches were
  merged into these entries; the census counts stay in the cited results.
- Tensor-pool capacity milestones (former 18, 21–27, 29, 31, 34, 35) were
  removed. They record that each listed pool, pair product and
  rank-at-most-four triple product stops exactly at product rank. The ledger
  keeps a one-line summary. The general criterion (new 36), the graded
  ordering theorems (new 37, 38, 41) and the two all-length pool results
  (new 42, 43) remain.
- Route-specific restriction and mutation sweeps (former 9, 12, 15, 16, 19)
  and the folded-diamond seed (former 32) were removed as closed campaign
  milestones without a reusable scope.
- Former 51 (mutation and common-window edges are silting pairs) was removed:
  its consequence for rank two follows from new 6(b), and parts (a)–(b) are
  standard mutation facts plus an implementation identification.
- Former 69 (open commutator orbit lemma) and former 102 (degree-two socle
  action calculus) were removed as proof-internal lemmas of former 67 and 103.
  Their notes remain cited from new 19 and new 55.
- Former 116 (GF(7) matched framing data) was removed: the data are correct,
  but former 115 (new 23) excludes the realization they were built for.
- Merges: 17+20, 44+45, 57+60, 70+71+72, 83+88, 84+86, 4+5, 8+14,
  1+6+7+10+11+13, 2+3, 37+38+39, 48+50+55+58.
- Literature inputs listed under `Dependencies:` moved to `Evidence:`.
  Dependencies now name only catalog claims.
- Statements were shortened by removing proof remarks, census counts and
  repeated consequences. The complete pre-curation text of every entry is
  reproduced verbatim below.

The pre-curation catalog is also at Git commit `f8b425910`. Historical notes
and results keep their original claim numbers; use the table below.

## Former-to-current claim coordinates

| Former | Current | Where removed content lives |
|---|---|---|
| 1 | 71 | merged; census in `results/boundedness-counterexample/rank2-rad3-search.md` |
| 2 | 72 | merged |
| 3 | 72 | merged |
| 4 | 69 | merged |
| 5 | 69 | merged |
| 6 | 71 | merged |
| 7 | 71 | merged |
| 8 | 70 | merged |
| 9 | removed | `notes/2026-07-21-211456-kronecker-local-restriction-obstruction.md`; `results/boundedness-counterexample/kronecker-return-local-restrictions.md`; verbatim below |
| 10 | 71 | merged |
| 11 | 71 | merged |
| 12 | removed | `notes/2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md`; `results/boundedness-counterexample/nakayama-rank-compression.md`; verbatim below |
| 13 | 71 | merged |
| 14 | 70 | merged |
| 15 | removed | `notes/2026-07-22-053313-amalgamated-rickard-schofield-rank-cap.md`; `results/boundedness-counterexample/rickard-schofield-amalgamated-gf2.md`; verbatim below |
| 16 | removed | `notes/2026-07-22-064416-happel-unger-coil-block-compression.md`; `results/boundedness-counterexample/happel-unger-coil-block-compression-gf2.md`; verbatim below |
| 17 | 36 | merged |
| 18 | removed | `notes/2026-07-22-072928-tensor-amplification-reduction.md`; `results/boundedness-counterexample/tensor-amplification-gf2.md`; verbatim below |
| 19 | removed | `notes/2026-07-22-074032-gendo-universal-extension-lattice.md`; `results/boundedness-counterexample/gendo-universal-extensions-gf2.md`; verbatim below |
| 20 | 36 | merged |
| 21 | removed | `notes/2026-07-22-112044-exact-tensor-square-pool-boundary.md`; `results/boundedness-counterexample/exact-tensor-square-capacity-gf2.md`; verbatim below |
| 22 | removed | `notes/2026-07-22-122134-rank3-hereditary-tensor-boundary.md`; `results/boundedness-counterexample/hereditary-rank3-tensor-gf2.md`; verbatim below |
| 23 | removed | `notes/2026-07-22-130642-nakayama-tensor-capacity.md`; `results/boundedness-counterexample/nakayama-tensor-capacity-gf2.md`; verbatim below |
| 24 | removed | `notes/2026-07-22-144414-nakayama-tensor-length3-capacity.md`; `results/boundedness-counterexample/nakayama-tensor-length3-capacity-gf2.md`; verbatim below |
| 25 | removed | `notes/2026-07-22-150530-mixed-tensor-pool-capacity.md`; `results/boundedness-counterexample/mixed-tensor-pool-capacity-gf2.md`; verbatim below |
| 26 | removed | `notes/2026-07-22-151240-mixed-rank3-triple-capacity.md`; `results/boundedness-counterexample/mixed-rank3-triple-capacity-gf2.md`; verbatim below |
| 27 | removed | `notes/2026-07-22-153138-mixed-rank4-containing-triple-capacity.md`; `results/boundedness-counterexample/mixed-rank4-containing-triple-capacity-gf2.md`; verbatim below |
| 28 | 35 | compacted |
| 29 | removed | `notes/2026-07-22-155147-diamond-closed-point-mutations.md`; `results/boundedness-counterexample/diamond-closed-point-mutations-gf2.md`; verbatim below |
| 30 | 42 | compacted |
| 31 | removed | `notes/2026-07-22-161113-mixed-new-pool-capacity.md`; `results/boundedness-counterexample/mixed-new-pool-capacity-gf2.md`; verbatim below |
| 32 | removed | `notes/2026-07-22-165256-folded-diamond-boundary.md`; `results/boundedness-counterexample/folded-diamond-gf2.md`; verbatim below |
| 33 | 20 | compacted |
| 34 | removed | `notes/2026-07-22-181918-gf4-structured-frontier.md`; `results/boundedness-counterexample/diamond-gf4-split-tensor.md`; verbatim below |
| 35 | removed | `notes/2026-07-22-181918-gf4-structured-frontier.md`; `results/boundedness-counterexample/v2-transport-gf4-presentation-cell.md`; verbatim below |
| 36 | 43 | compacted; mixed pair/triple sentence only here and in its result |
| 37 | 73 | merged |
| 38 | 73 | merged |
| 39 | 73 | merged |
| 40 | 14 | unchanged statement |
| 41 | 1 | compacted |
| 42 | 4 | unchanged statement |
| 43 | 61 | unchanged statement |
| 44 | 62 | merged |
| 45 | 62 | merged |
| 46 | 5 | unchanged statement |
| 47 | 3 | unchanged statement |
| 48 | 74 | merged |
| 49 | 2 | unchanged statement |
| 50 | 74 | merged |
| 51 | removed | `notes/2026-09-02-091926-silting-pair-barrier.md`; consequence covered by new 6(b); verbatim below |
| 52 | 6 | unchanged statement |
| 53 | 7 | unchanged statement |
| 54 | 8 | unchanged statement |
| 55 | 74 | merged |
| 56 | 9 | unchanged statement |
| 57 | 10 | merged |
| 58 | 74 | merged |
| 59 | 11 | unchanged statement |
| 60 | 10 | merged |
| 61 | 12 | unchanged statement |
| 62 | 13 | unchanged statement |
| 63 | 17 | unchanged statement |
| 64 | 15 | compacted |
| 65 | 63 | compacted |
| 66 | 33 | unchanged statement |
| 67 | 19 | unchanged statement |
| 68 | 64 | unchanged statement |
| 69 | removed | `notes/2026-09-08-185819-open-orbit-framing-bound-and-regular-extensions.md` (cited from new 19); verbatim below |
| 70 | 65 | merged |
| 71 | 65 | merged |
| 72 | 65 | merged |
| 73 | 18 | unchanged statement |
| 74 | 30 | unchanged statement |
| 75 | 31 | unchanged statement |
| 76 | 16 | unchanged statement |
| 77 | 32 | unchanged statement |
| 78 | 66 | unchanged statement |
| 79 | 67 | unchanged statement |
| 80 | 44 | unchanged statement |
| 81 | 68 | unchanged statement |
| 82 | 46 | unchanged statement |
| 83 | 47 | merged |
| 84 | 45 | merged |
| 85 | 34 | unchanged statement |
| 86 | 45 | merged |
| 87 | 27 | unchanged statement |
| 88 | 47 | merged |
| 89 | 28 | unchanged statement |
| 90 | 29 | unchanged statement |
| 91 | 58 | unchanged statement |
| 92 | 60 | unchanged statement |
| 93 | 24 | regrouped into parts |
| 94 | 25 | unchanged statement |
| 95 | 26 | compacted |
| 96 | 49 | unchanged statement |
| 97 | 50 | unchanged statement |
| 98 | 51 | unchanged statement |
| 99 | 52 | regrouped into parts |
| 100 | 53 | unchanged statement |
| 101 | 54 | unchanged statement |
| 102 | removed | `notes/2026-09-09-135431-degree-two-socle-actions-and-own-copy-saturation.md`, `notes/2026-09-09-124529-all-degree-two-boundary-actions-and-exact-column-ranks.md`, `notes/2026-09-09-130550-simultaneous-boundary-kernels-and-the-balanced-construction-obstruction.md`; verbatim below |
| 103 | 55 | unchanged statement |
| 104 | 56 | regrouped into parts |
| 105 | 57 | unchanged statement |
| 106 | 59 | unchanged statement |
| 107 | 21 | unchanged statement |
| 108 | 48 | unchanged statement |
| 109 | 37 | unchanged statement |
| 110 | 38 | unchanged statement |
| 111 | 39 | unchanged statement |
| 112 | 40 | unchanged statement |
| 113 | 41 | unchanged statement |
| 114 | 22 | unchanged statement |
| 115 | 23 | unchanged statement |
| 116 | removed | `notes/2026-09-13-180530-wild-framing-top-ext-obstruction-and-matched-data.md`; `results/boundedness-counterexample/wild-framing.md`; realization excluded by new 23; verbatim below |

"Unchanged statement" means the mathematical statement is kept, with
claim cross-references renumbered and literature moved to `Evidence:`.

## Pre-curation catalog, verbatim

The text below is the complete former `CLAIMS.md` at commit `f8b425910`,
including every removed entry. Its claim numbers and internal links are the
former coordinates.

````text
# Durable claims: counterexample to the boundedness conjecture

### 1. Bounded rank-two radical-cube-zero exclusion over GF(2)

Status: verified-computationally

Statement: Let `Q` be the quiver with vertices `1,2`, loops `u:1->1`,
`v:2->2`, and arrows `a:1->2`, `b:2->1`.  Over `GF(2)`, let `A=kQ/I`, where
all cubic paths lie in `I` and the quadratic part of `I` is any uniform
relation subspace other than the full quadratic path space.  Across all `624`
such presentations, no basic
self-orthogonal right module having three indecomposable summands exists when
every summand has total dimension at most four.  Across the `214`
presentations whose quadratic quotient has dimension at most three, the same
holds with summand dimension at most five.

Every positive Ext degree was controlled by a finite closure of
indecomposable syzygy types; no case was unresolved at the explicit
32-type bound.

Evidence:
- [`2026-07-21-105622-rank2-radical-cube-zero-search.md`](notes/2026-07-21-105622-rank2-radical-cube-zero-search.md)
- [`rank2-rad3-search.md`](../../results/boundedness-counterexample/rank2-rad3-search.md)

Dependencies: none

### 2. Projective–injective rectangle exclusion in radical-square-zero ranks three and four

Status: verified-computationally

Statement: Let `n` be `3` or `4`, let `Q` be a connected quiver on `n`
labeled vertices with at most one arrow for each ordered vertex pair, including
loops, and let `A=GF(2)Q/J^2`.  Suppose the separated quiver of `Q` is
non-Dynkin.  There is no basic self-orthogonal right `A`-module with more than
`n` indecomposable summands when every summand is an indecomposable projective
or indecomposable injective `A`-module.

The computation covers all `187` such labeled rank-three presentations and all
`51,714` rank-four presentations.  In rank four, `672` presentations have an
oversized `Ext^1`-zero rectangle, but none remains zero in every positive
degree.  All positive degrees were certified by finite indecomposable syzygy
closures; no case was unresolved.

Evidence:
- [`2026-07-21-120223-projective-injective-rectangle-exclusion.md`](notes/2026-07-21-120223-projective-injective-rectangle-exclusion.md)
- [`projective-injective-rectangles.md`](../../results/boundedness-counterexample/projective-injective-rectangles.md)

Dependencies: none

### 3. Projective–injective rectangle exclusion in a rank-three monomial radical-cube-zero scope

Status: verified-computationally

Statement: Let `Q` be a connected quiver on three labeled vertices with at
most one arrow for each ordered vertex pair, including loops.  Suppose the
separated quiver of `Q` is non-Dynkin and `Q` has at most eleven composable
quadratic paths.  Over `GF(2)`, let `A=GF(2)Q/I`, where `I` is generated by all
cubic paths and any proper subset of the quadratic paths.  There is no basic
self-orthogonal right `A`-module with more than three indecomposable summands
when every summand is an indecomposable projective or indecomposable injective
`A`-module.

The computation covers all `75` such labeled quivers and all `56,085` such
labeled presentations.  Exactly `666` algebras have an oversized
`Ext^1`-zero rectangle, but none remains zero in every positive degree.  All
positive degrees were certified by finite indecomposable syzygy closures; no
case was unresolved at the recorded 32-type and dimension-64 bounds.

Evidence:
- [`2026-07-21-123749-rank-three-monomial-projective-injective-exclusion.md`](notes/2026-07-21-123749-rank-three-monomial-projective-injective-exclusion.md)
- [`projective-injective-rad3-monomial.md`](../../results/boundedness-counterexample/projective-injective-rad3-monomial.md)

Dependencies: none

### 4. Local dimension-five radical-cube-zero relation-plane exclusion over GF(2)

Status: verified-computationally

Statement: Let R range over the two-dimensional subspaces of the GF(2)-space
with ordered basis x^2, xy, yx, y^2, and set

~~~text
A_R = GF(2)<x,y> / (R, every word of length three).
~~~

Across all 35 labeled relation planes, no basic self-orthogonal right
A_R-module having at least two indecomposable summands exists when every
summand has total dimension at most five. Every A_R is a five-dimensional
local rank-one representation-infinite algebra. Every positive Ext degree was
controlled by a finite closure of indecomposable syzygy types; no case was
unresolved at the recorded 128-type and dimension-256 bounds.

Evidence:
- [2026-07-21-142737-local-dimension-five-radical-cube-zero-exclusion.md](notes/2026-07-21-142737-local-dimension-five-radical-cube-zero-exclusion.md)
- [local-dimension5-radical-cube-zero.md](../../results/boundedness-counterexample/local-dimension5-radical-cube-zero.md)

Dependencies: none

### 5. Split local dimension-five embedding-dimension exclusion over GF(2)

Status: verified-computationally

Statement: Let A be a split local five-dimensional GF(2)-algebra.

1. If dim J/J^2=2, then no basic self-orthogonal right A-module having at
   least two indecomposable summands exists when every summand has total
   dimension at most five.
2. If dim J/J^2=3, then no nonzero self-orthogonal indecomposable right
   A-module exists through total dimension four.

For embedding dimension three, all 511 nonzero multiplication forms were
reduced to 11 GL(3,2)-congruence orbits. For embedding dimension two and
J^3 nonzero, associativity and normalization leave eight
Loewy-length-four deformation masks. The J^3=0 case is
boundedness-counterexample:4. Every positive Ext degree was controlled by a
finite closure of indecomposable syzygy types, with no unresolved case at the
recorded 128-type and dimension-256 bounds.

Evidence:
- [2026-07-21-145224-local-dimension-five-embedding-frontier.md](notes/2026-07-21-145224-local-dimension-five-embedding-frontier.md)
- [local-dimension5-embedding-dimension-frontier.md](../../results/boundedness-counterexample/local-dimension5-embedding-dimension-frontier.md)

Dependencies: boundedness-counterexample:4

### 6. Rank-two Kronecker-return monomial exclusion over GF(2)

Status: verified-computationally

Statement: Let Q have parallel arrows a,b:1->2 and one return arrow c:2->1.
For every subset S of ac,bc,ca,cb, set

~~~text
A_S = GF(2)Q / (every cubic path, S).
~~~

Across all 16 labeled presentations, no basic self-orthogonal right
A_S-module having at least three indecomposable summands exists when every
summand has total dimension at most six. The computation found 69
self-orthogonal module occurrences and 38 all-degree compatible pairs among
657 indecomposable occurrences, but no compatible triangle. Every positive
Ext degree was controlled by finite indecomposable syzygy closure; no case
was unresolved at the recorded 128-type bound.

Evidence:
- [2026-07-21-152442-rank-two-kronecker-return-exclusion.md](notes/2026-07-21-152442-rank-two-kronecker-return-exclusion.md)
- [rank2-kronecker-return-rad3.md](../../results/boundedness-counterexample/rank2-kronecker-return-rad3.md)

Dependencies: none

### 7. Three-arrow Kronecker-return quadratic-orbit exclusion over GF(2)

Status: verified-computationally

Statement: Let `Q` have parallel arrows `a,b,d:1->2` and one return arrow
`c:2->1`.  Put

~~~text
X = span_GF(2){ac,bc,dc},       Y = span_GF(2){ca,cb,cd}.
~~~

For arbitrary subspaces `R1<=X` and `R2<=Y`, let

~~~text
A(R1,R2) = GF(2)Q / (R1,R2,every cubic path).
~~~

No basic self-orthogonal right `A(R1,R2)`-module having at least three
indecomposable summands exists when every summand has total dimension at most
four.  If `R1=X` or `R2=Y`, the same holds when every summand has total
dimension at most five.

A simultaneous change of basis in `a,b,d` reduces ordered relation-subspace
pairs to 20 orbits classified by
`(dim R1,dim R2,dim(R1 intersection R2))`.  The complete dimension-four run
contains 2,964 indecomposable occurrences, 41 self-orthogonal occurrences,
and six compatible pairs.  The seven full-side dimension-five orbit types
contain 4,562 indecomposable occurrences, 25 self-orthogonal occurrences, and
12 compatible pairs.  Neither scope contains a compatible triple, and every
positive Ext degree was controlled with no unresolved syzygy closure at the
128-type bound.

Evidence:
- [2026-07-21-183212-three-arrow-kronecker-return-orbits.md](notes/2026-07-21-183212-three-arrow-kronecker-return-orbits.md)
- [rank2-three-arrow-kronecker-return.md](../../results/boundedness-counterexample/rank2-three-arrow-kronecker-return.md)

Dependencies: none

### 8. Local dimension-six two-loop relation-line exclusion over GF(2)

Status: verified-computationally

Statement: Let `r` range over the nonzero elements of the `GF(2)`-space with
ordered basis `x^2,xy,yx,y^2`, and set

~~~text
A_r = GF(2)<x,y> / (r, every word of length three).
~~~

Across all 15 labeled presentations, no nonzero self-orthogonal
indecomposable right `A_r`-module exists through total dimension five. Hence
there is no basic self-orthogonal module with at least two indecomposable
summands in that module-dimension range. The computation covers 1,068
indecomposable-module occurrences. Every positive Ext degree was controlled
by finite indecomposable syzygy closure, with no unresolved case at the
recorded 128-type and dimension-256 bounds.

These are exactly the labeled split local six-dimensional
radical-cube-zero algebras with radical-layer dimensions `(1,2,3)`. Every
one is representation-infinite via its two-loop radical-square-zero quotient.

Evidence:
- [2026-07-21-195858-local-dimension-six-relation-lines.md](notes/2026-07-21-195858-local-dimension-six-relation-lines.md)
- [local-dimension6-two-loop-relation-lines.md](../../results/boundedness-counterexample/local-dimension6-two-loop-relation-lines.md)

Dependencies: none

### 9. Kronecker-return local-restriction obstruction over GF(2)

Status: verified-computationally

Statement: For every subset `S` of `ac,bc,ca,cb`, let `A_S` be as in
`boundedness-counterexample:6` and put

~~~text
B_S = GF(2)·1 + J(A_S)  <=  A_S.
~~~

Restrict to `B_S` each self-orthogonal indecomposable right `A_S`-module of
total dimension at most six occurring in claim 6.  Across all 16
presentations there are 69 such source-module occurrences.  Every restriction
is indecomposable; within each presentation the restrictions are pairwise
non-isomorphic; and none is self-orthogonal over `B_S`.  No restricted case is
unresolved at the recorded 128-type and dimension-256 syzygy bounds.

This statement concerns only restrictions of the 69 source modules.  It does
not classify all modules over `B_S`, or restrictions of other `A_S`-modules.

Evidence:
- [2026-07-21-211456-kronecker-local-restriction-obstruction.md](notes/2026-07-21-211456-kronecker-local-restriction-obstruction.md)
- [kronecker-return-local-restrictions.md](../../results/boundedness-counterexample/kronecker-return-local-restrictions.md)

Dependencies: boundedness-counterexample:6

### 10. Small cyclic rank-two radical-square-zero exclusion over GF(2)

Status: verified-computationally

Statement: Let `Q` be a connected quiver on two labeled vertices having
`l1,l2,a12,a21` loops at vertex 1, loops at vertex 2, arrows `1->2`, and
arrows `2->1`, respectively. Suppose the total number of arrows is two, three,
or four, `Q` has an oriented cycle, and its separated quiver is non-Dynkin.
For `A=GF(2)Q/J^2`, there is no basic self-orthogonal right `A`-module having
at least three indecomposable summands when every summand has total dimension
at most four.

This covers all 38 labeled multiplicity tuples in the stated scope. Across
them the computation finds 2,279 indecomposable occurrences, 152
self-orthogonal occurrences, and 68 all-degree compatible pairs, but no
compatible triple. For `(l1,l2,a12,a21)=(0,2,1,0)`, the same exclusion holds
through summand dimension six: the 54 indecomposables contain five
self-orthogonal types, three compatible pairs, and maximum clique size two.
Every positive Ext degree is controlled by finite indecomposable syzygy
closure; no case is unresolved at the recorded eight-type bound.

Evidence:
- [2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md](notes/2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md)
- [rank2-small-radical-square-zero.md](../../results/boundedness-counterexample/rank2-small-radical-square-zero.md)

Dependencies: none

### 11. One-point two-loop radical-cube-zero exclusion over GF(2)

Status: verified-computationally

Statement: Let `Q` have `a:1->2` and loops `x,y:2->2`. For an arbitrary
subset `S` of `ax,ay,xx,xy,yx,yy`, set

~~~text
A_S = GF(2)Q / (S, every cubic path).
~~~

Across all 64 labeled monomial presentations, there is no basic
self-orthogonal right `A_S`-module having at least three indecomposable
summands when every summand has total dimension at most four. The computation
finds 2,778 indecomposable occurrences, 171 self-orthogonal occurrences, and
24 all-degree compatible pairs, but no compatible triple.

The exclusion extends through summand dimension five for the presentation
with no quadratic relations and through dimension six for the masks `3d`
(only `ay` survives quadratically) and `3f` (all quadratic paths zero). Their
maximum clique sizes are one, two, and two, respectively. Every positive Ext
degree is controlled by finite indecomposable syzygy closure; no case is
unresolved at the recorded 128-type and dimension-512 bounds.

Evidence:
- [2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md](notes/2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md)
- [one-point-two-loop-rad3.md](../../results/boundedness-counterexample/one-point-two-loop-rad3.md)

Dependencies: none

### 12. Vertex-partition rank-compression obstruction for four Nakayama sources

Status: verified-computationally

Statement: Over `GF(2)`, let `A(c)` be the cyclic Nakayama algebra with
Kupisch series `c`, where

~~~text
c in {[3,4,4,4], [5,6,6], [3,4,3,4], [5,6,5,6,6,6]}.
~~~

For every proper set partition `pi` of the vertices, let `B_pi` be the unital
subalgebra generated by `J(A(c))` and the sums of primitive idempotents in
each block. Restrict every self-orthogonal indecomposable `A(c)`-module to
`B_pi`, decompose, and deduplicate. Across all 234 proper partitions, the
largest all-degree compatible clique among the resulting types never exceeds
the number of blocks. No restriction is unresolved at the recorded 256-type
and dimension-1,024 syzygy bounds.

For 15 selected targets--four of rank three, two of rank four, and nine of
rank five--a direct QPA enumeration of every indecomposable through total
dimension six finds 1,040 indecomposable occurrences, 169 self-orthogonal
occurrences, and 462 compatible pairs. Every target has maximum clique size
equal to its rank; none has an oversized clique or an unresolved closure.

The four source algebras are representation-finite and are used only as
explicit sources for the algebra-changing construction. The direct target
statement is limited to the 15 certificate rows and does not classify their
representation type.

Evidence:
- [2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md](notes/2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md)
- [nakayama-rank-compression.md](../../results/boundedness-counterexample/nakayama-rank-compression.md)

Dependencies: none

### 13. Two-by-two rank-two radical-cube-zero exclusion over GF(2)

Status: verified-computationally

Statement: Let `Q` have parallel arrows `a,b:1->2` and `c,d:2->1`. For an
arbitrary subset `S` of

~~~text
ac, ad, bc, bd, ca, cb, da, db,
~~~

set

~~~text
A_S = GF(2)Q / (S, every cubic path).
~~~

Across all 256 labeled monomial presentations, there is no basic
self-orthogonal right `A_S`-module having at least three indecomposable
summands when every summand has total dimension at most four. The computation
finds 10,912 indecomposable occurrences, 322 self-orthogonal occurrences, and
50 all-degree compatible pairs, but no compatible triple.

For mask `77`, whose surviving quadratic paths are `bd` and `db`, the same
exclusion holds through summand dimension six: 57 indecomposables contain four
self-orthogonal types, two compatible pairs, and maximum clique size two.
Every positive Ext degree is controlled by finite indecomposable syzygy
closure; no case is unresolved at the recorded 128-type and dimension-512
bounds. Every presentation is representation-infinite via its
radical-square-zero quotient.

Evidence:
- [2026-07-21-233810-two-by-two-rank-two-radical-cube-zero-exclusion.md](notes/2026-07-21-233810-two-by-two-rank-two-radical-cube-zero-exclusion.md)
- [rank2-two-by-two-rad3.md](../../results/boundedness-counterexample/rank2-two-by-two-rad3.md)

Dependencies: none

### 14. Split-local dimension-six long-Loewy exclusion over GF(2)

Status: verified-computationally

Statement: A normalized list of 332 presentations surjects onto all
nonuniserial split local six-dimensional `GF(2)`-algebras of Loewy length at
least four.  It consists of 252 presentations with radical layers
`(1,2,2,1)`, 64 with layers `(1,3,1,1)`, and 16 with layers
`(1,2,1,1,1)`.

Across all 332 presentations, no nonzero self-orthogonal indecomposable right
module exists through total dimension four.  For the 268 embedding-dimension
two presentations, the exclusion reaches total dimension five.  The searches
cover 17,884 indecomposable-module occurrences and have no unresolved syzygy
closure at the recorded 256-type and dimension-1,024 bounds.

The dimension-six regular/injective pair is also excluded without a module
bound.  For `P=A_A` and `I=D({}_A A)`, 104 presentations have `P` isomorphic
to `I`, 216 have nonzero `Ext^1_A(I,P)`, and the remaining 12 have
`dim Ext^2_A(I,P)=4`.  Thus `P+I` is never a basic self-orthogonal pair in
this presentation list.

Evidence:
- [2026-07-22-005343-local-dimension-six-long-loewy-exclusion.md](notes/2026-07-22-005343-local-dimension-six-long-loewy-exclusion.md)
- [local-dimension6-long-loewy.md](../../results/boundedness-counterexample/local-dimension6-long-loewy.md)

Dependencies: none

### 15. Amalgamated Rickard--Schofield line-family exclusion over GF(2)

Status: verified-computationally

Statement: For `n>=2`, let `A(n;L,R)` be the `GF(2)`-algebra on vertices
`u_0,...,u_{n-1},v,w`, arrows

```text
a_i:u_i->v,       b,g:v->w,       d_i:w->u_i,
```

and relations

```text
a_i L_i=0,       R_i d_i=0,       d_i a_i=0,
```

where every `L_i` and `R_i` is independently one of `b`, `g`, or `b+g`.
These algebras have rank `n+2`.

For `n=2`, all 81 parameter assignments have no basic self-orthogonal right
module with more than four summands when every nonprojective/noninjective
summand has total dimension at most five.  The computation has 3,087
enumerated indecomposable occurrences, 792 certified self-orthogonal
occurrences, and 1,482 compatibility edges; every maximum clique has size
four.

Modulo arm permutations and simultaneous `GL(2,2)` change of the Kronecker
arrows, the analogous exclusion holds for all 31 parameter orbits at `n=3`
through total dimension five and all 90 parameter orbits at `n=4` through
total dimension four.  Their respective occurrence/edge counts are
`(2066,478,1422)` and `(6227,1694,5933)`, and every maximum clique has size
exactly the rank, five and six respectively.  All indecomposable projectives
and injectives are included regardless of the dimension bound.  Every
positive Ext assertion is certified by finite indecomposable-syzygy closure;
there are no unresolved cases at type bound 256 and dimension bound 1,024.

Evidence:
- [2026-07-22-053313-amalgamated-rickard-schofield-rank-cap.md](notes/2026-07-22-053313-amalgamated-rickard-schofield-rank-cap.md)
- [rickard-schofield-amalgamated-gf2.md](../../results/boundedness-counterexample/rickard-schofield-amalgamated-gf2.md)

Dependencies: none

### 16. Happel--Unger coil block-compression obstruction over GF(2)

Status: verified-computationally

Statement: Let `A` be the rank-seven `GF(2)`-algebra on arrows

```text
a:1->2, b:2->3, g:3->4, d:5->3, e:3->6, n:6->7
```

with relations `abg=0`, `den=0`, and `aben=0`.  For every set partition
`pi` of the vertices, let `B_pi` be the unital subalgebra generated by `J(A)`
and the sums of primitive idempotents in the blocks of `pi`.

Across all 876 proper partitions, restriction to `B_pi` creates no basic
self-orthogonal module with more summands than the number of blocks from any
of these four source sums: the Happel--Unger module `Z`, the regular module,
the injective cogenerator, and the recorded seven-summand self-orthogonal sum
containing `Z`.  At target ranks one through five all four restrictions fail
self-orthogonality.  At rank six, `Z` survives six of 21 partitions, the
regular module and injective cogenerator each survive one, and their largest
basic surviving restrictions have six summands; the seven-summand sum
survives none.

For each rank-six target, a broader 32-type source pool consists of `Z`, all
indecomposable projectives and injectives, and every self-orthogonal
indecomposable enumerated through total dimension four.  Restriction and
deduplication gives 31 target types in every case.  Every exact all-degree
compatibility graph has maximum clique six, equal to the target rank.  No
syzygy closure is unresolved at type bound 1,024 and dimension bound 32,768.

This statement is about the recorded restrictions; it does not classify all
modules over the 876 target algebras.

Evidence:
- [2026-07-22-064416-happel-unger-coil-block-compression.md](notes/2026-07-22-064416-happel-unger-coil-block-compression.md)
- [happel-unger-coil-block-compression-gf2.md](../../results/boundedness-counterexample/happel-unger-coil-block-compression-gf2.md)

Dependencies: none

### 17. Tensor-permutation amplification from a long nonnegative semiorthogonal sequence

Status: proved/agent

Statement: Let `A` be a split finite-dimensional `k`-algebra of rank `n`.
Suppose `M_1,...,M_m` are indecomposable self-orthogonal right `A`-modules
such that every endomorphism residue is split,

```text
End_A(M_r)/rad End_A(M_r) = k,
```

and

```text
Ext_A^d(M_r,M_s)=0 for every d>=0 whenever r<s.
```

If `m>n`, then the boundedness conjecture fails.  More precisely, for every
weak composition `c=(c_1,...,c_m)` of `t`, the direct sum of the distinct tensor
words with `c_r` copies of `M_r` is a basic self-orthogonal module over
`A^(tensor t)` with `t!/(c_1!...c_m!)` indecomposable summands.  For some
`t` and `c` this number exceeds the rank `n^t`.

Evidence:
- [2026-07-22-072928-tensor-amplification-reduction.md](notes/2026-07-22-072928-tensor-amplification-reduction.md)

Dependencies: none

### 18. Tensor-amplification boundary in the coil and Rickard--Schofield GF(2) pools

Status: verified-computationally

Statement: In the 21 rank-six one-pair Happel--Unger compression pools from
claim 16, all 507 certified self-orthogonal type occurrences have
endomorphism residue degree one.  Their exact maximum nonnegative
semiorthogonal sequence lengths are five in three targets and six in 18
targets, never more than the target rank.

In the symmetry-reduced amalgamated Rickard--Schofield pools from claim 15,
the `(arms,rank,bound,orbits)` strata `(2,4,5,10)`, `(3,5,5,31)`, and
`(4,6,4,90)` contain respectively 99, 478, and 1,694 certified
self-orthogonal type occurrences.  Every endomorphism residue degree is one.
The maximum nonnegative semiorthogonal sequence lengths are respectively
four, five, and six, again no more than rank.  There are no unresolved
syzygy closures in the inherited finite scopes.

Thus neither exotic-residue tensor splitting nor the tensor-permutation
criterion of claim 17 produces a boundedness counterexample from these
recorded pools.

Evidence:
- [2026-07-22-072928-tensor-amplification-reduction.md](notes/2026-07-22-072928-tensor-amplification-reduction.md)
- [tensor-amplification-gf2.md](../../results/boundedness-counterexample/tensor-amplification-gf2.md)

Dependencies: `boundedness-counterexample:15`,
`boundedness-counterexample:16`, `boundedness-counterexample:17`, and
`boundedness-counterexample-claude:6`

### 19. Universal-extension-lattice obstruction in a rank-two GF(2) gendo host

Status: verified-computationally

Statement: Let `Gamma=GF(2)<x,y>/(x^2,xy,yx,y^2)` and let `A` be the split
rank-two, dimension-13 basic endomorphism host constructed from
`Gamma+D(Gamma)`.  It has one indecomposable projective-injective.  For the
simple right modules `S1,S2`, the modules

```text
X=tau(S1),        Y=tau^(-1)(S2)
```

are nonprojective indecomposable self-orthogonal modules with
`dim Ext^1_A(X,Y)=6`.

For every nonzero subspace `L` of `Ext^1_A(X,Y)`, construct the universal
extension `0->Y^r->E_L->X->0`, where `r=dim L`.  Across all 2,824 nonzero
subspaces, the strata `r=1,...,6` contain respectively
`28,24,16,10,5,1` distinct indecomposable middle-summand types.  Every one
of these types has a nonzero positive self-Ext; no closure is unresolved at
type bound 512 and dimension bound 65,536.  The strata contain respectively
`13,7,3,1,0,0` types with nontrivial End-residue, but none is
self-orthogonal.

Thus this complete universal-extension lattice supplies no
projective-injective-assisted pair, exotic-residue tensor candidate, or
tensor-permutation candidate.

Evidence:
- [2026-07-22-074032-gendo-universal-extension-lattice.md](notes/2026-07-22-074032-gendo-universal-extension-lattice.md)
- [gendo-universal-extensions-gf2.md](../../results/boundedness-counterexample/gendo-universal-extensions-gf2.md)

Dependencies: `boundedness-counterexample:17`,
`boundedness-counterexample-claude:6`, and
`boundedness-counterexample-claude:8`

### 20. Exact tensor-word criterion and a three-module rank-two reduction

Status: proved/agent

Statement: Let `A` be a finite-dimensional `k`-algebra and let
`M_1,...,M_m` be elementary indecomposable self-orthogonal modules.  Call an
ordered pair `(r,s)` positive when `Ext_A^d(M_r,M_s)=0` for every `d>0`, and
strong when it is positive and `Hom_A(M_r,M_s)=0`.  For tensor words `M_u,M_v`
of a common length,

```text
Ext_{A^(tensor t)}^{>0}(M_u,M_v)=0
```

if and only if some coordinate `(u_j,v_j)` is strong or every coordinate is
positive.  Every tensor word is indecomposable.  A set of words satisfying
this criterion in both directions is a basic self-orthogonal family whenever
each distinct pair has a strong coordinate in at least one direction.

In particular, suppose `A` is split of rank two and has elementary
indecomposable self-orthogonal modules `X,Y,Z` such that

```text
Ext^{>0}(X,Y)=Ext^{>0}(Y,X)=0,
Ext^{>0}(X,Z)=Ext^{>0}(Z,X)=0,
Ext^{>0}(Y,Z)=0,
Hom(X,Y)=Hom(X,Z)=Hom(Y,Z)=0.
```

Then the five tensor words

```text
X tensor X,  X tensor Z,  Y tensor Z,  Z tensor X,  Z tensor Y
```

are pairwise non-isomorphic indecomposable summands of a self-orthogonal
module over `A tensor A`.  Since `A tensor A` has rank four, this is a
boundedness counterexample.

Evidence:
- [2026-07-22-091650-tensor-word-capacity-criterion.md](notes/2026-07-22-091650-tensor-word-capacity-criterion.md)

Dependencies: none

### 21. Exact tensor-square boundary in the recorded GF(2) source pools

Status: verified-computationally

Statement: Apply the exact positive/strong tensor-word criterion of claim 20
at word length two to every certified elementary self-orthogonal pool in the
symmetry-reduced amalgamated Rickard--Schofield scopes of claim 18.  In the
`(arms,rank,module bound,classes)` strata

```text
(2,4,5,10),  (3,5,5,31),  (4,6,4,90),
```

none of the 131 unrestricted word compatibility graphs has a clique of size
respectively 17, 26, or 37.  Here unrestricted means that no pairwise
non-isomorphism filter is imposed, so the graphs overcount rather than
undercount possible basic summands.  Consequently no tensor-square word
family from any recorded pool exceeds the rank of the tensor-square algebra.
All inherited syzygy closures are resolved and all End-residue degrees are
one.

For the rank-six Happel--Unger compression pool obtained by merging vertices
4 and 5, the 26 elementary letters have 498 positive directed pairs including
the diagonal and 282 strong pairs.  Its 676-word unrestricted graph has
125,676 edges and no clique of size 37.  In this row every compatible pair is
also certified non-isomorphic either by a strong coordinate or by unequal
tensor dimension vectors.  This selected result does not cover the other 20
coil word graphs.

Evidence:
- [2026-07-22-112044-exact-tensor-square-pool-boundary.md](notes/2026-07-22-112044-exact-tensor-square-pool-boundary.md)
- [exact-tensor-square-capacity-gf2.md](../../results/boundedness-counterexample/exact-tensor-square-capacity-gf2.md)

Dependencies: `boundedness-counterexample:15`,
`boundedness-counterexample:16`, `boundedness-counterexample:18`, and
`boundedness-counterexample:20`

### 22. Rank-three hereditary tensor-square pool boundary over GF(2)

Status: verified-computationally

Statement: Let `H(m12,m13,m23)` be the path algebra over `GF(2)` of the
acyclic three-vertex quiver with `mij` arrows `i->j`.  For each algebra, form
the elementary self-orthogonal pool consisting of all indecomposable modules
through the stated total-dimension bound together with all indecomposable
projectives and injectives without a dimension bound.  Apply the exact
positive/strong tensor-square criterion of claim 20.

For the eight profiles

```text
(2,2,0), (2,0,2), (0,2,2), (2,2,1),
(2,1,2), (1,2,2), (2,2,2), (3,2,0)
```

through dimension four, and additionally `(2,2,0)` and `(2,2,1)` through
dimension five, every unrestricted tensor-square word graph has maximum
clique exactly nine, equal to `rank(H tensor H)`.  The pools contain between
8 and 14 elementary letters.  In every row the nine projective tensor words
give a 9-clique and exact search excludes a 10-clique.  There are no
unresolved checks and all certified End-residue degrees are one.

The unrestricted graph imposes no non-isomorphism filter, so it can only
overcount potential basic summands.  This is a finite-pool exclusion, not a
statement about arbitrary modules beyond the recorded bounds or all
hereditary algebras.

Evidence:
- [2026-07-22-122134-rank3-hereditary-tensor-boundary.md](notes/2026-07-22-122134-rank3-hereditary-tensor-boundary.md)
- [hereditary-rank3-tensor-gf2.md](../../results/boundedness-counterexample/hereditary-rank3-tensor-gf2.md)

Dependencies: `boundedness-counterexample:20`

### 23. Complete Nakayama source pools have exact tensor-square capacity equal to tensor rank

Status: verified-computationally

Statement: For each cyclic Nakayama algebra over `GF(2)` with Kupisch series

```text
[3,4,4,4], [5,6,6], [3,4,3,4], [5,6,5,6,6,6],
```

take the complete pool of elementary indecomposable self-orthogonal modules
and apply the exact positive/strong tensor-square criterion of claim 20.  The
four pools contain respectively 9, 10, 10, and 20 letters.  Their unrestricted
word graphs have respectively 81, 100, 100, and 400 vertices, and maximum
cliques 16, 9, 16, and 36, exactly the ranks of the tensor-square algebras.

The lower bounds are the tensor products of indecomposable projectives.  The
upper bounds are exact negative target decisions in the unrestricted graphs,
which impose no non-isomorphism filter and therefore can only overcount
potential basic summands.  Across all four complete representation-finite
module categories there are 80 indecomposables and 49 self-orthogonal
occurrences, with no unresolved all-degree check and no nontrivial
End-residue degree.

This includes the nontransitive one-way Ext geometry of the rank-six Kupisch
series `[5,6,5,6,6,6]`.  The claim covers tensor words of length two only.

Evidence:
- [2026-07-22-130642-nakayama-tensor-capacity.md](notes/2026-07-22-130642-nakayama-tensor-capacity.md)
- [nakayama-tensor-capacity-gf2.md](../../results/boundedness-counterexample/nakayama-tensor-capacity-gf2.md)

Dependencies: `boundedness-counterexample:12` and
`boundedness-counterexample:20`

### 24. Three complete Nakayama source pools have exact tensor-cube capacity equal to tensor rank

Status: verified-computationally

Statement: For each cyclic Nakayama algebra over `GF(2)` with Kupisch series

```text
[5,6,6], [3,4,4,4], [3,4,3,4],
```

take the complete pool of elementary indecomposable self-orthogonal modules
and apply the exact positive/strong tensor-word criterion of claim 20 at word
length three.  Their unrestricted word graphs have respectively 1,000, 729,
and 1,000 vertices and maximum cliques 27, 64, and 64, exactly the ranks of
the corresponding tensor-cube algebras.

The lower bounds are the tensor products of indecomposable projectives.  The
first two upper bounds are direct exact maximum-clique decisions.  For
`[3,4,3,4]`, five verified graph-automorphism generators reduce every
hypothetical 65-clique to one of 31 forced nonprojective representatives.
Each forced neighbor graph has eight universal vertices; after peeling them,
all 31 exact clique maxima are 55 rather than the required 56.  The graphs
are unrestricted and therefore overcount rather than undercount possible
basic tensor summands.

This claim covers word length three only for the three displayed pools.  It
does not cover the 20-letter rank-six pool `[5,6,5,6,6,6]` or arbitrary
modules over the tensor-product algebras.

Evidence:
- [2026-07-22-144414-nakayama-tensor-length3-capacity.md](notes/2026-07-22-144414-nakayama-tensor-length3-capacity.md)
- [nakayama-tensor-length3-capacity-gf2.md](../../results/boundedness-counterexample/nakayama-tensor-length3-capacity-gf2.md)

Dependencies: `boundedness-counterexample:20` and
`boundedness-counterexample:23`

### 25. Pairwise mixed tensor products of 13 recorded GF(2) pools stop at product rank

Status: verified-computationally

Statement: Take the eight recorded rank-three hereditary elementary pools,
the four complete cyclic Nakayama elementary pools, and the selected
26-letter rank-six Happel--Unger compression pool.  For every unordered pair
of distinct pools, form all mixed words `M_i tensor N_j` and apply the exact
positive/strong criterion of claim 20.  Every factor is a split `GF(2)`
algebra, every inherited all-degree closure is resolved, and every
endomorphism residue degree is one.

Across all 78 unordered pairs, the unrestricted mixed word graph has exact
maximum clique equal to the product of the two algebra ranks.  The scope
contains 28 hereditary--hereditary, 32 hereditary--Nakayama, eight
hereditary--coil, six Nakayama--Nakayama, and four Nakayama--coil products.
Because the unrestricted graphs impose no pairwise non-isomorphism filter,
they overcount possible basic tensor summands; hence no mixed word family in
this scope exceeds product rank.

This is a finite-pool, two-factor statement.  It does not cover arbitrary
modules, unlisted pools, or tensor words with three or more different
factors.

Evidence:
- [2026-07-22-150530-mixed-tensor-pool-capacity.md](notes/2026-07-22-150530-mixed-tensor-pool-capacity.md)
- [mixed-tensor-pool-capacity-gf2.md](../../results/boundedness-counterexample/mixed-tensor-pool-capacity-gf2.md)

Dependencies: `boundedness-counterexample:20`,
`boundedness-counterexample:21`, `boundedness-counterexample:22`, and
`boundedness-counterexample:23`

### 26. All mixed triples of nine recorded rank-three GF(2) pools stop at rank 27

Status: verified-computationally

Statement: Take the eight recorded rank-three hereditary elementary pools
and the complete ten-letter Nakayama pool with Kupisch series `[5,6,6]`.
For every unordered triple of distinct pools, form all three-factor tensor
words and apply the exact positive/strong criterion of claim 20.  Every
factor is a split `GF(2)` algebra, every inherited all-degree closure is
resolved, and every elementary endomorphism residue degree is one.

All `binomial(9,3)=84` unrestricted word graphs have exact maximum clique
27, equal to the product rank and attained by projective tensor words.  The
graphs range from 576 to 1,848 vertices.  Because they impose no pairwise
non-isomorphism filter, they overcount rather than undercount possible basic
tensor summands.

This covers triples of three distinct pools in the displayed rank-three
list.  It does not cover repeated factors, arbitrary modules, rank-four or
rank-six pools, or four and more tensor factors.

Evidence:
- [2026-07-22-151240-mixed-rank3-triple-capacity.md](notes/2026-07-22-151240-mixed-rank3-triple-capacity.md)
- [mixed-rank3-triple-capacity-gf2.md](../../results/boundedness-counterexample/mixed-rank3-triple-capacity-gf2.md)

Dependencies: `boundedness-counterexample:20`,
`boundedness-counterexample:22`, `boundedness-counterexample:23`, and
`boundedness-counterexample:25`

### 27. All mixed triples of eleven recorded rank-at-most-four GF(2) pools stop at product rank

Status: verified-computationally

Statement: Take the eight recorded rank-three hereditary pools and the three
complete Nakayama pools with Kupisch series `[5,6,6]`, `[3,4,4,4]`, and
`[3,4,3,4]`.  For every unordered triple of distinct pools, form all
three-factor tensor words and apply the exact positive/strong criterion of
claim 20.  Every factor is a split `GF(2)` algebra, every inherited
all-degree closure is resolved, and every elementary endomorphism residue
degree is one.

All `binomial(11,3)=165` unrestricted word graphs have exact maximum clique
equal to product rank.  Claim 26 supplies the 84 rank-three-only rows at
rank 27.  Of the remaining 81 rank-four-containing rows, 72 have exact
maximum 36 and nine have exact maximum 48.  Their graphs range from 576 to
1,680 vertices.  The unrestricted graphs overcount possible basic tensor
summands because they impose no pairwise non-isomorphism filter.

This covers triples of three distinct pools in the displayed list.  It does
not cover repeated factors, arbitrary modules, rank-six pools, or four and
more tensor factors.

Evidence:
- [2026-07-22-153138-mixed-rank4-containing-triple-capacity.md](notes/2026-07-22-153138-mixed-rank4-containing-triple-capacity.md)
- [mixed-rank4-containing-triple-capacity-gf2.md](../../results/boundedness-counterexample/mixed-rank4-containing-triple-capacity-gf2.md)

Dependencies: `boundedness-counterexample:20`,
`boundedness-counterexample:22`, `boundedness-counterexample:23`,
`boundedness-counterexample:25`, and `boundedness-counterexample:26`

### 28. First-Ext obstruction for quotients of a new-source projective

Status: proved/agent

Statement: Let `B` be a split one-point extension of a finite-dimensional
algebra `A`, let `P` be the new-source indecomposable projective, and write
`rad P=R` as a right `A`-module on the old vertices.  For every
`A`-submodule `L` of `R`, there is a natural isomorphism

```text
Ext_B^1(P/L,P/L) = Hom_A(L,R/L).
```

In particular, if `R=direct-sum_{i=1}^r M_i` and every ordered cross-Hom
`Hom_A(M_i,M_j)`, `i != j`, is nonzero, then no quotient by a nonempty proper
direct sum of the `M_i` is rigid.  If all cross-Hom spaces are
one-dimensional, its first self-Ext dimension is `|S|(r-|S|)` for the subset
`S` defining the kernel.

If `A` is local, every nonzero pair of finitely generated `A`-modules has a
nonzero Hom: project the source onto the unique simple and include that simple
into the target socle.  Consequently `Hom_A(L,R/L)` is nonzero for every
nonzero proper submodule `L<R`.  Thus no proper nontrivial quotient `P/L` is
rigid, including quotients by diagonal or graph submodules rather than
direct-sum kernels.

For the two-dimensional Schulz quantum-exterior modules with distinct
rational parameters, every ordered cross-Hom is one-dimensional.  Hence the
natural one-point-extension attempt that packages parameter-orbit-separated
Schulz modules into `rad P` cannot turn the quotients into self-orthogonal
modules, even though parameter separation controls their higher Ext tail.

Evidence:
- [2026-07-22-153607-one-point-quotient-ext1-obstruction.md](notes/2026-07-22-153607-one-point-quotient-ext1-obstruction.md)

Dependencies: none

### 29. The three-round diamond closed-point pool stops at tensor rank through length three

Status: verified-computationally

Statement: Over `GF(2)`, let `A` be the rank-three algebra on the diamond
quiver with two arrows `a,b:v0->v1`, two arrows `c,d:v1->v2`, and relations
`ad-bc` and `bd+bc+ac`.  Its simple projective dimensions are `2,1,0`.
Starting from the dimension-vector `[2,2,2]` closed-point module with
`a=c=I_2` and `b=d=[[0,1],[1,1]]`, perform the three explicitly recorded
bounded rounds of nonzero first extensions.

Among the resulting indecomposable types are four nonprojective
self-orthogonal split bricks, of dimension vectors `[2,3,2]`, `[2,3,2]`,
`[3,4,2]`, and `[2,4,3]`.  Together with the indecomposable projectives and
injectives they give a ten-letter elementary pool whose direct compatibility
number is three.  Under the exact all-degree positive/strong criterion of
claim 20, its unrestricted tensor-word graphs have maximum clique nine at
length two and 27 at length three, exactly the ranks of the respective tensor
powers.

This exhausts only the three recorded mutation rounds and word lengths two
and three.  It does not classify all modules or all iterated extensions over
this algebra.

Evidence:
- [2026-07-22-155147-diamond-closed-point-mutations.md](notes/2026-07-22-155147-diamond-closed-point-mutations.md)
- [diamond-closed-point-mutations-gf2.md](../../results/boundedness-counterexample/diamond-closed-point-mutations-gf2.md)

Dependencies: `boundedness-counterexample:20`

### 30. The explicit v2-transport pool has tensor capacity exactly two

Status: proved/agent

Statement: Over `GF(2)`, take the rank-two algebra with arrows
`a:v1->v1`, `c:v1->v2`, `d:v2->v1` and relations `aa`, `dcdc`, and
`dc-dac`.  Let `M1,M2` be the explicit right modules of dimension vectors
`[2,0]` and `[6,2]` recorded in the evidence.  Finite syzygy closure
certifies that they are indecomposable nonprojective noninjective modules and
that all their positive self- and cross-Ext groups vanish.

Adjoin the two indecomposable projectives and two indecomposable injectives.
For this six-letter self-orthogonal pool, the direct compatibility number is
two and the claim-20 three-module pattern does not occur.  At every tensor
word length `t>=1`, its exact positive/strong compatibility graph has clique
number `2^t`, equal to the rank of `A^(tensor t)`.  The upper bound follows
from the two-coloring

```text
{P2,I2,M2} disjoint-union {P1,I1,M1},
```

because every distinct mutually positive pair and every strong pair crosses
the coloring.  The `2^t` words on `{M1,M2}` attain the bound.

This is an exact all-word-length statement about the displayed six letters;
it does not classify other modules over the host or its tensor powers.

Evidence:
- [2026-07-22-160446-v2-transport-pair-tensor.md](notes/2026-07-22-160446-v2-transport-pair-tensor.md)
- [2026-08-25-074002-v2-all-tensor-powers.md](notes/2026-08-25-074002-v2-all-tensor-powers.md)
- [v2-transport-pair-tensor-gf2.md](../../results/boundedness-counterexample/v2-transport-pair-tensor-gf2.md)

Dependencies: `boundedness-counterexample:20`

### 31. Expanded mixed pair and rank-at-most-four triple capacities equal product rank

Status: verified-computationally

Statement: Adjoin the ten-letter rank-three diamond pool of claim 29 and the
six-letter rank-two v2-transport pool of claim 30 to the 13 recorded `GF(2)`
pools of claim 25.  Every one of the 27 unordered pair products containing a
new pool has exact unrestricted word-graph maximum equal to product rank.
Together with claim 25, all `binomial(15,2)=105` pair products in the expanded
list are exact at product rank.

For triples, adjoin the same two pools to the eleven rank-at-most-four pools
of claim 27.  Every one of the 121 triples containing a new pool has exact
unrestricted maximum equal to product rank.  Together with claim 27, all
`binomial(13,3)=286` triples in the expanded rank-at-most-four list are exact
at product rank.  The new triple graphs have 384 to 1,680 vertices and none
timed out.

The pair scope includes the recorded rank-six pools; the triple scope does
not.  This does not cover arbitrary modules, repeated factors, four factors,
or unlisted pools.

Evidence:
- [2026-07-22-161113-mixed-new-pool-capacity.md](notes/2026-07-22-161113-mixed-new-pool-capacity.md)
- [mixed-new-pool-capacity-gf2.md](../../results/boundedness-counterexample/mixed-new-pool-capacity-gf2.md)

Dependencies: `boundedness-counterexample:20`,
`boundedness-counterexample:25`, `boundedness-counterexample:27`,
`boundedness-counterexample:29`, and `boundedness-counterexample:30`

### 32. The folded diamond seed has a uniform second-Ext obstruction over 67 relation subspaces

Status: verified-computationally

Statement: Over `GF(2)`, fold the two outer vertices of the claim-29 diamond
quiver to obtain arrows `a,b:x->y`, `c,d:y->x`.  Impose `ad-bc`,
`bd+bc+ac`, and all cubic paths.  The folded closed-point module of dimension
vector `[4,2]` is indecomposable, nonprojective, noninjective, and has
endomorphism dimensions `(total,radical,residue)=(6,4,2)`, but

```text
dim Ext^1(M,M)=0,    dim Ext^2(M,M)=2.
```

The module annihilates the four opposite-corner quadratic paths
`ca,cb,da,db`.  After adding any one of the 67 subspaces of their
four-dimensional `GF(2)` span to the relation ideal, its first and second
self-Ext dimensions remain exactly `0,2`.

For the baseline with no added opposite-corner relation, all 757
indecomposables through total dimension six were enumerated.  Fourteen are
first-Ext rigid, and exactly two are all-degree self-orthogonal under finite
syzygy closure: one projective and one injective.  This arbitrary-module
statement is bounded to the baseline and dimension six; the 67-presentation
statement concerns only the explicit seed.

Evidence:
- [2026-07-22-165256-folded-diamond-boundary.md](notes/2026-07-22-165256-folded-diamond-boundary.md)
- [folded-diamond-gf2.md](../../results/boundedness-counterexample/folded-diamond-gf2.md)

Dependencies: none

### 33. The quadratic diamond over GF(4) is gentle and satisfies boundedness

Status: proved/agent

Statement: Let `A_4` be the `GF(4)` algebra on

```text
a,b:v0->v1,    c,d:v1->v2
```

with relations `r1=ad-bc` and `r2=bd+bc+ac`.  If `z^2+z+1=0`, set

```text
alpha=a+z^2 b,  beta=a+z b,
gamma=c+z d,    delta=c+z^2 d.
```

Then

```text
alpha gamma = r2+z r1,    beta delta = r2+z^2 r1.
```

The arrow changes are invertible, so `A_4` has the monomial presentation
with relations `alpha gamma` and `beta delta`; in particular it is gentle.
Its simple projective dimensions are `2,1,0`, hence every module is perfect.
For a self-orthogonal right module `U`, its stalk complex is presilting over
`A_4^op`, which is again gentle.  The gentle presilting rank theorem bounds
its number of indecomposable summands by three.  Thus `BC_R(A_4)` holds for
all modules, not only in a computed dimension range.

The literature input is Amiot--Plamondon--Schroll,
arXiv:1904.02555v3, TeX lines 596--606 and 1138--1268: indecomposable
summands of a presilting object give an admissible arc collection, whose
size is bounded by the number of arcs in a dissection, equivalently the
algebra rank.  Liu--Zhou, arXiv:2302.12502v2, TeX lines 295--297,
explicitly records the resulting positive answer to the presilting Rank
Question for gentle algebras.

Evidence:
- [2026-07-22-181918-gf4-structured-frontier.md](notes/2026-07-22-181918-gf4-structured-frontier.md)
- [diamond-gf4-split-tensor.md](../../results/boundedness-counterexample/diamond-gf4-split-tensor.md)

Dependencies: Amiot--Plamondon--Schroll, arXiv:1904.02555v3;
Liu--Zhou, arXiv:2302.12502v2

### 34. The split GF(4) diamond pool stops at tensor rank in 80 new mixed decisions

Status: verified-computationally

Statement: The claim-29 exotic `[2,2,2]` `GF(2)` module splits over
`GF(4)` into two conjugate indecomposable bricks `X_z,X_{z^2}` of dimension
vector `[1,1,1]`.  Both have projective dimension two and are
self-orthogonal.  Their cross profiles in degrees one through three are

```text
dim Ext^{1,2,3}(X_z,X_{z^2}) = (0,1,0)
                              = dim Ext^{1,2,3}(X_{z^2},X_z).
```

Adjoining them to the scalar extensions of the ten claim-29 letters gives
a 12-letter split pool with direct compatibility maximum three.  Its exact
tensor-word maxima are `9` at length two (`144` vertices, `2,137` edges)
and `27` at length three (`1,728` vertices, `293,747` edges).  In both
graphs every compatible pair is dimension- or strong-edge-separated.

After scalar extension to `GF(4)`, the new pool also has exact capacity
equal to product rank in 14 mixed pairs and 66 mixed triples: 13 pairs and
55 triples with the previously recorded base pools, one pair with the
v2-transport pool, and 11 triples containing both new pools and one base
pool.  All 80 mixed decisions are exact and none timed out.

Evidence:
- [2026-07-22-181918-gf4-structured-frontier.md](notes/2026-07-22-181918-gf4-structured-frontier.md)
- [diamond-gf4-split-tensor.md](../../results/boundedness-counterexample/diamond-gf4-split-tensor.md)

Dependencies: `boundedness-counterexample:29`,
`boundedness-counterexample:30`, `boundedness-counterexample:31`

### 35. The GF(4) v2-transport P2-to-P1 cell contains only the known rigid cokernel

Status: verified-computationally

Statement: The explicit v2-transport pair of claim 30 remains
indecomposable, self-orthogonal, and mutually all-degree Ext-orthogonal over
`GF(4)`.  In the projective-presentation cell `P2 -> P1` containing its
dimension-vector `[6,2]` member `M2`, the Hom space has dimension four.
Among all `4^4=256` maps, 240 are injective and their cokernels form exactly
two isomorphism types.  Both are indecomposable of projective dimension one;
one has self-Ext-one dimension one, while the other is precisely `M2` and is
rigid.  Thus this complete field-parameter cell contributes no new rigid
letter.

This does not classify other projective presentations or arbitrary modules
over the `GF(4)` algebra.

Evidence:
- [2026-07-22-181918-gf4-structured-frontier.md](notes/2026-07-22-181918-gf4-structured-frontier.md)
- [v2-transport-gf4-presentation-cell.md](../../results/boundedness-counterexample/v2-transport-gf4-presentation-cell.md)

Dependencies: `boundedness-counterexample:30`

### 36. The non-gentle rank-three relation-plane pools have exact all-length tensor capacity

Status: verified-computationally

Statement: Over `GF(2)`, consider the rank-three quiver with two arrows
`a,b:v0->v1`, two arrows `c,d:v1->v2`, and a two-dimensional relation plane
in `span{ac,ad,bc,bd}`.  The 35 planes have five
`GL(2,2) x GL(2,2)` orbits of sizes `3,3,9,18,2`, represented by the two
rulings, tangent, split secant, and nonsplit secant.

For the non-gentle tangent representative `(ac,ad+bc)` and ruling-left
representative `(ac,ad)`, all indecomposable right modules through total
dimension seven were enumerated.  Their simple projective dimensions are
`(2,1,0)`.  The tangent scope contains 73 indecomposables, of which 21 are
self-orthogonal; ruling contains 187, of which 20 are self-orthogonal.  Their
exact all-degree compatibility maxima are both three.  Ruling-right follows
by opposite duality.

Every retained type is a split brick.  The tangent pool has two
non-isomorphic types of dimension vector `(2,3,2)`, while ruling has one.
Nevertheless, explicit three-colorings are proper on the exact unrestricted
tensor-square graphs.  The two-coordinate witness argument proves that the
induced coloring is proper at every word length, so both tensor-word
capacities are exactly `3^t` for all `t>=1`.

Each pool also has exact capacity equal to product rank in its 13 mixed pair
products with the prior durable pools.  All 55 tangent triples with two
distinct old rank-at-most-four pools are exact at product rank.  The ruling
relation table embeds into the tangent table, so these 55 triple upper bounds
also transfer to ruling.

The arbitrary-module exclusion is bounded to total dimension seven.  The
all-length assertion concerns only the recorded finite elementary pools; it
does not prove boundedness for either algebra.

Evidence:
- [2026-07-22-191454-rank3-relation-plane-boundary.md](notes/2026-07-22-191454-rank3-relation-plane-boundary.md)
- [rank3-relation-plane-gf2-d7.md](../../results/boundedness-counterexample/rank3-relation-plane-gf2-d7.md)

Dependencies: `boundedness-counterexample:20`,
`boundedness-counterexample:25`, and `boundedness-counterexample:27`

### 37. Paired rank-two relation planes have sixteen finite-global-dimension orbits and no small triangle

Status: verified-computationally

Statement: Over `GF(2)`, let `Q` have arrows
`a,b:v0->v1` and `c,d:v1->v0`.  For two-dimensional planes

```text
R0 <= span{ac,ad,bc,bd},    R1 <= span{ca,cb,da,db},
```

set `A=GF(2)Q/(R0,R1, every path of length four)`.  The 1,225 ordered
plane pairs form 58 orbits under the coupled `GL(2,2) x GL(2,2)` arrow
action.  Their Cartan determinants have distribution

```text
-15:2, -7:15, -3:4, 0:8, 1:16, 3:4, 5:9.
```

Exactly the 16 determinant-one orbits have finite global dimension: QPA
computes their simple projective dimensions as `(3,2)` or `(2,3)`, while
Cartan non-unimodularity excludes finite global dimension in every other
orbit.  These 16 orbits contain 216 labeled presentations.

For every finite-global-dimension orbit representative, all indecomposable
right modules through total dimension five were enumerated and completed by
all indecomposable projectives, injectives, and nonzero first AR translates
of the simples.  Across 1,196 indecomposable occurrences, every orbit has
exactly six self-orthogonal types, four compatible pairs, and maximum
compatibility clique two.  All positive Ext groups are controlled by global
dimension three, and no decision is unresolved.

Evidence:
- [2026-07-22-210822-paired-relation-plane-boundary.md](notes/2026-07-22-210822-paired-relation-plane-boundary.md)
- [rank2-two-by-two-relation-plane-loewy4-gf2-d5.md](../../results/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-gf2-d5.md)

Dependencies: none

### 38. The nonfinite paired relation-plane orbits have only projective/injective self-orthogonals through dimension four

Status: verified-computationally

Statement: In the paired `GF(2)` relation-plane stratum of
`boundedness-counterexample:37`, the 42 orbit representatives with nonunit
Cartan determinant have infinite global dimension.  For every such
representative, all indecomposable right modules through total dimension
four were enumerated and completed by all indecomposable projectives and
injectives.

Across 1,726 indecomposable occurrences, exactly 168 are self-orthogonal:
the two projectives and two injectives in each orbit.  The remaining 1,558
occurrences have positive self-Ext.  Finite indecomposable-syzygy closures
certify every positive-degree assertion with no unresolved case; the largest
closure uses nine types.  Each compatibility graph has exactly the
projective edge and injective edge, hence maximum clique two.

Evidence:
- [2026-07-22-211633-nonfinite-paired-plane-closure.md](notes/2026-07-22-211633-nonfinite-paired-plane-closure.md)
- [rank2-two-by-two-relation-plane-loewy4-nonfinite-gf2-d4.md](../../results/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-nonfinite-gf2-d4.md)

Dependencies: `boundedness-counterexample:37`

### 39. All relation dimensions give 238 coupled orbits and four new negative frontiers

Status: verified-computationally

Statement: Over `GF(2)`, retain the quiver and length-four cutoff of claim 37
but allow both quadratic relation subspaces to have arbitrary dimensions
from zero through four.  The `67^2=4,489` ordered subspace pairs form 238
orbits under the coupled `GL(2,2) x GL(2,2)` arrow action.  Of these, 200
have nonunit Cartan determinant and hence infinite global dimension.  Exactly
18 have certified finite global dimension: the 16 claim-37 `(2,2)` orbits
of global dimension three and the vertex-swapped `(0,4)` and `(4,0)` orbits
of global dimension two.  In the remaining 20 determinant-`-1` orbits, both
simple resolutions remain nonterminating through degree eight; their global
dimension is unresolved.

Four new relation-dimension slices have exact all-positive-degree module
searches:

```text
(dim R0,dim R1)  orbits  bound  occurrences  selforth  edges  max clique
(0,4)                 1      6          749         8      5           2
(1,3)                11      5          975        41     22           2
(2,4)                 5      6          362        20     10           2
(3,3)                11      6          537        34     19           2
```

The `(0,4)` search is controlled by global dimension two and includes
projective, injective, and first-AR completion.  The other searches include
projective/injective completion and use exact finite syzygy closures, with
no unresolved occurrence.  Vertex interchange covers `(4,0)`, `(3,1)`,
and `(4,2)`.  No searched compatibility graph contains a triangle.

Evidence:
- [2026-07-22-223000-all-relation-dimension-boundary.md](notes/2026-07-22-223000-all-relation-dimension-boundary.md)
- [rank2-two-by-two-all-relation-dimensions-loewy4-gf2.md](../../results/boundedness-counterexample/rank2-two-by-two-all-relation-dimensions-loewy4-gf2.md)

Dependencies: `boundedness-counterexample:37-38`

### 40. Boundedness in rank at most two and global dimension at most two

Status: proved/agent

Statement: Let `A` be an Artin algebra with at most two simple modules
up to isomorphism and `gl.dim A<=2`. For all finitely generated right
modules `M,N`, `Ext_A^2(M,N)=0` if and only if `pd_A M<=1` or
`id_A N<=1`. Every self-orthogonal module is a summand of a tilting
object of `K^b(proj A)` and has at most `|A|` nonisomorphic
indecomposable summands. The same assertions hold for left modules.

Evidence:
- [2026-09-05-121527-boundedness-in-rank-two-global-dimension-two.md](notes/2026-09-05-121527-boundedness-in-rank-two-global-dimension-two.md)
- [Finite QPA verification](../../results/boundedness-counterexample/rank2-global-dimension-two.md)

Dependencies: Tsukamoto, arXiv:1705.03279v3; Aihara--Iyama,
arXiv:1009.3370v2.

### 41. Finite-pd Boundedness is equivalent to oversized presilting

Status: proved/agent

Statement: Over finite-dimensional basic algebras over an algebraically
closed field, a finite-projective-dimension counterexample to the Boundedness
Conjecture exists if and only if there are a finite-dimensional basic algebra
`A` and a basic presilting complex `P in K^b(proj-A)` with `|P|>n(A)`.
More precisely, if `P` has `m` summands and is written on its smallest common
support interval `[0,N]`, the Chang--Tang construction, applied through opposites,
produces a faithful basic right module `U` over a basic algebra `C` with

```text
pd_C(U)<=N,  Ext_C^{>0}(U,U)=0,
n(C)=(N+1)n(A),  |U|=Nn(A)+m,
|U|-n(C)=m-n(A).
```

Conversely, the direct sum of the minimal projective resolutions of the
indecomposable summands of any basic finite-pd self-orthogonal module is a
basic presilting complex with the same number of summands.

Evidence:
- [2026-08-24-124452-oversized-presilting-transfer.md](notes/2026-08-24-124452-oversized-presilting-transfer.md)
- Chang--Tang, arXiv:2608.20722v1, TeX lines 369--685

Dependencies: none

### 42. A presilting object in the full-rank orthogonal creates positive defect

Status: proved/agent

Statement: Let `E` be a basic full-rank presilting object in a Hom-finite
triangulated category of bounded complexes, and let `X` be a nonzero basic
presilting object in its total right orthogonal.  Then `E+X[t]` is presilting
for every sufficiently negative integer `t` and has strictly more summands
than `E`.  Consequently, a nonzero presilting object in the phantom
orthogonal of the full-rank non-generating Krah/Chang--Tang input yields,
via claim 41, a faithful finite-pd Boundedness counterexample.

Evidence:
- [2026-08-24-124452-oversized-presilting-transfer.md](notes/2026-08-24-124452-oversized-presilting-transfer.md)

Dependencies: `boundedness-counterexample:41`; Chang--Tang,
arXiv:2608.20722v1

### 43. Shifted line-bundle presilting admits an exceptional ordering

Status: proved/agent

Statement: Let `Z` be a connected integral projective variety over an
algebraically closed field, with `K_0(Z)` of finite rank.  Every basic
presilting object whose indecomposable summands are shifts of line bundles can
be topologically reordered as an exceptional sequence.  Consequently it has
at most `rank K_0(Z)` summands.

Evidence:
- [2026-08-24-140854-mxy-wall-object-obstruction.md](notes/2026-08-24-140854-mxy-wall-object-obstruction.md)

Dependencies: none

### 44. Three consecutive MXY collections produce an eight-dimensional wall brick

Status: verified-computationally

Statement: On a nonempty Zariski-open locus of blow-ups of `P^2` at ten
points in characteristic zero, for every `a>=0` the projection of
`O(F_{a+2})` through the common block and terminal exceptional pair of the
Mi--Xie--Yang collection `A_a` is a nonzero indecomposable class-zero object
`X_a in A_a^perp` satisfying

```text
RHom(X_a,X_a) = k in degree 0
                 direct-sum k^3 in degree 2
                 direct-sum k^4 in degree 3.
```

The finite computation consists of exact fat-point interpolation matrices at
one explicit `GF(1009)` configuration; their maximal ranks certify the stated
nonempty characteristic-zero open locus.

Evidence:
- [2026-08-24-140854-mxy-wall-object-obstruction.md](notes/2026-08-24-140854-mxy-wall-object-obstruction.md)
- [mxy-wall-object.json](../../results/boundedness-counterexample/mxy-wall-object.json)

Dependencies: none; Mi--Xie--Yang, arXiv:2608.11796v1, TeX lines 866--915,
1238--1306, and 1400--1572

### 45. A positive square-zero cell has no perfect presilting object

Status: proved/agent

Statement: Let `B` be a connected graded algebra over a field with zero
differential, `B^0=k`, `B^1=0`, nonzero positive-degree radical, and
`rad(B)^2=0`.  Every nonzero object of `per(B)` has a positive self-extension.
In particular, the thick closure of each MXY wall object `X_a` in claim 44
contains no nonzero presilting object.

Evidence:
- [2026-08-24-140854-mxy-wall-object-obstruction.md](notes/2026-08-24-140854-mxy-wall-object-obstruction.md)

Dependencies: `boundedness-counterexample:44`

### 46. Phantom presilting objects necessarily have negative self-Hom

Status: proved/agent

Statement: Let `C` be a proper triangulated category whose Euler form factors
through `K_0(C)`.  If `X` is a nonzero presilting object with `[X]=0`, then
`Hom_C(X,X[i])` is nonzero for some `i<0`.  In particular, every nonzero
presilting object in a phantom category has a negative self-Hom.

Evidence:
- [2026-08-24-203840-derived-amplifier-checkpoint.md](notes/2026-08-24-203840-derived-amplifier-checkpoint.md)

Dependencies: none

### 47. Oversized presilting objects have no silting sub-sum and a non-admissible thick closure

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field `k`, let
`n=n(A)`, and let `P` be a basic presilting object of `K^b(proj-A)` with
`|P|>n` indecomposable summands.  Then:

- no direct summand of `P` is silting; in particular no `n` summands of `P`
  are two-term complexes up to a common shift, and for `n=2` with `P`
  supported in `[0,2]` some summand has support exactly `[0,2]`;
- `thick(P)` is not right admissible in `K^b(proj-A)`, and the dg
  endomorphism algebra of `P` is not smooth;
- if `Hom(P,P[i])=0` for all `i!=0` and `k` is perfect, then `End(P)` has
  infinite global dimension.

Evidence:
- [2026-09-02-070642-oversized-presilting-admissibility-gate.md](notes/2026-09-02-070642-oversized-presilting-admissibility-gate.md)
- Aihara--Iyama, arXiv:1009.3370v2, TeX lines 472, 482--483, 680--688,
  803--813; Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines
  1746--1753; Orlov, arXiv:1402.7364v5, TeX lines 1614--1628 and
  1721--1722; Elagin--Lunts--Schnürer, arXiv:1810.07626v2, TeX lines
  281--285

Dependencies: none

### 48. The windows of length at most four over the sixteen rank-two finite-global-dimension orbits have no small oversized presilting object

Status: verified-computationally

Statement: Over `GF(2)`, for each of the 16 finite-global-dimension orbit
representatives of claim 37, consider every minimal complex of indecomposable
projective right modules supported in a window of length at most four whose
terms contain at most four indecomposable projective summands in total,
together with the minimal projective resolutions of all self-orthogonal
nonprojective indecomposable modules of total dimension at most five
(completed by the injectives and the first AR translates of the simples).  Up
to isomorphism, the rigid indecomposable complexes in the first family are
exactly the two projective stalks and four two-term complexes of shapes
`P_0->P_1^2`, `P_1->P_0^2`, `P_0^2->P_1`, and `P_1^2->P_0`; no rigid
indecomposable complex has support of length three or four.  Placing all
these objects at every offset in `[0,2]`, respectively `[0,3]`, gives exact
positive-Ext compatibility graphs of clique number 2 (14 objects and 11
edges, respectively 23 objects and 18 edges).  Hence no basic presilting
object of `K^b(proj-A)` with three summands has all its summands in this
scope.  The scope contains 209,152 differentials after symmetry reduction,
of which 76,472 are indecomposable; all Ext decisions are exact through the
Chang--Tang tensor model.

Evidence:
- [presilting-window-rank2-gf2-w2-b4.md](../../results/boundedness-counterexample/presilting-window-rank2-gf2-w2-b4.md)
- [presilting-window-rank2-gf2-w3-b4-m5.md](../../results/boundedness-counterexample/presilting-window-rank2-gf2-w3-b4-m5.md)
- [2026-09-02-070642-oversized-presilting-admissibility-gate.md](notes/2026-09-02-070642-oversized-presilting-admissibility-gate.md)

Dependencies: `boundedness-counterexample:37`, `boundedness-counterexample:41`,
`boundedness-counterexample:47`

### 49. Spaced shifts turn a finite-pd nonnegative semiorthogonal sequence into a presilting object

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and let
`M_1,...,M_m` be self-orthogonal right modules of finite projective dimension
with `Hom(M_i,M_j)=0` and `Ext^{>0}(M_i,M_j)=0` for all `i<j`.  For
`g>=max_i pd(M_i)`, the object `direct-sum_i M_i[-gi]` is presilting in
`K^b(proj-A)` with `sum_i |M_i|` indecomposable summands.  If this number
exceeds `n(A)` and the field is algebraically closed, claim 41 yields a
finite-projective-dimension Boundedness counterexample; no tensor power and
no End-residue hypothesis is needed.  More generally, for modules `M,N` of
finite projective dimension and `t>=1`, the object `M direct-sum N[-t]` is
presilting exactly when `M` and `N` are self-orthogonal,
`Hom(M,N)=0=Ext^{>0}(M,N)`, and `Ext^{>t}(N,M)=0`.

Evidence:
- [2026-09-02-071512-spaced-shift-presilting-criterion.md](notes/2026-09-02-071512-spaced-shift-presilting-criterion.md)

Dependencies: `boundedness-counterexample:41`

### 50. One universal-extension round over the rank-two orbits yields three-term rigid objects but no oversized presilting object

Status: verified-computationally

Statement: Over `GF(2)`, for each of the 16 finite-global-dimension orbit
representatives of claim 37 in the window `[0,3]`, take the six rigid types
of claim 48 at every offset, and for every ordered pair `(X,Y)` of these 20
objects with `1<=dim Hom_K(X,Y[1])<=3`, together with between one and five
of the pairs with dimension four, adjoin every rigid indecomposable summand
of the universal extension of `X` by `Y` that is not a contractible disk, at
every offset.  This adds four or five rigid types per orbit, among them two
or three indecomposable complexes of support length three with up to
thirteen projective summands.  The exact positive-Ext compatibility graph on
the enlarged pool of 30 or 32 objects has clique number 2 in every orbit;
each new object is compatible only with the object it was extended from.
Hence no basic presilting object with three summands lies in this scope.

Evidence:
- [presilting-window-rank2-gf2-ue-w3-c4.md](../../results/boundedness-counterexample/presilting-window-rank2-gf2-ue-w3-c4.md)

Dependencies: `boundedness-counterexample:41`, `boundedness-counterexample:48`

### 51. Mutation edges and common-window edges are silting pairs

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and
`T=K^b(proj-A)`.  (a) If `X direct-sum M` is a basic silting object with `X`
not in `add M`, and `Z` is the cone of a left `add M`-approximation of `X`,
then the basic object with additive closure `add(M direct-sum Z)` is silting;
hence it is not a direct summand of any oversized presilting object.  (b) In
the Chang--Tang tensor model, the universal extension of `X` by `Y` along
`Ext_B^1(X,Y)=Hom_T(X,Y[1])` is, up to copies of `Y` and contractible
summands, the shifted cone `Cone(f)[-1]` of a minimal left
`add(Y[1])`-approximation `f` of `X`; if `X direct-sum Y[1]` is basic silting,
then `Y` together with the new summand forms a silting pair.  (c) Two
compatible objects lying in a common two-term window form a silting pair,
and a compatible pair with linearly dependent Grothendieck classes is not
silting.  Consequently every compatible pair recorded in claims 48 and 50
between complexes of the pools is a silting pair, and no oversized presilting
object can be assembled from those pools.

Evidence:
- [2026-09-02-091926-silting-pair-barrier.md](notes/2026-09-02-091926-silting-pair-barrier.md)
- Aihara--Iyama, arXiv:1009.3370v2, TeX lines 803--806 and 900--918;
  Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 1746--1753;
  Chang--Tang, arXiv:2608.20722v1, TeX lines 510--570

Dependencies: `boundedness-counterexample:47`

### 52. Oversized presilting objects have no almost-complete silting summand; rank two reduces to non-completable objects

Status: proved/agent

Statement: Let `T` be a Hom-finite Krull--Schmidt triangulated category
over a field with a silting object, for instance `K^b(proj-A)`.  (a) If
`P` is a basic presilting object and `P'` a direct summand of `P` such that
`P' direct-sum W` is silting for some indecomposable `W`, then
`P' direct-sum Y` is silting for every indecomposable summand `Y` of `P`
outside `add P'`, and hence `P=P' direct-sum Y`.  (b) If `|P|>n(A)`, no
summand of `P` with `n(A)-1` indecomposable summands is partial silting; for
`n(A)=2` every summand of `P` is non-completable.  (c) If `n(A)=2` and
every presilting indecomposable of `K^b(proj-A)` is partial silting, then
every basic presilting object has at most two summands and the Boundedness
Conjecture holds for all `A`-modules of finite projective dimension; this
applies to silting-discrete algebras of rank two.  (d) A rigid
indecomposable with zero or non-primitive Grothendieck class is
non-completable, and two compatible objects with dependent classes are both
non-completable.

Evidence:
- [2026-09-02-093327-rank-two-reduction-to-noncompletable-objects.md](notes/2026-09-02-093327-rank-two-reduction-to-noncompletable-objects.md)
- Iyama--Yang, arXiv:1408.2678v3, TeX lines 1037--1066, 1152--1160,
  1259, 1299--1301, 1402--1410; Aihara--Mizuno, arXiv:1509.07387v3, TeX lines
  298--303, 338--344, 592--594, 634--635; Aihara--Iyama, arXiv:1009.3370v2,
  Theorem `indecomposable case` and TeX lines 803--813

Dependencies: `boundedness-counterexample:41`, `boundedness-counterexample:47`

### 53. Three-term presilting objects complete when the two-term silting objects above them have a minimal element

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and let
`X` be a presilting object of `K^b(proj-A)` with `A>=X>=A[2]`.  For a
two-term silting object `U` with support `tau`-tilting module `M_U=H^0(U)`,
`U>=X` holds if and only if `H^0(X)` lies in `Fac M_U`.  If the set of
two-term silting objects `U` with `H^0(X)` in `Fac M_U` has a minimal
element, then `X` is partial silting.  Consequently: over a `tau`-tilting
finite algebra every such `X` is partial silting; and if `X` is
non-completable then `H^0(X)` is nonzero and lies in the intersection of the
torsion classes of an infinite strictly descending chain of two-term silting
objects starting at `A`, so `A` is `tau`-tilting infinite.  In rank two,
every three-term summand of an oversized presilting object has this
property.

Evidence:
- [2026-09-02-100046-three-term-completion-via-two-term-minimality.md](notes/2026-09-02-100046-three-term-completion-via-two-term-minimality.md)
- Aihara--Mizuno, arXiv:1509.07387v3, TeX lines 424, 441--445, 601--616;
  Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 668--676, 884--892,
  1737--1753

Dependencies: `boundedness-counterexample:52`

### 54. Non-completable three-term presilting objects in rank two have isotypic end terms

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field with two
simple modules, and let `X=(P^{-2}->P^{-1}->P^0)` be a non-completable
three-term presilting indecomposable object of `K^b(proj-A)`, written as a
minimal complex with `A>=X>=A[2]`.  Then `P^0` is a direct sum of copies of
one indecomposable projective `P_a`, `P^{-2}` is a direct sum of copies of
one indecomposable projective `P_b`, and `H^0(X)` lies in `{}^{perp}S_{1-a}`.
Consequently every three-term summand of an oversized presilting object over
`A` has isotypic first and last terms, and every summand of such an object is
a minimal complex of length at least three.

Evidence:
- [2026-09-02-100932-isotypic-ends-of-noncompletable-three-term-objects.md](notes/2026-09-02-100932-isotypic-ends-of-noncompletable-three-term-objects.md)
- Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 1746--1753

Dependencies: `boundedness-counterexample:52`, `boundedness-counterexample:53`

### 55. No small rigid complex with zero or non-primitive class over the rank-two orbits

Status: verified-computationally

Statement: Over `GF(2)`, for each of the 16 finite-global-dimension orbit
representatives of claim 37, among the minimal complexes of projectives of
the 49 cheapest shapes in the recorded cost order of the run (40 three-term
shapes of total multiplicity 5 or 6 with non-primitive class and 9
four-term shapes of total multiplicity 6 with class zero, listed per orbit in
the checkpoint), no complex is rigid and indecomposable.  Hence none of the
274,512 candidates after symmetry reduction is a non-completable rigid
object detected by claim 52(d).

Evidence:
- [presilting-window-rank2-gf2-np-w3.md](../../results/boundedness-counterexample/presilting-window-rank2-gf2-np-w3.md)

Dependencies: `boundedness-counterexample:52`

### 56. A finite completability certificate for three-term presilting objects in rank two

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field with two
simple modules, `X` presilting with `A>=X>=A[2]`, `N=H^0(X)`, and suppose
`Hom(N,S_j)=0` for exactly one `j` (otherwise `X` is partial silting).  Let
`A=U_0>U_1>...` be the descending chain of two-term silting objects with
`U_1` the left mutation of `A` at `P_j` and `U_{i+1}` the unique lower
mutation of `U_i`.  If `N` is not in `Fac H^0(U_i)` for some `i>=1`, then
`U_{i-1}` is minimal among the two-term silting objects `U` with `N` in
`Fac H^0(U)`, and `X` is partial silting.  Likewise `X` is partial silting
if `N` lies in the torsion class of a two-term silting object `V` other
than `A` and `A[1]` but not in that of its lower mutation, in particular if
all composition factors of `N` are isomorphic to one simple.  Hence a
non-completable such `X` has `N` in `Fac H^0(U_i)` for every `i`, and
partial-siltingness is decidable by a finite mutation chain whenever it
holds.

Evidence:
- [2026-09-02-110406-finite-completability-certificate-rank-two.md](notes/2026-09-02-110406-finite-completability-certificate-rank-two.md)
- Demonet--Iyama--Jasso, arXiv:1503.00285v6, content.tex lines 393--399
  and 506--520; Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines
  1013--1017 and 1746--1753

Dependencies: `boundedness-counterexample:53`

### 57. The top cohomology of a rigid three-term complex of projectives is a rigid module

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and
`X=(P^{-2}->P^{-1}->P^0)` a complex of finitely generated projective right
modules in degrees `-2,-1,0` with `N=H^0(X)`.  If `Hom(X,X[1])=0` then
`Ext_A^1(N,N)=0`, and if also `Hom(X,X[2])=0` then every homomorphism
`P^{-2}->N` factors through `d^{-2}`.  Consequently, over a rank-two
algebra, every three-term summand of an oversized presilting object has
rigid top cohomology with a single simple in its top and lying in a limit
torsion class, and dually for its bottom term.

Evidence:
- [2026-09-02-120405-top-cohomology-of-rigid-three-term-complexes-is-rigid.md](notes/2026-09-02-120405-top-cohomology-of-rigid-three-term-complexes-is-rigid.md)

Dependencies: `boundedness-counterexample:52`, `boundedness-counterexample:54`,
`boundedness-counterexample:56`

### 58. No rigid three-term complex with isotypic ends and at most six projective summands in the completed range

Status: verified-computationally

Statement: Over `GF(2)`, for each of the 16 finite-global-dimension orbit
representatives of claim 37, among the minimal three-term complexes of
projectives with isotypic first and last terms and total multiplicity 5 or
6 belonging to the first 42 or 43 shapes of the recorded cost order (listed
per orbit in the checkpoint; 133,680 candidates after symmetry reduction),
none is rigid and indecomposable.  The completability certificate of claim
56, implemented through module-level mutation chains of depth 8 on both
sides and validated on every rigid object of claim 50, therefore records
no survivor.

Evidence:
- [presilting-window-rank2-gf2-iso-w3.md](../../results/boundedness-counterexample/presilting-window-rank2-gf2-iso-w3.md)

Dependencies: `boundedness-counterexample:54`, `boundedness-counterexample:56`

### 59. Tau-rigid top cohomology forces completion; the rank-two three-term completion problem

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and `X` a
presilting object of `K^b(proj-A)` with `A>=X>=A[2]`.  If `H^0(X)` is
`tau`-rigid, then `X` is partial silting; hence a non-completable such `X`
has top cohomology that is rigid but not `tau`-rigid, and over algebras
whose rigid modules are all `tau`-rigid, in particular hereditary ones,
every three-term presilting object is partial silting.  In rank two, if the
descending two-term chain of claim 56 has cones converging to a ray
`R_{>0} rho`, the top cohomology of a non-completable three-term object has
all its quotients of nonnegative `rho`-weight.  Liu--Zhou's non-completable
presilting object lives over an algebra with three simples, so the question
whether every three-term presilting object over an algebra with two simples
is partial silting is open; a positive answer gives finite-pd Boundedness in
the three-term window over every rank-two algebra.

Evidence:
- [2026-09-02-125509-tau-rigid-top-cohomology-forces-completion.md](notes/2026-09-02-125509-tau-rigid-top-cohomology-forces-completion.md)
- Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 450--456 and
  733--737; Asai, arXiv:1905.02180v2, TeX lines 668--690 and 2011--2025;
  Liu--Zhou, arXiv:2302.12502, TeX lines 289--297

Dependencies: `boundedness-counterexample:53`, `boundedness-counterexample:57`

### 60. The first term of a rigid three-term complex avoids the top of its top cohomology

Status: proved/agent

Statement: Let `X=(P^{-2}->P^{-1}->P^0)` be a minimal complex of finitely
generated projective modules over a finite-dimensional algebra with
`N=H^0(X)`.  If `Hom(X,X[2])=0`, then every homomorphism `P^{-2}->N` has
image in `rad N`, so no indecomposable summand of `P^{-2}` has its simple
top among those of `top N`; over an algebra with two simple modules a rigid
three-term complex with last term in `add P_a` has first term in
`add P_{1-a}`.  If `Hom(X,X[1])=0`, every `f:P^{-1}->N` with `f d^{-2}=0`
has image in `rad N`.

Evidence:
- [2026-09-02-133706-first-and-last-terms-have-different-types.md](notes/2026-09-02-133706-first-and-last-terms-have-different-types.md)

Dependencies: `boundedness-counterexample:57`

### 61. Middle cohomology and the sides of the two-term silting poset for rigid three-term complexes

Status: proved/agent

Statement: Let `X=(P^{-2}->P^{-1}->P^0)` be a minimal complex of projectives
with `N=H^0(X)`, `L=H^{-1}(X)`.  If `Ext^1(N,N)=0` and `Hom(X,N[2])=0`
there is an exact sequence `0->Hom(X,N[1])->Hom_A(L,N)->Ext^2_A(N,N)->0`;
so a rigid `X` has `Hom_A(L,N)` isomorphic to `Ext^2_A(N,N)`, and dually
over `A^op`.  For `n(A)=2`, `2-silt A` is `{A,A[1]}` together with two
mutually incomparable sides `Side_c={U: 0 != T_U contained in {}^perp S_c}`,
each with a greatest and a least element.  If `top N` is a nonzero multiple
of `S_a` and `b` is the other vertex, then `Up(X)={U: U>=X}` is `{A}` plus
an upset of `Side_b` containing its greatest element, `Down(X)={U: X>=U[1]}`
is `{A[1]}` plus a downset of `Side_b` containing its least element, and
`X` is partial silting whenever the two sets meet; a non-completable
presilting `X` has these sets disjoint without extremal elements, so
`Hom(X,U[2]) != 0` for all `U` in `Up(X) minus {A}`.

Evidence:
- [2026-09-02-140106-two-sided-structure-of-rigid-three-term-complexes.md](notes/2026-09-02-140106-two-sided-structure-of-rigid-three-term-complexes.md)
- Liu--Zhou's non-completable object is a module stalk (arXiv:2302.12502, Remark `rmk:app`, TeX lines 818--823)

Dependencies: `boundedness-counterexample:53`, `boundedness-counterexample:54`,
`boundedness-counterexample:57`, `boundedness-counterexample:60`;
Aihara--Mizuno arXiv:1509.07387v3

### 62. The syzygy criterion for self-orthogonal modules of projective dimension two

Status: proved/agent

Statement: Let `N` be a module over a finite-dimensional algebra with
`pd N=2` and `Ext^1(N,N)=0=Ext^2(N,N)`.  For `U` in `2-silt A`, `U>=N`
if and only if `N` lies in `T_U`, and `N>=U[1]` if and only if
`tau(Omega N)` lies in `F_U`.  Hence `N` is partial silting whenever a
functorially finite torsion class lies between `T(N)` and
`{}^perp tau(Omega N)`, in particular whenever `Omega N` is `tau`-rigid,
equivalently `Ext^2(N,P(N))=0`.  A three-term complex `X` with
`H^{-2}(X)=0` is the cocone of a class `theta` in `Ext^2(H^0X,H^{-1}X)`,
and its rigidity and its two-term-ness with respect to any two-term silting
object are expressed by Yoneda products with `theta`.

Evidence:
- [2026-09-02-141035-syzygy-criterion-for-module-stalks.md](notes/2026-09-02-141035-syzygy-criterion-for-module-stalks.md)

Dependencies: `boundedness-counterexample:53`, `boundedness-counterexample:61`;
Adachi--Iyama--Reiten arXiv:1210.1036v3; Aihara--Mizuno arXiv:1509.07387v3

### 63. Second self-Ext is nonzero in projective dimension two over the specified square-zero Kronecker extensions

Status: proved/agent

Statement: Let `B=k(0 => 1)` have `m>=2` parallel arrows over any field,
including two arrows `a,b` in an arrow basis. Let `I` be a
finite-dimensional `B`-bimodule such that left
multiplication by `b:e_1 I e_j -> e_0 I e_j` and right multiplication
by `a:e_i I e_0 -> e_i I e_1` are isomorphisms for every `i,j`.
For `A=B semidirect I`, every finite-dimensional module of projective
dimension exactly two has nonzero second self-Ext, on either side.
Every self-orthogonal module of projective dimension at most two therefore
has projective dimension at most one and a classical tilting completion,
and has at most two nonisomorphic indecomposable summands. These assertions
include all sixteen `GF(2)` finite-global-dimension hosts of claim 37.

Evidence:
- [2026-09-05-130246-second-ext-for-equal-corner-square-zero-extensions.md](notes/2026-09-05-130246-second-ext-for-equal-corner-square-zero-extensions.md)
- [Finite second-Ext verification](../../results/boundedness-counterexample/equal-corner-square-zero-pd2.md)
- [Identification of the sixteen hosts, Section 4](notes/2026-09-05-114637-pd2-completion-for-kronecker-square-zero-extensions.md)

Dependencies: none for the theorem; the host list is `boundedness-counterexample:37`.

### 64. Boundedness and terminal syzygies for two-simple monomial algebras of finite global dimension

Status: proved/agent

Statement: Over every field, let A=kQ/I be a finite-dimensional monomial
algebra with at most two vertices and finite global dimension. Every finite
self-orthogonal right U has pd U<=1 or id U<=1, has a classical tilting
or cotilting completion, and has at most |Q_0| indecomposable types.
The dual assertions hold on the left. Every such two-vertex algebra is
an alternating block algebra: after a possible vertex swap, block i
contains b_i>=1 arrows 0->1 for odd i and 1->0 for even i; precisely
the products from a later block to an earlier opposite block are zero,
in traversal order. There are no loops or higher minimal relations,
and its global dimension is the number of blocks (including 0 and 1).
If the first block has r arrows a_1,...,a_r and P_i=e_iA, put
K=P_0/(direct-sum_i a_iP_1). For every finite N with pd N=d>=2,
Omega^(d-1)N is isomorphic to K^u direct-sum P_1^v for some u>0,v>=0,
and Ext^d(N,Y) is isomorphic to coker(Y_0->Y_1^r)^u, with components
a_i. For self-orthogonal N of pd>=2, this aggregate map is onto
with kernel (rad N)_0; the final-block dual map is injective with
image (soc N) at its target if id N>=2. In the unit-multiplicity
specialization F_n, n>=3, every module of projective dimension exactly
two has nonzero second self-Ext.

Evidence:
- [Exhaustive monomial classification and aggregate terminal syzygy](notes/2026-09-08-200725-two-simple-monomial-finite-global-dimension-classification.md)
- [Weighted deformation and Euler proof of the whole-class bound](notes/2026-09-08-200725-boundedness-for-two-simple-monomial-finite-global-dimension.md)
- [Ordinary Fibonacci projective-dimension-two obstruction](notes/2026-09-05-122957-fibonacci-algebras-have-no-self-orthogonal-pd2-modules.md)

Dependencies: Liu--Yang, arXiv:1310.3480v1, TeX523--541 and581--607,
for the named family, with reversed block labels as specified in the
classification note; bar resolutions, path calculations and Bongartz completion.

### 65. Highest Hom degree excludes presilting in semibrick-generated categories

Status: proved/agent

Statement: Let C be a k-linear Hom-finite Krull--Schmidt triangulated
category and S_1,...,S_r a finite family with negative pairwise Hom zero,
Hom(S_i,S_j)=0 for i!=j, and division endomorphism rings. Suppose D>0,
all pairwise Hom above D vanish, and Hom(S_i,S_j[D])!=0 for every i,j.
Then thick(S_1,...,S_r) contains no nonzero presilting object. More
precisely, in its bounded length heart with simples S_i, an object Z
with extreme nonzero cohomology degrees a<=b satisfies
Hom(Z,Z[D+b-a]) isomorphic to Hom(H^a Z,H^b Z[D])!=0.

In particular, the thick closure of a coconnective class-zero brick in a
proper category with an Euler form contains no nonzero presilting object.
Here coconnective means that all negative self-Hom vanish. For Mattoo's
complex rational-surface phantom in arXiv:2510.26107v1, this excludes the
thick subcategory generated by all projected skyscrapers, and separately
each allowed fixed positive-n projected curve family. The point-generated
subcategory is proper and does not contain the phantom's strong generator.

Evidence:
- [Highest-Hom proof and exact source matches](notes/2026-09-08-173026-highest-hom-obstructs-presilting.md)

Dependencies: Koenig--Yang, arXiv:1203.5657v2, TeX1546--1563;
Mattoo, arXiv:2510.26107v1, TeX364--420 and795--842.

### 66. Almost split extensions survive generator Hom functors

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field, V a
finite right generator, B=End_A(V) with ordinary composition, and
F=Hom_A(V,-) with right B-action by precomposition. If M is an
indecomposable nonprojective right module outside add(V), then
Ext_B^1(F(M),F(tau M))!=0. If tau M is isomorphic to M, then F(M) is
rigid if and only if it is projective, if and only if M belongs to add(V).
For R=k<x,y>/(x^2,y^2,yx+qxy), q!=0, every regular indecomposable
module is tau-fixed, including arbitrary lengths, closed-point blocks
over nonsplitting fields, and the blocks at infinity. The conclusion
applies to every finite generator V over R.

Evidence:
- [Almost split sequence proof](notes/2026-09-08-173026-almost-split-extensions-survive-generator-hom.md)
- [Transpose calculation for all regular blocks](notes/2026-09-08-185819-open-orbit-framing-bound-and-regular-extensions.md)

Dependencies: existence of almost split sequences and tau=DTr.

### 67. Framing bounds over self-injective algebras

Status: proved/agent

Statement: Let A be a finite-dimensional self-injective C-algebra, R any
finite right module, and B=A[R] the split one-point extension with a new
source. Write X=(V,N,f), N=Q direct-sum N0, with Q projective and N0
without projective summands. If tau Omega^(m-1)N0 is stably isomorphic
to N0 for some m>=1 and Ext_B^j(X,X)=0 for j in {1,m,m+1}, then
|X|<=|A|+1. Consequently Boundedness holds for every one-point extension
of a symmetric periodic C-algebra, and for A[R] when
A=C<x,y>/(x^2,y^2,xy+qyx), q!=0, and R is any finite sum of regular
indecomposable modules. Separately, over any field, if A is local
self-injective, R is a nonzero sum of individually tau-fixed nonprojective
indecomposables, N has no projective summands and tau N is isomorphic
to N, then Ext_B^1(X,X)=Ext_B^2(X,X)=0 forces X=P^d or S^d, where
d=dim V and P,S are the new projective and simple.

Evidence:
- [Stable-duality framing theorem and class applications](notes/2026-09-08-185819-open-orbit-framing-bound-and-regular-extensions.md)
- [Strictness of the intermediate summand-count inequality](notes/2026-09-08-185819-rigid-gluing-can-merge-indecomposable-types.md)

Dependencies: `boundedness-counterexample:69`; Auslander--Reiten duality,
Kronecker classification and dual Bongartz completion.

### 68. Highest Hom and generator geometry exclude all summands of homogeneous cones

Status: proved/agent

Statement: Let X,Y lie in a triangulated category and D>0. Assume
Hom(X,X[q])=Hom(Y,Y[q])=Hom(X,Y[q])=0 for q>D and
Hom(Y,X[D])!=0. For every p>=1 and f:X->Y[p], its cone C admits a
surjection Hom(C,C[D+p-1])->Hom(Y,X[D]); hence C is not presilting.

In Mattoo's phantom of claim65, over C on the blowup of P^2 at ten very
general points, let i be the inclusion and let Q_j be the twelve nonzero
projections i^*O(E_1),...,i^*O(E_10),i^*O(H),i^*O(2H).
For every integer p, all X,Y in add(Q_1,...,Q_10,Q_h,Q_t), and every
f:X->Y[p], no nonzero direct summand of cone(f) is presilting. The sums
X,Y are unshifted; internally different shifts and further iterated cones
are outside the statement.

Evidence:
- [Cone lemma, projected Hom calculation and ordinary-cone proof](notes/2026-09-08-173916-projected-generator-one-cone-obstruction.md)

Dependencies: Mattoo, arXiv:2510.26107v1; Petrakiev,
arXiv:1211.6380v1, Main Theorem and n=10 value, TeX70--78.

### 69. An open commutator orbit bounds stabilizer simple factors

Status: proved/agent

Statement: Let k be algebraically closed, E a finite-dimensional unital
k-algebra, M a finite-dimensional E-bimodule and h in M. If the map
delta_h:E->M, a|->ha-ah, is surjective, then its kernel F is a unital
subalgebra with at most as many isomorphism classes of simple modules
as E. Equivalently, s(F)<=s(E).

Evidence:
- [Open-orbit character lemma](notes/2026-09-08-185819-open-orbit-framing-bound-and-regular-extensions.md)

Dependencies: none for the elementary proof; the associated-line-bundle
ingredient also matches Borovoi--van Hamel, arXiv:1010.3414v3,
TeX1952--1996 and2009--2039.

### 70. Projected torsion sheaves and the exceptional pencil splitting

Status: proved/agent

Statement: In Mattoo's complex rational-surface phantom of claim 65,
with projection i*, projected coherent torsion sheaves are pairwise
coconnective. Their closure under finite extensions, sums and summands,
and every common shift of that closure, contains no nonzero presilting
object; its thick closure is the whole phantom. Let pi:X->P^2 be the
blowup, and Q_h=i*O(H), Q_t=i*O(2H). For two independent linear forms
with base point z, cone(Q_h^2->Q_t) is i* L pi* k(z). If z=p_i is
a blown-up point, this splits as i*O_(E_i)(-1)[1] direct-sum i*O_(E_i).
The latter unshifted objects are coconnective bricks with third self-Hom
dimensions 1482 and 1368, respectively. No nonzero summand of any such
pencil cone is presilting.

Evidence:
- [Projection, pencil splitting and exact highest-Hom cancellation](notes/2026-09-08-185819-projected-torsion-pencils-and-mixed-line-cones.md)

Dependencies: `boundedness-counterexample:65`, `boundedness-counterexample:68`;
Mattoo, arXiv:2510.26107v1, projection spectral sequence TeX251--298.

### 71. The mixed-shift line-chain cones have no presilting summands

Status: proved/agent

Statement: In the phantom and notation of claim 68, choose any i,
nonzero degree-zero maps a:Q_i->Q_h and c:Q_h->Q_t, and any
b in Hom(Q_h,Q_h[1]). The cone of
f:Q_i direct-sum Q_h[-1] -> Q_h direct-sum Q_t[-1], with block matrix
[[a,b],[0,c]], has no nonzero presilting direct summand. This holds
for all line directions, including lines through a second blown-up point.

Evidence:
- [Line-sheaf endpoint calculation and mixed-cone proof](notes/2026-09-08-185819-projected-torsion-pencils-and-mixed-line-cones.md)

Dependencies: `boundedness-counterexample:68`; the checked exceptional
line-bundle geometry in its evidence note.

### 72. The exceptional-curve image and fixed-anchor evaluations contain no new presilting objects

Status: proved/agent

Statement: On the complex surface of claim 70, fix an exceptional curve
j:E->X and put Q=i*O_E(-1), T=i*O_E. No nonzero summand of an object
in the image of i*j*:D^b(coh E)->phantom is presilting. The same holds
for every cone(X->Y[p]) with X,Y in add(Q,T) and any integer p.
Set R_0=T and R_(n+1)=cone(Q^{r_n}->R_n), where the map evaluates
a basis of Hom(Q,R_n) and r_n=dim Hom(Q,R_n). These objects and Q
remain pairwise coconnective, r_1=303 and
r_n>=303*245^(n-1) for n>=1. No finite iteration, even followed by
independent shifts of the pair, gives a semibrick with Q.
No assertion about all of thick(Q,T) is made.

Evidence:
- [Curve image, exact evaluation and iterative growth proof](notes/2026-09-08-193735-exceptional-curve-pair-and-evaluation-mutation.md)

Dependencies: `boundedness-counterexample:68`, `boundedness-counterexample:70`;
Mattoo, arXiv:2510.26107v1, TeX251--298.

### 73. The canonical even-Fibonacci section has a derived retraction

Status: proved/agent

Statement: Over any field, for A=F_(2p+2), B=F_(2p), p>=1, there are
an exact G:mod B->mod A and a triangle functor K:D^b(A)->D^b(B)
with KG naturally isomorphic to Id. For V=(Y,Z;A_i,B_i), GV has
vertex spaces (Y direct-sum Z direct-sum Y,Y), extreme arrows the
last projection and first inclusion, and middle arrows (0,A_i,0)
and (0,B_i,0). For all finite V,W, the induced Ext_B^n(V,W)->
Ext_A^n(GV,GW) is split injective for every n>=0, and |GV|=|V|.
Every U with the first arrow onto, last arrow injective,
ker r_1=(rad U)_0, im r_(2p+2)=(soc U)_0 and 2z=py is isomorphic
to G(V), where y=dim U_1 and z=dim U_0-2y.
The general inner Ext-one map need not be surjective, even under all four
gates; its exhibited counterexample is nonrigid.

Evidence:
- [Three-term derived functor, nilpotent endomorphism kernel and exact boundary](notes/2026-09-08-193735-even-fibonacci-middle-strip-and-derived-retraction.md)

Dependencies: the block presentation of `boundedness-counterexample:64`;
complexes and Krull--Schmidt for the functors.

### 74. A maximal self-orthogonal simple with infinite projective and injective dimension

Status: proved/agent

Statement: Over any field k, let A=kQ/(ax,x²,yx,y²,yc,ca), with
arrows a:0->1, c:1->0 and x,y:1->1, in traversal order. This algebra
has dimension ten. Its simple right module S at vertex zero is
self-orthogonal and has infinite projective and injective dimension.
Every rigid finite right module N satisfying
Ext_A^i(S,N)=Ext_A^i(N,S)=0 for every i>0 belongs to add(S).
In particular S is maximal with respect to adjoining self-orthogonal
summands, with one indecomposable type over a two-simple algebra. Its
subcategory thick(S) is equivalent to D^b(mod k) but is neither left nor
right admissible in D^b(mod A). The positive-Ext perpendicular S^perp
has no finite Ext-progenerator, and ^perp S has no finite Ext-injective
cogenerator.

Evidence:
- [Periodic resolutions, perpendicular normal form and maximality proof](notes/2026-09-08-204123-ten-dimensional-maximal-self-orthogonal-simple.md)
- [Adjoint and perpendicular-generator obstructions](notes/2026-09-08-205302-maximality-does-not-supply-adjoints-or-perpendicular-generators.md)

Dependencies: direct path and linear-algebra proofs, derived realization
of a self-orthogonal module, and elementary exact-category arguments.

### 75. Self-orthogonality lifts formally but need not specialize under flat degeneration

Status: proved/agent

Statement: For a finite free C[[t]]-algebra A_R, every finite A_0-module
M_0 with Ext²(M_0,M_0)=0 has a free lift M_R, unique up to an isomorphism
inducing the identity on M_0 if Ext¹(M_0,M_0)=0. Self-orthogonality
of M_0 implies self-orthogonality of M_R and its generic fiber,
End(M_R)/t End(M_R)=End(M_0), pd_AR M_R<=pd_A0 M_0 when finite,
and id_AK M_K<=id_A0 M_0 when finite.
Conversely, for the diamond 0--a->1--b->3, 0--c->2--d->3 and
A=C[t]Q/(ab-tcd), all fibers have global dimension two and the same
primitive Cartan matrix, and A_0 is monomial. The generic module
S_0 direct-sum P_2 is self-orthogonal of dimension vector (1,0,1,1),
but every special-fiber module of that vector has second self-Ext
isomorphic to C. No finite ramified base change repairs this failure.

Evidence:
- [Unavoidable diamond obstruction and formal lifting proof](notes/2026-09-08-204123-self-orthogonality-and-deformation-transport.md)

Dependencies: none for the statement; the additional completion application
in the note uses `boundedness-counterexample:64`.

### 76. Terminal syzygies and Boundedness for a nonmonomial algebra of global dimension five

Status: proved/agent

Statement: Over any field k, let A=kQ/(cb,ad,ba,d(a+c),bcd), where
a,c:0->1 and b,d:1->0, in traversal order. It has dimension twelve
and global dimension five, and admits no monomial presentation.
Put v=a+c and K=P_0/vP_1. Every finite right module N with pd N=q>=2
satisfies Omega^(q-1)N=K^u direct-sum P_1^w for some u>0,w>=0;
for every finite Y, Ext_A^q(N,Y)=coker(v:Y_0->Y_1)^u.
Every self-orthogonal right module U has pd U<=1 or id U<=1,
admits classical tilting or cotilting completion, and has at most two
nonisomorphic indecomposable summands.

Evidence:
- [Path basis, mixed projective kernel and dual terminal gates](notes/2026-09-08-204123-nonmonomial-global-dimension-five-terminal-gate.md)

Dependencies: `boundedness-counterexample:64` only to exclude a monomial
presentation; elementary Kronecker Euler pairing and classical completion.

### 77. Arbitrary syzygies occur inside faithful full-rank cotilting modules

Status: proved/agent

Statement: Let A be a split basic finite-dimensional C-algebra of finite
global dimension and R a nonzero finite right A-module. Put
B=[[C,R],[0,A]] and U=D(_B B), with old A-modules embedded at zero
new-vertex component. Then U is faithful, basic, tilting and cotilting,
with |U|=n(B)=n(A)+1, and R is a direct summand of Omega_B U.
For every m>=1, Ext_A^m(R,R) occurs as a direct summand of both
Ext_B^m(Omega U,Omega U) and Ext_B^(m+1)(U,P(U)), where P(U) is the
minimal projective cover. In particular such a U can have pd U=2,
nonrigid Omega U and nonzero Ext_B²(U,P(U)).

Evidence:
- [One-point extension construction and explicit dimension-seven example](notes/2026-09-08-205302-arbitrary-syzygies-in-faithful-cotilting-modules.md)

Dependencies: standard one-point extension and dimension-shifting identities.

### 78. Surface presilting is detected by cohomology and Postnikov composition

Status: proved/agent

Statement: Let X be a smooth projective surface and P∈D^b(coh X), with
V_i=H^i(P) and adjacent Postnikov classes κ_i∈Ext²(V_i,V_(i−1)). Put
d_q:⊕_i Hom(V_i,V_(i+q))→⊕_i Ext²(V_i,V_(i+q−1)),
(f_i)↦((-1)^q f_(i−1)[2]κ_i−κ_(i+q)f_i)_i.
Then P is presilting exactly when Ext¹(V_i,V_j)=0 for j≥i, every d_q
for q≥1 is an isomorphism, and d_0 is surjective. Every finite sequence
of coherent V_i and adjacent κ_i reconstructs an object with these data.
For any vector bundle E, RHom(E,P)=0 exactly when all Ext¹(E,V_i)
vanish and all maps Hom(E,V_i)→Ext²(E,V_(i−1)), f↦κ_i f, are
isomorphisms. For fixed sheaves these conditions define an open subset of
the finite-dimensional space of adjacent classes, after the required
Ext vanishings and dimension equalities hold.

Evidence:
- [Exact criterion, reconstruction and phantom application](notes/2026-09-08-234425-surface-cohomology-and-postnikov-criterion.md)

Dependencies: the standard hyper-Ext spectral sequence and its Postnikov
differential, recorded in Ishii–Okawa–Uehara, arXiv:2107.03051v1,
TeX2352–2389; `boundedness-counterexample:42` only for the campaign application.

### 79. Two low-rank torsion-free cohomology sheaves exclude class-zero presilting

Status: proved/agent

Statement: On any smooth projective surface over an algebraically closed
field of characteristic zero, no nonzero presilting object with zero K_0
class has exactly two nonzero torsion-free cohomology sheaves of rank at
most two, in any two degrees. Over any field the same exclusion holds
for two vector bundles A,B admitting a common line bundle N with
A^∨≅A⊗N and B^∨≅B⊗N. In particular, equal-class rank-two bundles
always meet this common-self-duality hypothesis.

Evidence:
- [Determinant duality and an independent local-freeness proof](notes/2026-09-08-234425-two-low-rank-cohomology-sheaves-excluded.md)

Dependencies: `boundedness-counterexample:78`; for the classical complex
local-freeness statement, Coskun–Huizenga, arXiv:1907.06739v2,
Proposition 6.4(1), TeX988–996.

### 80. Second Tor obstructs the nonsplit localization thickening

Status: proved/agent

Statement: For every field k and m≥3 there is an explicit split basic
three-simple algebra B_m, of dimension 3+3m+m(m−1)(2m−1)², and m
three-dimensional right modules M_i forming a semibrick, such that every
Ext¹_(B_m)(M_i,M_j) vanishes but, writing r=m−1,
dim Ext²_(B_m)(M_i,M_j)≥(r−1)(r⁴−r²−1)−δ_ij>0.
The construction is a nonsplit square-zero extension of the three-vertex
Neeman–Ranicki–Schofield algebra for k^m. Its first change-of-rings
transgression is an isomorphism on every ordered pair, so inflation kills
all old second-Ext classes; the positive second-Ext groups over B_m arise
from the next Tor module. Hence no member of this family gives a
Boundedness counterexample via the displayed semibrick.

Evidence:
- [Explicit multiplication, both transgressions and all-field lower bound](notes/2026-09-08-235003-second-tor-obstructs-localization-thickening.md)

Dependencies: change-of-rings spectral sequences; Neeman–Ranicki–Schofield,
arXiv:math/0205034v2, TeX874–1073, for the original localization construction.

### 81. Three consecutive torsion-free cohomology sheaves of ranks (1,2,1) are excluded

Status: proved/agent

Statement: Let X be a smooth connected projective complex surface with
H¹(O_X)=H²(O_X)=0. No nonzero presilting object in D^b(coh X) with
zero K_0 class has exactly three consecutive nonzero torsion-free
cohomology sheaves of ranks (1,2,1), in increasing cohomological degree.
The middle rank-two sheaf need not split or be semistable.

Evidence:
- [Postnikov constraints, rigidity and the Hodge-index contradiction](notes/2026-09-09-000224-three-cohomology-ranks-one-two-one-excluded.md)

Dependencies: `boundedness-counterexample:78`; the local-freeness lemma
in the evidence for `boundedness-counterexample:79`; Mukai's inequality
as stated by Coskun–Huizenga, arXiv:1907.06739v2, TeX990–997.

### 82. Annihilated degree-two arrows force acyclic presilting support

Status: proved/agent

Statement: Let E be a finite-dimensional nonnegatively graded k-algebra
with zero differential, E⁰=k^m and E¹=0. Write J=E^(>0), and let
B⊂E² be a k^m-bimodule with BJ=JB=0 and B∩J²=0. Form the quiver
with dim_k(e_jBe_i) arrows i→j. For every presilting object of perf(E),
the vertices appearing in any finite minimal projective dg model induce
an acyclic subquiver. Such models exist for all perfect retracts.
If additionally e_iJe_i=0 for every i and e_jBe_i≠0 for every i≠j,
every nonzero presilting object is (e_iE)[s]^r for one vertex i,
integer s and r≥1; perf(E) then has no silting object when m≥2.
The conclusions hold over every field.

Evidence:
- [Graded orbit dominance, cycle traces and the retract argument](notes/2026-09-09-025416-annihilated-arrows-and-the-full-asymmetric-triple.md)
- [Earlier complete-arrow proof](notes/2026-09-09-005844-quantum-pencil-dg-model-and-small-orbit-categories.md)

Dependencies: finite dg minimal models, nilpotent idempotent lifting,
linear algebra and the formal inverse-function theorem.

### 83. A quantum pencil has no new presilting types in its entire thick closure

Status: proved/agent

Statement: Let q∈k× have infinite order, choose distinct c_1,...,c_m∈k
and nonzero μ_i in distinct q^Z-orbits. There is an explicit split basic
three-simple algebra Γ of dimension 8+8m and four-dimensional right
modules X_i, all with dimension vector (1,1,2), such that Hom(X_i,X_j)
is k for i=j and zero otherwise, Ext²(X_i,X_j) is k for i≠j and zero
otherwise, and every other positive Ext vanishes. Each X_i has infinite
projective and injective dimension. Every nonzero presilting object of
thick(X_1,...,X_m) in D^b(mod Γ) is X_i[s]^r for some vertex i,
integer s and r≥1. These parameter choices exist for every m
over C with q=2.

Evidence:
- [Presentation, exact infinite resolution, Ext table and formality](notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md)

Dependencies: `boundedness-counterexample:82`; strictly unital minimal
A∞ transfer over k^m and enhanced Morita theory.

### 84. Injective factorization preserves the NRS head's second extensions

Status: proved/agent

Statement: Let H have arrows a_j:1→2, b_j:2→3 for j=1,...,m and
relations a_jb_k=0 for j≠k; let V_i be its thin colour modules. For
a finite-dimensional algebra A and finite H–A-bimodule L, put
Γ=[[H,L],[0,A]], e=e_1+e_2+e_3 and X_i=V_i⊗_H eΓ. Let
f_l:e_3L→(X_l)_A be the terminal structure map. If Tor_2^H(V_i,L)=0
and f_l factors through an injective right A-module, restriction gives
a surjection Ext²_Γ(X_i,X_l)→Ext²_H(V_i,V_l), whose target has
dimension (m−1)(m−2)+1−δ_il. Injectivity of either e_3L or e_2L
suffices for the factorization hypothesis.

Evidence:
- [Head-map lifting through an injective module](notes/2026-09-09-005844-injective-factorization-and-terminal-tor-obstructions.md)
- [Original terminal-injective special case](notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md)

Dependencies: the explicit NRS projective resolution and exact head
restriction.

### 85. A self-orthogonal module with a stable twisted return is projective

Status: proved/agent

Statement: Let B be a finite-dimensional algebra over any field, φ a
k-algebra automorphism and M a finite self-orthogonal right B-module.
If Ω_B^d M is isomorphic to M_φ in the stable category for some d>0,
then M is projective. Over an algebraically closed field, rigidity alone
implies stable periodicity under the same return hypothesis. This does
not require B to be self-injective and does not apply to a recurrence
confined to an auxiliary syzygy of M.

Evidence:
- [Connected automorphism orbits, stable identity and scalar extension](notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md)

Dependencies: the open-orbit criterion for rigid modules; finiteness of
the component group of Aut(B); base change for Ext.

### 86. Radical coordinate terminal maps force positive third extensions

Status: proved/agent

Statement: For the NRS head H of claim 84 with m≥2, let A be any
nonzero finite-dimensional k-algebra and choose r_j∈A, s_j∈rad A.
Set L_3=A, L_2=L_1=A^m, with b_k acting by left s_k into coordinate k
and a_j by left r_j from coordinate j into coordinate j. For
Γ=[[H,L],[0,A]] and X_i=V_i⊗_H eΓ, put
N_l=A⊕⊕_(j≠l) A/r_jA. Then every ordered pair satisfies
dim Ext³_Γ(X_i,X_l)≥(m−1)² dim top N_l
≥(m−1)² dim(A/rad A)>0. No injectivity of A or vanishing of terminal
Tor is assumed.

Evidence:
- [Second-syzygy decomposition and the surviving top quotient](notes/2026-09-09-005844-injective-factorization-and-terminal-tor-obstructions.md)

Dependencies: explicit projective presentations and dimension shifting.

### 87. Finite-pd self-orthogonal modules descend across local coefficient extensions

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra and R any finite-
dimensional local k-algebra with residue k-algebra k. Extension
S↦S⊗_kR and reduction X↦X/X rad R induce inverse bijections on
isomorphism classes of finite-pd self-orthogonal modules over A and
A⊗_kR. They preserve projective dimension and the number of
nonisomorphic indecomposable summands. Consequently finite-pd
Boundedness holds for one algebra exactly when it holds for the other.
Neither commutativity nor a Frobenius assumption on R is required.

Evidence:
- [Ext comparison, radical layers and the constant-lift proof](notes/2026-09-09-012429-noncommutative-local-coefficients-and-self-orthogonality.md)
- [Earlier commutative Hom-complex proof](notes/2026-09-09-005844-self-orthogonal-modules-over-local-commutative-thickenings.md)

Dependencies: the local socle argument for finite projective dimension,
projective base change and Nakayama's lemma.

### 88. Two-colour and specified three-colour quantum-pencil subcategories have no new presilting types

Status: proved/agent

Statement: Use the quantum-pencil algebra Γ and modules X_i of claim 83,
permitting arbitrary nonzero μ_i and retaining distinct c_i and
infinite-order q. Every nonzero presilting object of thick(X_i,X_j),
for any two colours, is copies of a shift of one of those modules.
The same holds for thick(X_i,X_j,X_l) whenever their parameter set is
{μ,μ/q²,μ/q⁴}, {μ,μ/q,μ/q³}, or {μ,μ/q²,μ/q³}.
No restriction on cone length, shifts, multiplicities or retracts is
imposed.

Evidence:
- [Strict dg model, all-gap pair formality and explicit ternary gauge](notes/2026-09-09-005844-quantum-pencil-dg-model-and-small-orbit-categories.md)
- [Full asymmetric-triple classification](notes/2026-09-09-025416-annihilated-arrows-and-the-full-asymmetric-triple.md)

Dependencies: the exact projective resolutions underlying
`boundedness-counterexample:83`; `boundedness-counterexample:82`;
relative strictly unital minimal A∞ transfer and enhanced Morita theory.

### 89. Every rigid module over a dual-number extension is induced

Status: proved/agent

Statement: Let A be any finite-dimensional algebra over any field k,
R=k[t]/(t²) and B=A⊗_kR. Extension S↦S⊗R and reduction X↦X/Xt
induce inverse bijections on isomorphism classes of finite rigid
modules, and of finite self-orthogonal modules, over A and B. They
preserve projective dimension, including infinity, and basic summand
count. For arbitrary finite A-modules S,T and every n≥0,
Ext_B^n(S⊗R,T⊗R)≅Ext_A^n(S,T)⊗R. In particular BC(A)⇔BC(B)
and ARC(A)⇔ARC(B), for right modules. If A is self-injective, so
is B and the latter equivalence specializes to Tachikawa II.
No finite-pd or initial R-freeness hypothesis is imposed.

Evidence:
- [Connected scaling, the relative extension and its splitting](notes/2026-09-09-012429-rigid-modules-over-dual-number-extensions.md)

Dependencies: the rigid open-orbit criterion, faithful Ext base change,
Krull–Schmidt and projective resolution induction.

### 90. Flat Artinian deformations preserve the specified Boundedness bounds

Status: proved/agent

Statement: Let R be a finite-dimensional commutative local k-algebra
with radical J and residue k, let B be a finite free central R-algebra,
and put A=B/BJ. Every finite-pd self-orthogonal right B-module X
reduces to a self-orthogonal A-module S=X/XJ, with pd_A S=pd_B X
and |S|=|X|. Thus finite-pd BC(A) implies finite-pd BC(B).
If J²=0 and dim_k J≥2, the same self-orthogonality and summand-count
conclusion holds for every R-free self-orthogonal X, without finite pd.
For any R-free X one has pd_B X=pd_A(X/XJ), allowing infinity.
Here |X| counts nonisomorphic indecomposable summands; no splitting
A→B is assumed.

Evidence:
- [Resolution reduction, highest Ext and the square-zero recurrence](notes/2026-09-09-012429-self-orthogonality-under-flat-artinian-deformations.md)

Dependencies: projective base change through R-split resolutions,
radical filtrations and nilpotent endomorphism reduction.

### 91. Rigid skew-group lifts require a finite geometric Nakayama orbit

Status: proved/agent

Statement: Let a finite group G act on a finite-dimensional Frobenius
k-algebra A, and let a finite right A-module M carry an honest
G-equivariant structure. Put
B=A⋊G and denote its lift by N. If N is rigid, then after extension to
an algebraic closure M is isomorphic to a twist by some positive power
of the Nakayama automorphism of A. This necessity holds in every
characteristic, without a restriction on |G|. If |G| is invertible in k,
Ext_B^n(N,N)≅Ext_A^n(M,M)^G for all n≥0. More generally, self-injective
A gives self-injective B, and restriction preserves projectivity; hence
an invariant-free positive self-Ext representation of a nonprojective
M would give a self-orthogonal nonprojective B-module.

Evidence:
- [Transfer, Nakayama restriction and geometric rigidity](notes/2026-09-09-032402-single-equivariant-lifts-and-the-nakayama-orbit-obstruction.md)

Dependencies: the rigid open-orbit criterion used in
`boundedness-counterexample:85`; exactness of nonmodular invariants.

### 92. Positive self-Ext survives the stated finite symmetries

Status: proved/agent

Statement: Over any field k, let A_i=k⟨x_i,y_i,z_i⟩/(x_i²,y_i²,z_i²,
x_i y_i+q_i y_i x_i,y_i z_i+q_i z_i y_i,z_i x_i+q_i x_i z_i),
where q_i has infinite multiplicative order, and set
M_i=A_i/(x_i+λ_i y_i)A_i with λ_i≠0. For r≥1 put A=⊗A_i and
M=⊗M_i. Then dim Ext_A^n(M,M)=binomial(r,n)3^(r−n) for 0≤n≤r,
and these groups vanish for n>r. Let a finite group G act on A,
with |G| invertible in k, and equip M with a coherent semilinear
G-action. Its lift N to A skew G satisfies

    dim Ext_(A skew G)^1(N,N) >= number of G-orbits on the factor triples >=1.

The induced action on J(A)/J(A)^2 necessarily permutes those triples.
No grading or tensor-factor preservation is assumed for the action.
For r=1 every coherent finite-group lift has a nonzero positive
self-Ext, even when |G| is not invertible. When |G| is invertible,
its first self-Ext is k and its self-Ext vanishes in every degree ≥2.

Evidence:
- [Full stabilizers and the canonical tensor Ext quotient](notes/2026-09-09-032402-liu-schulz-stabilizers-preserve-the-first-self-extension.md)
- [All-characteristic obstruction and characteristic-two axis recovery](notes/2026-09-09-192536-liu-schulz-equivariant-obstruction-in-every-characteristic.md)
- [The modular single-factor obstruction](notes/2026-09-09-200507-modular-equivariant-obstructions-and-an-exact-a4-lift.md), sections 1–8.

Dependencies: `boundedness-counterexample:91,106`; tensor-product resolutions
and the field Künneth formula.

### 93. Irreducible families and projective returns control finite Euler pairings

Status: proved/agent

Statement: Let A be finite-dimensional over a field k,
with finite right modules. Define χ_A(K,Y)=Σ_(n≥0)(−1)^n dim Ext_A^n(K,Y)
when Ext_A^n(K,Y)=0 for n sufficiently large. On every irreducible
family of pairs of bounded complexes with common degree bounds, fixed
term dimensions, and regular action and differential
matrices, the derived Euler characteristic is constant wherever derived
Hom is bounded. It sums all integer degrees with their signs. An
Ext-finite special fibre gives the same upper vanishing bound at the
generic fibre. This holds over every field, also for vector-bundle
families, and includes ordinary module families. For the following twist
assertions assume k algebraically closed.
Then χ_A(K_g,Y)=χ_A(K_h,Y) for g,h∈Aut(A)^0
whenever both numbers are defined.
If Ω_A^d K is stably K_φ, d>0 is odd, and the image of φ in
π_0 Aut(A) has odd order, there is a rational virtual projective class
α_K∈K_0(proj A)⊗Q such that χ_A(K,Y)=dim Hom_A(α_K,Y)
for every such Y, interpreting Hom dimension linearly on virtual classes.
Also, if A=⊗_(i=1)^r A_i and each factor has an exact sequence
0→(M_i)_(φ_i)→P_i→M_i→0 with P_i projective and
φ_i∈Aut(A_i)^0, then χ_A(⊗M_i,Y)=2^(−r)dim Hom_A(⊗P_i,Y)
for every Ext-finite pair (⊗M_i,Y), with arbitrary Y.
For any finite lists K_i,Y_j with all pairs Ext-finite, where each K_i
is a finite direct sum of finite-pd modules, the stated odd-return modules,
and the stated tensor modules over A, every row of [χ_A(K_i,Y_j)]
lies in the span over Q of the |A| projective-Hom rows. Thus this matrix
has rank at most |A|. If all positive Ext groups vanish, it is the Hom
dimension matrix. No self-injectivity or finite pd of the return modules
is assumed.

Evidence:
- [General irreducible-family constancy](notes/2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md), section 1.
- [Bounded complex families and fixed-module maps](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md), section 4.2.
- [Connected Euler constancy, projective corrections and generic tensor proof](notes/2026-09-09-040945-connected-euler-pairings-and-triangular-homological-repairs.md)
- [Jørgensen–Şega source families and the exponential special fibre](notes/2026-09-09-045218-jorgensen-sega-euler-pairings-and-the-exponential-special-fibre.md)

Dependencies: rank semicontinuity, minimal projective resolutions,
stable cancellation and field extension for Ext.

### 94. Controlled Tor pairings bound triangularly induced self-orthogonal semibricks

Status: proved/agent

Statement: Let k be algebraically closed, H,A finite-dimensional, L a finite
H–A-bimodule, and Γ=[[H,L],[0,A]], with e=1_H. Let V_1,...,V_m
be pairwise Hom-orthogonal right H-bricks, each with pd_H V_i≤d for
a fixed d≥1. Put X_i=V_i⊗_H eΓ, Y_i=V_i⊗_H L and
T_(i,s)=Tor_s^H(V_i,L). Suppose ⊕X_i is self-orthogonal. Then
m≤|H|+|A|=|Γ| if either of the following holds: all T_(i,s)=0
for 1≤s<d and each T_(i,d) is in the finite-direct-sum class of
claim 93; or every T_(i,s), 1≤s≤d, is in that class and every
pair (T_(i,s),Y_j) is independently known to be Ext-finite.
The X_i remain pairwise Hom-orthogonal bricks. H need not have finite
global dimension, and no projectivity or injectivity of L is assumed.
In the single-terminal-Tor case with the NRS head and m≥2 from
claim 84, the stronger bound m≤|A| holds. When this NRS old corner
A is local, self-orthogonality already forces every Tor_1^H(V_i,L)
to vanish, so membership of every Tor_2^H(V_i,L) in the stated class
alone excludes every m≥2.

Evidence:
- [Derived induction, Tor truncation and the common Euler row span](notes/2026-09-09-040945-connected-euler-pairings-and-triangular-homological-repairs.md)
- [Automatic first-Tor vanishing over a local old corner](notes/2026-09-09-042817-all-quantum-exterior-euler-pairings-and-triangular-induction.md)

Dependencies: `boundedness-counterexample:93`; derived induction and the
finite cohomology filtration; the explicit NRS head resolution for its
stronger specialization.

### 95. Short-local Euler pairings bound arbitrary triangular semibricks

Status: proved/agent

Statement: Let A be a finite-dimensional split local algebra over any field k,
J=rad A, J³=0, and a=dim_k A. Every pair of finite right modules K,Y
with Ext_A^n(K,Y)=0 eventually satisfies χ_A(K,Y)=dim K·dim Y/a.
For every Z∈D^b(mod A) with RHom_A(Z,Y) bounded, the same formula is
χ_A(Z,Y)=(Σ_s(−1)^s dim H^s(Z))·dim Y/a, with derived Euler
characteristics summed over all integer degrees and numerical division in Q.
Let H be any finite-dimensional k-algebra, L any finite H–A-bimodule,
and Γ=[[H,L],[0,A]], with e=1_H. Every self-orthogonal semibrick
X_1,...,X_m of right Γ-modules whose restrictions V_i=X_i e have
finite pd_H satisfies m≤|H|+1=|Γ|. No induction, brick or
Hom-orthogonality hypothesis is imposed on the V_i, and no Tor condition
is imposed. If the V_i are the NRS colour heads of claim 84, then m≤2;
if also X_i=V_i⊗_H eΓ, no such system with m≥2 exists.
The assertions hold for arbitrary L and nonsplit brick endomorphism rings.
They do not assert Boundedness for arbitrary self-orthogonal Γ-modules.

Evidence:
- [Short-local recurrence, bounded complexes and arbitrary semibricks](notes/2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md)
- [Independent quantum-exterior special-case proof](notes/2026-09-09-042817-all-quantum-exterior-euler-pairings-and-triangular-induction.md)

Dependencies: `boundedness-counterexample:93`; minimal resolutions and
irreducible radical-square-zero module strata; derived induction; the
explicit NRS head resolution in claim 84 for that specialization.

### 96. Symmetric local algebras have finite Euler matrices of unbounded rank

Status: proved/agent

Statement: Over every field k and integer r≥1, the symmetric split local
algebra A_r=(k[x,y]/(xy,x²−y³))^(⊗r) admits 2^r finite sources and
2^r finite targets with all positive cross-Ext zero and Hom dimension
matrix of rank 2^r over Q. For m≥4 put p=m−2, q=m−1,
B=k[x,y]/(xy,x^p−y^q), A=B^(⊗m), K_x=B/xB, K_y=B/yB and
Y=B/(x−y)B. Let C_j have K_x in tensor factor j and K_y elsewhere,
and U_l have B in factor l and Y elsewhere. Then positive Ext vanishes
in both directions between every C_j and U_l, and
Homdim(C_j,U_l)=m−2+δ_jl. For T_i=⊕_(j≠i)C_j this gives
Homdim(T_i,U_l)=(m−1)(m−2)+1−δ_il, exactly the NRS second-Ext
matrix. These are Ext-free pair data; no connecting bimodule or
Boundedness witness is asserted.

Evidence:
- [Exact zero divisors, tensor polarization and common-map obstruction](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md)

Dependencies: field Künneth formula and the NRS resolution in claim 84.

### 97. Polarized realization requires residual tails and a different common middle

Status: proved/agent

Statement: Use A,B,C_i,U_i from claim 96 with m≥5, p=m−2, q=m−1,
and put Z=B/(x+y^(q−1))B. Let W_k have B in factor k and Z elsewhere.
There are no fixed finite A-modules R,M and maps R→M with respective
kernels C_i and cokernels U_i for every i.
For the NRS head H_m of claim 84, suppose a finite H_m–A-bimodule L
has Tor_1^H(V_i,L)=0, V_i⊗_H L≅U_i and elementary omission kernels
ker([B_l]_(l≠i):L_3^(m−1)→L_2)≅C_i. Set
E_i=coker([B_l]_(l≠i)), P=ker(⊕E_i→L_1) and Q=coker(⊕E_i→L_1),
using the induced maps from the arrows a_i. For each k, at least one of
P,Q has infinitely many nonzero Ext_A^n(−,W_k). If every E_i≅rad U_i,
then L_3 is neither projective nor isomorphic to rad A⊕P₀ for any
projective P₀. This exclusion permits arbitrary maps and arbitrary
cokernel of the total map [B_1,...,B_m]:L_3^m→L_2.
The quotient configuration with P=0, Q=k and E_i=rad U_i does exist,
but its connecting B maps and transgression are not asserted to exist.
All statements hold over every field.

Evidence:
- [Common-map Euler obstruction](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md), section 4.
- [Residual tails, fibre products and all radical-middle epimorphisms](notes/2026-09-09-055019-polarized-quotients-and-the-common-middle-obstruction.md)
- [Ext growth and coordinate intersections for arbitrary total cokernel](notes/2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md)

Dependencies: `boundedness-counterexample:93` and
`boundedness-counterexample:96`; the NRS resolution in claim 84.

### 98. Polarized colour maps require large stable Ext images

Status: proved/agent

Statement: Use the polarized A,C_i,U_i of claim 96 with m≥5 over any
field. Put E_i=rad U_i, u_i:E_i→U_i, D=2m−3,
c₀=D·2^(m−1), b_n=binom(n+m−2,m−2), a_n=binom(n+m−3,m−3).
Suppose maps B_i:M→L between finite A-modules have
ker B_-i≅C_i and coker B_-i≅E_i, where B_-i is the map from
M^(m−1) with all columns except i. Write π_i:L→E_i for the quotient
and f_i=π_i B_i. For r_i,n=rank Ext_A^n(u_i f_i,U_i), every i and n≥3
satisfy r_i,n−1+r_i,n≥(c₀−2)b_n−2^m a_n−2b_(n+1)>0.
Thus every u_i f_i is nonzero modulo maps through projectives.
At most one f_i can be split epic. These conclusions allow arbitrary
total cokernel and impose no transgression condition.
If additionally the induced maps C_j→M→E_l→U_l from the allowed
omission coordinates span Hom_A(C_j,U_l) for every j,l, then there is
no decomposition M=N⊕(⊕_h E_h^(r_h)) with
underline Hom_A(C_j,N)=0 for even one j. Here underline Hom quotients
maps through projectives. In particular this excludes every such middle
with N in the stable thick subcategory generated by U_1,...,U_m.
It does not exclude all shifted-E middles or all connecting bimodules.

Evidence:
- [Colour-map Ext images, split maps and stable residues](notes/2026-09-09-073714-colour-map-ext-images-and-unshifted-middle-obstructions.md)
- [First shifted-E maps and the excluded coordinate-frame repair](notes/2026-09-09-073714-shifted-radical-middles-and-the-unrepairable-frame.md)

Dependencies: `boundedness-counterexample:96` and
`boundedness-counterexample:97`; stable duality for symmetric algebras.

### 99. Every polarized syzygy map to a colour module lands in its radical

Status: proved/agent

Statement: Use the polarized A,C_i,U_i of claim 96 with m≥5 over any
field, and put E_i=rad U_i. For every h,l and n≥0, the map
Ext_A^n(E_h,U_l)→Ext_A^n(E_h,k) induced by the top quotient is zero.
Every actual map Ω^n E_h→U_l from a minimal syzygy, including n=0,
therefore has image in E_l. For b_n=binom(n+m−2,m−2),
a_n=binom(n+m−3,m−3) and c₀=(2m−3)2^(m−1),
dim Ext_A^n(E_h,U_l) is (c₀−1)b_n when h=l and
b_n+(2^m−1)a_n when h≠l, including n=0.
In the self case Ext_A^n(E_l,U_l)≅(U_l/soc U_l)^(b_n) as A-modules.
In the cross case, with R=Y^(tensor m), there is an A-module splitting
Ext_A^n(E_h,U_l)≅(R/soc R)^(a_n)⊕k^(b_n), whose first summand
is the canonical image of Ext_A^n(U_h,U_l). Every sum of radical
coefficients times natural cohomology operators kills the complementary
semisimple summand and has exactly its image rank on the first summand.
This splitting can be fixed in all degrees so that every homogeneous
f∈Ext_A^d(E_h,E_h), d≥0, preserves both summands for every cross
target U_l. Every f completes to a morphism of E_h→U_h→k→E_h[1];
its cross action is the direct sum of the induced actions on the
canonical image and the kernel in Ext_A^(n+1)(k,U_l).
Ranks add exactly, also for tuples of classes with different degrees.
For the socle inclusion s_i:k→E_i, pullback to Ext_A^n(k,U_l)
is zero when l≠i and is coefficient-top projection when l=i,
for every n≥0. Every cross-colour source-lifting obstruction in
ker[Ext_A^(d+1)(k,U_i)→Ext_A^(d+1)(U_j,U_i)], j≠i, is realized
by an actual class s_iβ with β∈Ext_A^d(E_j,k), for every d≥0.
More precisely every f∈Ext_A^d(E_j,E_i), j≠i, has a decomposition
f=t u_j+s_iγ+δ_iβ, where t∈Ext_A^d(U_j,E_i),
γ∈Ext_A^d(E_j,k), β∈Ext_A^(d−1)(E_j,k), and β is omitted at d=0.
Here δ_i:k→E_i[1] is the connecting map. At every U_l with l≠i,
the source and socle parts act zero, so f acts through δ_i* and kills
the canonical image of Ext_A^n(U_i,U_l), for every n≥0.
No simultaneous omitted-map realization is asserted.

Evidence:
- [All-degree augmentation maps and exact dimensions](notes/2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md)
- [Cross Ext splitting as modules and exact operator ranks](notes/2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md)
- [Every own-colour extension preserves the fixed splitting](notes/2026-09-09-113436-every-own-colour-extension-preserves-the-cross-ext-splitting.md)
- [Socle actions and every cross-colour lifting obstruction](notes/2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md)

Dependencies: `boundedness-counterexample:96`; minimal resolutions,
finite duality, long exact sequences and field Künneth.

### 100. All positive odd-syzygy middles are excluded

Status: proved/agent

Statement: Use the polarized A,C_i,U_i of claim 96, with m≥5 over any
field, and put E_i=rad U_i. There are no finite maps B_i:M→L with
ker B_-i≅C_i and coker B_-i≅E_i, where B_-i omits column i, if M
is a projective plus any finite direct sum of positive odd syzygies
of the E_h and U_h. Degrees, colours, multiplicities, all maps and
kernel embeddings are unrestricted. No epimorphy, total-cokernel or
transgression-frame hypothesis is required.

Evidence:
- [The universal odd-middle exclusion and odd-U stabilization](notes/2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
- [The tensor-probe criterion](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)

Dependencies: `boundedness-counterexample:99`, `boundedness-counterexample:103`;
Künneth and the vanishing odd local Y action on the three-dimensional probe.

### 101. Natural even operators exclude common-arrow constructions

Status: proved/agent

Statement: Use the polarized A,C_i,U_i of claim 96, m≥5 and E_i=rad U_i.
Let χ_s,ψ_s be the degree-two operators for x_s^(m−2)−y_s^(m−1),x_sy_s.
Suppose finite maps B_i:M→L have ker B_-i=C_i and coker B_-i=E_i,
where B_-i omits column i, and put f_i=π_iB_i for the quotient π_i:L→E_i.

Over every field, no such diagram has M=P⊕⊕_(i,a)Ω^(2s_(i,a))E_i,
with P projective and a finite collection of s_(i,a)≥0, when each
own-colour component of f_i is Θ_(i,a)(E_i) for an A-coefficient
homogeneous degree-s_(i,a) polynomial in χ_s,ψ_s, assigning each
operator degree one, and other-colour components are stably zero.
Degrees, coefficients and multiplicities are unrestricted; s=0 includes
coefficient multiplication. The exclusion persists if other-colour
components are replaced by socle-factor maps through k→E_i and
arbitrary extra sources with such components are added, retaining
own-colour polynomial outputs separately.

Stable means modulo projectives. All exclusions require no total-cokernel,
epimorphy or transgression-frame hypothesis.

Evidence:
- [All natural even-operator middles over every field](notes/2026-09-09-110957-all-natural-even-operator-middles-are-excluded.md)
- [Separate socle-factor components cannot repair natural systems](notes/2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md)

Dependencies: `boundedness-counterexample:96`, `boundedness-counterexample:97`,
`boundedness-counterexample:99`;
Eisenbud (1980), Section 1, Proposition 1.3 and Corollaries 1.4–1.5,
with checked source locators in the evidence.

### 102. Complete degree-two boundary and socle action calculus

Status: proved/agent

Statement: In the polarized setup of claims 96 and 99, over every
field with m≥5, fix i≠j and put Q=m−1. Write κ_j for the x_j top
functional of E_j, ν_j for the sum of its x_j and y_j top functionals,
and ν_r for its off-j top functional at factor r. Let ξ_s be the
simple x_s degree-one class and θ_jδ_j=χ_j the high-relation class.
Modulo classes acting zero on all Ext^n(k,U_l), every β∈Ext¹(E_j,k)
has a unique expression hθ_j+Σ_(s≠j)b_sξ_sκ_j+
Σ_(r=1..m,s≠j)a_rsξ_sν_r. The quotient has dimension m² and its
kernel has dimension m(m+3)/2. The map β↦δ_iβ is injective;
restriction to these boundary actions has the same all-target kernel.

For a finite column of β_a with distinct output copies, put
ℓ_a=Σb_asα_s, L_ar=Σa_arsα_s in the exterior degree-one space
on s≠j, and W_self=span{ℓ_a,L_ar}. A superscript (l) deletes α_l.
For a subspace W in N exterior variables including α_i, define
H_N(0;z)=0 and H_N(W;z)=[1−z^(r−e)/(1+z)^r](1−z)^(-N),
where r=dim W and e=1 if α_i∈W, otherwise e=0.
The generating function Σ_(n≥0)rank(δ_iβ_a)^* z^n, with common
source Ext^n(E_i,U_l), is zero at l=i and H_Q(W_self;z) at l=j.
At a third target l, it is (1−z)^(-Q) if some h_a≠0. Otherwise,
with W_B=span{ℓ_a^(l)} and W_T=span{ℓ_a^(l),L_ar^(l)}, it is
H_(Q−1)(W_T;z)+z²/(1−z²) H_(Q−1)(W_B;z).
These are all-degree Yoneda ranks; actual second-syzygy maps have
the same positive-Ext ranks. No common-arrow realization follows.

For simultaneous source colours at a fixed cross target U_l, l≠i, put
Γ=Λ(α_s:s≠l)⊗k[t_s:s≠l], J_s=(α_s,t_s). A nonzero effective
scalar period term makes the source-quotient column injective. Otherwise,
let T span all effective own and boundary two-forms, W_l all linear
forms at source l, and W_j all canonical L forms at source j≠i,l,
after deleting l. With ω_W the product of a basis and ω_0=1, its
exact kernel is J_i∩Ann_Γ(T,W_l)∩⋂_(j≠i,l)(J_j+ω_(W_j)Γ).
For each period-support subset S⊂{s:s≠l}, replace J_j by the whole
exterior algebra when j∈S and by α_jΛ otherwise; call the resulting
exterior kernel K_S. Its source-graded Hilbert series is
z^(−1)Σ_S[z²/(1−z²)]^|S| Hilb(K_S;z). Subtracting from (1−z)^(-Q)
gives the exact source-quotient rank; the own canonical rank adds to it.
This permits arbitrary finite multiplicities and effective own degree-two
simple ends. Different outputs retain their individual normal-form rows.

Every γ∈Ext²(E_j,k), modulo the common kernel of its actions on all
Ext^n(k,U_l), has a unique form Zκ_j+cχ_jκ_j+ℓθ_j+Σ_r Z_rν_r,
where Z,Z_r are scalar combinations of χ_s and ξ_sξ_t with s,t≠j and s<t for products,
and ℓ is a scalar linear combination of ξ_s, s≠j. This quotient has
dimension m(m²+1)/2 and kernel dimension m(2m²+6m+1)/3.
For fixed i≠j these socle-source quotient actions are exactly (J_j)_3
in Γ_i=Λ(α_s:s≠i)⊗k[t_s:s≠i].

Evidence:
- [The full degree-two socle-action quotient](notes/2026-09-09-135431-degree-two-socle-actions-and-own-copy-saturation.md)
- [The complete boundary-action quotient and exact column ranks](notes/2026-09-09-124529-all-degree-two-boundary-actions-and-exact-column-ranks.md)
- [Simultaneous kernels and their finite exterior formula](notes/2026-09-09-130550-simultaneous-boundary-kernels-and-the-balanced-construction-obstruction.md)

Dependencies: `boundedness-counterexample:99`; exterior algebra,
long exact sequences and tensor products of minimal resolutions.

### 103. Tensor probes constrain own-colour period maps

Status: proved/agent

Statement: In the polarized setup of claim 96 over any field, m≥5, set
N=B/(x−y²), T_i=B_i⊗N_else, and E_i=rad U_i. Let M be projective plus
any finite sum of Ω^(d_a)E_(j_a), with arbitrary d_a≥0. If a common-arrow
diagram has omitted kernels C_i and cokernels E_i, let f_i:M→E_i be
its induced colour maps. It is impossible for even one row i to have
every own-colour component equal, modulo projectives, to φ+s_iγ,
where s_i:k→E_i is the socle and φ has a compatible U_i-end ξ whose
action on Ext_A^n(U_i,T_i) vanishes for all sufficiently large n.
All off-colour components, finite multiplicities, and degrees are unrestricted.
In particular this excludes own ends in the ideal generated by off-i
coefficient radicals and the unit degree-one Y extension classes, with
arbitrary socle, boundary and off-colour source-factor additions.
No epimorphy, total-cokernel, or transgression-frame hypothesis is required.

In characteristic two, m≥6, one own second-syzygy component with end
(ε+b)L+v is also excluded: ε is a nonzero off-i coefficient linear form,
b∈rad B_i is arbitrary, L is a nonzero scalar high-period linear form,
and v is any scalar exterior two-form. Compatible lifts, finite socle
and boundary additions, and all off-colour components are arbitrary;
additional own canonical components are not included in this clause.

In characteristic two, m≥6, actual maps from two copies of Ω²E_h per
colour nevertheless satisfy every common-arrow adjacent-rank identity
against every U_l in all required degrees. Thus these original polarized
rank tests do not suffice for the prescribed diagram.

Evidence:
- [All distinguished-factor corrections to the free-coefficient family](notes/2026-09-09-135855-own-factor-period-corrections-are-excluded.md)
- [The tensor-probe theorem and exact polarized-target compatibility](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)

Dependencies: `boundedness-counterexample:96`, `boundedness-counterexample:97`,
`boundedness-counterexample:99` and `boundedness-counterexample:102`; Künneth and the source long exact sequences.

### 104. Exact common-quotient images and colourwise odd-middle bounds

Status: proved/agent

Statement: In claim 96's polarized setup over any field, m≥5, put
R=Y^⊗m, Q=R/(rad R)² and E'_h=ker(U_h→Q). These kernels are pairwise
nonisomorphic indecomposables of dimension (2m−3)2^(m−1)−m−1. Their
fibre product realizes the quotient configuration with residual Q.
Set r=m−1, D=2m−3, V_s=(1−z)^(-s), P_s=(1−z²)^(-s),
b_n=[z^n]V_r and p_n=[z^n]P_r. For W_i=B_i⊗Z_else,
Z=B/(x+y^(m−2)), Hom(Q,W_i) has dimension two and
dim Ext^n(Q,W_i)=m b_n−b_(n+1)>0 for n≥1. Moreover
Ext^n(E'_h,W_i)≅Ext^(n+1)(Q,W_i) for every h and n≥1.

For T_i=B_i⊗N_else, N=B/(x−y²), in all degrees n≥0,
g_n=dim Ext^n(Q,T_i)=m b_n−b_(n+1)+p_n+p_(n+1).
The generating series of ranks of the actual maps
Ext^n(Q,T_i)→Ext^n(U_h,T_i) are A_i=(2+r z)P_r and
A_h=(2+(r−1)z)P_(r−1) for h≠i. With a_h(n)=[z^n]A_h,
dim Ext^n(E'_h,T_i)=dim Ext^n(U_h,T_i)−a_h(n)+g_(n+1)−a_h(n+1),
where the U_h dimensions are D b_n for h=i and 6[z^n]V_(r−1) otherwise.

If maps B_i:M→L have omitted kernels C_i and cokernels E'_i, and M
is projective plus finitely many positive odd syzygies of E'_h, U_h and Q,
let r_j count only the displayed E'_j summands, with multiplicity.
Then (m+1)r_j≥(2m−3)2^(m−2)−2m for every j. All maps and degrees
are unrestricted; no total-cokernel or transgression hypothesis is needed.
At m=5 this requires at least eight E'_j summands of each colour.
In particular every middle built solely from positive odd Q and U_h
syzygies and projectives is excluded.

For any finite middle M, no such diagram can have even one induced
colour map f_i:M→E'_i factoring, modulo projectives, through add(Q).
This permits arbitrary finite multiplicities in that factorization.
No common-arrow realization is asserted.

Evidence:
- [Exact Ext dimensions and actual augmentation images](notes/2026-09-09-143742-exact-ext-images-for-the-radical-square-common-quotient.md)
- [Local parity and the colourwise arbitrary-map obstruction](notes/2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
- [Odd-Q stabilization and every map through add(Q)](notes/2026-09-09-144909-quotient-syzygies-and-maps-through-the-common-quotient.md)

Dependencies: `boundedness-counterexample:96`, `boundedness-counterexample:97`;
rank-one resolutions, tensor duality, restriction and coinduction.

### 105. Square-zero deformations classify quotient epimorphism kernels

Status: proved/agent

Statement: In claim 104's setup put J=ker(A→Q), I_i=ker(A→U_i),
u_s=x_s−y_s, v_s=x_s^(p−1)+y_s^p, p=m−2, and σ_i=x_i^p.
The U_i-module F_i=J/I_iJ fits 0→Q^(m−1)→F_i→E'_i→0 and has
dimension (2m−3)2^(m−1)+m²−m−2. Every map J→U_i lands in E'_i
and is canonical multiplication by a∈U_i plus a map into
W_i=ann_(U_i)(E'_i). The induced map J→E'_i is an epimorphism
exactly when a is a unit.

Set T=∏_(t≠i)y_t and H_i=span_k{σ_iT,v_iT,σ_iT/y_t:t≠i}⊂A.
The epimorphism kernels are precisely the ideals
K_i=(u_s−a_s:s≠i), with arbitrary a_s∈H_i. They are indecomposable,
have dimension (2m−3)^m−(2m−3)2^(m−1), and satisfy
Ext_A^n(A/K_i,C_h)=Ext_A^n(K_i,C_h)=0 for every h and n>0.
Some are not isomorphic to I_i as A-modules.

More generally, for arbitrary a_s∈(v_i)A, the tensor product of the
alternating complexes with coefficients u_s−a_s and
v_s+a_s(x_s^(p−2)−y_s^(p−1)) is a free resolution of
A/(u_s−a_s:s≠i); this quotient has dimension (2m−3)2^(m−1).
For any target C annihilated by every a_s, its Ext groups into C
agree in every degree with those of U_i into C.

Evidence:
- [The conormal module, full epimorphism classification and filtered resolution](notes/2026-09-09-144909-deformed-epimorphism-kernels-for-the-enlarged-quotient.md)

Dependencies: `boundedness-counterexample:96`, `boundedness-counterexample:104`;
Frobenius duality, square-zero filtrations and tensor resolutions.

### 106. Modular obstructions for equivariant self-orthogonality

Status: proved/agent; the multiplicative spectral sequence and support criterion have exact literature matches

Statement: Let a finite group G act on a finite-dimensional k-algebra A,
put B=A skew G, and let N be a finite left B-module with restriction
M to A. Eventual vanishing of Ext_B^i(N,N) implies that N restricted
to kG is projective. In characteristic p its dimension is consequently
divisible by the order of a Sylow p-subgroup.
Put R=End_A(M) with its conjugation G-action. The degree-one
restriction kernel is H^1(G,R). If R has a G-equivariant unital
k-algebra augmentation R->k, then Hom(G,k_add) injects into
Ext_B^1(N,N); in characteristic p rigidity forces p not to divide
|G_ab|. Retain this augmentation and suppose that for some d>=1 the
only nonzero positive self-Ext over A is Ext_A^d(M,M)=k with trivial
G-action. Then N is not self-orthogonal. If |G| is invertible in k,
Ext_B^d(N,N)=k. If char k=p divides |G|, a nonzero self-Ext occurs in
some degree

    1 <= i <= max(d+2, 2(p-1)|G|/p).

No self-injectivity assumption is needed for these assertions.

Evidence:
- [Scalar cocycles, single-degree obstruction, support restriction and exact A4 test](notes/2026-09-09-200507-modular-equivariant-obstructions-and-an-exact-a4-lift.md)

Dependencies: none in this catalog; exact primary source locators are
recorded in the evidence note.

### 107. Projective framing bounds lifts of finite-pd Hom-orthogonal modules

Status: proved/agent

Statement: Over any field k, let B=[[C,L],[0,H]] for finite-dimensional
algebras C,H and a finite C–H-bimodule L. Let
X_i=(V_i,M_i,f_i:V_i tensor_C L→M_i), 1≤i≤m, be right B-modules,
with V_i projective over C, nonzero M_i of finite pd over H, and
Hom_H(M_i,M_j)=0 for i≠j. If Ext_B^r(X_i,X_j)=0 for every i,j and
r>0, then m≤|C|+|H|. In particular, indecomposable X_i satisfy
Boundedness. If H additionally has finite global dimension, m≥2,
End_H(M_i)=k, and all [M_i] coincide in K_0(mod H), then m≤|C|.
No projective-dimension condition on L or X_i, and no cross-Hom
vanishing between the X_i, is assumed.

Evidence:
- [Projective-framing rank obstruction](notes/2026-09-13-142059-projective-framing-rank-obstruction.md)

Dependencies: none in this catalog.

### 108. Six maximal self-orthogonal bricks with no shifted-module partners

Status: proved/agent

Statement: Over any field k, let H have three arrows a_0,a_1,a_2:0→1,
three arrows b_0,b_1,b_2:1→2, and relations
a_0b_2−a_1b_0=a_0b_2−a_1b_2=a_0b_1−a_2b_0=a_0b_1−a_2b_1=0.
Its six indecomposable right modules M_i of dimension (1,1,1) are
self-orthogonal bricks. For an indecomposable module N and integer r,
M_i⊕N[r] is presilting exactly when r=0 and N≅M_i. Every self-orthogonal
module of dimension (t,t,t), t>0, with no endpoint-simple direct summand
is M_i^t for a unique i. Neither total one-sided orthogonal to M_i in
D^b(mod H) contains a nonzero pretilting object. Here pretilting means
vanishing of self-Hom in every nonzero degree; presilting only requires
vanishing in positive degrees. Neither orthogonal contains a nonzero
presilting object represented, up to shift, by a two-term projective
complex. No maximal-presilting assertion for arbitrary complex partners
is made.

Evidence:
- [Faithful middle evaluation, composition bound and Euler identity](notes/2026-09-13-144239-six-maximal-self-orthogonal-bricks.md)
- [Two-term exclusion with arbitrary projective multiplicities](notes/2026-09-13-151449-two-term-orthogonal-exclusion.md)

Dependencies: none in this catalog.

### 109. Graded ordering bounds all tensor powers and shifts of a negative-Euler pool

Status: proved/agent

Statement: Let E_i be a finite exceptional family over a split finite-global-
dimension algebra A, and let d(i,j) be the largest nonzero graded Hom
degree when total Hom is nonzero. If rational φ_i satisfy
d(i,j)>φ_j−φ_i for every such off-diagonal pair, every basic presilting
family of shifted length-t tensor words has at most |A|^t members.
The bound transfers to a presilting family F_i with End(F_i)=k over a
same-rank split algebra when its graded Hom support contains that of E_i.

In particular, over any field let A_r have arrows f:0→1, h:2→3,
g:0→3 and t_1,...,t_r:1→2, with f t_i=t_i h=0. For every r≥0 and
t≥1, shifted tensor words in the ten projective complexes specified in
the evidence note have presilting basic count at most 4^t. The pool's
complex P_1⊕P_3→P_0⊕P_2 with matrix [[f,0],[g,h]] is indecomposable
presilting with self-Hom k in degree zero, k^r in degree −1 and zero
elsewhere. Its Euler self-pairing is 1−r.

Evidence:
- [Graded ordering, specialization and all-power bound](notes/2026-09-13-151449-graded-tensor-word-ordering.md)
- [Exact GF(2) graded profile certificate](../../results/boundedness-counterexample/graded-square-zero-pool.md)

Dependencies: graded Künneth formula and the Euler pairing on perfect complexes.

### 110. Graded Euler ordering bounds tensor powers with middle-arrow differentials

Status: proved/agent

Statement: Let A be a nonnegatively graded finite-dimensional algebra
with A_0=k^n, and let X_i be bounded linear projective complexes that
are presilting after forgetting internal grading and have End_K(X_i)=k.
Let L_ij^p be the coefficient-degree-zero degree-p chain maps X_i→X_j.
If rational φ_i satisfy p>φ_j−φ_i whenever L_ij^p≠0 and
(i,j,p)≠(i,i,0), every basic presilting family of shifted length-t
tensor words in the X_i has at most n^t members, for every t≥1.
No finite-global-dimension or Koszul hypothesis on A is needed.

Over every field, the criterion applies to the ten complexes of claim
109 over A_2 enlarged by P_2^m→P_1^(m+1) and P_2^(m+1)→P_1^m
for every m≥1, with the two middle arrows on adjacent matrix diagonals.
This infinite source family therefore has bound 4^t in every tensor
power with arbitrary relative shifts.

Evidence:
- [Polynomial Euler pairing, constant-term order and all-field certificate](notes/2026-09-13-160834-graded-euler-ordering-with-middle-arrow-complexes.md)
- [Exact scalar-chain-map and full-Hom data](../../results/boundedness-counterexample/middle-arrow-tensor-pool.md)

Dependencies: `boundedness-counterexample:109` for the ten old source complexes;
graded Künneth and Euler characteristic of a bounded projective Hom complex.

### 111. Short tree-hereditary tensor powers satisfy the bound with arbitrary shifts

Status: proved/agent, with finite ingredients verified-computationally over GF(2)

Statement: For the thirty-module `d5` pool specified in the evidence,
over GF(2), every basic presilting family of shifted length-t external
tensor products has at most 6^t members for t=1,2,3. All integer shifts
are allowed.

Evidence:
- [Short tensor bounds and cyclic families](notes/2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
- [Presentations, exact finite scopes and certificate manifest](../../results/boundedness-counterexample/hereditary-hom-cycles.md)

Dependencies: graded Künneth and the Euler pairing on perfect complexes.

### 112. Cyclic self-orthogonal tensor families and independent classes

Status: proved/agent, with the general eight-cycle exclusion computer-assisted

Statement: Over any field, let H be the path algebra of 0→1→2→3
and 0→3. Let A,B,C,D,E,F be its thin modules with supported arrows
one and dimension vectors (0,1,0,0), (0,0,1,0), (1,0,0,1), (0,1,1,0),
(1,0,1,1), (1,1,0,1). The eight length-six words displayed in the
evidence give a self-orthogonal module T over H^⊗6 with eight brick
summands, pd T≤6, End(T) the radical-square-zero oriented eight-cycle,
and primitive independent summand classes. More generally, for every
t≥1, any eight distinct words in these six modules over H^⊗t whose
direct sum is self-orthogonal and whose nonzero Hom maps contain a
directed eight-cycle have linearly independent classes in K_0(H^⊗t)⊗Q.

Evidence:
- [Construction and all-length eight-cycle independence](notes/2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
- [Fixed-candidate and rank-cut certificate manifest](../../results/boundedness-counterexample/hereditary-hom-cycles.md)

Dependencies: graded Künneth and the hereditary Euler formula.

### 113. Internal Hom degree bounds tensor powers of graded finite-pd modules

Status: proved/agent

Statement: Let A be a finite-dimensional nonnegatively graded algebra
with A_0=k^n, and let M_i be graded modules with finite graded projective
resolutions, End_A(M_i)=k and Ext_A^{>0}(M_i,M_i)=0. For each i≠j
with nonzero Hom and zero positive Ext, let δ_ij be the least internal
degree of a nonzero Hom map. If rational φ_i satisfy δ_ij>φ_j−φ_i
for every such pair, any basic presilting family of shifted length-t
tensor words in the M_i has at most n^t members, for every t≥1.

Over every field this applies to the fourteen-module `a31` pool:
the projectives and injectives over H=k(0→1→2→3,0→3), together with
the six modules A,...,F of claim 112. Its bound is 4^t for every tensor
power and arbitrary relative shifts. The eight-cycle of claim 112
has graded Euler determinant 1−z^12 for the path-length grading.

Evidence:
- [Criterion, all-field proof and graded determinant](notes/2026-09-13-173256-internal-hom-degree-bounds-all-hereditary-tensor-powers.md)
- [Exact internal-degree certificate manifest](../../results/boundedness-counterexample/hereditary-hom-cycles.md)

Dependencies: `boundedness-counterexample:112` for the specified eight-cycle;
graded Künneth and the graded Euler pairing on perfect complexes.

### 114. Regular Kronecker framing preserves the finite-pd rank bound

Status: proved/agent

Statement: Over any field k, let C be the two-arrow Kronecker algebra,
H any finite-dimensional k-algebra, L any finite C–H-bimodule, and
Γ=[[C,L],[0,H]]. Let U_i=(V_i,M_i,f_i) be finite-pd right Γ-modules
whose direct sum is self-orthogonal, with nonzero M_i satisfying
Hom_H(M_i,M_j)=0 for i≠j. If every V_i is an indecomposable split
regular module R_(λ_i,l_i), with λ_i∈P¹(k) and l_i≥1, then
m≤n(Γ). No projectivity of V_i or L is assumed, and the regular
lengths are unrestricted.

Evidence:
- [Hom kernels and positive minimum-matrix determinant](notes/2026-09-13-180530-regular-kronecker-framing-cannot-exceed-rank.md)

Dependencies: finite-pd Euler pairing and Kronecker Jordan-block Hom equations.

### 115. Natural first-Ext gates and low-rank hereditary framing exclusion

Status: proved/agent

Statement: For arbitrary finite-dimensional C,H, a finite C–H-bimodule L
and right modules U_i=(V_i,M_i,f_i) over Γ=[[C,L],[0,H]], let Q_j
be the image of the adjoint V_j→Hom_H(L,M_j). Then
dim Ext¹_Γ(U_i,U_j)≥dim Ext¹_C(V_i,V_j)−dim Ext¹_C(V_i,Q_j).
In particular, mutual Ext¹-vanishing requires injectivity of the
quotient-induced maps Ext¹_C(V_i,V_j)→Ext¹_C(V_i,Q_j).

If C is hereditary, gldim H≤2, the M_i are individually self-orthogonal
and the U_i are mutually self-orthogonal, equality of all [V_i] in
K_0(C) implies dim Ext²_H(M_i,M_j)≤dim Ext¹_H(M_i,M_j).
Under the same heredity, global-dimension and self-orthogonality hypotheses,
if the M_i are nonzero, pairwise Hom-orthogonal and have equal classes,
then m≤n(C) whenever n(C)≤2, with no equal-class assumption
on V_i; equal classes of the V_i force m≤1 for any n(C).

Evidence:
- [Extension lifting, naturality and the exposed-vertex argument](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)

Dependencies: extension pushout, hereditary cohomology decomposition,
the triangular induction triangle and the Euler pairing.

### 116. Six exceptional modules and matching hereditary Hom/Ext dimensions

Status: verified-computationally over GF(7)

Statement: The explicitly presented 14-dimensional three-simple algebra
H' in the evidence has global dimension two and six thin modules M_i
with Hom matrix I, Ext¹ matrix zero and Ext² matrix J−I. For the six
explicit framing modules V_i in the evidence with λ_i=0,...,5,
the displayed C-modules Z_j of
dimension (9,2) satisfy Homdim(V_i,Z_j)=31−δ_ij and
Ext¹dim(V_i,Z_j)=1−δ_ij. Their targets R_j satisfy
Homdim(V_i,R_j)=δ_ij and Ext¹dim(V_i,R_j)=6+δ_ij.
The R_j simultaneously occur as Hom_H'(L_head,M_j) for an explicit
C–H' bimodule with H'-components P_0 and P_2 and no positive H'-Ext.
No common bimodule realizing the R_j and Z_j together is asserted.

Evidence:
- [Exact presentations and projective head maps](notes/2026-09-13-180530-wild-framing-top-ext-obstruction-and-matched-data.md)
- [Fixed-candidate verifier and output manifest](../../results/boundedness-counterexample/wild-framing.md)
- [Exclusion of the proposed self-orthogonal realization](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)

Dependencies: none in this catalog.
````

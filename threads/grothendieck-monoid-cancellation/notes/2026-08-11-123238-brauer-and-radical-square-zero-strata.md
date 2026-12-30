# Brauer-tree and radical-square-zero cancellation strata

Date: 2026-08-11T12:32:38+09:00
Agent: codex
Type: certified computation
Campaign: grothendieck-monoid-cancellation

## Result

The exact Markov-fiber criterion was applied over `GF(2)` to two classified
representation-finite families beyond the first named-algebra battery.

- Every planar marked Brauer tree algebra with four or five edges and
  exceptional multiplicity at most two is positive.  The exact enumeration has
  13 four-edge and 32 five-edge presentations.  It includes every mirror cyclic
  order, so torsion and torsion-free classes are both covered by duality.
- Every connected basic radical-square-zero algebra with exactly three vertices
  and Dynkin separated quiver is positive.  There are 30 representatives up to
  isomorphism and opposite; both sides were computed.
- Among four-vertex connected basic radical-square-zero algebras, every case
  whose separated Dynkin components have at most 20 positive roots in total is
  positive.  There are 68 representatives up to isomorphism and opposite; both
  sides were computed.

The combined certificate has 241 algebra sides, 15,680
torsion-free-class/side pairs, and 3,996 Markov moves.  The independent verifier
checked 6,366 exact-path steps and reported

```text
{'certificate_verified': True, 'side_count': 241,
 'markov_relations': 3996, 'exact_path_steps': 6366}
```

Thus the Grothendieck monoid of every torsion class and torsion-free class in
the stated strata is cancellative and isomorphic to its dimension-vector
monoid.

Status: `verified-computationally` over exactly the recorded `GF(2)` strata.

## Structural observations

For a fixed five-edge planar Brauer tree, the torsion-free-class count and
Markov-relation count are independent of exceptional multiplicity and marked
vertex throughout the census.  All have 252 torsion-free classes, agreeing with
the known formula `binomial(2e,e)` for support tau-tilting modules of an
`e`-edge Brauer tree algebra.  Asashiba--Mizuno--Nakashima prove the latter count
for arbitrary tree shape and multiplicity, but that counting theorem alone does
not imply cancellation.

The two-sided radical-square-zero computation is not redundant.  Some opposite
pairs have different Markov-relation counts (for example 22 versus 33), yet all
relations on both sides are connected.

The attempted four-vertex `E_8`-separated pilot was stopped after the cost was
localized to general QPA indecomposable enumeration.  It produced no negative
evidence and is not part of the certified scope.  A separated-quiver-specific
module importer would be needed before the `E_7`/`E_8` boundary is an efficient
closed stratum.

## Evidence

- `results/grothendieck-monoid-cancellation/family_strata_markov_f2.md`
- `data/grothendieck-monoid-cancellation/family_strata_markov_f2.json`
- `experiments/grothendieck-monoid-cancellation/markov_fiber_census.py`
- `lib/python/subcat/finite_family_generators.py`
- Asashiba--Mizuno--Nakashima, *Simplicial complexes and tilting theory for
  Brauer tree algebras*, arXiv:1902.08774v2; local TeX
  `references/items/arxiv/1902.08774/source/arxiv-source.tex`, lines 537--549
  and 2933--2959.

## Limit of the result

This is not a universal proof.  It closes two substantial finite family
strata, while the general representation-finite bound-algebra question remains
open.  The Brauer count pattern suggests an all-size family theorem, but neither
the derived-invariance argument nor the support-tau-tilting enumeration in the
literature presently supplies the required exact-sequence connectivity.

## Canonical implications

1. Add the closed family census as a durable computational claim.
2. Replace the 36-algebra battery as the sole computational boundary by the
   combined named battery and classified-family strata.
3. Record all-size Brauer cancellation and high-root radical-square-zero cases
   as active structural frontiers, not established results.

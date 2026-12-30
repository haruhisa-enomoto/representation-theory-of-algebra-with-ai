# Gorsky--Williams deformation/HN separation and summand/HN boundary

Date: 2026-08-12T13:14:36+09:00
Agent: GPT-5.6 Sol

## Status

- Deformation versus Harder--Narasimhan: verified-computationally over `Q`
  and over `GF(q)` for
  `q in {2,3,4,5,7,8,9,11,101,1009}`, using the previously certified complete
  finite census and the exact theorem of Gorsky--Williams on the HN maximum
  for an acyclic quiver.
- Summand versus Harder--Narasimhan: open.  Complete finite tests and bounded
  representation-infinite tests found equality, but no general proof has been
  established.

## Deformation and HN differ

Let

```text
A = KQ/(ad),
a:0->1, b:0->2, c:0->3, d:1->2.
```

The complete computation already recorded in claim 6 has 70
square-equivalence classes of maximal green sequences and 112 directed
elementary-deformation edges.  There is one square-equivalence class of
maximal green sequences of length four.  Call it `[G_max]`.  Exactly 69 of
the 70 classes reach `[G_max]` in the reflexive-transitive closure of the
directed elementary-deformation graph.  Thus there is a class `[H]` with

```text
[H] not <=_pentagon [G_max].
```

The quiver of `A` is acyclic.  Gorsky--Williams, arXiv:2301.08681v3,
source lines 1502--1513, prove that the canonical length-four source-mutation
sequence is the unique maximum for the HN and summand orders.  Consequently,

```text
[H] <=_HN [G_max].
```

This separates the deformation and HN orders on the same algebra that
separates the deformation and summand orders.  The argument uses no new HN
enumeration: the HN comparison is the cited general theorem, while the
noncomparison in the deformation order is the complete finite reachability
calculation.

## Exact HN calculation on the finite example

As a separate check over `GF(2)`, the stable-factor multisets were computed
for all 19 indecomposable modules and all 70 square-equivalence classes.
For a torsion state `T`, the torsion radical of an indecomposable module was
obtained by enumerating its submodules and selecting the maximal submodule in
`T`.  Successive differences along a maximal chain give the stable brick
factors.  Square-equivalent chains gave identical signatures.

The three relation counts, including reflexive pairs, are

```text
deformation = 675
summand     = 679
HN          = 679
```

The summand and HN relations agree on all 70 classes.  Four ordered pairs are
in both global orders but not in the deformation order.

## Search boundary for summand versus HN

No separation between the summand and HN orders was found in the following
completed exact finite calculations over `GF(2)`:

- the 19-indecomposable counterexample algebra above;
- hereditary `D4`;
- the cluster-tilted algebras of types `A4` and `D4` used in the screens;
- both nontrivial bound `D4` tree quotients with one or two length-two zero
  relations;
- all seven connected non-Nakayama representation-finite three-vertex
  radical-square-zero presentation classes;
- all completed representation-finite four-vertex radical-square-zero
  presentation classes in the recorded screen; and
- all completed representation-finite string cases in the dimension-seven
  three-simple monomial inventory.

The following representation-infinite checks are bounded evidence only:

- for the affine acyclic `K_{2,2}` quiver, all 100 maximal green sequences
  found by the complete depth-10 mutation enumeration, all 1,876 summand-order
  pairs, and all 25 indecomposables of composition length at most six;
- for the acyclic triangle-with-tail quiver with arrows
  `0->3, 1->2, 1->3, 2->3`, 42 bounded maximal green sequences, 376 strict
  summand pairs, and all 45 indecomposables over `GF(2)` of length at most six;
  and
- for the acyclic complete quiver on four linearly ordered vertices, 13
  bounded maximal green sequences, 28 strict summand pairs, and all 900
  indecomposables over `GF(2)` of length at most six.

An independent cluster calculation also found no easier obstruction of the
form `summ(source) superset summ(target)` but
`bricks(source) not superset bricks(target)` among all connected acyclic
rank-three quivers with arrow multiplicities at most four, or among the
completed simple acyclic rank-four screens through mutation depth 14.  Such
an obstruction would refute HN refinement immediately by
Gorsky--Williams Lemma 4.9.

These searches do not prove equality.  The remaining exact target is either
to construct a summand/HN separation or to prove that the two global orders
coincide.  The most concrete proof route is to characterize refinement of
the HN brick-chain filtrations of two complete torsion chains in terms of the
Ext-projective summands of their functorially finite torsion classes.

## Canonical implications

- Claim 6 strengthens from a deformation/summand separation to separations
  of deformation from each of the two global orders.
- The owner-directed all-pairs follow-up is reduced to the summand/HN pair.
  A proof that these two orders always coincide is an accepted full
  resolution of that remaining pair.

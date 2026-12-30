Date: 2026-08-25T06:45:59+09:00
Agent: codex
Type: theory correction

# Face-complete circuits are settled; a trivalent Fox theta is not

## The reduced incidence graph

Fix one positive grade excess in the stabilized integral Fox gate.  Contract
unit rows, circuit-definition rows, proper factorization comparisons, and
stable-only boundaries, while retaining the core critical-wall rows.  For a
finite support, form the bipartite incidence graph `G` on the remaining rows
and correction columns.

A dual obstruction is a vector on the row generators whose signed sum at
each correction column is zero.  A selected row brings *all* of its Fox faces
with it.  This last point is load-bearing: a graph cycle which uses two edges
of a three-face row and ignores its third edge is not by itself a dual chain.

The actual base-form class has normalized coefficient one on the core wall
rows and zero on stable rows before centering.  The campaign needs to control
its pairing, not the relative cokernel for arbitrary wall right-hand sides.

## What the single-circuit argument proves

Call a simple incidence circuit **face-complete** if, after unit contractions,
every row on it has exactly the faces used by the circuit.  Equivalently, its
sheet neighborhood is unbranched and is an actual cyclic correction
subcomplex.

### Lemma

Every face-complete simple circuit which meets a core wall is harmless for
the normalized wall class or is a genuine order-two fold.

### Proof

If the occurrence map has no repeated marked track, this is the simple
unfolded port cycle already reduced to a proper comparison, a
closed-chain/affine source, or a fully ported stable contour.  The first is a
unit contraction; the second is representation-infinite; and the third is
excluded by the distinct-wall switch lemma.  A stable-only circuit has zero
wall pairing.

Otherwise choose the first repeated marked track.  If an arc between
successive occurrences crosses a different critical wall, cutting at the
first wall gives an unfolded simple mixed port circuit, already excluded.
The intervening routes are therefore stable.  Their return rays lie in one
Hom flag; a strict comparison is a contracted chord, so they agree and the
circuit is a genuine order-`q` power fold.  The fixed higher-bicycle residue
excludes `q>=3`.  Here the composite-return cleaving condition is satisfied
because the routes have just been made stable and comparison-saturated.
Thus `q=2`.

Evidence status: **proved/agent** for face-complete circuits.

## Why the cactus shortcut fails

It is tempting to use the graph fact that a non-cactus 2-connected graph
contains a theta subdivision.  If a theta has routes `P_1,P_2,P_3`, its three
pairwise unions are graph cycles.  But at either branch vertex one of two
things can happen.

1. The branch vertex is a three-face stable row.  Each pairwise graph cycle
   omits the third Fox face of that same row.
2. The branch vertex is a correction column with three same-oriented sheet
   germs.  Pairing two germs does not remove the remaining incidence required
   by the column balance.

In either case the pairwise graph cycle is not a face-complete chain.  It
cannot be fed into the lemma above.  In particular, one may not declare the
three theta routes to be three order-two folds, nor may one identify three
parallel routes with a cubic power.

Both recorded determinant-three fixtures have precisely this theta support.
The five-column seed is excluded because its trivalent row is directly the
forbidden distinct-wall switch.  A larger theta can move the trivalent face
through deterministic stable transport before it reaches any wall, and that
is the remaining assembly issue.

## Exact remaining lemma

The graph language nevertheless localizes the gap:

> **Face-complete development lemma.**  Let a support-minimal dual Fox chain
> have a trivalent incidence core.  After splitting actual row occurrences,
> saturating comparison gates, and cutting at every forced critical wall,
> either it contains a face-complete mixed port circuit, its occurrence source
> is cleaving and representation-infinite, or all three germs are successive
> occurrences of one stable return track.

The last alternative, and only that alternative, is covered by the terminal
power lemma.  The local three-proper-branch and distinct-wall-switch lemmas
settle the two smallest branch vertices.  What is still missing is their
propagation through an arbitrary chain of three-face rows without inserting
an artificial sector at a `p`-pronged sheet node.

Evidence status: **open** for the face-complete development lemma and hence
for the odd-primary assembly theorem.

## Canonical implications

- Retain the complete analysis of face-complete/unbranched port circuits.
- Do not classify pairwise cycles of a theta unless every row on that cycle
  is face-complete.
- The remaining obstruction is a genuinely trivalent Fox chain, not yet a
  pair of overlapping pennies and not yet a higher power.
- A successful proof must either develop the third face into the same circuit
  or use all three faces to build a uniform cleaving source.

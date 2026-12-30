# One free map on a finite category of bricks

Date: 2026-12-22T20:58:43+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let k be algebraically closed in arbitrary characteristic.
Let C be an additive Hom-finite Krull–Schmidt k-category. Let
U,V:C→vect_k be additive k-linear functors with finite-dimensional
values. Form the category of all pairs

    (X, f:U(X)→V(X))

with arbitrary linear f and morphisms h in C satisfying
V(h)f=f′U(h). Use a fixed finite list of indecomposables of C
with endomorphism ring k, and allow arbitrary sums X of the
listed objects.

**Theorem.** Either there are only finitely many bricks among
these pairs, or there are infinitely many pairwise Hom-orthogonal
bricks with bounded multiplicities. In the latter case one can
take each multiplicity at most six. There is a finite criterion
using the two functors on the list and the five critical posets.

A special case takes a constant source space of variable dimension
and an additive functor of an independent target. Compare the
[loopless deletion argument](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#the-poset-of-summands-and-the-kronecker-family).
Here the same object supports both functors and we will use
both sets of matrix operations.

## Tests and proof

Discard repetitions of isomorphic objects on the list. If
U(C_i),V(C_i) are both nonzero at a listed object C_i, use
distinct f there. All are bricks, with zero Hom in both directions
between distinct choices because End(C_i)=k.

Henceforth suppose the two nonzero supports are disjoint. When
f=0 only an individual listed object gives a brick. For a brick
with f≠0 the action of End(X) on U(X)⊕V(X) is faithful: a map
acting by zero preserves f and is therefore scalar, hence zero.
This gives the following restrictions on the occupied labels:

1. Each contributes on exactly one side. Call the two lists I,J,
   contributing to U and V respectively. Both are nonempty.
2. All maps between the two lists vanish in both directions.
3. On either list the corresponding functor acts injectively on
   every Hom space.

Test every choice of lists satisfying 1–3. A value of dimension
≥2 on either list gives an infinite semibrick. Indeed take just
that label and an opposite label, once each. Choose nonzero f
up to scaling. The two independent scalars force the assertion.

Otherwise each value has dimension one. Choose bases. On each
side there is a poset with i′≤i if Hom(C_i,C_i′)≠0. The
composition of two such maps is detected on lines, and maps
in both directions force isomorphism. Matrices of morphisms
on the two sums are exactly the poset triangular matrices.
Incomparable pairs on both sides give the four-entry family
with entries 1 except for a variable nonzero lower right
entry. Diagonal row and column operations give the same
semibrick conclusion.

Thus, up to transposition, J is a chain. The V sum has its
flag of partial sums. The blocks of f are arbitrary columns
into the whole sum, indexed by I. Use the
[critical poset calculation](2026-12-22-200919-critical-subspace-systems-with-a-common-flag-and-opposite-matrices.md)
with all lower bounds zero and all upper bounds the entire
space, with no rows. Its poset is the disjoint union of I and
a chain of length |J|−1. All such matrix problems lift back,
since flags split, the two sides have zero cross Hom and the
maps are detected faithfully. The critical family has ambient
dimension at most six, and the individual column sizes are
bounded by that dimension by the column test. Zero labels and
equalities of flag steps are allowed when lifting the family.
Otherwise the list contributes only finitely many bricks.
These tests are exhaustive, proving the theorem.

In particular a category C with finitely many indecomposable
objects, all bricks, satisfies the dichotomy on *all* pairs.
For C merely brick-finite it applies to all pairs with X a
direct sum of bricks.

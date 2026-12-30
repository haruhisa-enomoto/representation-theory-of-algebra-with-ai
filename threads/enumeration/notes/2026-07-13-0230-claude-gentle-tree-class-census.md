Date: 2026-07-13 02:30 JST
Agent: claude
Type: computation

# Complete gentle-tree class census (≤ 5 vertices): R_Q is placement-blind, L_I is not; the crossing is the unique non-palindromic profile

Recorded run: `gentle_trees_census_v1` (paired). CLASS: every gentle
tree algebra on ≤ 5 vertices — all trees (path3/4/5, star3/4,
spider(2,1,1)), all orientations with string-compatible degrees, all
gentle relation sets: 138 algebras, 38 invariant profiles. Engine:
`thinreps.tree_string_algebra` (tree strings are thin). |L_Q| = |L_S|
asserted in every case (OP count identity across the class).

## Finding 1: the crossing is the UNIQUE non-palindromic R_Q profile

Of 38 profiles (138 algebras), exactly ONE has non-palindromic R_Q:
the star4 2-in-2-out gentle crossing (all 12 incarnations) — the
bh-campaign row 28 crossing algebra. Every other gentle tree algebra
on ≤ 5 vertices has palindromic R_Q. This is class-level evidence for
the crossed-double-flows palindromy trigger (bh row 28): within gentle
trees of this size, crossing is not just sufficient to break palindromy
— nothing else breaks it.

## Finding 2: R_Q is blind to relation placement; L_I is not

Verified across the census: (tree shape, #ind) DETERMINES (|L_Q|, R_Q)
— e.g. every 1-relation gentle path5 has |L_Q| = 360 with one common
R_Q, regardless of where the relation sits — while |L_I| takes
multiple values within 10 of the 15 (shape, #ind) classes (e.g. the
four 1-relation gentle path5 placements give |L_I| = 1936, 2464, 2480,
2768). CONSEQUENCE for the program: on gentle trees the L_Q rank
polynomial is a degenerate invariant — consistent with, and refining,
the OP-invariance phenomenon (R_Q forgets exactly the kind of local
data that op-duality moves around) — and R_I is a strictly finer
isomorphism invariant. Conjecture (data-level): for gentle TREE
algebras, R_Q depends only on the underlying tree and the number of
relations. Proof route: a deletion/transfer argument showing each
gentle relation contributes a fixed R_Q-factor correction independent
of position; the hereditary anchor is ORT.

## Sanity anchors inside the census

Hereditary path5 profiles reproduce the round-1 orientation spectrum
exactly (|L_I| = 9440 … 18752 with the right multiplicities); linear
Nakayama values (18/24/54/72/162/216/…) match round-1 grids; star3
gentle = the 0150 note's case.

## Proposed ledger changes

1. New row: gentle-tree class census — the two findings above,
   verified-computationally (exact scope: all 138 algebras, ≤ 5
   vertices); placement-blindness conjecture opened; cross-thread feed
   to bh row 28 (unique-crossing) and op-invariance (count identity on
   a new class).
2. Frontier: prove placement-blindness of R_Q on gentle trees; extend
   the census to 6-vertex trees (adds caterpillars/E6-shape
   systematically); band-free string algebras on trees with longer
   monomial relations (same engine, relations argument already
   supports arbitrary monomial sets via walk filtering).

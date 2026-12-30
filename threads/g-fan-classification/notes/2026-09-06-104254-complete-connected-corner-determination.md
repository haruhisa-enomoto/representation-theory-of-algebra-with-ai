# Complete connected corner determination in rank four

Date: 2026-09-06T10:42:54.716033+09:00
Agent: Codex
Status: proved/agent, using the specified verified finite enumeration

Every connected convex rank-four g-fan over an arbitrary field belongs,
up to coordinate permutation and simultaneous sign reversal, to the 307
fans in `data/g-fan-classification/rank-four-frontier.json`. Each of their
corner collections admits exactly one fan passing the necessary conditions.
Consequently the four labelled rank-three corner fans determine a convex
rank-four g-fan whenever one exists. This does not assert existence for
every one of the 307 candidates.

## Exhaustiveness argument

The corner and global-arrow arguments reduce every connected target fan to
one of 1,169 collections. The finite ray bound and completion theorem then
include every possible target fan in that collection's geometric search.
Every collection has now been exhausted. The last stratum, consisting of
all 43 collections with 101–150 necessary full-support rays, has no
geometric completion. Its geometry and reduction records are verified.
The [preceding checkpoint](2026-09-06-102645-connected-corner-frontier-with-forty-three-uncompleted.md)
closed the complementary 1,126 collections.

After the rank-three reduction and sign-coherent wall tests, precisely
307 collections have one surviving fan and 862 have none. Eight collections
initially have multiple geometric completions; 26 alternatives fail the
rank-three reduction condition. All 307 survivors are pairwise inequivalent
under `S₄ × {±1}`, and all 103,688 inverse-cone rows pass the wall-sign
condition. There are no uncompleted collections in the necessary universe.
The computation's exact commands, files, and software are in the
[completion manifest](../../../results/g-fan-classification/rank-four-completion-frontier.md).

For determination in fixed coordinates, take two target fans with the same
labelled corners and apply the same group element carrying that corner
collection to its stored representative. The enumeration at that labelled
representative has at most one surviving completion, so the transported
fans, and hence the original fans, coincide. For decomposable fans the
coordinate support blocks and their fans are recovered from the corners;
the product result supplies determination there as well.

The 88 decomposable classes are already realized over every field. Thus
there are at most 395 classes in the full campaign scope. Realizing or
excluding the remaining connected candidates is the exact unresolved step;
the number 395 is currently an upper bound.

## Canonical implications

The geometric enumeration is complete. General rank-four corner
determination is established with computational evidence; full algebraic
classification remains open. The campaign now focuses on realization and
further algebraic exclusions among the 307 connected candidates.

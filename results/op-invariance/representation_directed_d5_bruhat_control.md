# D5 Bruhat-subword model for the binomial representation-directed control

Date: `2026-07-17`

Scope: exact Weyl-group, reduced-word, symbolic-Hom, and all-subset calculation on the fixed nonhereditary binomial five-simple fifteen-module control; mechanism discriminator, not census.

Conventions: profiles use kept-set cardinality while Bruhat length uses deleted-set cardinality; leftmost/rightmost means the lexicographically first/last position tuple among reduced subwords for the same Weyl element; module indices use lexicographic order of the stored binary dimension vectors.

Script: `experiments/op-invariance/representation_directed_d5_bruhat_control.py`

Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/representation_directed_d5_bruhat_control.py`.

For the unique five-simple, fifteen-indecomposable binomial control, the fifteen nonnegative Tits roots form the inversion set of a length-15 element of `W(D5)` after an explicit integral root-basis change.

There are `492` adapted reduced expressions. Their root orders are exactly the `492` linear extensions of the nonzero-Hom order.

For every adapted expression, complements of leftmost reduced subwords are exactly all `840` quotient-closed subsets, and complements of rightmost reduced subwords are exactly all `840` submodule-closed subsets. Sliding an element from its leftmost to rightmost embedding is therefore an explicit cardinality-preserving bijection on this genuinely nonhereditary control.

A canonical working word is `[3, 2, 4, 3, 2, 1, 4, 5, 3, 2, 1, 4, 3, 2, 4]`, with module-root order `[4, 5, 12, 13, 6, 7, 2, 14, 10, 11, 3, 8, 9, 1, 0]`. The deleted-set Bruhat profile is `[1, 5, 14, 30, 53, 80, 105, 121, 123, 110, 86, 58, 33, 15, 5, 1]`, the reverse of the kept-set profile as required by the ORT grading convention.

In this order the actual inverse Hom matrix is exactly the standard Coxeter-word mesh: each column is its current position plus the previous occurrence of the same letter, minus the last intervening occurrence of every adjacent letter.

This is an exact finite mechanism certificate, not a proof for arbitrary representation-directed algebras.

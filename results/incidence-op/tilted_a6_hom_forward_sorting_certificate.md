# Tilted-A6 Hom-forward sorting certificate

Date: 2026-07-12

Command:

```text
bash tools/uv-run python experiments/incidence-op/tilted_a6_hom_forward_sorting_certificate.py
```

Conventions: right modules over `GF(2)`; FAC uses complete traces from
arbitrary direct sums; sorting means lexicographically first reduced supports.

Fresh QPA gives 18 indecomposables, 73 nonzero Hom pairs,
and exactly 7,980 Hom-forward linear extensions. The FAC system
has 50 minimal rules and 3,120 deletion masks.

Of the eight stored A6 inversion-set embeddings, exactly indices `2` and `5`
satisfy both Papi conditions by Hom reachability, and both are
projective-adapted. In each, every Hom-forward order recovers a
reduced expression, and every adjacent swap of linear extensions is a Coxeter
commutation. Thus all 7,980 orders are connected by commutations and lie
in one commutation class.

Canonical words are:

```text
243214563452345232
534563214325432545
```

For each word, all 3,120 transported Armstrong supports equal all 3,120
Q-deletion masks statewise. The six failed embeddings retain their explicit
outside-inversion-set Papi witnesses in the paired JSON.

This is a fixed-case certificate, not a class theorem.

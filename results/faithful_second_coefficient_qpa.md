# Faithful Second-Coefficient QPA Check

Conventions: right modules over `GF(2)`.  QPA enumerates/certifies modules,
injectives, projectives, Hom images, AR arrows, and Ext dimensions.  Python
computes `K_Q = ind Fac(injectives)` and the relative singleton closures above
that core.  The opposite-algebra run is the submodule-side comparison.

The tested statement is

```text
[q^(m+1)] F_Q(A;q) = [q^(m+1)] F_Q(A^op;q),
m = |ind Fac(injectives)|.
```

| case | indecomposables | core sizes A/op | next coefficients A/op | match |
|---|---:|---:|---:|---|
| A3 zigzag | 6 | 3 / 3 | 3 / 3 | yes |
| D4 hereditary | 12 | 4 / 4 | 7 / 7 | yes |
| commutative square | 11 | 5 / 5 | 3 / 3 | yes |
| lollipop r=3 | 7 | 4 / 4 | 2 / 2 | yes |
| loop with two exits | 11 | 4 / 4 | 6 / 6 | yes |
| star-tail quotient | 14 | 6 / 6 | 7 / 7 | yes |
| bowtie | 11 | 7 / 7 | 1 / 1 | yes |
| cyclic string beta-delta | 11 | 4 / 4 | 3 / 3 | yes |
| Auslander algebra of k[x]/(x^3) | 21 | 7 / 7 | 2 / 2 | yes |

All nine Ringel core-size controls and all nine next-coefficient comparisons
pass.

The finer relative singleton-closure signatures need not match.  For D4 they
are `{1:7, 5:1}` and `{1:7, 4:1}`.  In the lollipop, cone-boundary candidates
number `3` versus `2`, but mixed trace completion removes one candidate on the
first side, leaving the matching outer-fringe counts `2=2`.  Raw Ext
dimensions and sinks of the induced complement AR quiver also fail as general
pointwise tests.

Artifacts:

```text
scripts/python/faithful_second_coefficient_qpa.py
data/faithful_second_coefficient_qpa.json
agents/codex/2026-07-10-2119-faithful-first-layer.md
```

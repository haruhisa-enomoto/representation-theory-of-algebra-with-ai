# Conditional leaf-boundary rotation probe

Date: `2026-07-11T19:39:11+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/leaf_boundary_rotation_probe.py`

Conventions: right modules.  The input Horn rules are the exact minimal rules
for the displayed split modules and use generation by direct sums on the Fac
side and joint kernels on the Sub side.

For the lollipop `1-a->2`, `x:2->2`, `ax=x^3=0` and `I=k*x^2`, number the
modules as in the JSON.  The cycle

`p=(P1 I2 P2 I1)=(0 3 1 2)`

fixes modules `4,5,6`.  On an `I`-boundary Q-class `C`, set

`mu(C)=C` if `I2` is absent, and `mu(C)=p(C)` if `I2` is present.

This is a cardinality-preserving bijection to the Sub boundary.  Its inverse
is the identity when `P1` is absent and `p^-1` when `P1` is present.  It
preserves both minimal-ideal hit events (`x^2` and `a`), including their
intersection.  The forward map preserves inclusion, but its inverse does not;
thus the nonisomorphic boundary posets are related by a bijective monotone
map, not a poset isomorphism.  The common polynomial is

`q^3[2]_q[4]_q`.

| boundary poset | minima | strict comparable pairs | covers |
|---|---:|---:|---:|
| lollipop Q | 2 | 19 | 9 |
| lollipop S | 1 | 22 | 10 |
| outward A3 Q | 1 | 42 | 20 |
| outward A3 S | 2 | 36 | 18 |
| outward D4 arm Q | 1 | 3339 | 440 |
| outward D4 arm S | 4 | 2916 | 408 |

Thus even the smallest leaf boundaries require a state-dependent migration;
they are not related by an inclusion-poset or closure-system isomorphism.

The D4 overlap gate is sharper.  A monotone Q-to-S bijection is impossible
because it would inject 3,339 strict source comparisons into only 2,916 target
comparisons.  A monotone S-to-Q bijection is also impossible: the certified
rank-five witness `[0, 1, 2, 3, 10]` has no same-rank Q target whose lower
and upper comparability counts dominate it rank by rank.  Thus the three
overlapping D4 arm leaves cannot support a monotone rotation braid of the
lollipop kind.

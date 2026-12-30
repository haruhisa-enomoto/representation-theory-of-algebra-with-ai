# Full equal-hull quotient audit for long pivots

Date: 2026-07-15T10:51:58+09:00

Command:

```bash
uv run python experiments/op-invariance/long_pivot_full_hull_quotient_audit.py
```

Conventions: finite-dimensional right modules over `GF(2)` in QPA
oracle order. Full hull classes are formed at fixed coordinate rank
from the exact stored pair `(Fac(I_R),Sub(P_R))`. Only the three
previously certified long-pivot controls are analyzed.

| case | states | full hull classes | nontrivial classes | plateau-connected | quotient comps | aligned | fwd complete (relevant) | rev complete (relevant) | confluent / co-confluent | representative-dependent classes |
|---|---:|---:|---:|---|---:|---|---|---|---|---:|
| asymmetric_nakayama | 11 | 11 | 0 | True | 7 | True | True | True | True / True | 0 |
| commutative_diamond | 70 | 70 | 0 | True | 25 | True | True | True | True / True | 0 |
| targeted_lollipop | 16 | 14 | 2 | True | 6 | True | True | True | True / True | 2 |

Nakayama and diamond have only singleton full hull classes, so
their quotient conditions are exactly their state-level conditions.
The lollipop has precisely two nontrivial full hull classes,
`{49,97}` and `{51,99}`. Both are connected by the certified
plateau pivots `97->49` and `99->51`.

Strict edges are not representative-independent on the lollipop.
The first class is entered at representative `97` by `112->97`
and exited at representative `49` by `49->81`; the second is
entered at `99` and exited at `51`. Thus no representative of
either class carries both the strict entrance and strict exit.
Changing representatives along the plateau is essential to both
forward and reverse completeness. After full-hull contraction,
all three one-object quotients are boundary-aligned, forward and
reverse complete on boundary-relevant components, and locally
confluent in both directions.

The lollipop block edges do not change its two relay classes or
the quotient components. The block-augmented quotient also passes
the same completeness and (co)confluence conditions.

## Source integrity

Input: `data/op-invariance/long_approximation_pivot_audit.json`

SHA-256: `38f883d16c3a578d3259d951514512a678dddb3db2ea93ae2d65e80fac55ffd0`

# Stored synthetic translation-quiver minus-one probe

Date: 2026-07-15

Command:

```bash
uv run python experiments/op-invariance/translation_quiver_minus_one_probe.py
```

Conventions: coefficient lists are in ascending powers of `q`; every
difference is `LP(q)-LP_rev(q)`.  This script reads the committed ladder
profiles and does not reimplement the translation-quiver recursion.

## Result

All 122 stored asymmetric synthetic pairs satisfy
`LP(-1)=LP_rev(-1)`.  Equivalently, every nonzero difference is divisible
by `1+q`; the exact divisibility-order distribution is
`{1: 2, 2: 4, 3: 22, 4: 25, 5: 27, 6: 14, 7: 13, 8: 12, 9: 3}`.

The seed-101 all-visible-axiom example at mismatch index 10 has

```text
LP(q)-LP_rev(q) = -q(1+q)^5.
```

The connected BDBC middle-only witness has

```text
LP(q)-LP_rev(q) = q^4(1+q)^6(q^2+q+1).
```

## Scope

This is exact evidence only for the stored synthetic corpus.  It is not a
theorem for finite translation quivers and none of these synthetic
witnesses is asserted to be the AR quiver of an algebra.

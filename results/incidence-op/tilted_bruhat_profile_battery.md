# Tilted-window Bruhat-profile battery

Date: 2026-07-12

Command:

```text
bash tools/uv-run python experiments/incidence-op/tilted_bruhat_profile_battery.py
```

Conventions: right modules over `GF(2)`; quotient closure uses quotients
of direct sums. The Q profile grades selected indecomposables, while the
Bruhat interval grades the complementary missing set.

| case | type | indec. | Q-closed / `[e,w]` | result |
|---|---:|---:|---:|---|
| `radical_square_zero_A3` | `A3` | 5 | 18 | reverse Q = Bruhat |
| `tilted_A5_crossing` | `A5` | 13 | 504 | reverse Q = Bruhat |
| `tilted_A6_crossing_projective_tail` | `A6` | 18 | 3,120 | reverse Q = Bruhat |

The first two rows reverify existing statewise sorting certificates. The
independent row is the non-palindromic crossing projective-tail algebra,
which is not isomorphic to its opposite (the unique length-two arm points
toward the uniquely four-valent central vertex, and reverses in the opposite),
and has profile

```text
[1, 6, 20, 50, 102, 176, 263, 346, 405, 424, 398, 335, 252, 168, 98, 49, 20, 6, 1]
```

Its Tits Gram matrix has determinant `7`. Exhaustive positive-root-basis
search finds `12` A6 bases. Exactly `8` send all 18 module roots to an inversion
set, giving four distinct Weyl-group elements:

```text
5764312, 6574312, 6754132, 6754213
```

Every one has a principal Bruhat interval of size `3,120`, and every
coefficient of its length histogram is the reverse of the Q profile.
The remaining four positive Gram embeddings do not give inversion sets;
thus the inversion-set hypothesis is genuinely tested rather than inferred
from the Tits form.

No aggregate counterexample occurs in this fixed battery.

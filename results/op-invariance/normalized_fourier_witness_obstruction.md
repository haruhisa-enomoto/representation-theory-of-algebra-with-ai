# Normalized Fourier-witness obstruction

Date: 2026-07-11T20:22:06+09:00

Command: `bash tools/uv-run python experiments/op-invariance/normalized_fourier_witness_obstruction.py`

Conventions: right modules; `K` is the finite-field cardinality and `Z` is
the OP rank variable. Fac uses all Hom-image spans (direct sums included),
and Sub uses independent joint kernels. The normalized local weight of a
`d`-dimensional nonzero witness space inside an `n`-dimensional ambient
top-dual/socle is

```text
(K^d-1)/(K^n-1).
```

This is the probability that a uniformly chosen nonzero ambient Fourier
character/vector lies in the witness kernel. A2 passes trivially because all
local ambient spaces are one-dimensional.

| case | common OP profile | normalized Q polynomial minus normalized S polynomial |
|---|---|---|
| hereditary A3 fork | `[1, 3, 5, 6, 5, 3, 1]` | `-2*K*Z**2*(Z + 1)**2/(K + 1)` |
| x^3 lollipop | `[1, 2, 3, 4, 4, 3, 2, 1]` | `-K*Z**2*(Z + 1)*(2*K*Z**2 + 2*K*Z + 2*K + 2*Z**2 + 3*Z + 3)/(K + 1)**2` |

The S polynomial equals the ordinary profile in both controls because every
indecomposable socle is simple. The exact normalized Q coefficients are:

- A3: `['1', '3', '(3*K + 5)/(K + 1)', '2*(K + 3)/(K + 1)', '(3*K + 5)/(K + 1)', '3', '1']`.
- lollipop: `['1', '2', '(K**2 + 3*K + 3)/(K + 1)**2', '2*(K + 2)/(K + 1)**2', '(3*K + 4)/(K + 1)**2', '(K + 3)/(K + 1)', '2', '1']`.

The exponent tables in the JSON count, rank by rank, how many closed sets
have zero, one, or two omitted two-dimensional tops in the partial
one-uncovered-axis state. They are computed directly from the exact Horn
systems and coordinate top-cover data embedded in the script; no census or
floating-point calculation is used. The string graph-map data are
field-independent, so the displayed rational identities hold for every
finite-field cardinality `K`.

Interpretation: uniform nonzero-vector/Fourier averaging is not transported
from trace tops to joint-kernel socles, already on the A3 fork. Exact recovery
of the existential condition requires the alternating Gaussian-subspace
Möbius weights, not a positive normalized witness average.

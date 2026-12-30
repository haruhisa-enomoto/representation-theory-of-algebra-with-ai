# Residual conormal directions of the JS pair

Date: 2026-10-27 14:51:24 JST
Agent: /root/structural_route; promoted by /root
Status: verified-computationally over Q, α=2, for the complete weight-minus-one residual conormal space.

## Exact scope and output

The [mathematical note](../../threads/commutative-auslander-reiten/notes/2026-10-27-145124-coupled-ring-tangents-and-cube-zero-coefficients.md) fixes the ordered
quadratic presentation of the commutative JS algebra G. A residual map
from its ideal of relations to G vanishes on the first five relations;
the other five may map to arbitrary linear forms, giving 25 coefficients.
The calculation imposes every polynomial syzygy constraint in degrees
three and four. Higher-degree constraints land in G of degree at least
four and hence are automatically zero. Degree-two relations are linearly
independent. Thus the finite calculation covers the entire stated weight.

The native results are:

| Invariant | Value |
|---|---:|
| Fiber dimension and Hilbert layers | 12; (1,5,5,1) |
| Cubic polynomial syzygy dimension | 16 |
| Quartic polynomial syzygy dimension | 80 |
| Residual constraint matrix | 25×160 |
| Kernel dimension | 4 |
| Remaining coordinate-translation gauge dimension | 1 |
| Quotient dimension | 3 |

The note gives the four-parameter kernel explicitly and identifies the
three representatives used in the [coupled-module certificate](js-coupled-module-tangent.md).
The all-degree and cube-zero conclusions use the separate proof arguments
and that companion certificate; they are not inferred from a finite
syzygy sample.

## Regeneration and replay

Backend: qpa-rust 0.2.1, exact rational arithmetic, with version read at
runtime. The program realizes the polynomial algebra truncated in degree
five as a commutative one-vertex quiver quotient. This preserves the
entire cubic and quartic calculation. Native multiplication, kernels and
rank operations supply every algebra and syzygy calculation. A no-arrow
QPA algebra encodes the parameter vector spaces with row-action matrices.
The routine QPA preflight passed. No paper source or other experiment is
read by the program.

```bash
uv run python experiments/commutative-auslander-reiten/js_residual_conormal.py --output data/commutative-auslander-reiten/js-residual-conormal.json
uv run python experiments/commutative-auslander-reiten/js_residual_conormal.py --verify data/commutative-auslander-reiten/js-residual-conormal.json --output /tmp/js-residual-conormal-replay.json
```

Local certificate: `data/commutative-auslander-reiten/js-residual-conormal.json`, 46524 bytes.
SHA256: `005306761da8c484d127403b352abc98b2ce040ca4a2ba38251f5f3e35df7a6c`.
Schema: `js-g12-residual-conormal-v1`.
It contains the ordered presentation, complete constraint matrix, tangent
basis and translation vector. Data remain local and ignored by Git.

Promoted replay passed in approximately 0.044 seconds and matched all
mathematical fields. A negative control changing tangent dimension 4 to 5
was rejected at the exact-certificate comparison. Replay is a consistency
check with the same native engine, not an independent mathematical audit.

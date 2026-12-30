# Four-arm six-state reversal obstruction

- Command: `bash tools/uv-run python experiments/op-invariance/four_arm_gamma_reversal_obstruction.py`
- Conventions: Finite-dimensional right modules over an algebraically closed field; quotient closure means Fac(add C), including direct-sum quotients; q=1 is the total number of ORT quotient-closed systems.
- Scope: exact `q=1` ORT contractions for all `16` arm tuples in `{0,1}^4`.
- Common-state order: `vew, ve, vw, w, v, 0`.

## Result

Let `X` have rows `c(a,b,c,d)` and let `Y` have rows
`c(d,c,b,a)`.  Exact ranks are

```text
rank X                 = 6
rank [X|Y]             = 11
rank [X|1]             = 7
rank [X|1|Y]           = 12
rank (Y-X)             = 5.
```

Thus no arm-independent linear or affine map sends every six-state
contribution vector to its reversed vector.  The right kernel of `Y-X` is
exactly `span((1,1,1,1,1,1))`; total summation is the only fixed linear
gamma weighting, so no proper state grouping is reversal invariant on this
scope.

The small exact inconsistency certificate is

```text
cases        = [[0, 0, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]]
coefficients = [-5106, 30, 683]
source sum   = [0, 0, 0, 0, 0, 0]
reverse sum  = [2479296, -579864, -766128, -196908, -743688, -192708].
```

For the single case `[1, 0, 0, 0]`, the source and reversed diagonal
sector operators have disjoint spectra:

```text
source   = [12432, 6216, 4224, 1104, 2112, 552]
reversed = [15984, 5328, 3168, 828, 1056, 276].
```

Therefore `diag(c)^T B = B diag(c_rev)` forces `B=0`; even a degenerate
fixed sectorwise weighted-adjoint pairing is impossible for that case.
These statements obstruct a six-common-state mechanism only.  They do not
contradict aggregate reversal equality or a transform on a larger/growing
channel space.

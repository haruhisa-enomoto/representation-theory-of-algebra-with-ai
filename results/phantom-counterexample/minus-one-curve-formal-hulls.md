# Computation: all finite-degree `(-1)`-curve formal-hull cases

Date: 2026-08-05T05:50:38+09:00
Agent: codex
Status: verified-computationally

## Question and exact scope

For a numerical `(-1)`-curve class

```text
C=nH-sum_i m_iE_i
```

on the ten-point blowup, and an integer `a`, compute the first two self-Ext
dimensions of the projection of `j_*O_C(a)` into Krah's phantom.  Check the
complete Golod--Shafarevich necessary inequality throughout the finite region
left by the symbolic argument:

```text
0<=n<=24,                 0<=a<2n+12.
```

For each `n>=1`, the program enumerates every nonincreasing nonnegative
ten-tuple satisfying

```text
sum_i m_i=3n-1,           sum_i m_i^2=n^2+1.
```

It includes every such numerical type, whether or not an auxiliary Weyl-orbit
recognizer would identify it as geometric.  It separately includes the
degree-zero original exceptional class.  Permuting the multiplicities loses
nothing because the ten corresponding vertices and all their path weights are
symmetric.

## Implementation and command

- Program:
  [`verify-minus-one-curve-formal-hulls.py`](../../experiments/phantom-counterexample/verify-minus-one-curve-formal-hulls.py)
- Backend: CPython 3.12.11 in the repository `uv` environment; all arithmetic
  is exact integer arithmetic.
- `uv` version: 0.11.28.
- The calculation is deterministic and has no random input.
- Exact successful command from the repository root:

  ```text
  UV_CACHE_DIR=/tmp/phantom-minus-one-uv-cache uv run python experiments/phantom-counterexample/verify-minus-one-curve-formal-hulls.py data/phantom-counterexample/minus-one-curve-formal-hulls.json
  ```

The program directly evaluates the weighted directed-path formula for the
degenerate projection spectral sequence.  Before the finite audit it checks
the four P27 calibration vectors and 6,570 instances of the two symbolic tail
formulas.  It also checks the numerical boundary of the symbolic `n>=25`
estimate.

## Output and decisive invariants

- Local machine-readable artifact:
  `data/phantom-counterexample/minus-one-curve-formal-hulls.json`
- Enumerated multiplicity types: `1,095`.
- Enumerated `(type,a)` pairs: `56,520`.
- Every pair satisfies

  ```text
  4 dim Ext^2-(dim Ext^1)^2<0.
  ```

- The global maximum is `-76,897`, attained for the original exceptional
  class at `a=0`, with self-Ext vector `(1,289,1656,1368)`.
- The recorded per-degree type counts, pair counts, maxima, and witnesses are
  all included in the JSON artifact and are asserted by the verifier.

## Mathematical scope of the conclusion

The companion note proves symbolically that both infinite twist tails violate
the same inequality for every curve degree, and that the middle region does so
for every `n>=25`.  This finite exact audit supplies precisely the remaining
degrees `0,...,24`.  Together they cover every geometric `(-1)`-curve and every
integer twist.  The computation does not by itself identify which additional
enumerated numerical types are represented by curves.


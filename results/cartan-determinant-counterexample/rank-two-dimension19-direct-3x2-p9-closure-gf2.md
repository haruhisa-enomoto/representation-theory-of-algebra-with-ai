# Dimension-19 direct-`(3,2)` P9 closure over `GF(2)`

Date: 2026-07-24T05:31:37+09:00
Status: verified-computationally

## Result

Every split basic `GF(2)` algebra with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and radical-layer profile

```text
P9=(3,2)|(3,3)|(4,1)|(0,1)
```

on the direct-`(3,2)` quiver has infinite global dimension.

Exact tensor-line compression replaces `18,032,931` labeled homogeneous
flags by `35,403` homogeneous orbits. Quotienting the three tail coordinates
by cubic-arrow gauge and the remaining stabilizers gives `132,045` filtered
flag-tail candidate orbits. Exact top-socle and grading certificates exclude
`129,862`; all `2,183` residuals are valid dimension-19 presentations.

The compact QPA certificate gives every residual a closed cycle of
nonprojective syzygy summands:

```text
2,171 scalar/simple certificates
   11 fixed mixed-module self-recurrences
    1 explicit matrix-module self-recurrence
```

The verifier reconstructs all presentations, checks their structural
invariants, and replays `2,314` exact direct-summand edges. It uses the
`qpa` Python binding, distribution `qpa-rust 0.1.0`, over `GF(2)`, with
right modules and left-to-right path multiplication.

This completes direct `(3,2)` over `GF(2)` and lowers the binary
dimension-19 frontier from `22` to `21` profiles. No arbitrary-field closure
is asserted.

## Verification

```text
RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p9-cycles-gf2.py \
  --workers 8 \
  --output .research-scratch/cartan-determinant-counterexample/\
p9-cycle-verification.json
```

The full enumeration commands and mathematical reduction are recorded in
[`2026-07-24-053137-dimension19-direct-3x2-p9-gf2-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-053137-dimension19-direct-3x2-p9-gf2-closure.md).

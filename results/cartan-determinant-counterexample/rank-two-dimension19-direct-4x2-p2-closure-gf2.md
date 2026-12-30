# Dimension-19 direct-`(4,2)` P2 closure over `GF(2)`

Date: 2026-07-24T06:55:37+09:00
Status: verified-computationally

## Result

For the dimension-19 Cartan target

```text
[[4,3],[7,5]]
```

on the direct-`(4,2)` quiver, the profile

```text
P2=(4,2)|(2,2)|(2,1)|(1,2)|(1,0)
```

has infinite global dimension over `GF(2)`.

The exact homogeneous cover has `120,015` raw flags and `22` orbits.
Filtered admissibility leaves `2,816` gauge cosets containing `180,224`
raw representative tails. These are a complete cover with deliberately
retained homogeneous-stabilizer duplicates, not an isomorphism-class count.
The certificate categories are `22` path-graded, `1,519` otherwise
positively weighted, `1,263` with a quadratic top-socle obstruction, and
`12` residual.

QPA closes the residuals by eight recurrences
`S_1|Omega^2(S_1)` and four explicit two-module syzygy cycles. The linked
verifier reconstructs each residual presentation from the enumeration
certificate before replaying all module witnesses.

The binary dimension-19 frontier therefore falls from `18` to `17`
profiles. The arbitrary-field frontier remains `28`.

## Verification

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p2-enumeration-gf2.py

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p2-cycles-gf2.py
```

The complete scope, counts, conventions, and timing are recorded in
[`2026-07-24-065537-dimension19-direct-4x2-p2-gf2-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-065537-dimension19-direct-4x2-p2-gf2-closure.md).

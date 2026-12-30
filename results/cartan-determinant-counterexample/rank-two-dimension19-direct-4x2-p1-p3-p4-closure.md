# Dimension-19 direct-`(4,2)` P1/P3/P4 closure

Date: 2026-07-24T06:29:21+09:00
Status: proved/agent for P1 and P4; verified-computationally for P3

## Result

For the dimension-19 Cartan target

```text
[[4,3],[7,5]]
```

on the direct-`(4,2)` quiver, the profiles

```text
P1=(4,2)|(2,2)|(1,1)|(1,2)|(2,0),
P4=(4,2)|(2,3)|(1,1)|(1,1)|(2,0)
```

are impossible over every field. Quotient-dual tensor compatibility forces,
respectively, a space of dimension at least two inside a cubic line and a
two-dimensional quintic layer inside a one-dimensional tensor intersection.

Over `GF(2)`, the profile

```text
P3=(4,2)|(2,2)|(3,1)|(1,2)
```

also has infinite global dimension. Its `11,025` raw homogeneous flags form
six orbits. Exact arrow-lift gauge and stabilizer quotients give `1,552`
filtered candidate orbits: `6` path-graded, `1,459` positively weighted,
`65` with a quadratic top-socle obstruction, and `22` residual.

All `22` residuals are valid dimension-19 presentations. The compact QPA
certificate closes them by eight recurrences `S_1|Omega^2(S_1)`, four
recurrences `S_1|Omega^3(S_1)`, and ten two-module syzygy cycles. The
verifier reconstructs the presentations and replays all `32` cycle edges.

The arbitrary-field dimension-19 frontier therefore falls from `30` to
`28` profiles, and the binary frontier falls from `21` to `18`.

## Verification

```text
RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p3-cycles-gf2.py \
  --output .research-scratch/cartan-determinant-counterexample/\
p3-direct42-cycle-verification.json
```

The complete proof, census, and reproduction commands are in
[`2026-07-24-062921-dimension19-direct-4x2-p1-p3-p4-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-062921-dimension19-direct-4x2-p1-p3-p4-closure.md).

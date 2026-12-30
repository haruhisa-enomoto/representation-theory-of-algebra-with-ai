# Dimension-19 direct-`(3,2)` first reduction

Date: 2026-07-24T04:08:22+09:00
Status: mixed proved/agent and verified-computationally

## Result

For split basic dimension-19 algebras with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and direct arrow multiplicities `(3,2)`, there are nine necessary
radical-layer profiles.

The first finite-field-first pass closes:

```text
P4 over every field,
P3, P5, P6, P7, and P8 over GF(2).
```

It also closes the distinct-line branch of P2 over `GF(2)`, reduces P5 and
P6 over arbitrary fields to pure cubic tensors, and reduces P7 over arbitrary
fields to one pure-tensor tail normal form.

The exact frontier change is:

```text
arbitrary-field dimension-19 profiles: 31 -> 30
GF(2) dimension-19 profiles:           30 -> 24
```

Within direct `(3,2)`, the binary residual profiles are P1, aligned P2, and
P9.

## Five complete binary closures

P3 starts with `567` homogeneous flags, four graded orbits, and `1,280`
cubic-arrow-gauge cosets. Grading and Saorin filters leave six classes. One
has a same-simple recurrence. In each of the other five, the two
indecomposable nonprojective right modules

```text
M_y:       a=b=c=x=0, y=1,
M_x+y:     a=b=c=0, x=y=1
```

satisfy

```text
M_x+y | Omega^2(M_y),    M_y | Omega^2(M_x+y).
```

This closes P3.

P7 is compressed by pure-tensor outer-factor normalization rather than a raw
`259,455`-flag orbit batch. Its complete filtered gauge quotient has
`986,916` classes. Exact top-socle tests and positive gradings reduce the
pure branch to `28` stabilizer orbits; every one has a reverified QPA
syzygy-summand cycle.

P8 has `4,851` homogeneous flags, `25` graded orbits, `800` tail-gauge
cosets, and `386` filtered-isomorphism classes. Positive weights, Saorin
guards, two tail-valid splits, and eleven reverified QPA recurrences exhaust
all classes.

## Further exact screens

The distinct-line P2 branch has exactly

```text
1,536 = 888 exact-top + 648 positive-weight
```

tail-gauge cosets and no residual.

After the arbitrary-field pure-tensor reduction, the P5/P6 binary screen has
`7,709` exact tail-gauge parameter records. The first filters leave:

```text
P5 distinct exterior lines:   2
P5 repeated exterior line:    5
P6 repeated exterior line:  143
total:                       150.
```

These are not filtered-isomorphism counts. QPA rebuilds all `150`, verifies
their dimension, admissibility, Loewy length, and Cartan matrix, and finds a
reverified direct syzygy-summand cycle in every case. Thus P5 and P6 are
closed over `GF(2)`.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-recon-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p2-distinct-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-gf2-summaries.py

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-3x2-p3-module-cycle-python-qpa.py \
  --all-five-cycle --summary-only

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p7-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p5-p6-compressed-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p5-p6-cycles-gf2.py
```

The compact certificates are:

- `rank-two-dimension19-direct-3x2-p3-gf2-summary.json`
- `rank-two-dimension19-direct-3x2-p3-module-cycle-gf2.json`
- `rank-two-dimension19-direct-3x2-p5-p6-syzygy-cycles-gf2.json`
- `rank-two-dimension19-direct-3x2-p7-gf2-closure-summary.json`
- `rank-two-dimension19-direct-3x2-p8-gf2-closure-summary.json`

QPA records use `qpa-rust 0.1.0`, `GF(2)`, right modules, and left-to-right
path multiplication.

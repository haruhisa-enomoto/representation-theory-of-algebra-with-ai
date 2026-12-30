# Dimension-19 direct-`(3,2)` P1/P2 closure over `GF(2)`

Date: 2026-07-24T04:38:48+09:00
Agent: codex, with exact computation and independent audit by
`dim19_3x1_theory`
Status: verified-computationally

## Outcome

Let `A` be a split basic algebra over `GF(2)` with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and three arrows `0->1` and two arrows `1->0`. The two radical-layer
profiles

```text
P1=(3,2)|(2,2)|(2,1)|(1,2)|(2,0),
P2=(3,2)|(2,2)|(3,1)|(1,2)|(1,0)
```

have infinite global dimension.

The earlier checkpoint closed the distinct-line branch of P2. The exact
calculation here closes P1 and the remaining aligned branch of P2. Together
with the existing P3 and P5--P8 closures, this leaves only P9 in the binary
direct-`(3,2)` stratum.

The arbitrary-field dimension-19 frontier remains `30` profiles. The
`GF(2)` frontier drops from `24` to `22`.

## Complete normalized census

Normalize the outer incidence to

```text
b=1,   u=1,   L=<1,2>.
```

Its stabilizer in `GL(3,2) x GL(2,2)` has order `16`. Since the two group
orders are `168` and `6`, the raw-to-normalized factor is

```text
168*6/16=63.
```

The complete counts are:

| Profile | Raw homogeneous flags | Fixed-slice flags | Homogeneous orbits | Tail-gauge cosets on orbit representatives | Dimension-19 cosets |
|---|---:|---:|---:|---:|---:|
| P1 | 1,953 | 31 | 9 | 9,984 | 136 |
| aligned P2 | 1,701 | 27 | 10 | 6,144 | 192 |

The exact quotient-dimension distributions on the homogeneous orbit
representatives are

```text
P1:          dim 17: 8,912,   dim 18:   936,   dim 19: 136;
aligned P2:                    dim 18: 5,952,   dim 19: 192.
```

The projected tail box is deliberately larger than the actual profile.
Every assignment was closed under the two-sided ideal through degree five,
with `J^6=0`. Assignments of dimension `17` or `18` therefore fail to
realize the prescribed dimension-19 radical-layer signature.

## Homological certificate

For each minimal quadratic relation space, take the kernel of its
quadratic-to-quartic tail map. This is the space of exact pure quadratic
relations in the chosen cubic-arrow gauge section. The four standard
full-factor intersections test both vertices and both multiplication
orientations.

A nonzero intersection gives a minimal-relation top vector killed by the
radical. It is therefore a top-socle copy of the same simple in its second
syzygy over `A` or `A^op`. Thus that simple has infinite projective
dimension.

Every one of the `136+192` dimension-19 tail-gauge cosets has such a
witness in some cubic-arrow gauge section. The exact residual count is zero.
No bounded-resolution inference is used.

The normalized dimension-19 flag-tail multiplicities are `208` for P1 and
`480` for aligned P2; before outer normalization they are `13,104` and
`30,240`.

## Verification

The durable verifier reconstructs the normalized flags, homogeneous orbits,
minimal relations, tail slots, cubic-arrow gauge, every tail-gauge coset,
the exact truncated ideal, and the four top-socle intersections:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p1-p2-aligned-gf2.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension19-direct-3x2-p1-p2-aligned-closure-gf2.json
```

It completed successfully in `315.59` seconds. A separate implementation
independently rebuilt all `16,128` quotient representatives and their
homogeneous-stabilizer orbits in `265.71` seconds and reproduced the saved
counts row by row.

As a bounded independent algebra-engine check, the verifier constructs two
valid and one collapsed sample from each profile in QPA. The host/QPA
dimension pairs are

```text
P1:          19/19, 19/19, 17/17;
aligned P2:  19/19, 19/19, 18/18.
```

The valid samples have QPA row-projective Cartan matrix
`[[4,7],[3,5]]`, whose transpose is the repository matrix
`[[4,3],[7,5]]`. The engine is the Python binding `qpa`, distribution
`qpa-rust 0.1.0`, over `GF(2)`, with right modules and left-to-right path
products. The session QPA preflight passed.

The recurring filtered-ideal, tail-gauge, and top-test operations were
promoted to the tested `lib/cartan_rank_two/filtered.py` API. The relevant
library test suite has `16` passing tests.

## Canonical implications

- Close direct-`(3,2)` P1 and P2 over `GF(2)`.
- Set the binary dimension-19 frontier to `22` profiles.
- Continue direct `(3,2)` over `GF(2)` only with P9.
- Make no new arbitrary-field conclusion from this finite-field census.

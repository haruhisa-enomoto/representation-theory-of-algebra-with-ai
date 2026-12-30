# P14184 complete-linear relation-rank closure

Status: verified-computationally

Field: `GF(2)`

Profile: `D36-S042-(2,4)-P14184`

Module sides: right and left, tested independently

Path multiplication: left-to-right

## Scope and result

The exact terminal homogeneous cover has 47 orbits. The complete-linear
flat-family relation-socle rank screen closes all 47 before explicit
flat-tail enumeration, filtered action, or QPA.

| Quantity | Exact value |
|---|---:|
| Terminal homogeneous orbits | 47 |
| Closed homogeneous orbits | 47 |
| Minimum certified recurrence rank | 1 |
| Maximum active residual parameters | 5 |
| Raw tail assignments accounted for | 7,649,336,754,176 |
| Flat tail assignments accounted for | 138,412,032 |

The recorded run took 108.244 seconds in total: 13.787 seconds for the
homogeneous prefix and terminal cover and 94.457 seconds for the 47 family
screens. These timings describe this run and are not a benchmark contract.

## Reproduction

```bash
uv run python \
  experiments/cartan-determinant-counterexample/p14184-complete-linear-relation-rank/verify.py
```

Machine-readable output:

```text
data/cartan-determinant-counterexample/
  p14184-complete-linear-relation-rank/certificate.json
```

Implementation:

```text
lib.cartan_rank_two.filtered_family.
gf2_complete_linear_family_relation_socle_certificate
```

The verifier uses exact Python integer and Boolean-polynomial arithmetic.
QPA is not used.

## Mathematical basis

On the complete linear flat chart, the screen evaluates Claim 41's exact
relation-socle rank

```text
rank([W T])-rank(W)-rank([L(W) L(T)])+rank(L(W)),
```

where `W=RI+IR`, `T` is the defining-relation block, and `L` is the chosen
arrow-annihilation channel map modulo the ideal. Literal unit elimination
leaves small residual polynomial matrices, and only parameters occurring in
those residuals are enumerated. See
[`2026-07-31-005759-complete-linear-relation-rank-screen.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-31-005759-complete-linear-relation-rank-screen.md)
for the derivation and runner consequence.

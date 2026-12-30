# Dimension-16 `GF(4)` nonsplit-pencil probe

Date: 2026-07-24T00:13:25+09:00
Agent: codex, with enumeration and QPA runs by `dim16_targeted_gf3`
Status: verified-computationally for the fixed-anchor scope

## Exact scope

This computation treats one characteristic-specific anchor in the residual
dimension-16 cell

```text
G=(8,6),        Aker=(7,5)
```

over

```text
GF(4)=GF(2)[w]/(w^2+w+1).
```

The fixed large quadratic dual is

```text
Qw=<c*a*, d*b*+e*f*, e*b*+w*d*f*+e*f*>.
```

Its transverse pencil is `span(I,J)` with

```text
J=[[0,w],[1,1]],
det(sI+tJ)=s^2+s*t+w*t^2.
```

The determinant is irreducible over `GF(4)`. This anchor does not descend
from `GF(2)`, because every binary homogeneous quadratic over `GF(2)` splits
after scalar extension to `GF(4)`.

The scope is exactly every nonzero tail `d mod Qw` for this fixed anchor. It
is not a census of every `GF(4)` anchor or every algebra in the residual
cell.

## Gauge quotient

The exact normalized affine gauge has `138,240` elements. Its fixed-`Qw`
stabilizer has order `90`; all stabilizer elements have zero affine
correction on this graph-free slice. The six-dimensional quotient has

```text
4^6-1=4095
```

nonzero tails. Their fixed-stabilizer quotient has exactly `149` orbits:

| Orbit size | Orbits | Tail vectors |
|---:|---:|---:|
| 5 | 3 | 15 |
| 15 | 20 | 300 |
| 30 | 126 | 3780 |
| **Total** | **149** | **4095** |

Every tail passes the existing common-factor top test, so none is removed
before the QPA screen.

## Exact QPA screen

Every orbit representative validates as

```text
dimension:          16
repository Cartan:  [[3,4],[4,5]]
admissible:         yes
Loewy length:       5.
```

The exact outcomes are:

| Outcome | Orbits | Tail vectors |
|---|---:|---:|
| Positive-grading certificate | 23 | 495 |
| Syzygy-recurrence certificate only | 9 | 225 |
| Bounded unresolved at depth four | 117 | 3375 |

The simple screens themselves find recurrence in `11` orbits; two of those
already have positive-grading certificates. There are no terminated simple
traces.

The `117` bounded rows remain open. Failure to terminate through depth four
is not evidence of infinite global dimension, and this computation does not
close the anchor. It found no counterexample in the exact stated scope.

## Reproducibility

The durable artifacts are:

- [`rank-two-dimension16-gf4-nonsplit-pencil-all-tails-python-qpa.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gf4-nonsplit-pencil-all-tails-python-qpa.py)
- [`merge-rank-two-dimension16-gf4-nonsplit-pencil-shards.py`](../../../experiments/cartan-determinant-counterexample/merge-rank-two-dimension16-gf4-nonsplit-pencil-shards.py)
- `rank-two-dimension16-gf4-nonsplit-pencil-depth4.json`

The record uses the `qpa-rust` Python binding `0.1.0`, QPA's Conway
`GF(4)`, right modules, and left-to-right path multiplication. The exact run
was split into disjoint orbit-index ranges `1--50`, `51--100`, and
`101--149`; the merge checker requires disjoint complete coverage and
identical enumeration data. Aggregate QPA record time was `4188.63`
seconds, with `26--27` minutes parallel wall time.

The promoted driver replaces the original scratch import with the tested
maintained `bounded_simple_syzygy_screen`. A one-orbit rerun reproduced the
original enumeration, validation, grading, simple trace, and outcome
exactly.

## Canonical implications

- Record that this genuinely nonsplit `GF(4)` anchor contains no terminating
  candidate in the exact depth-four screen.
- Retain its `117` bounded orbits as unresolved; do not treat the fixed
  anchor or the residual dimension-16 cell as closed.
- Prefer the advancing dimension-19 frontier over deeper screening of this
  fixed anchor unless new theory supplies a sharper certificate.

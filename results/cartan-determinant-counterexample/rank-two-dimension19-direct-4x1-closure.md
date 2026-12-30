# Dimension-19 direct-`(4,1)` closure

Date: 2026-07-24T01:40:18+09:00
Status: proved/agent over arbitrary fields; exact bounded `GF(2)` cross-check

## Result

Let `A` be a split basic finite-dimensional algebra over an arbitrary field,
with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and four arrows `0->1` and one arrow `1->0`. Then `A` has infinite global
dimension.

All `19` necessary radical-layer profiles close:

| Mechanism | Profiles |
|---|---|
| Direct or opposite second-syzygy simple split | `P1-P10,P12,P15-P18` |
| Tensor-overlap impossibility | `P11,P14` |
| Split-or-positive-grading dichotomy | `P13,P19` |

The delicate P12 case is characteristic-free. Its four terminal
quotient-dual lines force a repeated tensor factor. After choosing a paired
primal arrow, the resulting length-six path is a new minimal relation whose
length-five suffix is radical-killed. This produces

```text
S0 | Omega^2(S0).
```

Two independent audits checked the quotient-dual/primal distinction,
minimality of this relation, and the strict filtered top argument.

## Binary strategy check

The exact `GF(2)` stage entered only the eight profiles left by the first
structural pass. It found P11 and P14 empty and obtained the following final
homogeneous flag counts for the realized cells:

```text
P12       22,785
P13      113,925
P15       16,065
P16    1,708,875
P17    1,400,175
P19  649,481,175
```

A P15 pilot showed that the P19 orbit batch would take roughly `35.4`
hours before materialization, so it was stopped before launch. The cheap
P12/P13 stages reduced to `15/51` `GL(4,2)` orbits and `3,200/696`
projected tail assignments.

For P12, positive grading, the Saorin guard, and exact cubic-arrow gauge
leave `162` binary gauge cosets unresolved. This bounded residual is not
used as evidence for closure; the arbitrary-field second-syzygy argument
closes the profile. No QPA computation was run.

The compact certificate is
`rank-two-dimension19-direct-4x1-p12-gf2-summary.json`.
Run

```text
uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-two-dimension19-direct-4x1-p12-gf2.py
```

to check its orbit, tail, support, and gauge totals.

## Frontier change

This closure removes eight formerly residual profiles:

```text
arbitrary-field dimension-19 frontier: 39 -> 31
GF(2) dimension-19 frontier:           38 -> 30
```

The next finite-field-first stratum is direct `(3,2)`.

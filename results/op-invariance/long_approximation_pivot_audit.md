# Long approximation-pivot audit

Date: 2026-07-15T10:43:51+09:00

Command:

```bash
uv run python experiments/op-invariance/long_approximation_pivot_audit.py
```

Conventions: finite-dimensional right modules over `GF(2)` in QPA
oracle order. Heredity is tested by all minimal right-approximation
kernels. Corrected reduced one-object long pivots are reconstructed in
all cases; the lollipop additionally receives the exhaustive balanced
block and hull-plateau audits described below.

| case | hereditary | Q/S boundary | edges | components | boundary-aligned | all-complete | relevant-complete | critical pairs | locally confluent |
|---|---:|---:|---:|---:|---|---|---|---:|---|
| asymmetric_nakayama | 11 | 6 / 6 | 4 | 7 | True | False | True | 0 | True |
| commutative_diamond | 70 | 24 / 24 | 51 | 25 | True | False | True | 6 | True |
| targeted_a3_line | 7 | 6 / 6 | 1 | 6 | True | True | True | 0 | True |
| targeted_a3_fork | 8 | 8 / 8 | 0 | 8 | True | True | True | 0 | True |
| targeted_lollipop | 16 | 6 / 6 | 8 | 8 | False | False | False | 0 | True |

`all-complete` asks whether every non-S-boundary hereditary vertex
has an outgoing edge. `relevant-complete` restricts this question to
components containing a Q or S boundary vertex. Local confluence is
tested by directed reachability for every pair of distinct immediate
successors.

## Certificates

The Nakayama path and commutative-diamond long pivot are stored with
their exact QPA indices and kernel decompositions in the JSON artifact.
The diamond adjacent state `R={9}` is independently rejected by the
all-object approximation-kernel test.

## Lollipop correction and bounded repairs

The lollipop reduced one-object graph has four boundary-misaligned
components: S-only `{49,81}` and `{51,83}`, and Q-only `{97,112}`
and `{99,114}`. Thus literal graph-source/graph-sink uniqueness does
not imply boundary alignment.

All `131` multi-object block requests were
tested (`112` have hereditary sources).
There are `4` legal reduced block
labels but only `2` new edge pairs;
the combined reduced graph still has `8`
components and remains boundary-misaligned.

There are exactly `2` legal one-object
hull-plateau edges, `97->49` and `99->51`. Their subgraph has directed
cycles: `False`. Adding them
to the one-object graph leaves `6`
components and restores the claimed boundary pattern:
`True`.
Adding the legal reduced block edges as well gives the same conclusion:
`True`.

## Scope

These are five fixed `GF(2)` controls, not a census and not a
base-change theorem. The balanced-block and hull-plateau enumerations
are exhaustive only for the stated lollipop coordinate model.

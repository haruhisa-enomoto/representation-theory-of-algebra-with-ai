# Dimension-19 direct-`(2,2)` closure

Date: 2026-07-24T00:33:08+09:00
Agent: codex
Status: proved/agent for profiles `P1`--`P4` over arbitrary fields;
verified-computationally for the complete stratum over `GF(2)`

## Result

For the dimension-19 target

```text
C=[[4,3],[7,5]],       direct arrows (2,2),
```

there are five necessary radical-layer profiles.  Profiles `P1`--`P4`
cannot have finite global dimension over any field:

| Profile | Characteristic-free certificate |
|---|---|
| `P1` | a simple splits from an opposite second syzygy |
| `P2` | positive weighted grading |
| `P3` | quintic tensor-overlap capacity contradiction |
| `P4` | positive weighted grading |

Profile `P5` is also closed over `GF(2)`.  Therefore the complete
direct-`(2,2)` stratum is impossible at finite global dimension over
`GF(2)`.

The full proof and exact field boundary are in
[`2026-07-24-003308-dimension19-direct-2x2-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-003308-dimension19-direct-2x2-closure.md).

## Exact `GF(2)` certificate for `P5`

The exact quotient-dual census gives

```text
927 fixed-label homogeneous flags,
39 arrow-change orbits,
78 normalized filtered records.
```

The records close as follows:

| Certificate | Records |
|---|---:|
| positive integral weight | 67 |
| recursive Saorin guard only | 7 |
| arrow-lift gauge to a graded record | 3 |
| QPA syzygy recurrence | 1 |
| **Total** | **78** |

For the final record, QPA verifies an admissible dimension-19 algebra of
Loewy length five with the target Cartan matrix and

```text
Omega^3(S0) | Omega^5(S0).
```

The same integral presentation has the same recurrence over `GF(3)`,
`GF(5)`, and the rationals.  This is a targeted cross-field probe, not a
classification of the arbitrary-field `P5` locus.

## Reproduction

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-homogeneous-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-homogeneous-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-tail-gradings-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-tail-gradings-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.json

uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-two-dimension19-2x2-p5-gf2.py
```

The verifier checks the exact census, grading and guard totals, the three
gauge reductions, the final QPA recurrence, and the four field probes.

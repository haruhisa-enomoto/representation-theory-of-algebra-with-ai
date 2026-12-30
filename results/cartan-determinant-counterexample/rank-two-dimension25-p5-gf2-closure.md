# Rank-two dimension-25 P5 binary bounded closure

Date: 2026-07-25T12:02:27+09:00
Agent: codex, with exact computation by `d25_g5_ext_pilot`
Status: proved/agent (complete cover, filtered-isomorphism, and top-socle
implications); verified-computationally (exact QPA and ideal/action checks)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-171 profile

```text
D25-S14-(3,1)-P5
layers=(3,1);(1,2);(2,1);(1,2);(2,1);(1,2);(2,1);(1,0)
C=[[5,4],[9,7]]
```

has global dimension greater than five.

This is a bounded binary exclusion. It does not address another field or
another dimension-25 profile.

## Complete cover

The 21 homogeneous flags form one arrow-change orbit. Its ten complete
same-parity tail coordinates give 1,024 assignments. QPA checks all
quotients:

| Dimension | Loewy length | Assignments |
|---:|---:|---:|
| 17 | 6 | 512 |
| 23 | 8 | 256 |
| 25 | 9 | 256 |

The last row consists precisely of the admissible targets with the required
Cartan matrix. Equality with the fixed 25-dimensional homogeneous quotient
forces their recorded radical layers degree by degree.

## One filtered-isomorphism orbit

Exact ideal equality in `GF(2)Q/J^9` gives 256 singleton target classes. The
full filtered action uses three generators for the order-eight homogeneous
stabilizer and all 21 elementary arrow lifts into quotient degrees three,
five, and seven. These 24 generators act transitively on the target ideals,
and QPA independently checks one ideal image for every generator.

Before orbit saturation, the structural partition is:

| Certificate | Targets |
|---|---:|
| Quadratic top-socle recurrence | 8 |
| Positive integral grading | 28 |
| Saorin guard only | 2 |
| Structural residual | 218 |

The unique filtered orbit contains tail zero, whose exact quadratic
top-socle dimensions are `[0,1,1,0]`. Transporting that certificate closes
the entire orbit. No bounded module-resolution call is needed and no
global-dimension-at-most-five candidate remains.

## Maintained computation boundary

P5 and P18 now use the shared tested engine
[`d25_filtered_cover.py`](../../lib/cartan_rank_two/d25_filtered_cover.py).
Their experiment drivers specify only the profile layers and complete tail
scope. This replaces the scratch adapter that imported another experiment.

The machine-readable records are:

- `P5/P18 cover costs`; and
- `complete P5 closure`.

The P5 driver and cross-artifact verifier are in
[`rank-two-dimension25-p5-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p5-gf2/).
Run the verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p5-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, and left-to-right path multiplication. The QPA
preflight, full canonical P5 run, regenerated P18 preservation run, focused
library tests, and both cross-artifact verifiers pass.

## Canonical consequence

P5 and P18 are now eliminated from the six profiles in Claim 171 over
`GF(2)`. Four binary dimension-25 numerical profiles remain. The
arbitrary-field six-profile frontier is unchanged.

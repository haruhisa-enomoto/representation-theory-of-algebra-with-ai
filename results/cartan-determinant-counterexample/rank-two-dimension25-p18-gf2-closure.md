# Rank-two dimension-25 P18 binary bounded closure

Date: 2026-07-25T11:47:16+09:00
Agent: codex, with exact computation by `d25_g5_ext_pilot`
Status: proved/agent (complete cover, filtered-isomorphism, and grading
implications); verified-computationally (exact QPA and ideal/action checks)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-171 profile

```text
D25-S14-(3,1)-P18
layers=(3,1);(1,3);(3,1);(1,2);(2,1);(1,1);(1,1);(1,0)
C=[[5,4],[9,7]]
```

has global dimension greater than five.

This is a bounded binary exclusion. It does not address another field or
another dimension-25 profile.

## Complete cover

The 21 homogeneous flags form one arrow-change orbit. Its seven complete
same-parity tail coordinates give 128 assignments. QPA checks all 128
quotients:

- 64 are admissible dimension-25 targets of Loewy length nine with the
  required Cartan matrix;
- 64 instead have dimension 23 and Loewy length eight.

The target tails are exactly those for which tail bits zero and six agree.
The associated-graded quotient of a retained deformation is a degreewise
quotient of the fixed 25-dimensional homogeneous quotient. Equality of total
dimensions therefore forces the recorded radical layers in every degree.

## One filtered-isomorphism orbit

Exact ideal equality in `GF(2)Q/J^9` gives 64 singleton ideal classes. The
full filtered action uses three generators for the order-eight homogeneous
stabilizer and all 21 elementary arrow lifts into quotient degrees three,
five, and seven. The 24 generators form one orbit on the 64 target ideals.
QPA independently checks one ideal image for every generator.

Before orbit saturation, one target is path-length graded, 15 admit another
positive integral grading, and 48 remain structurally unresolved. The single
filtered orbit contains tail zero, whose four arrows all have weight one.
Thus every target is isomorphic to an algebra with a positive grading and has
infinite global dimension. In particular, no bounded module-resolution call
is needed and no global-dimension-at-most-five candidate remains.

## Durable computation

The machine-readable records are:

- `P5/P18 cover costs`; and
- `complete P18 closure`.

The promoted computation and cross-artifact verifier are in
[`rank-two-dimension25-p18-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p18-gf2/).
Run the verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p18-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, and left-to-right path multiplication. The QPA
preflight, full canonical regeneration, and cross-artifact verifier pass.

## Canonical consequence

P18 is eliminated from the six profiles in Claim 171 over `GF(2)`. Five
binary dimension-25 numerical profiles remain. The arbitrary-field
six-profile frontier is unchanged.

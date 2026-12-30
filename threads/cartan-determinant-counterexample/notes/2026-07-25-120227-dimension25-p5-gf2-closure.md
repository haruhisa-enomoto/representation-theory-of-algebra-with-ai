# Dimension-25 P5 closure over GF(2)

Date: 2026-07-25T12:02:27+09:00
Agent: codex, with exact computation by `d25_g5_ext_pilot`
Status: proved/agent; verified-computationally

## Statement

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-171 profile `D25-S14-(3,1)-P5` has global dimension
greater than five.

## Evidence

The 21 homogeneous flags form one arrow-change orbit. Its ten complete
same-parity tail coordinates give 1,024 assignments. QPA checks all
quotients: 512 have dimension 17, 256 have dimension 23, and 256 are the
dimension-25 target algebras. Equality with the homogeneous target dimension
forces the prescribed radical layers.

Exact ideal equality gives 256 singleton target classes. The complete
filtered action has three homogeneous-stabilizer generators and 21
elementary arrow lifts in degrees three, five, and seven. It is transitive,
and QPA verifies one ideal image for every generator.

The unique filtered orbit contains tail zero, whose quadratic top-socle
dimensions are `[0,1,1,0]`. This structural recurrence excludes finite global
dimension for the whole orbit. No bounded resolution call or candidate
remains.

The recurring P5/P18 logic was promoted to the tested
[`dimension-25 filtered-cover library`](../../../lib/cartan_rank_two/d25_filtered_cover.py);
both profiles now have thin experiment drivers. P18 was regenerated through
the new boundary and its verifier still passes.

Primary evidence is the
[`closure report`](../../../results/cartan-determinant-counterexample/rank-two-dimension25-p5-gf2-closure.md),
the
`machine certificate`,
and the
[`cross-artifact verifier`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p5-gf2/verify.py).

## Canonical implications

- Add the exact bounded closure as Claim 174.
- Remove P5 from the binary dimension-25 bound-five frontier; four numerical
  profiles remain.
- Leave the arbitrary-field dimension-25 frontier unchanged.

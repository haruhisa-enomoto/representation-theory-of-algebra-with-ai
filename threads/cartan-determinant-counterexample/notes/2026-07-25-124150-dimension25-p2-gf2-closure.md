# Dimension-25 P2 closure over GF(2)

Date: 2026-07-25T12:41:50+09:00
Agent: codex, with exact pilot computation by `d25_g5_ext_pilot`
Status: proved/agent; verified-computationally

## Statement

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-171 profile `D25-S12-(2,2)-P2` has global dimension
greater than five.

## Evidence

The nine homogeneous flags form one arrow-change orbit. Its 17 complete
same-parity tail coordinates give 131,072 assignments. Exact stagewise
truncated-ideal ranks leave precisely 256 terminal-flat tails. QPA checks
every one and verifies the target dimension, admissibility, Loewy length,
Cartan matrix, and radical layers.

Exact ideal equality gives 256 singleton classes. The full filtered action
has two homogeneous-stabilizer generators and all 18 elementary arrow lifts
in degrees three and five. It has 12 orbits. Eleven contain a positive
grading, quadratic top-socle recurrence, or Saorin guard. The remaining
16-tail orbit has representative `9984`; its right simple `S0` has
nonprojective sixth syzygy of dimension vector `[94,165]`. No
global-dimension-at-most-five candidate remains.

The shared
[`dimension-25 filtered-cover library`](../../../lib/cartan_rank_two/d25_filtered_cover.py)
now handles P2, P5, and P18. Primary evidence is the
[`closure report`](../../../results/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2-closure.md),
the
`machine certificate`,
the
`cover-cost artifact`,
and the
[`cross-artifact verifier`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2/verify.py).

## Canonical implications

- Add the exact bounded closure as Claim 175.
- Remove P2 from the binary dimension-25 bound-five frontier; exactly three
  numerical profiles remain.
- Leave the arbitrary-field dimension-25 frontier unchanged.

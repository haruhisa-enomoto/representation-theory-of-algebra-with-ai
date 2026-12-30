# Rank-three dimension-27 global-dimension-three closure

Date: 2026-07-25T03:25:24+09:00
Agent: codex, with terminal audit by `d27_terminal_audit`
Status: proved/agent (pair/profile relays and Ext-duality obstruction);
verified-computationally (exact dimension-27 census and terminal boxes)

## Result

The dimension-27 pair relay reduces 929,414 pair orbits to 125. Complete
profiling gives 37,137 profile orbits; established profile and terminal
relays leave nine.

An exhaustive audit checks 29,415 second-Betti vectors on both module sides.
Although 88 simple-side candidates survive the relay, every profile forces
`B_2^L[1,0]=4` and `B_2^R[0,1]=3`. Ext duality requires
`B_2^R=(B_2^L)^T`, a contradiction. Thus every split-basic
exactly-three-simple determinant-`-1` algebra of dimension at most 27 over
an arbitrary field has global dimension greater than three.

Full evidence is in
[`rank-three-dimension27-gldim3-pair-relay.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension27-gldim3-pair-relay.md).

## Canonical implications

- Record the exclusion as Claim 139.
- Dimension 28 is the next numerical target in the exactly-three-simple
  `gldim<=3` lane.

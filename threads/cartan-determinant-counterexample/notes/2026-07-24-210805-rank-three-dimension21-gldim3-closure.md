# Rank-three dimension-21 global-dimension-three closure

Date: 2026-07-24T21:08:05+09:00
Agent: codex, with independent residual-proof and maintained-computation
audits by `rank3_d21_y2_structure`, `rank3_d21_y3_structure`,
`rank3_d21_y4_grading`, `rank3_d21_residual_proof_audit`, and
`rank3_d21_maintained_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact dimension-21 census)

## Conclusion

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly three simple modules, `dim_k A<=21`, and `det C(A)=-1` satisfies
`gldim(A)>3`.

## Exact census

At dimension 21, direct enumeration gives 655,578 labeled loopless strongly
connected Cartan-arrow pairs after the nonnegative-syzygy and cubic-capacity
conditions. They form 54,927 pair orbits over 667 Cartan orbits.

There are 335,258 fixed-pair radical-profile occurrences, 333,500 full
profile orbits, and a labeled checksum of 3,976,482. The old two-sided screen
leaves 493 profile orbits on 259 pair orbits. Terminal radical tails exclude
439, leaving 54 profiles on 26 pairs. Forced positive support gradings close
42 more. The final twelve profile orbits are exactly the family

```text
C=[[1,1,2],[3,1,3],[3,2,5]],
R_x=[[0,x,3],[0,0,1],[1,3,0]],      x=0,1,2,3,
H_2=[[0,1,0],[3-x,0,0],[0,0,y]],    y=2,3,4,
H_3=[[0,0,1],[0,0,0],[0,1,0]],
H_4(2,2)=4-y.
```

Here `H_1=R_x^T`, all other `H_4` entries vanish, and terminal zero layers
are omitted.

## Structural closure

For `y=2`, degree-one generation and associativity in `gr_J(A)` factor the
two-dimensional loop space `G_4(2,2)` through the one-dimensional space
`G_3(1,2)`, forcing its dimension to be at most one. Hence these four
profiles are unrealizable.

For `y=4`, one has `J^4=0`. The only nonzero cubic corners have no quadratic
paths, while cubic paths in every other corner already vanish. The relation
ideal is path-length homogeneous, so the all-ones positive grading and Claim
10 force infinite global dimension.

For `y=3`, the simple `S_1` has `Q_1=P_2`, and Euler gives
`Q_2=Q_3+P_0` as a projective sum. Since

```text
LL(P_0)<LL(P_1)<LL(P_2),
```

the maximal-Loewy terminal argument forces `Q_3=0`, so exactness would inject
`P_0` into `P_2`. Every such radical map kills the nonzero
three-dimensional space `e_1Ae_0`, because `e_1J^2e_2=0`. This is
impossible.

All three arguments are characteristic-free and tolerate arbitrary filtered
relation tails. Independent audits checked their Peirce orientations,
Loewy conventions, and exact numerical premises.

## Evidence

- Human-readable result:
  [`rank-three-dimension21-gldim3-frontier.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension21-gldim3-frontier.md)
- Machine-readable result:
  `rank-three-dimension21-gldim3-frontier.json`
- Verification program:
  [`rank-three-dimension21-gldim3-frontier.py`](../../../experiments/cartan-determinant-counterexample/rank-three-dimension21-gldim3-frontier.py)

The maintained run completed in 462.75 seconds with peak memory 600,636 KiB.
Its 493 old-screen profiles, 54 terminal survivors, and twelve structural
residuals agree exactly with the independently audited pilot sets. Focused
tests, compilation, and Ruff pass.

## Canonical implications

- Add Claim 109.
- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 21.
- Move the next exactly-three-simple global-dimension-three target to
  dimension 22.

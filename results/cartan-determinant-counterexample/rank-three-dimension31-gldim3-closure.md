# Rank-three dimension-31 global-dimension-three exclusion

Date: 2026-07-25T07:52:19+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality` and
independent audit by `d31_rankone_s1_r2`
Status: proved/agent (pair/profile reductions, Ext duality, and the
quadratic-relation obstruction); verified-computationally (exact
dimension-31 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules,

```text
dim A<=31, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly closes the loopless strongly connected
dimension-31 frontier. Claim 94 handles reducible quivers, and Claim 157
handles all smaller dimensions. This is a bounded global-dimension
exclusion, not an infinite-global-dimension statement.

## Exact pair and profile reduction

The exact pair census and profile-independent relay give:

```text
Cartan weak compositions                         30,260,340
labeled determinant-minus-one Cartans               119,049
labeled strongly connected Cartan/arrow pairs   163,921,725
two-sided nonnegative second-syzygy pairs         60,636,033
pairs satisfying radical-cube capacity            58,210,602
pair orbits                                         4,852,552
pair-relay survivors                                    1,391
```

The pair-orbit size distribution is
`6:3,337, 12:4,849,215`; its weighted sum is 58,210,602.

Complete profiling of the 1,391 pair survivors gives:

```text
fixed-pair radical-profile occurrences             7,019,253
profile orbits                                      6,630,057
labeled profile checksum                           79,477,074
profile orbits surviving the base screen              254,158
terminal-relay profiles                                  9,737
```

The profile-orbit size distribution is
`6:13,935, 12:6,616,122`. The parallel run used 64 disjoint chunks over
the sorted pair representatives. A complete dimension-13 fixture verifies
that shard merging agrees with serial enumeration.

## Ext transpose and final obstruction

The terminal audit exhausts 11,548,073 integer second-Betti vectors on both
module sides and finds 98,301 feasible simple-side rows. There are 31,933
left Betti-matrix assemblies and 40,312 right assemblies before cross-side
compatibility. The identities

```text
B_n(A^op)=B_n(A)^T, n=2,3,
```

leave 3,266 profiles and 9,750 complete six-row assemblies.

For arrow matrix `R` and degree-two radical layer `L_2`, every realization
must satisfy at each vertex `i`

```text
B_2[i,i] >= sum_m R[i,m] R[m,i] - L_2[i,i].
```

All 9,750 assemblies violate this necessary bound: 403 fail it on four of
their six side/simple rows, and 9,347 fail it on all six. Thus the final
residual is empty without relying on a solver.

As a corroborating check, the assemblies use 32,540 distinct fixed
filtration systems. The quadratic screen fails 31,734 and passes 806.
GLPK 5.0 and CBC 2.10.7 agree that 31,738 are infeasible and 802 feasible;
the four extra infeasible systems pass the quadratic screen. There is no
GLPK/CBC disagreement.

## Durable artifacts and checks

- [`pair_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension31-gldim3/pair_relay.py)
  and `pair-relay.json`
- [`profile_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension31-gldim3/profile_relay.py)
  and `profile-relay.json`
- [`terminal_audit.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension31-gldim3/terminal_audit.py)
  and `terminal-audit.json`
- [`filtration_closure.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension31-gldim3/filtration_closure.py)
  and `filtration-closure.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension31-gldim3/verify.py)
  and `verification.json`
- [`verify_sharding.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension31-gldim3/verify_sharding.py)

Exact replay commands are recorded in the artifacts. The canonical
cross-artifact verifier, the dimension-13 sharding fixture, and an
independent raw-record audit pass. The parameterized checksum change in the
reused verifier also rechecks the dimension-30 artifacts successfully.

The run used CPython 3.12.11 through `uv`, the maintained
`lib.cartan_search` API, GLPK 5.0, and CBC 2.10.7. Twenty-four focused
library tests, Ruff, and bytecode compilation pass.

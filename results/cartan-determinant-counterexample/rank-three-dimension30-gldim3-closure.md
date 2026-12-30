# Rank-three dimension-30 global-dimension-three exclusion

Date: 2026-07-25T05:48:21+09:00
Agent: codex, with the dimension-30 computation and audit by
`d20_p4_p6_equality`
Status: proved/agent (pair/profile reductions, Ext duality, and the quadratic
relation obstruction); verified-computationally (exact dimension-30 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly three simple modules,

```text
dim A<=30, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly closes the loopless strongly connected
dimension-30 frontier. Claim 94 handles reducible quivers, and Claim 153
handles all smaller dimensions. This is a bounded global-dimension
exclusion, not an infinite-global-dimension statement.

## Exact reduction

The exact pair census and profile-independent relay give:

```text
Cartan weak compositions                         23,535,820
labeled determinant-minus-one Cartans                64,476
labeled strongly connected Cartan/arrow pairs    71,337,642
two-sided nonnegative second-syzygy pairs         26,293,080
pairs satisfying radical-cube capacity            25,196,520
pair orbits                                         2,101,433
pair-relay survivors                                      989
```

The pair-orbit size distribution is
`6:3,446, 12:2,097,987`; its weighted sum is 25,196,520.

Complete profiling of the 989 pair survivors gives:

```text
fixed-pair radical-profile occurrences             1,860,729
profile orbits                                      1,827,227
labeled profile checksum                           21,856,464
profile orbits surviving the base screen              110,603
terminal-relay profiles                                  2,468
```

The profile-orbit size distribution is
`6:11,710, 12:1,815,517`. The exact parallel census used 32 disjoint chunks;
the merged counts, orbit weights, and survivor set agree with the canonical
serial operation, independently checked on a complete dimension-13 fixture.

## Ext transpose and final obstruction

The terminal audit exhausts 3,234,074 integer second-Betti vectors on both
module sides and finds 23,382 feasible simple-side rows before cross-side
compatibility. The opposite-side identity

```text
B_n(A^op)=B_n(A)^T, n=2,3,
```

leaves 132 profiles and 374 complete six-row Betti assemblies.

For arrow matrix `R` and degree-two radical layer `L_2`, an actual algebra
must satisfy at every vertex `i`

```text
B_2[i,i] >= sum_m R[i,m] R[m,i] - L_2[i,i].
```

There are 1,276 distinct fixed side/simple systems among the 374 assemblies.
At the row level, 1,272 fail this forced quadratic-relation bound and four
pass it. At the assembly level, 372 fail on all six rows and two fail on four
rows. Consequently every assembly violates a necessary condition, so the
dimension-30 residual is empty.

As a redundant check, GLPK 5.0 and CBC 2.10.7 both find all 1,276 maintained
fixed filtration systems infeasible, with no solver disagreement.

## Durable artifacts and checks

- [`pair_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension30-gldim3/pair_relay.py)
  and `pair-relay.json`
- [`profile_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension30-gldim3/profile_relay.py)
  and `profile-relay.json`
- [`terminal_audit.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension30-gldim3/terminal_audit.py)
  and `terminal-audit.json`
- [`filtration_closure.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension30-gldim3/filtration_closure.py)
  and `filtration-closure.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension30-gldim3/verify.py)
  and `verification.json`
- [`verify_sharding.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension30-gldim3/verify_sharding.py)

The canonical cross-artifact verifier and the independent sharding fixture
pass. Twenty-four targeted maintained-library tests, Ruff, and bytecode
compilation also pass. The census used CPython 3.12.11 and the maintained
`lib.cartan_search` API; exact replay commands are recorded in the artifacts.

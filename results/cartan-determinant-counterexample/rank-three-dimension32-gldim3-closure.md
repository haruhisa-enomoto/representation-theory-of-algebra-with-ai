# Rank-three dimension-32 global-dimension-three exclusion

Date: 2026-07-25T13:30:06+09:00
Agent: codex, with exact computation by `d32_resume` and promotion audit by
`d32_promotion_audit`
Status: proved/agent (pair/profile reductions, Ext duality, and the
quadratic-relation obstruction); verified-computationally (exact
dimension-32 census)

## Result and scope

Assume the standard conventions for finite-dimensional split basic algebras,
their Cartan matrices, and minimal projective resolutions. Every such algebra
`A` over an arbitrary field with exactly three simple modules,

```text
dim A<=32, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly closes the loopless strongly connected
dimension-32 frontier. Claim 94 handles reducible quivers, Claim 163 handles
all smaller dimensions, and Claim 116 supplies the profile-independent pair
relay. This is a bounded global-dimension exclusion, not an
infinite-global-dimension statement.

## Exact pair and profile reduction

The exact pair census and profile-independent relay give:

```text
Cartan weak compositions                         38,608,020
labeled determinant-minus-one Cartans               104,784
labeled strongly connected Cartan/arrow pairs   164,443,860
two-sided nonnegative second-syzygy pairs         62,241,972
pairs satisfying radical-cube capacity            60,158,826
pair orbits                                         5,014,510
pair-relay survivors                                    2,580
```

The pair-orbit size distribution is
`6:2,549, 12:5,011,961`; its weighted sum is 60,158,826.

Complete profiling of the 2,580 pair survivors gives:

```text
fixed-pair radical-profile occurrences            13,913,682
profile orbits                                     13,776,256
labeled profile checksum                          165,266,724
profile orbits surviving the base screen             338,046
surviving pair orbits                                   2,081
terminal-relay profiles                                  8,791
```

The profile-orbit size distribution is
`6:8,058, 12:13,768,198`. The completed computation used 128 disjoint
chunks over the sorted pair representatives. The merged profile artifact is
canonical; the roughly 453 MiB of deterministic intermediate shards were not
promoted.

## Ext transpose and final obstruction

The terminal computation exhausts 25,974,393 integer second-Betti vectors on
both module sides and finds 109,357 feasible simple-side candidates. All
8,791 terminal profiles remain feasible separately on both sides. Across
them there are 47,765 left Betti-matrix assemblies and 79,992 right
assemblies before cross-side compatibility. The identities

```text
B_n(A^op)=B_n(A)^T, n=2,3,
```

leave 56 profiles and 121 complete six-row Betti assemblies.

For arrow matrix `R` and degree-two radical layer `L_2`, every realization
must satisfy at each vertex `i`

```text
B_2[i,i] >= sum_m R[i,m] R[m,i] - L_2[i,i].
```

Every one of the 121 assemblies violates this bound on all six
left/right simple rows. These are 726 assembly-row occurrences, representing
453 distinct fixed `(profile, side, simple, B_2, B_3)` rows. Thus the final
residual is empty. No integer-programming solver is needed for this last
step.

## Durable artifacts and checks

- [`pair_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension32-gldim3/pair_relay.py)
  and `pair-relay.json`
- [`profile_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension32-gldim3/profile_relay.py)
  and `profile-relay.json`
- [`terminal_closure.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension32-gldim3/terminal_closure.py)
  and `terminal-closure.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension32-gldim3/verify.py)
  and `verification.json`
- the reusable [`terminal_betti.py`](../../lib/cartan_search/terminal_betti.py)
  API and its focused
  `tests`

The compact terminal certificate retains all 56 compatible profile keys, all
121 complete assemblies, and every quadratic failure. It omits the
incompatible profiles' individual Betti candidates; `terminal_closure.py`
recomputes their complete enumeration from the merged profile artifact in
about 84 seconds on the recorded machine.

The verifier cross-validates the canonical pair/profile handoffs, orbit
checksums, all terminal keys, all retained Ext transposes, and every
quadratic failure. It does not claim an independent repetition of the
omitted terminal enumeration. Exact completed commands are recorded in the
artifacts, and the canonical drivers support a fresh replay.

The run used CPython 3.12.11 through `uv` and the maintained
`lib.cartan_search` API. The focused terminal-Betti regression tests, Ruff,
and bytecode compilation pass.

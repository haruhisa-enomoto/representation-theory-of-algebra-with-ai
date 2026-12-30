# Unique-arrow Hochschild propagation

Date: 2026-07-27T16:34:48+09:00

Agent: codex

Status: proved/agent; the finite census and benchmark statements are
verified-computationally over their exact stated scopes

## Result

Let `A` be a finite-dimensional split-basic loopless algebra over an
arbitrary field with two vertices. If `A` has finite global dimension and
exactly one arrow starts at a vertex `u`, then

```text
e_u J^3=0,       J^4=0.
```

Thus a rank-two determinant-minus-one algebra of finite global dimension
has at least two arrows in each direction. This is field-independent and
does not impose a global-dimension bound.

The theorem is now an exact Route-1 screen immediately after the quadratic
Hochschild dimension screen. On the complete D27/G8 benchmark cover it
intercepts 481 profiles after prior screens, removes 25 former numerical
survivors, and avoids 729 prescreens, 462 GLPK calls, and 80 Z3 audits.

## Source-profile theorem

Use left-to-right paths and put

```text
h_d(i)=dim e_i J^d/e_i J^(d+1).
```

Suppose the arrow space `u -> v` is one-dimensional and the reverse arrow
space has dimension `r`. Write

```text
a=h_2(u),       b=h_2(v),       c=h_3(v).
```

Finite global dimension forces the source profile to have the form

```text
                 h_0  h_1  h_2  h_3  h_d, d>=4
source u           1    1    a    0       0
source v           1    r    b    c       0
```

with

```text
a+b<=r,       c<=ab.
```

The other cubic layer need not vanish.

### Proof

Let `alpha:u->v` span the unique arrow space and let `B` be the reverse
arrow space. The two quadratic path spaces are

```text
P_u = k alpha tensor B,
P_v = B tensor k alpha.
```

Let `H_2^u` and `H_2^v` be the quotient-dual quadratic radical layers.
There are subspaces `U,V subset B^*` such that

```text
H_2^u = alpha^* tensor U,
rho^*(H_2^v) = alpha^* tensor V,
```

where `rho` rotates a two-arrow path. Claim 46's quadratic Hochschild
formula gives

```text
H_2^u intersect rho^*(H_2^v)=0,
```

so `U intersect V=0`.

The quotient-dual cubic layer lies in both universal extensions of the two
quadratic layers. Hence

```text
H_3^u
  subseteq (H_2^u tensor k alpha^*)
            intersect (k alpha^* tensor H_2^v)
  = k alpha^* tensor (U intersect V) tensor k alpha^*
  = 0.
```

Thus `h_3(u)=0`. Claim 14 with overlapping windows of lengths `(1,2,1)`
gives, for either source `s`,

```text
h_4(s)<=h_3(s)h_3(1-s)=0.
```

Therefore `J^4/J^5=0`. Since `J` is nilpotent, `J^4=J^5` implies `J^4=0`,
and all later radical layers vanish. The same nilpotence argument upgrades
`h_3(u)=0` to `e_uJ^3=0`.

The quadratic spaces have common dimension `r`; their transverse
quotient-dual subspaces give `a+b<=r`. Claim 14's two overlapping
quadratic windows give `c<=ab`.

Applying the source statement to `A^op` gives the endpoint version. In
particular, if the unique arrow is `u->v`, then `J^3e_v=0`.

Finally, Claim 10 says a finite-global-dimension rank-two
determinant-minus-one algebra has `J^4!=0`. Such an algebra therefore cannot
have a one-dimensional arrow direction.

## Sharp determinant-one boundary

The conclusion about the other cubic layer is sharp. Over any field, take

```text
alpha:u->v,       beta,gamma:v->u,
A=kQ/(alpha gamma, beta alpha).
```

Its source layers are

```text
u: (1,1,1,0),       v: (1,2,1,1),
```

with surviving cubic path `gamma alpha beta`. The Cartan matrix in repository
conventions is

```text
[[2,3],[1,2]],
```

so its determinant is one. For right modules, the kernel of
`P_v -> alpha A=Omega(S_u)` is `gamma A`, which is isomorphic to `P_u`;
hence `pd S_u=2`. Also

```text
Omega(S_v)=beta A direct-sum gamma A
          ~=S_u direct-sum P_u,
```

so `pd S_v=3` and `gldim(A)=3`. Thus finite global dimension alone does not
kill `h_3(v)`.

## Runner integration

`lib/cartan_rank_two/commutators.py` now emits an exact profile certificate
recording:

- the arrow and quadratic quotient dimensions;
- every unique-arrow source;
- the forced-zero cubic sources;
- forced vanishing at both sources from degree four onward; and
- every recorded profile layer violating those vanishings.

For a determinant-minus-one Route-1 profile, the existence of a unique
source already closes the profile through Claim 10, even if the supplied
profile stops before degree four. The producer and validator both recompute
the determinant and certificate. Current parked unique-arrow artifacts are
requeued, while completed older closures remain reusable. A validated
finite candidate in this stratum is treated as an evidence conflict rather
than silently replaced by the theorem.

The old Claim-43 unique-arrow top-window screen remains in the library and
validator because it has determinant-free content and supports historical
artifacts. It is preempted on the current determinant-minus-one production
path.

The gate remains immediately after the profile census rather than changing
the census state and profile identifiers. On D27 the whole census takes
about 1.3 seconds, whereas the gate removes hundreds of downstream exact
solver calls. Moving the theorem into state generation would save little,
complicate cache reuse, and make the paired benchmark less transparent.

## Complete D27/G8 audit

The fixed cover consists of every one- or two-arrow-direction profile in the
complete dimension-27 census:

```text
profiles                                      1,142
profiles with a one-arrow direction              835
already intercepted by quadratic HH0              354
intercepted at the new unique-arrow stage          481
```

The 481 intercepted profiles previously ended as:

```text
uniform Loewy closure                              156
unique-arrow top-window closure                    255
overlap-infeasible closure                          45
Route-1 survivor                                    25
```

The complete production partition is

```text
quadratic HH0                                      370
unique-arrow propagation                           481
uniform Loewy                                       61
filtered-rank split                                 29
overlap infeasible                                  69
numerically closed                                  40
survives                                            92
```

The exact workload comparison is

| Quantity | Screen disabled | Screen enabled | Change |
|---|---:|---:|---:|
| prescreen calls | 3,929 | 3,200 | -729 |
| prescreen-infeasible | 1,324 | 1,057 | -267 |
| GLPK calls | 2,605 | 2,143 | -462 |
| exact Z3 audits | 962 | 882 | -80 |
| Route-1 survivors | 117 | 92 | -25 |

The fixed-seed paired wall measurement was not a speed win:

| Quantity | Screen disabled | Screen enabled |
|---|---:|---:|
| external wall | 70.37 s | 76.69 s |
| profile screening | 61.806 s | 65.141 s |
| screening excluding reported Z3 audit time | 43.201 s | 33.788 s |
| reported Z3 audit time | 18.605 s | 31.353 s |

Targeted replay showed that the increase is concentrated in a few retained
large coupled degree-eight unsatisfiable systems. Z3's `QF_LIA` heuristic is
sensitive to the preceding solver sequence: fresh contexts, a generic
solver, arithmetic-solver variants, and fixed random seeds merely moved the
slow tail between profiles. A timeout would weaken exact verification and
was rejected. Therefore this checkpoint claims the exact workload and
survivor reductions, but no wall-time speedup.

A future solver optimization may add a certificate-checked exact rational
LP/Farkas prescreen before `QF_LIA`; that is a separate engine-level project,
not a safe local change to this theorem screen.

The optimized run remains inside the documented 45--90 second target band,
so D27/G8 remains the current Profile/Route-1 benchmark fixture.

## Commands

The paired benchmark used

```bash
PYTHONHASHSEED=0 /usr/bin/time -f 'external_seconds=%e' \
  uv run python -m tools.benchmark_cartan_route1_frontier \
  --pre-unique-arrow-hh0-propagation --output CONTROL.json

PYTHONHASHSEED=0 /usr/bin/time -f 'external_seconds=%e' \
  uv run python -m tools.benchmark_cartan_route1_frontier \
  --output OPTIMIZED.json
```

The exact comparison is preserved in
`cartan-route1-benchmark-d27-g8-unique-arrow-hh0-completed.json`.

## Verification

The complete repository suite passes: 453 tests and 18 subtests. Focused
tests include exhaustive `GF(2)` flag enumeration for arrow counts
`(1,1)`, `(1,2)`, `(2,1)`, `(1,3)`, and `(3,1)`, the determinant-one sharp
boundary, Route-1 stage ordering, artifact validation and tampering, parked
cache requeue, and candidate-conflict handling.

## Canonical implications

- Strengthen Claim 46 by the unique-arrow propagation theorem and its
  determinant-minus-one consequence.
- Keep Claims 10, 14, and 43: they supply distinct inputs or
  determinant-free conclusions.
- Keep D27/G8 as the Profile/Route-1 benchmark frontier.
- Seek a completion-monotone quartic cyclic-trace capacity next.

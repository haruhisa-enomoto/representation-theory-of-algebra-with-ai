# Rank-two second-syzygy top floors and exact Route-1 prescreen

Date: 2026-07-26T22:48:22+09:00
Agent: codex
Status: proved/agent; fixed-cover computation and differential solver audit verified

## Outcome

Claim 43's filtered second-syzygy calculation also gives lower bounds on
every degree-two Betti coordinate. Combined with Claim 14's relation-overlap
upper bounds, these floors close `35` profiles before integer feasibility and
remove six profiles from the current Route-1 survivor set.

The residual integer systems admit a separate exact interval-and-gcd
prescreen. It proves `1,810` of the remaining `4,081` systems infeasible
without starting GLPK or CBC. On the fixed dimension-27 benchmark, the two
changes together reduce wall time from `77.847` to `37.191` seconds and the
survivor count from `65` to `59`.

## Degree-two Betti floors

Fix one module side and the notation of Claim 43. For
`K=Omega^2(S_u)`, let

```text
a_n=dim gr_n(K e_u),       b_n=dim gr_n(K e_v),
A=sum_n a_n,               B=sum_n b_n,
p=#(u->v),                 q=#(v->u).
```

Every element of `rad(K)e_u` is a sum of images under the `q` reverse-arrow
maps. Their combined map

```text
(K e_v)^q -> K e_u
```

raises the strict kernel filtration by at least one. The filtered rank lemma
from the Claim-43 proof therefore gives

```text
dim rad(K)e_u <= cap(qb,a).
```

The analogous combined map `(K e_u)^p -> K e_v` gives

```text
dim rad(K)e_v <= cap(pa,b).
```

Since the multiplicities in `top(K)=K/rad(K)` are the degree-two Betti
coordinates of `S_u`,

```text
beta_2(u,u) >= A-cap(qb,a),
beta_2(u,v) >= B-cap(pa,b).                              (1)
```

The same formulas apply to the other source and to the opposite algebra.
They are field-independent and use only the radical-layer profile.

Claim 14 supplies field-independent upper bounds on the corresponding
minimal-relation, hence degree-two Betti, coordinates. If an upper bound is
smaller than its floor in (1), no algebra realizes that numerical profile.
When no immediate contradiction occurs, adding (1) to the maintained
finite-projective-dimension systems remains a valid strengthening.

## Exact interval-and-gcd prescreen

For a system in nonnegative integer variables, keep intervals

```text
L_i <= x_i <= U_i,
```

initially `L_i=0`, `U_i=infinity`. Normalize each inequality as

```text
sum_i c_i x_i <= d.
```

The least possible contribution of all variables except `x_j`, whenever
finite, gives the sound updates

```text
c_j>0:  U_j <= floor((d-min_others)/c_j),
c_j<0:  L_j >= ceil((min_others-d)/(-c_j)).
```

A complete interval minimum greater than `d`, or a lower endpoint greater
than an upper endpoint, certifies infeasibility. Equalities are propagated
in both directions. After substituting singleton intervals, an equality

```text
sum_i c_i x_i = d
```

is also impossible if `gcd_i(c_i)` does not divide `d`.

Every update is a necessary consequence of the original system, so the
maintained intervals contain every feasible nonnegative integral point.
The gcd test is an exact divisibility consequence. Thus the prescreen may
return `infeasible` or `undetermined`, but never asserts feasibility. A
finite work limit makes the latter outcome safe even for an unbounded
propagation cycle.

The maintained implementation uses a dependency worklist and requeues only
rows involving a tightened variable.

## Fixed-cover computation

Scope:

```text
field GF(2), rank 2, algebra dimension 27, gldim<=6,
all 1,142 profiles with a one- or two-arrow direction.
```

The degree-two floors immediately close `35` of the `247` profiles that had
reached numerical feasibility. Thirty were previously closed by a solver,
and five were prior survivors. Carrying the floors into the remaining
systems closes one further prior survivor.

The current numerical funnel constructs `3,392` individual systems and
`689` Ext-coupled systems. The exact prescreen rejects `1,193` and `617`,
respectively:

| Measure | After general Claim-43 screen | After Betti floors | Current |
|---|---:|---:|---:|
| Route-1 survivors | 65 | 59 | 59 |
| Exact prescreen rejections | 0 | 0 | 1,810 |
| GLPK calls | 4,718 | 4,081 | 2,271 |
| CBC infeasibility audits | 3,540 | 3,044 | 1,234 |
| Wall time | 77.847 s | 77.861 s | 37.191 s |

The maintained audit mode still ran every prescreen rejection through GLPK
and CBC. All `1,810` prescreen statuses agreed with both solvers, and the
complete outcome partition and all `59` survivors matched the optimized
run. The audit command was

```text
tools/benchmark_cartan_route1_frontier.sh --audit-prescreen \
  --output .research-scratch/cartan-determinant-counterexample/\
route1-frontier-prescreen-maintained-audit.json
```

The production benchmark command was

```text
tools/benchmark_cartan_route1_frontier.sh --output \
  .research-scratch/cartan-determinant-counterexample/\
route1-frontier-top-floor-prescreen.json
```

## Implementation

- `lib/cartan_rank_two/unique_arrow.py` computes all four right/left
  degree-two Betti-floor rows.
- `lib/cartan_search/finite_pd.py` provides generic Betti lower bounds and
  the rank-generic interval/gcd prescreen with structured certificates.
- `lib/cartan_campaign/route1.py` applies the profile contradiction first,
  carries surviving floors into every individual system, and invokes the
  exact prescreen before external solvers.
- `tools/benchmark_cartan_route1_frontier.py` records prescreen calls,
  certificates, time, and an opt-in full audit mode.

Only the Profile/Route-1 lane changed. No presentation enumeration or QPA
stage was rerun.

## Canonical implications

- Strengthen Claim 43 with the two degree-two Betti floors.
- Record the new profile closure and exact numerical prescreen in the
  rank-two runner theory map.
- Keep the dimension-27 one/two-arrow cover as the current Profile/Route-1
  benchmark; the optimized run still exercises both individual and coupled
  feasibility stages.

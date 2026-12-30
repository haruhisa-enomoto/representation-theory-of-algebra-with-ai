# Rank-three dimension 22 closes at global dimension three

Date: 2026-07-24T22:11:47+09:00
Agent: codex, with independent audit by `rank3_d22_theory_forecast`
Status: proved/agent (terminal-relay reduction);
verified-computationally (exact dimension-22 census)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A=22`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

## Reusable terminal relay

Put `T_p(t,v)=[J^pP_v:S_t]`, with `T_0=C`. In a minimal simple resolution
of length at most three, with terminal Betti rows `b_2,b_3`, minimality and
injectivity give

```text
sum_v b_3(v)T_p(t,v)
  <= sum_v b_2(v)T_(p+1)(t,v)
```

for every `p,t`. If `b_3=0`, exactness also injects `Q_2` into `JQ_1` and
gives the analogous inequality with domain `b_2` and target the arrow row.

Euler writes `b_3=b_2+sigma`. Each first-family slack is coordinatewise
nonincreasing in `b_2`, since its decrement is a nonnegative radical-layer
entry. Hence exact feasibility over the existing Betti box requires only
its lower vector and, when the corresponding `b_3` vanishes, the allowed
unit increments. If no unit passes, the lower vector is the sole candidate
and the `Q_2 -> JQ_1` relay decides it.

## Exact closure

The exact arithmetic stage has 78,782 pair orbits representing 943,206
labeled pairs. Eight bounded-memory profile strata give 650,120 profile
orbits and a labeled checksum of 7,782,798. The old screen leaves 1,498
profile orbits on 506 pair orbits.

The depth-one terminal screen leaves 151. The all-depth relay closes all
1,498 already on the left:

```text
1,297 terminal all-depth failures
  201 zero-Q_3 Q_2-to-Q_1 relay failures
    0 survivors.
```

A standalone implementation reproduced the full pair set and all orbit
counts. Independent profile regeneration recovered the identical 1,498
profiles, and exhaustive Betti-box enumeration agreed with the optimized
relay per simple. The full proof, counts, conventions, command, and
verification record are in
[`rank-three-dimension22-gldim3-frontier.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension22-gldim3-frontier.md).

## Canonical implications

- Add Claim 111.
- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 22.
- Promote and reuse the all-depth terminal relay in `lib/cartan_search`.
- Make dimension 23 the next rank-three `gldim<=3` target.

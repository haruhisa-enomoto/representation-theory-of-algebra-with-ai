# Rank-three dimension-23 global-dimension-three exclusion

Date: 2026-07-24T23:01:46+09:00
Agent: codex, with independent formula, implementation, census, and cost
audits by `rank3_d22_theory_forecast` and `rank3_d22_cost_pilot`
Status: proved/agent (pair-relay reduction);
verified-computationally (exact dimension-23 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A<=23`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

The new computation directly covers the loopless strongly connected
dimension-23 case. Claim 94 and the convex-component reduction in Claim 96
cover reducible quivers; Claim 111 covers all lower dimensions. This is a
strict bounded-global-dimension result, not an infinite-global-dimension or
nonsplit statement.

## Pair-level relay

Let `R(s,v)` be the arrow matrix and put

```text
T_p(t,v)=[J^pP_v:S_t].
```

The pair `(C,R)` determines

```text
T_0=C,       T_1=C-I,       T_2=C-I-R^T.
```

For the simple `S_s`, write

```text
delta_s=e_s-R_s-C^(-T)_s,       b_3=b_2+delta_s.
```

Terminal minimality requires, for every radical power `p` and target simple
`t`,

```text
F_(p,t)(b_2)
 =sum_v b_2(v)T_(p+1)(t,v)
  -sum_v (b_2(v)+delta_s(v))T_p(t,v)
 >=0.                                                    (1)
```

The coefficient of `b_2(v)` is
`T_(p+1)(t,v)-T_p(t,v)<=0`, so every slack is coordinatewise
nonincreasing. A necessary pair-level Betti box is

```text
ell_s=max(0,-delta_s) <= b_2 <= [Omega^2(S_s)].
```

Consequently:

- if `ell_s` fails (1) at `p=0` or `1`, every profile fails;
- if `ell_s+delta_s` is nonzero and passes, the pair remains possible;
- if `ell_s+delta_s=0`, any nonzero feasible passing increment contains an
  allowed coordinate unit, and monotonicity forces that unit to pass;
- if no allowed unit passes, only the zero-`b_3` candidate remains, and
  exactness requires the analogous `Q_2 -> JQ_1` inequalities at
  `p=0,1`.

This is a necessary profile-independent screen. Passing it does not assert
that a radical profile or algebra exists.

## Exact pair census

The exact arithmetic stage gives

```text
Cartan weak compositions                              3,108,105
labeled determinant-minus-one Cartans                    25,917
labeled loopless strongly connected pairs              7,912,806
two-sided nonnegative Omega^2 pairs                    2,395,623
pairs with length-three radical capacity               2,081,139
Cartan orbits                                                1,301
pair orbits                                               173,750.
```

The pair-orbit distribution is

```text
5*3 + 636*6 + 173,109*12 = 2,081,139.
```

The two-sided pair-relay partition is

```text
left Betti capacity                                    161,393
left terminal p=0,1                                     11,843
left zero-Q_3 Q_2-to-Q_1 relay                             408
right Betti capacity                                        63
right terminal p=0,1                                        14
right zero-Q_3 Q_2-to-Q_1 relay                             22
not excluded                                                  7.
```

## Targeted profile exhaustion

Complete maintained profile enumeration on the seven pair survivors gives

```text
fixed-pair profile occurrences                              32
full profile orbits                                         32
labeled checksum                                            384
old-screen survivors                                        19
old-survivor pair orbits                                      6.
```

All 32 profile orbits have size 12. Before the final relay, the fixed-pair
screen partition is one left Betti-capacity failure, eleven left
maximal-Loewy failures, one right maximal-Loewy failure, and 19 survivors.
The maintained all-depth two-sided relay excludes the 19 survivors:

```text
left terminal all-depth failure                              7
left zero-Q_3 Q_2-to-Q_1 failure                            12
survivors                                                    0.
```

No presentation enumeration is needed.

## Implementation, cost, and verification

- Program:
  [`rank-three-dimension23-gldim3-pair-relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension23-gldim3-pair-relay.py)
- Machine-readable result:
  `rank-three-dimension23-gldim3-pair-relay.json`
- Reusable pair and profile relays:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: none in mathematical output

Exact command:

```text
/usr/bin/time -f 'external_wall=%e max_rss_kb=%M' \
  uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension23-gldim3-pair-relay.py \
  --output \
  data/cartan-determinant-counterexample/rank-three-dimension23-gldim3-pair-relay.json
```

The canonical run took 491.16 seconds for the pair frontier, 22.14 seconds
for the pair relay, and 0.08 seconds for targeted profiles and their final
relay. Total internal time was 513.45 seconds; external wall time was 542.51
seconds, with peak RSS 165,596 KiB.

The maintained pair-relay implementation agrees status-by-status with the
independent scratch implementation on every pair orbit in dimensions 22 and
23. Four focused new tests cover a terminal failure, the zero-`Q_3` relay,
a passing unit, and a pair retained at `p=0,1` but excluded at deeper
profile depth. Together with the existing profile/frontier tests, all 18
targeted tests pass.

A deterministic unfiltered one-sixteenth sample measured 124,953 profile
orbits and 361 old survivors in 187.68 seconds, with no pair/profile safety
mismatch. It projects a full unfiltered profile census at roughly two
million profile orbits and 50 minutes. This sample justified the compressed
execution plan; the theorem itself uses exact exhaustion of all pair orbits
and every profile over the seven survivors.

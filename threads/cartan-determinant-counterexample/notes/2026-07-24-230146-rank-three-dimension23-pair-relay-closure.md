# Rank-three dimension 23 closes by the pair-level terminal relay

Date: 2026-07-24T23:01:46+09:00
Agent: codex, with independent formula, implementation, census, and cost
audits by `rank3_d22_theory_forecast` and `rank3_d22_cost_pilot`
Status: proved/agent (pair-relay reduction);
verified-computationally (exact dimension-23 census)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A<=23`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

## Profile-independent pair relay

Put `T_p(t,v)=[J^pP_v:S_t]`. Cartan and arrow data determine

```text
T_0=C,       T_1=C-I,       T_2=C-I-R^T.
```

For a simple `S_s`, Euler writes `b_3=b_2+delta_s`, where

```text
delta_s=e_s-R_s-C^(-T)_s.
```

The terminal injection `Q_3 -> JQ_2` requires, for `p=0,1` and every
target simple `t`,

```text
sum_v b_3(v)T_p(t,v) <= sum_v b_2(v)T_(p+1)(t,v).
```

Every slack is coordinatewise nonincreasing in `b_2`. The smallest possible
row is `ell=max(0,-delta_s)`, and the composition vector of `Omega^2(S_s)`
is a profile-independent upper bound. Thus failure at `ell` excludes the
whole box. If `ell+delta_s=0`, any nonzero passing increment would force a
passing allowed coordinate unit. If no unit passes, the only remaining
candidate has `Q_3=0`, and exactness supplies the analogous
`Q_2 -> JQ_1` inequalities. This gives an exact necessary pair-level
decision at powers zero and one. Apply it to `A` and `A^op`.

## Exact closure

The exact dimension-23 arithmetic stage has 173,750 pair orbits representing
2,081,139 labeled pairs. The pair relay partitions them as

```text
left Betti capacity                         161,393
left terminal p=0,1                          11,843
left zero-Q_3 relay                              408
right Betti capacity                              63
right terminal p=0,1                              14
right zero-Q_3 relay                              22
not excluded                                       7.
```

Complete profile enumeration on all seven survivors gives only 32 profile
orbits. The old screen leaves 19 on six pairs. The maintained all-depth
profile relay closes all 19 on the left:

```text
terminal all-depth failure                         7
zero-Q_3 Q_2-to-Q_1 relay failure                 12
survivors                                          0.
```

The proof, exact counts, commands, and verification record are in
[`rank-three-dimension23-gldim3-pair-relay.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension23-gldim3-pair-relay.md).

## Audit

An independent implementation reproduced the maintained pair-relay status
on every one of the 78,782 dimension-22 and 173,750 dimension-23 pair
orbits. A deterministic unfiltered one-sixteenth dimension-23 sample
contained 124,953 profile orbits and 361 old survivors; every profile on a
pair excluded by the coarse relay was also excluded by the maintained
profile relay. The seven surviving pairs were exhaustively profiled, so the
sample is supporting safety and cost evidence rather than an extrapolation
used in the conclusion.

## Canonical implications

- Add the reusable pair-level relay as Claim 116.
- Add the complete dimension-23 closure as Claim 117.
- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 23.
- Apply the pair relay before any dimension-24 profile enumeration.

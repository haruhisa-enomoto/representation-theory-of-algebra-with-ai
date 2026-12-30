# Rank-two dimension-26 global-dimension-four exclusion

Date: 2026-07-24T19:14:29+09:00
Agent: codex, with independent census, symmetry, and terminal-tail audit by
`rank2_g4_independent_audit`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=26,       det C(A)=-1.
```

Then

```text
gldim(A)>4.
```

Together with Claims 95, 101, and 102, this makes the arbitrary-field
rank-two `gldim<=4` lane empty through dimension 26. This is a strict
bounded-global-dimension exclusion, not an infinite-global-dimension result.

## Terminal radical-tail obstruction

Claim 94 reduces a hypothetical algebra in this box to global dimension
exactly four. Claims 95 and 102 give strict opposite Loewy orders and the
terminal terms of the short simple's resolution. On either module side, let
`P_u` be the long projective and `P_v` the short one, and put

```text
a=C(u,u),       b=C(u,v),       r=dim Ext^1(S_v,S_u).
```

Minimality and exactness give an injection `Q_3 -> JQ_2`, whose restrictions
give

```text
J^tQ_3 -> J^(t+1)Q_2
```

for every `t`. At `t=2`, comparison of the long simple gives

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)),                 (1)
```

where `h_2(u)=dim J^2P_u/J^3P_u`. The unknown diagonal second-Ext
multiplicity cancels. The same necessary inequality applies to `A^op`.

## Exact dimension-26 census

There are ten labeled positive-entry determinant-minus-one Cartan matrices in
three orbits. Four labeled Cartans in one orbit support Claim-14 arrow
pairs. They give 64 labeled Cartan-arrow states and 16 state orbits.

Exact necessary radical-layer enumeration over those normalized states gives

```text
profiles                                            459
equal left/right projective Loewy lengths           126
same left- and right-long vertex                    165
quadratic-shift failure                             166
old-screen residuals                                  2.
```

All 126 Loewy ties occur on both module sides. Of the 166 quadratic
failures, six fail only the left bound and 160 fail both bounds.

The two residuals both have

```text
C=[[4,3],[11,8]],       arrows=(3,2),
```

and, omitting terminal zero layers, their source-indexed profiles are

```text
(3,2);(2,6);(5,1);(1,1);(3,0),
(3,2);(2,6);(6,1);(1,1);(2,0).
```

Both have left/right Loewy lengths `(6,5)` and `(5,6)`. The left instance
of (1) is an equality. On the opposite side,

```text
a=8,       b=3,       r=2,       h_2(u)=6,
```

so the right side minus the left side of (1) is

```text
5 - 9 = -4.
```

Equivalently, the full terminal-tail screen contains the coefficient-zero
constraint `0*z<=-4`. Both residuals therefore fail, and none remains.

The full labeled census has 1,836 profiles and 459 full profile orbits. The
normalized storage is already a complete orbit transversal. The two old
residual orbits represent eight labeled profiles, split into four left-tail
and four right-tail failures under opposition.

## Verification and implementation

The maintained computation independently enumerates Cartans, Claim-14 arrow
states, necessary radical-layer profiles, both old screen bounds, the full
terminal-tail constraints, and all vertex/opposition orbits. It records every
normalized profile and the complete two residual certificates.

- Program:
  [`rank-two-dimension26-gldim4-terminal-tail.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension26-gldim4-terminal-tail.py)
- Machine-readable result:
  `rank-two-dimension26-gldim4-terminal-tail.json`
- Maintained screen:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary
- Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension26-gldim4-terminal-tail.py \
  --jobs 3 \
  --output data/cartan-determinant-counterexample/rank-two-dimension26-gldim4-terminal-tail.json
```

The maintained run took 2.39 seconds internally. A separate implementation
reconstructed all aggregate counts and symmetries from atomic state records
and directly reevaluated both decisive `t=2` inequalities. The independent
pilot took 40.26 seconds end to end with peak process-tree RSS 233,300 KiB;
the larger figure includes fresh-process, memory-monitoring, and atomic-record
orchestration.

## Canonical implications

- Extend the arbitrary-field rank-two `gldim>4` boundary through dimension
  26.
- Any split-basic two-simple determinant-minus-one algebra of global
  dimension four has dimension at least 27.
- Use the full terminal-tail screen first at dimension 27; presentation
  enumeration is not yet indicated.

# Rank-two dimension-27 global-dimension-four exclusion

Date: 2026-07-24T19:43:17+09:00
Agent: codex, with independent enumeration, symmetry, implementation, and
terminal-tail audits by `rank2_g4_independent_audit` and `rank2_g4_theory`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=27,       det C(A)=-1.
```

Then

```text
gldim(A)>4.
```

Together with Claims 95, 101, 102, and 105, this makes the arbitrary-field
rank-two `gldim<=4` lane empty through dimension 27. This is a strict
bounded-global-dimension exclusion, not an infinite-global-dimension result.

## Structural obstruction

Claim 94 reduces a hypothetical algebra in this box to global dimension
exactly four. Claims 95 and 102 give strict opposite projective Loewy orders
and an injective terminal differential

```text
Q_3 -> JQ_2.
```

On either module side, let `P_u` be the long projective and `P_v` the short
one, and put

```text
a=C(u,u),       b=C(u,v),       r=dim Ext^1(S_v,S_u).
```

Restricting the terminal injection to radical tails and comparing the long
simple at depth two gives the necessary inequality

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)),                 (1)
```

where `h_2(u)=dim J^2P_u/J^3P_u`. The unknown diagonal second-Ext
multiplicity cancels. The same condition applies to `A^op`.

## Exact census

Dimension 27 has 16 labeled positive-entry determinant-minus-one Cartan
matrices in four orbits. Eight labeled Cartans in two orbits support the
Claim-14 arrow bounds. They give 88 labeled Cartan-arrow states and 22 state
orbits, all of size four.

Exact enumeration over the 22 normalized states gives

```text
necessary profiles                                1,142
equal left/right projective Loewy lengths           319
same left- and right-long vertex                    338
quadratic-shift failure                             482
old-screen residuals                                  3.
```

All 319 Loewy ties occur on both module sides. Among the quadratic failures,
ten fail only on the left, one only on the right, and 471 on both sides.

The three residuals all have

```text
C=[[5,3],[12,7]],       arrows=(3,2),
```

and, omitting terminal zero layers,

```text
H_1=(3,2), H_2=(3,5), H_3=(m,1), H_4=(1,1),
H_5=(9-m,0),            m=6,7,8.
```

For the direct algebra the long vertex is `u=0`, and

```text
a=5, b=3, r=2, h_2(u)=3:
left side of (1)=6,     right side of (1)=5.
```

For the opposite algebra the long vertex is `u=1`, and

```text
a=7, b=3, r=2, h_2(u)=5:
left side of (1)=8,     right side of (1)=5.
```

Thus every residual contains a coefficient-zero depth-two long-simple
constraint `0*z<=-1` directly and `0*z<=-3` oppositely. Either side already
excludes all three profiles.

The full labeled census has 4,568 profiles and 1,142 full profile orbits,
each of size four. The normalized storage is therefore a complete orbit
transversal. The three old residual orbits represent 12 labeled profiles.

## Verification and implementation

The maintained computation enumerates all Cartans, Claim-14 arrow states,
necessary radical-layer profiles, old screens, complete terminal-tail
constraints, and vertex/opposition orbits. It records every normalized
profile and all three residual certificates.

- Program:
  [`rank-two-dimension27-gldim4-terminal-tail.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension27-gldim4-terminal-tail.py)
- Machine-readable result:
  `rank-two-dimension27-gldim4-terminal-tail.json`
- Reusable screens:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Reusable profile enumerator:
  [`layers.py`](../../lib/cartan_rank_two/layers.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension27-gldim4-terminal-tail.py \
  --jobs 3 \
  --output data/cartan-determinant-counterexample/rank-two-dimension27-gldim4-terminal-tail.json
```

The maintained run took 0.51 seconds internally. Because the old
weak-composition Cartesian product became wasteful at dimension 27, the
reusable profile enumerator now assigns layers degree by degree and imposes
the same product-splitting inequalities immediately. Two independent audits
proved the pruning bijection and compared exact sorted outputs against the old
enumerator on exhaustive and randomized inputs. The focused regression suite
also covers the dimension-27 census, list-valued inputs, large radical cutoffs,
and nonintegral-input rejection.

Both independent audits reconstructed every one of the 1,142 profiles in exact
order, all status and orbit counts, and the three long-simple witnesses. Fresh
one-, two-, and three-worker runs agree on the mathematical payload.

## Canonical implications

- Extend the arbitrary-field rank-two `gldim>4` boundary through dimension
  27.
- Any split-basic two-simple determinant-minus-one algebra of global dimension
  four has dimension at least 28.
- Use the same exact screen first at dimension 28 before considering
  presentation enumeration.

# Rank-two dimension-28 global-dimension-four exclusion

Date: 2026-07-24T20:29:51+09:00
Agent: codex, with independent census, symmetry, implementation, and
terminal-tail audits by `rank2_d28_independent_audit` and
`rank2_d28_maintained_design`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=28,       det C(A)=-1.
```

Then

```text
gldim(A)>4.
```

Together with Claims 95, 101, 102, 105, and 106, this makes the
arbitrary-field split-basic rank-two `gldim<=4` lane empty through dimension
28. This is a strict bounded-global-dimension exclusion: it does not prove
infinite global dimension or address nonsplit algebras.

## Structural obstruction

Claim 14 bounds the possible arrow pairs. Claim 94 reduces a hypothetical
algebra in this box to global dimension exactly four. Claims 95 and 102 then
give strict opposite projective Loewy orders and the necessary terminal
injection

```text
Q_3 -> JQ_2
```

for the short simple, on both module sides. Restricting this injection to
radical tails gives `J^tQ_3 -> J^(t+1)Q_2`.

If `P_u` is the long projective, `P_v` the short projective, and

```text
a=C(u,u),       b=C(u,v),       r=dim Ext^1(S_v,S_u),
```

then the depth-two long-simple comparison gives the necessary inequality

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)),                 (1)
```

where `h_2(u)=dim J^2P_u/J^3P_u`. The diagonal second-Ext multiplicity
cancels. The same condition applies to `A^op`.

## Exact census

Dimension 28 has ten labeled positive-entry determinant-minus-one Cartan
matrices in three orbits. Six labeled Cartans in two orbits support the
Claim-14 arrow bounds. They give 86 labeled Cartan-arrow states and 24 state
orbits: five of size two and nineteen of size four.

The authoritative census directly enumerates every one of the 86 labeled
states:

```text
labeled necessary profiles                        17,150
full profile orbits                                4,708
orbit sizes: 2 / 4                             841 / 3,867.
```

The orbit-level old-screen partition is

```text
equal left/right projective Loewy lengths           1,675
same left- and right-long vertex                     1,626
quadratic-shift failure                              1,405
old-screen residuals                                     2.
```

For efficient storage the maintained computation evaluates 5,612 profiles
over 24 canonical states. This is not an orbit transversal: 3,804 profile
orbits occur once and 904 occur twice because five states have a nontrivial
stabilizer. The program therefore separately enumerates all labeled states
and asserts exact equality with the symmetry expansion. The independent
enumerator reproduces this equality and the stabilizer count.

Both residual orbits have

```text
C=[[6,7],[7,8]],       arrows=(2,3),
H_1=(2,3), H_2=(4,6), H_4=(1,1),
```

and, omitting terminal zero layers,

```text
(H_3,H_5)=((3,4),(2,0))  or  ((4,4),(1,0)).
```

On the direct side the long vertex is `u=0` and

```text
(a,b,r,h_2(u))=(6,7,3,4).
```

Thus (1) reads `28<=10`. Equivalently, if the remaining diagonal
second-Ext multiplicity is `z`, the radical-tail comparison is

```text
Q_2=P_0^10 + P_1^z,       Q_3=P_1^(7+z),
4(7+z) <= 10+4z,
```

which is the coefficient-zero contradiction `0*z<=-18`.

For the opposite algebra the long vertex is `u=1` and

```text
(a,b,r,h_2(u))=(8,7,3,6).
```

Now (1) reads `36<=10`; the full comparison is

```text
Q_2=P_1^10 + P_0^z,       Q_3=P_0^(9+z),
4(9+z) <= 10+4z,
```

or `0*z<=-26`. Both sides therefore exclude both residual profile orbits.
The two orbits represent eight labeled residuals, all of which fail both
terminal-tail screens.

## Verification and implementation

The maintained program enumerates all Cartans, arrow states, necessary
radical profiles, screen outcomes, terminal-tail constraints, and full
vertex/opposition orbits. It records every canonical-state profile and the
complete residual certificates.

- Program:
  [`rank-two-dimension28-gldim4-terminal-tail.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension28-gldim4-terminal-tail.py)
- Machine-readable result:
  `rank-two-dimension28-gldim4-terminal-tail.json`
- Reusable terminal screens:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Reusable profile enumerator:
  [`layers.py`](../../lib/cartan_rank_two/layers.py)
- Reusable symmetry boundary:
  [`frontier.py`](../../lib/cartan_rank_two/frontier.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension28-gldim4-terminal-tail.py \
  --jobs 3 \
  --output data/cartan-determinant-counterexample/rank-two-dimension28-gldim4-terminal-tail.json
```

The recorded run took 8.05 seconds internally. A separate implementation
directly reproduced all Cartan, state, profile, orbit, stabilizer, screen, and
terminal-constraint counts, including both decisive inequalities. Focused
tests cover the symmetry action, stabilizer cases, profile validation, and the
dimension-28 terminal witnesses.

## Canonical implications

- Extend the arbitrary-field split-basic rank-two `gldim>4` boundary through
  dimension 28.
- Any split-basic two-simple determinant-minus-one algebra of global dimension
  four has dimension at least 29.
- Dimension 29 is the next rank-two bounded-global-dimension-four target.

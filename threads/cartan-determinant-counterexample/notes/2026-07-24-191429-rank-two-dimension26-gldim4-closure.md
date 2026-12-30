# Rank-two dimension-26 global-dimension-four closure

Date: 2026-07-24T19:14:29+09:00
Agent: codex, with independent census, symmetry, and terminal-tail audit by
`rank2_g4_independent_audit`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Conclusion

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules, `dim_k A=26`, and `det C(A)=-1`. Then

```text
gldim(A)>4.
```

This extends the Claims 95, 101, and 102 boundary through dimension 26.

## Structural input

Claim 94 already proves `gldim(A)>3`, so a hypothetical algebra with
`gldim(A)<=4` has global dimension exactly four. Claim 95 gives strict
opposite left/right projective Loewy orders. On either module side, write
`P_u` for the unique long projective and `P_v` for the short one, and set

```text
a=C(u,u),       b=C(u,v),       r=dim Ext^1(S_v,S_u).
```

The short simple has terminal terms

```text
Q_2=P_u^(b+r) direct-sum P_v^y,
Q_3=P_v^(a+1+y),
```

where `y` is the diagonal second-Ext multiplicity. The terminal differential
is injective with image in `JQ_2`, so for every `t>=0`,

```text
J^tQ_3 -> J^(t+1)Q_2
```

is injective. Comparing the long simple at `t=2` gives the Claim-102
inequality

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)),                 (*)
```

where `h_2(u)=dim J^2P_u/J^3P_u`. The coefficient of `y` cancels. This uses
only actual radical composition multiplicities and is valid over every
field with arbitrary filtered higher relation tails.

## Exact arithmetic

Direct positive-entry determinant arithmetic gives ten labeled Cartan
matrices in three orbits, of sizes two, four, and four. Four labeled Cartans
in one orbit support the Claim-14 necessary arrow pairs. They give 64 labeled
states and 16 state orbits, all of size four. The normalized representative
Cartan is

```text
C=[[4,3],[11,8]],
```

with arrow pairs `(p,q)` for `p=3,...,10` and `q=1,2`.

The exact per-state profile counts are

| Arrows | Profiles | Loewy tie | Same long | Quadratic fail | Residual |
|---:|---:|---:|---:|---:|---:|
| `(3,1)` | 16 | 0 | 9 | 7 | 0 |
| `(3,2)` | 9 | 0 | 3 | 4 | 2 |
| `(4,1)` | 72 | 17 | 28 | 27 | 0 |
| `(4,2)` | 25 | 4 | 5 | 16 | 0 |
| `(5,1)` | 91 | 31 | 34 | 26 | 0 |
| `(5,2)` | 25 | 4 | 5 | 16 | 0 |
| `(6,1)` | 68 | 23 | 25 | 20 | 0 |
| `(6,2)` | 21 | 4 | 5 | 12 | 0 |
| `(7,1)` | 44 | 16 | 17 | 11 | 0 |
| `(7,2)` | 17 | 4 | 5 | 8 | 0 |
| `(8,1)` | 24 | 8 | 9 | 7 | 0 |
| `(8,2)` | 15 | 4 | 5 | 6 | 0 |
| `(9,1)` | 12 | 4 | 5 | 3 | 0 |
| `(9,2)` | 11 | 4 | 5 | 2 | 0 |
| `(10,1)` | 4 | 1 | 2 | 1 | 0 |
| `(10,2)` | 5 | 2 | 3 | 0 | 0 |
| **Total** | **459** | **126** | **165** | **166** | **2** |

Every Loewy tie is a tie on both module sides. Six quadratic failures occur
only on the left side and 160 occur on both.

## The two residuals

Both old-screen residuals occur at arrows `(3,2)`, with profile indices five
and six:

```text
p5: (3,2);(2,6);(5,1);(1,1);(3,0),
p6: (3,2);(2,6);(6,1);(1,1);(2,0).
```

Terminal zero layers are omitted. Both have direct/opposite Loewy lengths
`(6,5)` and `(5,6)`. Their direct quadratic slacks are zero, and the direct
full tail interval for `y` is exactly `[0,0]`.

For the opposite algebra the long vertex is `u=1`, and

```text
a=8,       b=3,       r=2,       h_2(u)=6.
```

The two sides of `(*)` are

```text
(a+1)(b-r)=9,
(b+r)(a-1-h_2(u))=5.
```

Thus both profiles have slack `-4`. In the maintained full tail system this
is the coefficient-zero constraint

```text
0*y <= -4.
```

Both profiles have status `right_terminal_tail_failed`, leaving zero
residuals.

## Symmetry and verification

The 459 normalized profiles form 459 distinct full profile orbits, each of
size four, and cover 1,836 labeled profiles. The two old residuals are two
distinct full orbits representing eight labeled profiles. Under opposition,
four labeled objects fail the left tail and four fail the right tail.

The maintained computation records all profiles, screens, and orbit counts.
A separate standard-library implementation directly re-enumerated the
Cartans and arrow inequalities, rebuilt every aggregate from 16 atomic state
files, checked all profile budgets and product-splitting bounds, and directly
reevaluated both decisive inequalities. All counts and witnesses agree.

- Program:
  [`rank-two-dimension26-gldim4-terminal-tail.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension26-gldim4-terminal-tail.py)
- Certificate:
  `rank-two-dimension26-gldim4-terminal-tail.json`
- Reusable screen:
  [`gldim_four.py`](../../../lib/cartan_rank_two/gldim_four.py)

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension26-gldim4-terminal-tail.py \
  --jobs 3 \
  --output data/cartan-determinant-counterexample/rank-two-dimension26-gldim4-terminal-tail.json
```

The maintained run used deterministic integer arithmetic under Python
`3.12.11`; no QPA computation was required. A focused regression test stores
the direct interval `[0,0]` and the opposite coefficient-zero `-4` witness.

## Canonical implications

- Add Claim 105.
- Extend the arbitrary-field rank-two `gldim>4` boundary through dimension
  26.
- Move the next rank-two `G=4` numerical target to dimension 27.

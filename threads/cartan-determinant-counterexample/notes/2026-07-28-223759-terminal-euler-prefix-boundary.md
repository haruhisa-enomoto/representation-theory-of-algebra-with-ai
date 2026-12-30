# Terminal Euler-prefix inequalities and their exact boundary

Date: 2026-07-28T22:37:59+09:00
Agent: codex
Status: proved/agent

## Outcome

Claim 44's terminal Ext diamond gives a clean Euler-prefix identity. In
global dimension five with opposite left/right Loewy orders, it forces a
large cross degree-two Betti number and two Cartan inequalities. These
constraints are already implied by Route 1's coupled Ext and
second-syzygy systems, remove no present D29/G6 survivor, and do not close
rank two.

An exact formal determinant-`-1` package satisfies the terminal diamond,
Euler identity, two-sided Grothendieck positivity, and all terminal relay
inequalities. It fails only Claim 43's deeper filtered second-syzygy split.
Thus a terminal-only strengthening is exhausted unless it imports genuinely
new multiplication or filtered-syzygy structure.

## Euler-prefix theorem

Let `A` be a nonsemisimple split-basic rank-two algebra of finite global
dimension `g` and `det C(A)=-1`. Use Claim 44's notation: `l` and `r` are
the shorter left and right projective indices, `t=1-l`, `s=1-r`, and

```text
E_n(i,j)=dim Ext_A^n(S_i,S_j).
```

The terminal diamond gives

```text
E_g(s,t)=E_(g-1)(s,t)=0,
z=E_(g-2)(s,t)>0.
```

Put

```text
P_(g-3)(s,t)=sum_(n=0)^(g-3) (-1)^n E_n(s,t).
```

Splitting the Euler identity at degree `g-2` gives

```text
(C^(-T))_(s,t)=P_(g-3)(s,t)+(-1)^g z.               (1)
```

If `r=l`, then `s=t`; writing
`delta=-(C^(-T))_(s,s)>0`,

```text
P_(g-3)(s,s)=-delta-(-1)^g z.                       (2)
```

If `r!=l`, then `(s,t)=(l,r)`; writing
`h=(C^(-T))_(l,r)=C_(r,l)>0`,

```text
P_(g-3)(l,r)=h-(-1)^g z.                            (3)
```

Thus a same-order even terminal corner or an opposite-order odd terminal
corner forces a strict earlier alternating surplus.

## Global dimension five

Assume `g=5` and `r!=l`. Put

```text
p=E_1(l,r),       beta=E_2(l,r),       h=C_(r,l).
```

Equation (3) becomes

```text
beta=h+p+z.                                         (4)
```

The top multiplicity `beta` is bounded by the total `S_r` composition
multiplicity in `Omega^2(S_l)` and, after Ext transposition, by the
corresponding right second syzygy. Therefore

```text
beta <= p C_(r,r)-h,
beta <= p C_(l,l)-h.
```

Substituting (4) yields

```text
p(C_(l,l)-1)>=2h+z,
p(C_(r,r)-1)>=2h+z.                                 (5)
```

In the determinant-minus-one branch, `h>=p+1`; hence both displayed
diagonal entries are at least four, and at least five when `p=2`.

For `g=4`, (2) excludes matching Loewy orders and recovers the orientation
already contained in Claim 44's evidence.

## Formal barrier

Consider

```text
C=[[4,7],[7,12]],       det C=-1,
C^(-T)=[[-12,7],[7,-4]]
```

and the formal Betti matrices

```text
B_0=[[ 1,0],[ 0,1]],
B_1=[[ 0,2],[ 5,0]],
B_2=[[ 6,1],[13,1]],
B_3=[[20,0],[ 1,7]],
B_4=[[ 1,9],[ 0,1]],
B_5=[[ 0,1],[ 0,0]].
```

They satisfy

```text
sum_(n=0)^5 (-1)^n B_n=C^(-T)
```

and the terminal diamond with all four mandatory terminal entries equal to
one. The source-indexed radical layers

```text
(2,5),(1,8),(2,1),(1,2),(2,1),(1,1),(1,0)
```

reproduce `C`, satisfy the product-splitting layer inequalities, have
opposite left/right Loewy orders, and satisfy all four quantitative terminal
relay inequalities. The alternating syzygy composition matrices derived
from the `B_n` are nonnegative on both module sides and dominate their
corresponding Betti tops.

This package is not asserted to be an algebra or a resolution. It proves the
logical boundary: determinant sign, the terminal diamond, Euler, total
syzygy positivity, and terminal relay do not alone contradict one another.
The current Route-1 replay of its profile `D30-S016-(2,5)-P3` closes only by
Claim 43's filtered second-syzygy split.

## Current diagnostic

After the saturation-relay screen, the complete D29/G6 one/two-arrow cover
has:

```text
g=5 with matching Loewy order:       3 profiles
g=6 with opposite Loewy order:     147 profiles
g=6 with matching Loewy order:      38 profiles
```

The three `g=5` profiles are also among the `g=6` matching-order profiles,
so the profile count remains 185. Inequality (5) therefore removes none.

The repository QPA preflight passed against the source-faithful Rust port at
commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`. A known determinant-one
global-dimension-four algebra reproduced the terminal indices and confirms
that the determinant-minus-one hypothesis in the orientation corollary is
essential.

## Canonical implications

- Keep the Euler-prefix theorem as evidence attached to Claim 44; it does
  not merit a separate catalog entry.
- Do not add a redundant runner screen for (5), since the coupled Route-1
  system already implies it.
- Treat terminal Euler/relay alone as exhausted. A viable continuation must
  strengthen the internal filtered second syzygy or use multiplication data.

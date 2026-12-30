Date: 2026-08-11T21:00:09+09:00
Agent: codex
Type: theory

# Trivariate q-Gandhi theorem for linear-A pretorsion theories

## Status and statement

Let `A=k(1->2->...->n)` over an arbitrary field.  Write `M[a,d]` for the
interval module supported on `[a,d]`.  For a pretorsion theory `(T,F)`, define

```text
b(T) = #{a : M[a,n] lies in T}.
```

Use the alpha/beta coordinates of `pretorsion-partner:46`: `T=T_beta` has
`M[a,d] in T` exactly when `d<=beta_a`, and `F=F_alpha` has `M[a,d] in F`
exactly when `a>=alpha_d`.  Define an event at column `d` by

```text
epsilon_d(T,F)=1
```

exactly when

```text
alpha_d=d+1,  beta_d>=d,  and beta_a != d-1 for every a<d,
```

and put `e(T,F)=sum_d epsilon_d(T,F)`.  Then the natural trivariate
pretorsion polynomial

```text
G_n(x,y,q) = sum_((T,F) in PT(A))
             x^b(T) y^e(T,F) q^|T intersect F|
```

is the Han--Zeng trivariate q-Gandhi polynomial

```text
G_n(x,y,q)=D_(n+1)(x,y,q).                         (GQ-A)
```

Here `D_1=1` and

```text
D_m = Delta_q(x^2 D_(m-1)) + (y-1)xD_(m-1),
Delta_q f(x) = (f(1+qx)-f(x))/(1+(q-1)x).
```

The representation-theoretic identity is `proved/agent`, conditional only on
the proved/agent alpha/beta pair criterion in `pretorsion-partner:46`.  The
definition and named combinatorial interpretations of `D_m` are
`proved/literature`: Han--Zeng, *q-Polynomes de Gandhi et statistique de
Denert*, Discrete Mathematics 205 (1999), 119--143, recurrence at extracted
lines 65--100 and pistol interpretation at lines 812--896.

In particular, for

```text
H_n(q)=sum_((T,F) in PT(A)) q^|T intersect F|,
```

one has the exact all-rank identification

```text
H_n(q)=B_(n+1)(1,q),
```

where `B_m(x,q)=D_m(x,1,q)` is the first-kind q-Gandhi polynomial.  This is
not an OEIS match: the recurrence, the terminal `x` statistic, and the
trivariate `y` refinement all agree.

## Alpha/beta column weights

For fixed `beta`, put

```text
E_d={a<=d : beta_a>=d},
s_d=min({a : beta_a=d-1}, default n+1).
```

The alpha/beta criterion says that the allowed values in column `d` are

```text
alpha_d=1, or alpha_d=e+1 with e in E_d and e<=s_d.
```

The contribution of column `d` to the middle has size

```text
|E_d|                         if alpha_d=1,
#{a in E_d : a>e}             if alpha_d=e+1.       (1)
```

Thus the fixed-`beta` weight factors over columns.  This already gives a
direct finite product for `H_n(q)`, but the useful structure appears after
scanning columns and retaining only the number of alive rows.

## Alive-row transfer

Suppose there are `k` old alive rows just before column `d`.  Let `[r]_q` mean
`1+q+...+q^(r-1)`.  The possible transitions are as follows.

1. No old row dies.  If the newborn row is alive, the new state is `k+1` and
   the local weight is `[k+2]_q`; if it is born dead, the state is `k` and the
   weight is `[k+1]_q`.
2. Let the least dying old row have rank `j` among the alive rows, and choose
   `t` further dying rows above it.  There are `binom(k-j,t)` choices.  If the
   newborn is dead, the new state is `k-1-t` and the weight is
   `q^(k-j-t)[j]_q`; if it is alive, the state is `k-t` and the weight is
   `q^(k-j-t+1)[j]_q`.

Therefore the transfer image of the state monomial `x^k` is

```text
F_k(x,q)
 = x^(k+1)[k+2]_q + x^k[k+1]_q
   + sum_(1<=j<=k) sum_(0<=t<=k-j) binom(k-j,t)
       q^(k-j-t)[j]_q (x^(k-1-t)+q x^(k-t)).        (2)
```

Set `u=1+qx`.  Direct regrouping in (2), using Pascal's identity and
`[r+1]_q=1+q[r]_q`, gives

```text
F_0=1+(1+q)x,
F_k=uF_(k-1)+x^(k+1).                              (3)
```

On the other hand, if `K_k=Delta_q(x^(k+2))`, then

```text
K_k=(u^(k+2)-x^(k+2))/(u-x)
   =uK_(k-1)+x^(k+1),
K_0=u+x=1+(1+q)x.                                  (4)
```

Equations (3)--(4) prove

```text
F_k(x,q)=Delta_q(x^(k+2)).                         (5)
```

By linearity, the complete one-column transfer is consequently

```text
f(x) |-> Delta_q(x^2 f(x)).                        (6)
```

Starting with the empty path in state `1` and applying (6) `n` times gives
`B_(n+1)(x,q)`.  At the terminal column the alive-state exponent is exactly
`b(T)`, while (1) shows that the q-degree is exactly `|T intersect F|`.

## The y statistic

In the first transition of the preceding list, the constant term of
`[k+2]_q` is a distinguished branch: no old row dies, the newborn is alive,
and one chooses `alpha_d=d+1`.  This is precisely `epsilon_d=1`, and its
middle-column contribution is zero.  Giving that one branch weight `y`
instead of `1` changes (6) by exactly `(y-1)xf`.  Hence the trivariate
transfer is

```text
f(x) |-> Delta_q(x^2 f(x))+(y-1)xf(x),             (7)
```

which is Han--Zeng's defining recurrence for `D_(n+1)`.  This proves GQ-A.

Han--Zeng's Theorem 11 therefore supplies an exact equidistribution with
surjective pistols:

```text
G_n(x,y,q)
 = sum_(f in P_(n+1))
     x^max(f) y^fnd(f) q^((n+1)^2-den(f)).         (8)
```

Thus all three polynomial variables now have module-theoretic meanings.  A
direct bijection realizing (8), rather than equality through the common
recurrence, remains open.

## First consequences

- `H_n(0)=Cat_(n+1)`: zero middle is exactly the torsion-pair case.
- `H_n(1)=#PT(kA_n)=|G_(2n+4)|`, the unsigned Genocchi number.
- `deg H_n=n(n+1)/2`, and the leading coefficient is one, from the unique
  pair with middle `mod A`.
- The coefficient sequence of `H_n(q)` is log-concave for every `n<=12` by
  exact transfer computation.  No proof is presently known, so this remains
  only a rank-shape conjecture.

The exact coefficients, recurrence checks, and regeneration command are in

```text
experiments/type-a-pretorsion-combinatorics/middle_graded_linear_a.py
data/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.json
results/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.md
```

The transfer was computed through `n=12`; the independent fixed-`beta`
product was checked through `n=6`.

## A second-kind q-Gandhi conjecture for image-closed subcategories

Setting `y=0` in GQ-A proves

```text
C_(n+1)(1,q)
 = sum_((T,F): e(T,F)=0) q^|T intersect F|,         (9)
```

where `C_m(x,q)=D_m(x,0,q)` is the second-kind q-Gandhi polynomial.  Exact
enumeration gives the more surprising equality

```text
R_I(kA_n;q) ?= C_(n+1)(1,q),                       (GQ-II)
```

for every `n<=5`.  This is `open` in all ranks.  Its specialization at `q=1`
is the known median-Genocchi count of image-closed interval collections; the
content is the rank statistic.

The tempting fiberwise explanation is false.  Event-free pairs do not choose
one representative in every fixed-middle fiber:

| n | image-closed middles | middles not hit | middles hit more than once | maximum multiplicity |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 0 | 1 |
| 2 | 8 | 2 | 2 | 2 |
| 3 | 56 | 26 | 14 | 5 |
| 4 | 608 | 362 | 134 | 14 |
| 5 | 9440 | 6386 | 1814 | 42 |

Nevertheless the two rank distributions agree exactly in this scope.  Hence
GQ-II requires a genuine rank-preserving equidistribution or a second
recurrence, not a canonical section of the middle map.

Pilaud's size-preserving plumbing/Bruhat model for intersection-closed
interval collections (`image-closed:53`) gives a plausible route: translate
the size of an image-closed subcategory into the complementary length of its
Yoshi permutation, then compare that statistic with the Han--Zeng pistol or
Denert statistic in (9).  No such statistic-preserving bridge is established
here.

## Canonical implications

1. Replace the GEN-q search by theorem GQ-A and a direct-bijection problem.
2. Promote GQ-II to the leading numerical conjecture relating image-closed
   subcategories and pretorsion theories in equioriented type A.
3. Record the event-free fiber-section explanation as refuted already in
   `A_2`; future proofs must be global or recursively equidistributive.
4. Retain log-concavity only as exact evidence through `n<=12`, not as a
   theorem.

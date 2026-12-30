# Positive second-order Genocchi core by arch flattening

Date: 2026-08-13T11:38:12+09:00
Agent: codex
Type: proof
Strand: QNEG

## Summary

Let `P_(2r)(q)` be the edge-rank polynomial of path-edge-free terrain graphs
on `[2r]`, and let

```text
C_r(q)=q^(r-1)B_(r-1)(1,q^2)
```

be the rank polynomial of the canonical sparse lifts of right-covered terrain
graphs.  The integral second-order expansion proved previously is in fact
positive in every rank:

```text
P_(2r)(q)=C_r(q)+(1+q)C_r'(q)+(1+q)^2D_r(q),
D_r(q) in N[q]                                           (1)
```

for every `r>=1`.

The proof uses the contracted Motzkin model.  Its only apparent negative term
is indexed by a canonical Dyck path with one marked down-step.  Flatten the
marked step together with its matching up-step into two level steps and lower
the enclosed arch by one.  This is an injection into the two-level Motzkin
paths.  Special coefficient inequalities for the paired q-Gandhi weights show
that the image path dominates the negative marked-path weight.  This gives a
positive remainder, not just divisibility or evaluation at `q=-1`.

Status: `proved/agent`.

## 1. Local weights

Put `H=1+q`, `s=q^2`, and

```text
c_i=[ceil(i/2)]_s,   c_0=0,
gamma_i=q c_i c_(i+1),   gamma_0=0.
```

The contracted second-kind weights are

```text
a_(2j-1)=[2j-1]_q[j]_s,
a_(2j)=[j]_s[2j+1]_q,
kappa_i=q a_i a_(i+1).
```

They satisfy the useful exact identity

```text
a_i=c_i+H gamma_(i-1).                                (2)
```

Consequently

```text
kappa_i=gamma_i+H p_i+H^2 r_i,                        (3)
p_i=q(gamma_(i-1)c_(i+1)+c_i gamma_i),
r_i=q gamma_(i-1)gamma_i,
```

and all three displayed weights have nonnegative coefficients.

### Lemma 1.1: the local correction

For every `i>=1`, there is a polynomial `U_i(s) in N[s]` such that

```text
p_i-gamma_i'=H(q-1)U_i(q^2),                          (4)
a_i(q)^2-U_i(q^2) in N[q].                            (5)
```

Here the prime is formal differentiation in `q`.

### Proof

Write `F_i(s)=c_i c_(i+1)`, so that `gamma_i=qF_i(s)`.  Equation (3) gives

```text
p_i=sF_i(s)(c_(i-1)+c_i),
gamma_i'=F_i(s)+2sF_i'(s).
```

Their difference vanishes at `s=1`, and hence

```text
U_i(s)=
 {sF_i(c_(i-1)+c_i)-F_i-2sF_i'}/{s-1}.               (6)
```

For coefficient positivity, define

```text
V_j(s)=sum_(k=0)^(2j-2) min(k+1,2j-1-k)^2 s^k,
W_j(s)=sum_(k=0)^(2j-2)
       binom(min(k,2j-2-k)+2,2)s^k.
```

Direct coefficient extraction from (6) gives

```text
U_(2j-1)(s)=[j]_s V_j(s),
U_(2j)(s)=(1+2s+2s^2+...+2s^j)W_j(s).                (7)
```

Thus `U_i` is positive.  It remains to prove (5).  Let `Even(f)(s)` denote
the polynomial whose `s^k` coefficient is the `q^(2k)` coefficient of `f`.
For odd index one obtains

```text
Even(a_(2j-1)^2)-U_(2j-1)=s^j[j]_s R_j(s),           (8)
```

where, for `j>=2`, the coefficients of `R_j` are

```text
[s^k]R_j = (k+1)(4j-5-3k)       for 0<=k<=j-2,
          = (2j-2-k)^2           for j-1<=k<=2j-3.
```

For `j=1`, the right side of (8) is zero.  Every displayed coefficient is
nonnegative.

For even index,

```text
Even(a_(2j)^2)-U_(2j)=s^j S_j(s).                    (9)
```

Put `b_(j,k)=[s^k]S_j`.  Its nonzero range is described by the following
three positive formulas.  For `0<=k<=j-1`,

```text
b_(j,k)=(k+1)^2(2j-k-1).                             (10)
```

For `j<=k<=2j`, put `m=k-j` and `rho=2j-k`; then

```text
b_(j,k)=rho+8binom(rho,2)+6binom(rho,3)
        +4m rho+8m binom(rho,2)
        +binom(m,2)+4rho binom(m,2)+2binom(m,3).      (11)
```

Finally, for `2j+1<=k<=3j-2`,

```text
b_(j,k)=sum_(ell=1)^(3j-k-1) ell^2.                  (12)
```

Equations (8)--(12) prove nonnegativity of every even coefficient after
subtracting `U_i(q^2)`.  The odd coefficients of `a_i^2` are untouched and
nonnegative, proving (5).  `square`

Two further monotonicities will be used below.  Formula (2) gives
`a_i>=c_i` coefficientwise, while the parity formulas for `a_i` give

```text
a_i>=c_(i+1).                                        (13)
```

For odd `i`, the latter follows after factoring `[ceil(i/2)]_s`; for even
`i=2j`, use

```text
[2j+1]_q=(1+q)[j]_s+s^j
```

and subtract `[j+1]_s`.  It follows from (13) that

```text
kappa_i>=gamma_i,
kappa_(i-1)>=gamma_i   for i>=2.                     (14)
```

## 2. Separating the unique negative family

Put `n=r-1`.  By the paired S-fraction contraction, `P_(2r)` is the weight
sum of Motzkin excursions of length `2n` with

```text
up from height h:       1,
level at height h:      H a_(h+1),
down from height i:     kappa_i.                     (15)
```

An even-length excursion has an even number of level steps.  Hence the sum
of paths with at least one level step is `H^2 L_n`, where
`L_n in N[q]`.  Write `L_n=L_n^(2)+L_n^(>=4)` according as the path has
exactly two or at least four level steps; both summands are positive after
division by `H^2`.

The level-free paths are Dyck paths.  Expanding every down weight by (3)
gives

```text
M_n^(0)=C_r+H Q_n+H^2 R_n,    R_n in N[q],           (16)
```

where `Q_n` is the sum over canonical Dyck paths with one marked down-step,
using `p_i` at a marked step of height `i` and `gamma` at every other down
step.  Formal differentiation of the canonical Dyck-path sum gives the same
marked sum with `gamma_i'` in place of `p_i`.  Lemma 1.1 therefore gives

```text
Q_n-C_r'=H(q-1)S_n,                                  (17)
```

where

```text
S_n=sum_(pi,d) U_(height(d))(q^2)
                 product_(e!=d) gamma_(height(e))    (18)
```

is positive and `(pi,d)` runs over Dyck paths with one marked down-step.
Combining (16)--(18), the second quotient in (1) is

```text
D_r=L_n+R_n+(q-1)S_n.                                (19)
```

Thus the only negative contribution is the copy `-S_n`.

## 3. Arch flattening

Take a marked Dyck path `(pi,d)` in (18).  Suppose that `d` descends from
height `i` to `i-1`, and let `u` be its matching up-step.  The factor between
`u` and `d` stays weakly above height `i`.  Replace `u` and `d` by level steps
at height `i-1`; the enclosed factor is thereby lowered by one.  Denote the
resulting Motzkin path by `Phi(pi,d)`.

The image has exactly two level steps, at the same height, and the segment
between them stays weakly above that height.  Conversely, replacing those
two level steps by an up-step and a down-step raises the intervening segment
and recovers `(pi,d)`.  Since the image has only two level steps, they are
unique.  Thus

```text
Phi:{marked canonical Dyck paths}->
    {two-level Motzkin paths}
```

is injective.

After division by `H^2`, the two new level steps contribute `a_i^2`.
Every down-step outside the flattened arch changes from canonical weight
`gamma_j` to `kappa_j`.  Every down-step inside the arch descends one level,
so its new weight is `kappa_(j-1)` instead of `gamma_j`.  Lemma 1.1 and (14)
give, coefficientwise,

```text
a_i^2>=U_i(q^2),
kappa_j>=gamma_j,
kappa_(j-1)>=gamma_j.
```

Hence the weight of `Phi(pi,d)` in `L_n^(2)` dominates the weight of
`(pi,d)` in `S_n`.  Injectivity now yields

```text
L_n^(2)-S_n in N[q].                                 (20)
```

Finally, (19) can be regrouped as

```text
D_r=(L_n^(2)-S_n)+L_n^(>=4)+R_n+qS_n.                (21)
```

Every summand in (21) has nonnegative coefficients.  This proves (1) for all
`r`.  `square`

As a first-order corollary, the canonical-core complement also has an
all-rank positive quotient:

```text
{P_(2r)-C_r}/(1+q)=C_r'+(1+q)D_r in N[q].           (22)
```

Thus the previously bounded positive half-cancellation polynomial is settled
in all ranks, although an actual one-edge matching on terrain graphs remains
open.

## 4. Interpretation and remaining object-level problem

The proof supplies a positive weighted combinatorial model for the second
quotient.  It also explains the derivative term: it is the first correction
obtained by marking one canonical Genocchi down-step, and the apparent
negative half of its local correction is absorbed by flattening the marked
arch into the first available pair of level steps.

This does not yet partition the terrain graphs themselves into points, edges,
and squares.  The existing embedded terrain partitions for `r=2,3` remain
stronger at object level.  What is now proved in every rank is the complete
coefficientwise positivity statement which such a cubical filtration would
imply.

## Canonical implications

- Strengthen Claim 24 from an integral congruence to
  `D_r(q) in N[q]` for every rank.
- Replace the bounded `r<=20` positivity evidence in the current theory map
  by the all-rank arch-flattening theorem.
- Upgrade the positive canonical-core half-cancellation polynomial from its
  bounded verification to all ranks.
- Retain the literal point/edge/square terrain partition as an open
  object-level refinement, not as the source of polynomial positivity.

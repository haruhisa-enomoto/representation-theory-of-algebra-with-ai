Date: 2026-08-12T04:29:14+09:00
Agent: codex
Type: theory

# Two-sided exponential boundary law and exact second low layer

## Statement

Write

```text
H_n(q)=sum_(j=0)^N h_(n,j)q^j,
N=binom(n+1,2),
L_(n,k)=h_(n,k),
R_(n,k)=h_(n,N-k).
```

The second low-middle layer has the exact all-rank formula

```text
L_(n,2)=(n+6)/2 binom(2n+4,n-2)                  (n>=2).        (1)
```

Together with Claim 14's first layer,

```text
L_(n,0)=Cat_(n+1),
L_(n,1)=binom(2n+3,n-1),                          (2)
```

this gives single-product formulas for the first three low-middle
coefficients.

More generally, Claims 7 and 14 imply a common exponential boundary law.
Define the reversed polynomial

```text
Hhat_n(u)=sum_(k=0)^N R_(n,k)u^k=u^N H_n(u^(-1)).
```

Then, coefficientwise in the formal variable `u`,

```text
H_n(u/n)/Cat_(n+1)  -> exp(2u),
Hhat_n(u/n)         -> exp(2u).                   (3)
```

Thus the Catalan-normalized sparse edge and the monic dense edge have the
same Poisson-type scaling limit, despite base coefficients `Cat_(n+1)` and
one.

For the actual q-coefficients this gives a two-sided shape theorem.  For
every fixed `k>=1`,

```text
L_(n,k)^2/(L_(n,k-1)L_(n,k+1)) -> (k+1)/k,
R_(n,k)^2/(R_(n,k-1)R_(n,k+1)) -> (k+1)/k.        (4)
```

In particular, every fixed-width window at both ends of the actual rank
sequence is strictly log-concave for all sufficiently large `n`.

The exact formula (1) is `proved/agent`; the limits (3)--(4) are proved
consequences of the independent all-rank Claims 7 and 14.  The
representation-theoretic formulation retains Claim 1's conditionality.

## 1. Extraction of the second coefficient

Claim 14 gives, with `C=C(t)`,

```text
G_2(t):=sum_(m>=0)[q^2]B_m(1,q)t^m
       =C^3(C-1)^3(7-3C)/(2-C)^3.                (5)
```

Put `w=C-1`; then `w=t(1+w)^2`.  Lagrange inversion applied to (5) gives

```text
[t^m]G_2(t)
 =1/m [w^(m-1)] d/dw(
    ((1+w)^3w^3(4-3w)/(1-w)^3)) (1+w)^(2m)
 = (m+5)/2 binom(2m+2,m-3),                       (6)
```

with the value interpreted as zero for `m<3`.  Since
`H_n(q)=B_(n+1)(1,q)`, substituting `m=n+1` proves (1).

The first low coefficient has a direct marked-Dyck interpretation.  At
q-order one, an up step ending at height one has zero available marks, one
ending at height two has one mark, and one ending at height at least three
has two marks.  Summing these marked Dyck paths is Claim 14's generating
function `G_1`; Lagrange inversion gives the binomial formula in (2).

## 2. The common endpoint limit

For fixed `k`, Claim 14 says

```text
L_(n,k)/Cat_(n+1)
 ~(2^k/k!)(n+1)^k.                                (7)
```

Therefore the coefficient of `u^k` in the first expression of (3) tends
to `2^k/k!`.

At the opposite edge, Claim 7 says that `R_(n,k)` is eventually a degree-k
polynomial in `n` with leading coefficient `2^k/k!`.  Hence the coefficient
of `u^k` in the second expression of (3) has the same limit.  Since this is
true for every fixed `k`, both limits in (3) hold coefficientwise.

This agreement is not a consequence of palindromicity: `H_n(q)` is highly
asymmetric, and its endpoint constants are respectively Catalan and one.
It is a shared local-decoration law at two independently constructed edges.

## 3. Eventual log-concavity at both ends

Let `a_k=2^k/k!`.  Equations (7) and Claim 7 give, at either edge,

```text
edge_(n,k)=base_n a_k n^k(1+o(1)),
```

where `base_n=Cat_(n+1)` on the low edge and `base_n=1` on the high edge.
Consequently

```text
edge_(n,k)^2/(edge_(n,k-1)edge_(n,k+1))
 ->a_k^2/(a_(k-1)a_(k+1))
 =(k+1)/k>1.
```

This proves (4) and eventual strict log-concavity.  Unlike Claim 7's
Newton-coordinate shape result, (4) concerns the original q-coefficients at
both ends.

## Canonical implications

- The coefficient of two-dimensional middles is the single product in (1).
- The low and high endpoints share the coefficientwise scaling limit
  `exp(2u)` after their natural normalizations.
- The original pretorsion rank sequence is eventually strictly log-concave
  in every fixed-width window at both endpoints.
- The shared `2^k/k!` law is a concrete numerical bridge between the
  Catalan Dyck-path edge and the dense terrain-complement edge.

# Positive Stirling intertwiner and the finite hole-block bijection

Date: 2026-08-12T17:19:54+09:00
Agent: codex
Type: reusable construction and partial bijection
Strand: MIN-CUBE

## Summary

The Newton basis in Claim 55 gives more than an algebraic
tridiagonalization.  Its connection coefficients with the monomial basis
form a coefficientwise-positive generalized `q`-Stirling triangle.  This
triangle intertwines the minimum-middle production matrix with Claim 55's
Jacobi matrix.  The matrix identity is equivalent to one explicit positive
local polynomial identity.

After setting `q=1`, that local identity has a natural bijective proof by
`r`-Stirling partitions: a nonempty child subset is converted to a proper
subset, its complement is made into one distinguished hole block, and one
then deletes a final point.  This supplies the exact finite local mechanism
behind the record-refined factorial equality.  The remaining joint-bijection
problem is sharply localized: refine this hole-block bijection by the `q`
weight that records middle size/reduced reflection length.

All new identities and the `q=1` bijection below are `proved/agent`.  No
asymptotic or limiting statement is involved.

## 1. The positive connection triangle

Retain Claim 55's notation

```text
a_j=[j]_q+q^j u,
E_0(x)=1,
E_h(x)=product_(j=0)^(h-1)(x-a_j).
```

Define `R_(k,h)=R_(k,h)(u,q)` by

```text
x^k=sum_(h=0)^k R_(k,h)E_h(x).                     (1)
```

Newton interpolation gives

```text
R_(k,h)=h_(k-h)(a_0,a_1,...,a_h),                  (2)
```

where the `h_d` on the right is the complete homogeneous symmetric
polynomial.  In particular, `R` is unit lower triangular and
coefficientwise nonnegative in `u,q`.  Equivalently,

```text
R_(0,0)=1,
R_(k+1,h)=R_(k,h-1)+a_h R_(k,h).                   (3)
```

There is a useful restricted-growth-word model.  Let
`c=(c_0,...,c_k)` satisfy `c_0=0`,

```text
c_i<=1+max(c_0,...,c_(i-1)),   max(c)=h.
```

When `c_i` is not a new maximum, give it weight `q^c_i`, with one
additional factor `u` if `c_i` equals the current maximum.  New maxima have
weight one.  Appending the final letter proves (3), hence

```text
R_(k,h)=sum_c u^toprep(c) q^redsum(c),              (4)
```

where `toprep` counts repetitions of the current maximum and `redsum` is
the sum of the non-new-maximum letters.

Two specializations identify familiar finite triangles:

```text
R_(k,h)(1,q)=S_q(k+1,h+1),
R_(k,h)(r,1)={k+r \brace h+r}_r                    (5)
```

in the following conventions.  The first is the `q`-Stirling triangle with
recurrence `S_q(n+1,j)=S_q(n,j-1)+[j]_q S_q(n,j)`.
For a positive integer `u=r`, the second counts partitions of `r+k`
points into `r+h` blocks in which the first `r` distinguished points lie in
different blocks.  The latter interpretation follows directly by adjoining
each new ordinary point either as a new block, to one of the `h` ordinary
blocks, or to one of the `r` distinguished blocks.  Equivalently, color
each `toprep` choice in (4) by one of the `r` distinguished blocks; this is
a recursive bijection between the two models.

Sokal--Zeng's set-partition convention identifies the first polynomial in
(5) with the `lb` enumerator; see
`references/items/arxiv/2003.08192v2/source/masterpoly_v3a.tex:8833-8925`
and `:9058-9095`.

## 2. Positive production-matrix intertwining

Let `M` be the minimum-middle production matrix.  A state `k` has one empty
child subset, of new state `k+1` and weight one.  A nonempty subset
`B subseteq [k]` has new state

```text
ell(B)=min(B)-1+|B|
```

and weight `q^|B|`.  Thus

```text
M_(k,l)
 =1                                      if l=k+1,
 =sum_(nonempty B subseteq [k], ell(B)=l)q^|B|   otherwise.    (6)
```

Let `J` be the Jacobi matrix with

```text
J_(h,h+1)=1,
J_(h,h)=b_h=q^h u+(1+q)[h]_q,
J_(h,h-1)=lambda_h=q[h]_q(q^(h-1)u+[h-1]_q).       (7)
```

Since `M` and `J` are the matrices of the same operator `T_q` in the
monomial and Newton bases, respectively, (1) gives the exact intertwining

```text
M R=R J.                                            (8)
```

Entrywise, (8) says

```text
R_(k+1,h)
 +sum_(nonempty B subseteq [k])q^|B| R_(ell(B),h)
 =R_(k,h-1)+b_h R_(k,h)+lambda_(h+1)R_(k,h+1).     (9)
```

Using (3), the empty-child terms cancel and leave the particularly simple
positive identity

```text
sum_(nonempty B subseteq [k])q^|B| R_(ell(B),h)
 =q[h]_q R_(k,h)
  +q[h+1]_q a_h R_(k,h+1).                         (10)
```

The moment identity is now transparent at matrix level.  Evaluation at
`x=u` is the zeroth connection column, since
`R_(k,0)=u^k`.  Hence

```text
K_n(u,q)=e_0^T M^n R e_0=e_0^T R J^n e_0=e_0^T J^n e_0.       (11)
```

Thus a local weight-preserving bijection for (10) can be swept across a
minimum-middle generating path to produce the labelled Jacobi history used
on the permutation side of Claim 55.

## 3. The hole-block bijection at `q=1`

At `q=1`, (10) becomes

```text
sum_(nonempty B subseteq [k]) R_(ell(B),h)(u,1)
 =h R_(k,h)(u,1)
  +(h+1)(h+u)R_(k,h+1)(u,1).                       (12)
```

Fix a positive integer `u=r` and use the `r`-partition model from (5).
There is a bijection

```text
B |-> C(B)={1,...,m-1} union (B\{m}),   m=min B,   (13)
```

from the nonempty subsets of `[k]` to the proper subsets of `[k]`.
Its inverse sends a proper subset `C` to

```text
m=min([k]\C),
B={m} union (C intersect {m+1,...,k}).              (14)
```

Moreover, `|C(B)|=ell(B)-1`.

Consequently, an object on the left of (12) is equivalently

- a proper subset `C` of `[k]`; and
- an `r`-partition on the `r` distinguished base points, the selected
  points of `C`, and one final point `z`, with `r+h` blocks.

Insert the nonempty complement `[k]\C` as one additional block `H`.
The block `H` contains neither a distinguished base point nor `z`.  Delete
`z` and distinguish two cases.

1. If `{z}` was a singleton block, deletion leaves an `r`-partition
   counted by `R_(k,h)(r,1)`.  Among its `h` blocks containing no base
   point, one is marked as `H`.  This gives the first term on the right of
   (12).

2. If `z` was not a singleton, deletion leaves an `r`-partition counted by
   `R_(k,h+1)(r,1)`.  Choose `H` among its `h+1` blocks containing no base
   point, and remember the block `A` that contained `z`.  The block `A` is
   any of the other `r+h` blocks.  This gives the second term on the right.

The inverse reattaches `z` either as a singleton or to `A`, removes the
marked hole block `H`, and applies (14).  This proves bijectivity.  Since the
construction is natural in the set of `r` distinguished base points, it is
also the colored-object interpretation of the polynomial variable `u` in
(12).

## 4. Exact boundary of the `q`-lift

At `u=1`, the connection entries are the `lb`-enumerated `q`-Stirling
numbers.  It is tempting simply to keep the same hole-block bijection and
use `q^lb`.  That fiberwise lift already fails in the smallest informative
case.

Take `k=3`, `h=2`, and the output partition

```text
sigma={{0},{1,3},{2}}.
```

Its two possible non-base hole blocks are `{1,3}` and `{2}`.  Under the
inverse construction above, both choices have degree shift

```text
|B|+lb(input)-lb(sigma)=1.
```

But the required local factor is

```text
q[h]_q=q+q^2.
```

Thus the direct `lb` weighting of the unchanged output partition gives
`2q`, not `q+q^2`, in this fiber.  This refutes only the naive weighted lift,
not a `q`-bijection.  A successful lift must also transform the underlying
partition, plausibly using one of the known equidistributions among
`q`-Stirling statistics, or use the weak-sequence model (2) instead.

## Canonical implications

- Enrich Claim 55 by the positive `q`-Stirling connection triangle and the
  production-matrix identity `M R=R J`.
- Record that the common-history route has an explicit local set-partition
  bijection at `q=1`; the missing statistic is exactly the `q`-weight.
- Refine `MIN-CUBE`: seek a `q`-weighted hole-block transformation or a
  local bijection for (10).  Do not treat the algebraic intertwining alone
  as the desired direct joint bijection.

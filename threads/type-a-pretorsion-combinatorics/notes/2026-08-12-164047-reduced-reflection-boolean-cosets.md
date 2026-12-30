# Reduced-reflection Boolean cosets and the positive half-cancellation quotient

Date: 2026-08-12T16:40:47+09:00
Agent: codex
Type: proof and literature synthesis
Strand: MIN-CUBE

## Summary

Let

```text
P_n(q)=sum_(w in S_n)q^ell_R(w)
      =sum_(Z in M_n)q^|Z|,
r=floor(n/2),
C_n(q)=P_n(q)/(1+q)^r.                              (1)
```

Claim 54 proves that `C_n(q)` is a polynomial.  The open coefficientwise
positivity question has the following direct answer:

```text
C_n(q) is in N[q].                                  (2)
```

More precisely, let

```text
I_n={1,3,5,...,2r-1}
```

and let `H_n` act on one-line permutations by independently swapping the
entries in the adjacent position-pairs `(i,i+1)` for `i in I_n`.  Every
`H_n`-orbit is a Boolean cube of dimension `r`, has a unique
`ell_R`-minimum `w_min`, and satisfies

```text
sum_(w in w_min H_n) q^ell_R(w)
 =q^ell_R(w_min)(1+q)^r.                            (3)
```

Consequently

```text
C_n(q)=sum_(w_min)q^ell_R(w_min),                   (4)
```

where the sum ranges over the canonical orbit minima.  This is an
object-level Boolean cubulation on the permutation side.  Via Claim 55 it
proves positivity of the normalized minimum-middle polynomial, although a
direct cubulation of minimum middles themselves still requires a direct
size-preserving correspondence.

The same proof works for every set of pairwise nonadjacent simple
transpositions, not only the maximum set `I_n`.

The quotient has the exact finite boundary data

```text
C_n(1)=n!/2^r,
C_n(-1)=(-1)^floor((n-1)/2) r!,                    (5)

[q^0]C_n(q)=1,
[q^1]C_n(q)=binom(n,2)-r,                           (6)

deg C_(2m)=m(m-1),       [q^deg]C_(2m)=1,
deg C_(2m+1)=m^2,        [q^deg]C_(2m+1)=2          (m>=1).   (7)
```

The omitted rank-one case is `C_1(q)=1`.

Thus the positive representative set has factorially many elements but
signed imbalance exactly `r!`.

All statements are `proved/agent`.  The formula
`ell_R=2depth-inv` used below is `proved/literature`; the minimum-middle
interpretation retains the dependency on `pretorsion-partner:1,30` already
recorded in Claim 55.

## 1. One adjacent swap changes `ell_R` by one

Write a permutation as `w=w_1...w_n`, and let `s_i` swap the entries in
positions `i` and `i+1`.  Put

```text
a=w_i,       b=w_(i+1).
```

The type-A depth formula gives

```text
depth(w)=sum_j max(w_j-j,0).
```

Only the two displayed positions change, and hence

```text
depth(ws_i)-depth(w)
 =1_(b>i)-1_(a>i).                                  (8)
```

Since an adjacent swap changes only the inversion status of the pair
`(a,b)`,

```text
inv(ws_i)-inv(w)
 = 1       if a<b,
 =-1       if a>b.                                  (9)
```

Bagno--Biagioli--Novick--Woo prove

```text
ell_R=2depth-inv.                                   (10)
```

Equations (8)--(10) therefore give

```text
delta_i(w):=ell_R(ws_i)-ell_R(w) in {1,-1}.         (11)
```

Indeed, if `a,b` lie on the same side of the cut `i | i+1`, the depth
difference is zero and (11) is minus the inversion difference.  If they lie
on opposite sides, the depth difference and inversion difference combine to
give `+1` for `a<=i<b` and `-1` for `b<=i<a`.

## 2. Independent swaps give Boolean rank

Let `I` be any subset of `{1,...,n-1}` containing no consecutive integers,
and put

```text
H_I=<s_i:i in I> isomorphic to (Z/2Z)^|I|.
```

If `i,j in I` are distinct, swapping positions `j,j+1` leaves the entries in
positions `i,i+1` unchanged.  Therefore

```text
delta_i(ws_j)=delta_i(w)              for i!=j in I. (12)
```

Of course `delta_i(ws_i)=-delta_i(w)`.  Starting from any element `w` of an
orbit, define

```text
w_min=w product_(i in I:delta_i(w)=-1)s_i.          (13)
```

The product is order-independent.  Equations (11)--(12) show that

```text
delta_i(w_min)=1                         for all i in I,
ell_R(w_min product_(i in A)s_i)
 =ell_R(w_min)+|A|                       for A subset I.       (14)
```

Thus `w_min` is the unique minimum, the orbit is a ranked Boolean cube, and

```text
sum_(w in w_min H_I)q^ell_R(w)
 =q^ell_R(w_min)(1+q)^|I|.                         (15)
```

Taking `I=I_n` proves (2)--(4).

There is also a completely local description of the representative.  For
each `i in I`, order the values by

```text
i, i-1, ..., 1, n, n-1, ..., i+1.                  (16)
```

Then `w` is the minimum of its orbit exactly when `w_i` precedes `w_(i+1)`
in (16) for every `i in I`.  Equivalently, entries on the same side of the
cut are placed in decreasing order, while entries on opposite sides are
placed with the value at most `i` first.  This is just the four-case check in
Section 1.

## 3. Exact evaluations and edge coefficients

There are `n!/2^r` Boolean orbits, proving the first formula in (5) directly.
The second formula is Claim 54's exact residual after division by
`(1+q)^r`; under (4) it becomes the signed `ell_R`-enumeration of the
canonical minima.

Reduced reflection length zero occurs only at the identity, so
`[q^0]C_n=1`.  Reduced reflection length one occurs exactly at the
reflections, which in `S_n` are the `binom(n,2)` transpositions.  Comparing
the coefficient of `q` in

```text
P_n(q)=(1+q)^r C_n(q)
```

gives

```text
[q]C_n=binom(n,2)-r,                                (17)
```

proving (6).  In particular,

```text
[q]C_(2m)=2m(m-1),
[q]C_(2m+1)=2m^2.                                  (18)
```

## 4. Degree and maximal permutations

Let `E={i:w_i>i}` and `k=|E|`.  Then

```text
depth(w)=sum_(i in E)w_i-sum_(i in E)i
        <=[n+(n-1)+...+(n-k+1)]-[1+2+...+k]
        =k(n-k).                                    (19)
```

Also `inv(w)>=depth(w)`; equivalently, in Claim 55's arc statistics,
`inv-depth` is the nonnegative nesting number.  Hence

```text
ell_R(w)=2depth(w)-inv(w)
        <=depth(w)
        <=floor(n^2/4).                             (20)
```

Equality in (19) forces the excedance positions to be `{1,...,k}` and their
values to be `{n-k+1,...,n}`.  All `k(n-k)` cross-block pairs are then
inversions, so

```text
inv(w)=depth(w)
```

holds exactly when both blocks are increasing.  Finally `k(n-k)` is maximal
only for `k=m` when `n=2m`, and for `k=m,m+1` when `n=2m+1`.  The maximal
permutations are therefore

```text
n=2m:
  (m+1,m+2,...,2m,1,2,...,m),

n=2m+1:
  (m+1,m+2,...,2m+1,1,2,...,m),
  (m+2,m+3,...,2m+1,1,2,...,m+1).                  (21)
```

There is one in even rank and two in odd rank `n>=3`; for `n=1` the identity
is the sole permutation.  Since `(1+q)^r` is monic, (20)--(21) give (7).

## 5. Evidence and novelty boundary

The only literature input needed for the Boolean-coset proof is the
classical-type identity (10):

- E. Bagno, R. Biagioli, M. Novick, A. Woo, *Depth in classical Coxeter
  groups*, Journal of Algebraic Combinatorics 44 (2016), 645--676,
  arXiv:1507.01180v1, at
  `references/items/arxiv/1507.01180v1/source/arxiv-source.tex:1408-1442`.

Petersen--Tenner's elementary type-A depth formula can alternatively be used
in (8).  It is also stated in the Eu--Fu--Lo source cited in Claim 55 at
`references/items/arxiv/2406.16401v1/source/Bijective-Enumeration-formatted-abstract.tex:108-116`.

No source found by the repository search or a targeted web search states the
reduced-reflection Boolean-coset decomposition (15), the resulting
coefficientwise positivity, or the representative model (4).  This is a
scoped novelty finding, not an exhaustive certification.

## Canonical implications

- Add the Boolean-coset theorem and positive representative model as Claim
  56.
- Resolve the coefficientwise positivity half of `MIN-CUBE`.
- Retain as open the transport of this cubulation to minimum middles and the
  direct joint `(kappa,size)/(records,ell_R)` bijection.

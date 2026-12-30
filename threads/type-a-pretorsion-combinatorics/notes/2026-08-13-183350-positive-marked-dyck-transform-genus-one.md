# A positive marked-Dyck transform for genus-one Genocchi numbers

Date: 2026-08-13T18:33:50+09:00
Agent: codex
Type: exact coefficient formula and positive numerical model
Strand: QNEG

## Summary

Claim 37's algebraic genus-one series admits an explicit positive coefficient
formula.  It factors into three finite combinatorial choices:

```text
a reduced theta scheme,
six colored word slots,
an ordered tuple of outer-edge terrain trees.          (1)
```

The last factor is the marked-Dyck/generalized-Catalan class of Claim 29.
Consequently the genus-one coefficient of the first-kind Genocchi polynomial
is a positive finite transform of generalized Catalan ballot numbers, with no
coefficient extraction or alternating summation left.

This is a numerical model, not yet a direct bijection from D-cycles to the
objects in (1).  Constructing that bijection is the remaining native-Genocchi
problem.

## 1. The reduced scheme sequence

Write

```text
S(B)={(1-2B)^4 C(x(B))}/B^3=sum_(i>=0)s_iB^i.
```

The positive form in Claim 37 is

```text
S(B)=4+B+6B^2+8B^3+8B^4+7B^5
     +6B^6/(1-B)+B^8/(1-B)^3+B^8/(1-B)^4.           (2)
```

Hence

```text
(s_0,...,s_7)=(4,1,6,8,8,7,6,6),

s_i=6+binom(i-6,2)+binom(i-5,3)       for i>=8.     (3)
```

The same formula with the usual zero convention for binomial coefficients
also applies for `i=6,7`.

Equation (2) gives a concrete abstract scheme class.  There are finitely many
schemes of sizes zero through five; six persistent ray types begin at size
six; and at size eight two new families appear, parametrized respectively by
weak compositions into three and four parts.  These last two families account
for the hidden correction to the earlier conjecture.

At present, these are positive formal schemes extracted from the proved theta
sum.  They have not been identified as canonical subsets of the original
theta cores or D-cycles.

## 2. The six-slot sequence

Put

```text
D(B)=1/{(1-B)^2(1-2B)^3(1-4B)}=sum_(j>=0)d_jB^j.   (4)
```

Combinatorially, `d_j` counts placements of `j` tokens into six ordered word
slots:

```text
two ordinary slots, three slots with two colors per token,
and one slot with four colors per token.              (5)
```

Thus `d_j` is manifestly a positive integer.  Partial fractions in (4) give
the closed formula

```text
d_j={128*4^j-(18j^2+54j+144)2^j+3j+25}/9.          (6)
```

The first values are

```text
1,12,87,498,2493,11496,50323,213054,882921,... .   (7)
```

Formula (6) is not being used to prove positivity; the six-slot model (5)
does that directly.

## 3. The marked-Dyck ballot kernel

Let

```text
K(m,k)=[x^m]B(x)^k,
B=x/(1-2B).
```

Claim 29 identifies `B` with an outer-edge terrain tree, equivalently a
plane rooted tree with each non-root edge colored `L/R`.  Therefore `K(m,k)`
counts ordered `k`-tuples of such trees with total edge size `m`.
Lagrange inversion gives

```text
K(m,k)={k/m}2^(m-k)binom(2m-k-1,m-k)                (8)
```

for `1<=k<=m`, with zero outside this range.

## 4. Exact positive coefficient formula

Claim 37 and definitions (2), (4) give the factorization

```text
A_1(x)=B(x)^3 S(B(x))D(B(x)).                        (9)
```

Let

```text
g_n=[t]J_n(t)=[x^(n-1)]A_1(x).
```

Expanding the three positive factors in (9) and using (8) proves

```text
g_n=sum_(i,j>=0; i+j<=n-4)
       s_i d_j K(n-1,i+j+3)                         (10)

   =sum_(i+j<=n-4) s_i d_j {(i+j+3)/(n-1)}
       *2^(n-i-j-4)binom(2n-i-j-6,n-i-j-4).
```

Every summand has a direct positive meaning from (1).  In particular, (10)
is an explicit finite exact formula, not a recurrence or asymptotic
approximation.

It produces

```text
g_4,...,g_12=
4,73,902,9459,90860,827756,7285652,62628698,529371964.
```

The final entry is the first value beyond the earlier canonical-growth
census and contains the two-object late correction from Claim 37.

## 5. Literature boundary

Froese--Renken prove the terrain/Dumont-derangement bijection and the median
Genocchi enumeration in arXiv:2210.16281v1, `genocchi.tex`, lines `74--78`.
Deb--Sokal define D-cycles and develop multivariate continued fractions for
them in arXiv:2212.07232v1, `genocchi_v2c.tex`, lines `897--901` and
`4822--4905`.  Their displayed D-cycle refinements use record/cycle local
statistics, not the Hurwitz genus or the coefficient sequence above.

A search of the local Genocchi catalog, the cited D-cycle sources, and exact
initial terms found no previous genus-one D-cycle sequence, formula (10), or
six-slot/marked-Dyck transform.  This is a targeted novelty screen, not a
definitive literature-priority assertion.

## 6. Exact audit

The maintained implementation evaluates `s_i`, `d_j`, `K(m,k)`, and (10)
with integer arithmetic.  It checks the complete known genus-one row through
`n=11` and the corrected prediction at `n=12`.  The focused test is

```text
bash tools/uv-run pytest -q lib/python/subcat/test_terrain_theta.py
```

The implementation is in `lib/python/subcat/terrain_theta.py`.

## Canonical implications

- Record (10) as the paper-facing exact numerical form of Claim 37.
- Distinguish the proved positive abstract scheme model from the still-open
  direct bijection on D-cycles.
- Make the two weak-composition scheme families at size eight the sharp
  target for a native permutation interpretation.

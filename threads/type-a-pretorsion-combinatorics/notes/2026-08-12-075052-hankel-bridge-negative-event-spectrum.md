# Hankel bridge and negative event spectrum

Date: 2026-08-12T07:50:52+09:00
Agent: codex
Type: proof, numerical theorem, literature boundary, and computation
Strand: EVENT

## Summary

Retain Claim 26's event polynomial

```text
F_n(y)=D_(n+1)(1,y,1)
      =sum_((T,F) in PT(kA_n)) y^e(T,F),
```

where the module-theoretic equality inherits Claim 1's conditionality.  Put

```text
I_n=#L_I(kA_n),       P_n=#PT(kA_n).
```

The event-polynomial sequence is a Stieltjes moment sequence for every real
`y>=0`, with monic Jacobi coefficients

```text
beta_r=(r+1)(2r+y+2),
lambda_r=r(r+1)^2(r+y).                            (1)
```

Consequently, for every `m>=0`,

```text
H_m(y):=det(F_(i+j)(y))_(0<=i,j<=m)
       =product_(r=1)^m [r(r+1)^2(r+y)]^(m+1-r).  (2)
```

In particular, `H_m(y)` has the complete negative integral zero pattern

```text
y=-1,-2,...,-m
```

with respective multiplicities `m,m-1,...,1`.  The three values from Claim
26 now give exact bridges between whole determinant towers:

```text
det(P_(i+j))_(0<=i,j<=m)
  =(m+1)! det(I_(i+j))_(0<=i,j<=m),               (3)

det(I_(i+j+1))_(0<=i,j<=m)
  =(m+2)! det(P_(i+j))_(0<=i,j<=m).               (4)
```

There is a second rigidity at negative event fugacity.  For every positive
integer `s`, the sequence `(F_n(-s))_(n>=0)` satisfies the constant-
coefficient recurrence whose characteristic polynomial is

```text
chi_s(X)=product_(j=1)^s [X-j(s+1-j)].             (5)
```

Thus its characteristic multiset is the quadratic arch
`{j(s+1-j):1<=j<=s}`.  The first cases are

```text
F_n(-1)=1,
F_n(-2)=(1-n)2^n,
F_n(-3)=8*4^n-(7+4n)3^n.                          (6)
```

The first identity is the signed module count

```text
sum_((T,F) in PT(kA_n)) (-1)^e(T,F)=1             (7)
```

in every rank.  Equations (1)--(7) are `proved/agent`.  The accompanying
finite exact verification has the scope stated in Section 6.

## 1. Christoffel transform of the event moment

Claim 26 writes the augmented Han--Zeng moment as

```text
M_N(y)=yD_N(1,y,1)                                (8)
```

for `N>=1`, with `M_0(y)=1`.  Its continuous-dual-Hahn parameters are

```text
a=(3-y)/2,  b=(y-1)/2,  c=(y+1)/2,
d=-b^2=-(y-1)^2/4.                                (9)
```

Since `M_1(y)=y`, equation (8) gives

```text
F_n(y)=M_(n+1)(y)/M_1(y).                         (10)
```

For generic positive `y`, this is the normalized `x`-Christoffel transform,
or size-biased moment sequence, of the measure for `M_N(y)`.  On the
continuous-dual-Hahn density, the shifted spectral variable is

```text
x=u^2+b^2.
```

The gamma recurrence gives

```text
(u^2+b^2) Gamma(b+iu)Gamma(b-iu)
 =Gamma(b+1+iu)Gamma(b+1-iu).                     (11)
```

Because `b+1=c`, multiplication by `x` replaces the parameter triple
`(a,b,c)` by `(a,c,c)` while retaining the shift `d`.  Hence the monic
orthogonal polynomials for `F_n(y)` are

```text
p_r(x+d; a,c,c),

(a,c,c;d)=((3-y)/2,(y+1)/2,(y+1)/2;-(y-1)^2/4).  (12)
```

The standard continuous-dual-Hahn recurrence has

```text
B_r=(r+a)(r+c)+(r+a)(r+c)+(r+c)^2-r(r+1),
L_r=r(r-1+a+c)^2(r-1+2c).
```

Using `a+c=2`, `2c=y+1`, and the shift `d` gives

```text
B_r-d=(r+1)(2r+y+2),
L_r=r(r+1)^2(r+y),
```

which proves (1).  The argument first identifies the system where the
classical density is directly valid.  Both sides are polynomial identities
in `y`, and (10) is the polynomial continuation after cancelling its exact
factor `y`; therefore (1) holds formally for every `y`.

For `y>0`, the original Han--Zeng S-fraction has nonnegative weights

```text
alpha_(2r-1)=r(r-1+y),       alpha_(2r)=r(r+1).
```

It is therefore a Stieltjes moment sequence, and its normalized size-biased
measure is again supported on the nonnegative real axis.  Passing to the
coefficientwise limit at `y=0` proves the assertion there as well.  Thus
`(F_n(y))` is Stieltjes, and its infinite Hankel matrix is totally
nonnegative, for every real `y>=0`.

## 2. Hankel factorization

For a normalized moment sequence with monic Jacobi subdiagonal coefficients
`lambda_r`, the standard Gram-determinant identity is

```text
det(mu_(i+j))_(0<=i,j<=m)
 =product_(r=1)^m lambda_r^(m+1-r).                (13)
```

Substitution of (1) proves (2) for generic `y`, hence for every `y` as a
polynomial identity.  Its linear factors give the stated complete zero
pattern.  In particular, all leading Hankel determinants are strictly
positive at `y>=0`, consistently with the stronger total nonnegativity above.

## 3. The two determinant bridges

Claim 26 proves

```text
F_n(0)=I_n,       F_n(1)=P_n,       F_n(2)=I_(n+1)/2.  (14)
```

Taking the ratio of (2) at `y=1` and `y=0` gives

```text
H_m(1)/H_m(0)
 =product_(r=1)^m [(r+1)/r]^(m+1-r)
 =(m+1)!,                                         (15)
```

which proves (3).  Similarly,

```text
H_m(2)/H_m(1)
 =product_(r=1)^m [(r+2)/(r+1)]^(m+1-r)
 =(m+2)!/2^(m+1).                                 (16)
```

The last identity in (14) says that

```text
H_m(2)=2^(-(m+1))det(I_(i+j+1))_(0<=i,j<=m).
```

Combining this with (16) proves (4).  Thus the full chain is

```text
det(I_(i+j+1))
 =(m+2)!det(P_(i+j))
 =(m+2)!(m+1)!det(I_(i+j)).                       (17)
```

For example, at `m=1` the three determinants are

```text
det[[1,2],[2,8]]=4,
det[[1,3],[3,17]]=8,
det[[2,8],[8,56]]=48.
```

## 4. Negative integral fugacity and the quadratic spectrum

Set `y=-s` with `s>=1`.  Equation (1) has `lambda_s=0`.  A returning
Motzkin path can therefore never use height `s`, so every moment is computed
by the leading `s`-by-`s` Jacobi block.  Its monic characteristic polynomial
is the degree-`s` polynomial from (12).

At `y=-s`, write

```text
A=(s+3)/2,       C=(1-s)/2,       d=-(s+1)^2/4.
```

For `1<=j<=s`, put `X_j=j(s+1-j)`.  Then

```text
X_j+d=-(j-(s+1)/2)^2.                             (18)
```

The hypergeometric representation of the continuous-dual-Hahn polynomial,
evaluated using (18), is a nonzero prefactor times

```text
3F2(-s, s+2-j, j+1; 2, 2; 1).                    (19)
```

This is balanced.  Saalschutz's summation applies because

```text
1+(s+2-j)+(j+1)-2-s=2,
```

and its numerator contains `(1-j)_s=0`.  Hence (19) vanishes for every
`j=1,...,s`.  The characteristic polynomial is monic of degree `s`, so

```text
chi_s(X)=product_(j=1)^s (X-X_j),
```

proving (5), including the repeated roots paired by `j <-> s+1-j`.
Cayley--Hamilton now gives, if
`chi_s(X)=sum_(r=0)^s c_rX^r`,

```text
sum_(r=0)^s c_r F_(n+r)(-s)=0                    (20)
```

for every `n>=0`.  Solving (20) from the initial moments gives (6).

The case `s=1` is especially sharp: the Jacobi block is `[1]`, so every
moment equals one.  Via Claim 1 this proves the signed cancellation (7).
At even `s=2h`, the top quadratic node `h(h+1)` occurs twice; at odd
`s=2h-1`, the top node `h^2` occurs once.  This parity dichotomy explains
the polynomial-times-exponential terms already visible in (6).

## 5. What is and is not new here

The determinant product is formally obtainable from Han--Zeng's continued
fraction and the standard moment determinant identity.  Moreover, the
separate scalar Hankel transforms of the Genocchi and median-Genocchi
sequences are already public data: OEIS A091810 records the former, while
OEIS A005439 points to A168488 for the latter.  These scalar product formulas
should not be presented as new in isolation.

The new project-level content is instead the single event-polynomial theorem
that contains both scalar towers, the factorial determinant bridges (3)--(4)
between two different module-category counts, the triangular negative-zero
pattern in the event fugacity, and the negative-integral quadratic spectrum
(5), including the signed module identity (7).  Targeted catalog and web
searches found no statement of these combined identities or of (5).  This is
a literature boundary, not an exhaustive novelty certification.

The source locators used in the proof are:

- Han--Zeng, *q-Polynomes de Gandhi et statistique de Denert*, Discrete
  Mathematics 205 (1999), pages 2--9 and 14--19 of the local page-delimited
  derivative, for the interpolation and continued fraction;
- Gessel--Zeng, *Moments of Orthogonal Polynomials and Exponential Generating
  Functions*, arXiv:2107.00255v3, source lines `601--632` and `811--872`,
  for the continuous-dual-Hahn hypergeometric formula, recurrence, and
  moment functional;
- Deb--Sokal, *Classical continued fractions for some multivariate
  polynomials generalizing the Genocchi and median Genocchi numbers*,
  arXiv:2212.07232v1, source lines `782--850`; its source working notes at
  `5598--5656` explicitly recall the Han--Zeng interpolation and augmented
  S-fraction, but do not state (3)--(7).

## 6. Exact computation

The deterministic program

```text
experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py
```

now supplements Claim 26's checks as follows:

1. it verifies (1) as exact rational-polynomial identities through Jacobi
   level 100;
2. it constructs every exact `F_n(y)` through `n=320` and verifies (2)
   symbolically for every `0<=m<=6`;
3. it verifies (3)--(4) with exact integer determinants for every
   `0<=m<=10`;
4. for every `1<=s<=20`, it verifies the characteristic factorization (5)
   and the induced recurrence (20) at every available rank through 320;
5. it verifies all three closed formulas in (6) through rank 320.

Reproduction command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py
```

The machine-readable and human-readable artifacts are

```text
data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json,
results/type-a-pretorsion-combinatorics/event_mod_poisson_v1.md.
```

The finite calculations verify the formulas in their stated scope; the
all-rank statements rest on Sections 1--4.

## Canonical implications

1. Add the event Hankel factorization, determinant bridges, and negative
   quadratic spectrum as Claim 27.
2. Treat the scalar Genocchi/median-Genocchi Hankel products as known
   background; the cross-family bridge and signed event spectrum are the
   publication-facing numerical phenomena.
3. Retain O7 as a joint event/middle-rank problem: the exact marginal Hankel
   structure does not by itself prove reverse-TP2 after the `q` refinement.

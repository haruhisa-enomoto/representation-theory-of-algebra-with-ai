# Explicit cyclotomic spectrum from the cyclic interpolation nodes

Date: 2026-08-12T17:57:43+09:00
Agent: codex
Type: proof and structural strengthening
Strand: MIN-Q

## Summary

Claim 57 proves that, at a primitive `d`th root `zeta`, the minimum-middle
size evaluations are controlled by a degree-`d-2` polynomial `Q_d`.  This
note factors `Q_d` completely:

```text
Q_d(x)=product_(j=2)^(d-1)(x-r_j),
r_j=[j]_zeta(1-zeta^(1-j)).                         (1)
```

For the standard root `zeta=exp(2 pi i/d)`, this is

```text
r_j=2i sin(j pi/d)sin((j-1)pi/d)/sin(pi/d).         (2)
```

Moreover, `r_j=r_(d+1-j)`.  Thus every nonzero spectral value is doubled
when `d` is even.  When `d` is odd, all are doubled except the central value
`r_((d+1)/2)`.  Consequently all primitive-root evaluation sequences are
linear combinations of linear-times-exponential terms, with one additional
pure exponential in odd order.

The proof is not a determinant guess.  At a root of unity, the affine map
`x -> 1+zeta x` cyclically permutes the Newton interpolation nodes.  In the
node-value basis, the Jacobi block becomes cyclic bidiagonal; deleting its
zero row leaves an upper-triangular matrix whose diagonal is exactly (1).

This result is `proved/agent`.  It strengthens the general cyclotomic part
of Claim 57 and proves the proposed factorization route in opportunity
`CYC-ROOT`.

## 1. The cyclic Newton nodes

At `u=1`, Claim 55 uses

```text
a_j=[j]_q+q^j=[j+1]_q,
E_h(x)=product_(j=0)^(h-1)(x-a_j).                 (3)
```

Fix a primitive `d`th root `zeta` and work over `K=Q(zeta)`.  Put

```text
x_j=[j]_zeta,   j in Z/dZ.                          (4)
```

The values `x_0,...,x_(d-1)` are distinct, because
`x_j=x_k` would imply `zeta^j=zeta^k`.  Also,

```text
1+zeta x_j=x_(j+1).                                (5)
```

The roots of `E_d` are `a_0,...,a_(d-1)`, namely
`x_1,...,x_(d-1),x_0`.  Hence evaluation at the cyclic nodes gives an
isomorphism

```text
K[x]/(E_d) -> K^d,
f |-> (f(x_0),...,f(x_(d-1))).                     (6)
```

Let `bar T` be Claim 54's operator followed by remainder modulo `E_d`.
In the Newton basis `E_0,...,E_(d-1)`, its matrix is precisely the leading
Jacobi block `J_d(zeta)`: the `E_d` term in `T E_(d-1)` disappears modulo
`E_d`.

## 2. Bidiagonal form of the operator

Claim 54's operator is

```text
(T f)(x)
 =x f(x)+q x[f(1+qx)-f(x)]/(1-x+qx).               (7)
```

At `x=x_j`, equations (4)--(5) give

```text
x_(j+1)-x_j=zeta^j.
```

Therefore

```text
(bar T f)(x_j)
 =r_j f(x_j)+c_j f(x_(j+1)),                       (8)

c_j=zeta^(1-j)x_j,
r_j=x_j-c_j=x_j(1-zeta^(1-j)).                     (9)
```

For `j=0`, both `x_0` and `c_0` vanish, so the zeroth row of this matrix is
zero.  For `1<=j<=d-2`, row `j` has only a diagonal entry `r_j` and a
superdiagonal entry `c_j`; row `d-1` has diagonal `r_(d-1)` and the cyclic
entry `c_(d-1)` in column zero.

Expand `det(xI-J_d)` along the zero row.  After row and column zero are
removed, the cyclic entry disappears and the remaining matrix is upper
triangular.  Consequently

```text
det(xI-J_d)
 =x product_(j=1)^(d-1)(x-r_j).                    (10)
```

Since `r_1=[1](1-zeta^0)=0`, equation (10) becomes

```text
det(xI-J_d)=x^2 product_(j=2)^(d-1)(x-r_j).        (11)
```

This proves (1), including the universal double zero from Claim 57, without
induction on the characteristic polynomials.

## 3. Trigonometric and multiplicity form

Choose `zeta=exp(2 pi i/d)` and put `theta=pi/d`.  The elementary formulas

```text
[j]_zeta
 =exp(i(j-1)theta) sin(j theta)/sin(theta),

1-zeta^(1-j)
 =2i exp(-i(j-1)theta) sin((j-1)theta)              (12)
```

turn (9) into (2).  In particular, every `r_j`, `2<=j<=d-1`, is a positive
imaginary number.  Also,

```text
r_j=r_(d+1-j),                                     (13)
```

because the two sine factors in (2) are interchanged.

Writing `d=2m` or `d=2m+1`, equation (1) therefore has the sharper forms

```text
Q_(2m)(x)
 =product_(j=2)^m (x-r_j)^2,                       (14)

Q_(2m+1)(x)
 =(x-r_(m+1)) product_(j=2)^m (x-r_j)^2.           (15)
```

The primitive cubic and quartic factors in Claim 57 are immediate:

```text
Q_3(x)=x-(1+2zeta),
Q_4(x)=(x-2i)^2.                                   (16)
```

## 4. Exact form of every primitive-root sequence

By Claim 57, `P_n(zeta)` for `n>=2` satisfies the recurrence with
characteristic polynomial `Q_d`.  Equations (14)--(15) imply:

- if `d=2m`, there exist constants `A_j,B_j in Q(zeta)` such that

```text
P_n(zeta)=sum_(j=2)^m (A_j+B_j n)r_j^n;            (17)
```

- if `d=2m+1`, there are such constants and one further constant `C` with

```text
P_n(zeta)
 =C r_(m+1)^n+sum_(j=2)^m(A_j+B_j n)r_j^n.         (18)
```

The coefficients are uniquely determined by the first `d-2` values after
rank one.  Formulas (17)--(18) are structural closed forms; no limiting
argument is involved.

There is also an explicit reduced rational generating function.  Delete node
zero after the first application of `T`, and let `U` be the resulting
upper-bidiagonal matrix on nodes `1,...,d-1`.  Its diagonal is
`r_1,...,r_(d-1)` and its superdiagonal is `c_1,...,c_(d-2)`.  Since
`T(1)=x`, for every `n>=1`,

```text
P_n(zeta)=e_1^T U^(n-1) xvec,
xvec=(x_1,...,x_(d-1))^T.                          (19)
```

Put

```text
C_(j-1)=product_(k=1)^(j-1)c_k,
D_d(t)=product_(k=2)^(d-1)(1-r_k t).
```

Inverting the upper-bidiagonal matrix in (19) gives

```text
sum_(n>=1)P_n(zeta)t^(n-1)=N_d(t)/D_d(t),           (20)

N_d(t)=sum_(j=1)^(d-1)
 x_j C_(j-1)t^(j-1)
 product_(k=j+1)^(d-1)(1-r_k t).                   (21)
```

Here the factor with `k=1` is absent because `r_1=0`.

The denominator `D_d` in (20) is already reduced.  Indeed, an unreduced
upper-bidiagonal matrix has a cyclic first row and any column vector with
nonzero last coordinate is cyclic.  More explicitly, if its size is `m`,
the observability matrix built from `e_1^T,e_1^TU,...` has determinant a
nonzero product of the `c_j`, while the Krylov matrix built from a vector
`v` has determinant, up to sign,

```text
v_m^m product_(j=1)^(m-1)c_j^j.                    (22)
```

In the present case every `c_j` and `x_(d-1)` is nonzero.  Hence every
Jordan factor of `U` occurs in the scalar sequence (19) with its full
multiplicity.  Therefore (14)--(15) are the exact minimal recurrence
polynomials after rank one, not merely annihilating polynomials.

## 5. Relation to the open bijection problem

This spectral factorization is independent of the still-open direct
minimum-middle/permutation bijection.  On the permutation side it gives the
same spectrum for

```text
sum_(w in S_n)zeta^ell_R(w).
```

The bidiagonal node model is nevertheless a more concrete target for cyclic
cancellation than the tridiagonal Jacobi model: the possible exponential
rates are the explicit local differences `r_j`, and their double occurrence
is simply reversal `j <-> d+1-j`.

## Canonical implications

- Upgrade Claim 57 from existence of `Q_d` to the complete factorization
  (1), with multiplicities (14)--(15), and record that it is the exact
  reduced denominator by (20)--(22).
- Mark the algebraic factorization half of `CYC-ROOT` resolved.  The
  remaining problem is an object-level cyclic cancellation explaining the
  bidiagonal spectrum and, especially, the cubic and quartic closed forms.
- The cyclic-node quotient is a reusable finite method for other
  root-of-unity specializations of Claim 54's operator.

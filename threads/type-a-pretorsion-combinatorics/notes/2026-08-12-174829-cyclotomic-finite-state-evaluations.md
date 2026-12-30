# Cyclotomic finite-state evaluations of the minimum-middle size polynomial

Date: 2026-08-12T17:48:29+09:00
Agent: codex
Type: proof and exact numerical structure
Strand: MIN-Q

## Summary

Let

```text
P_n(q)=sum_(Z in M_n)q^|Z|
      =sum_(w in S_n)q^ell_R(w)
```

be the minimum-middle size polynomial from Claims 54--55.  At a primitive
`d`th root of unity `zeta`, its infinite sequence of evaluations is governed
by a finite matrix of size `d`, and after the first two terms by a recurrence
of order at most `d-2`.  The order reduction comes from a universal double zero in
the characteristic polynomial of the root-of-unity Jacobi block.

For the first two nontrivial roots this finite-state law collapses to closed
forms.  If `omega^2+omega+1=0`, then

```text
P_n(omega)=(1+omega)(1+2omega)^(n-2),   n>=2,      (1)
```

and therefore

```text
|Norm_(Q(omega)/Q) P_n(omega)|=3^(n-2).            (2)
```

If `i^2=-1`, then

```text
P_n(i)=[n+(4-n)i](2i)^(n-2)/2,          n>=2,      (3)
```

so

```text
|Norm_(Q(i)/Q) P_n(i)|
 =2^(2n-5)(n^2-4n+8).                              (4)
```

These are exact finite identities, not asymptotic estimates.  All results
below are `proved/agent`; the minimum-middle interpretation retains the
dependencies of Claims 54--55.

## 1. Root-of-unity truncation

At `u=1`, Claim 55's Jacobi coefficients simplify to

```text
b_h=q^h+(1+q)[h]_q,
lambda_h=q[h]_q^2,                                  (5)
```

because `q^(h-1)+[h-1]_q=[h]_q`.  Let `J(q)` be the corresponding infinite
Jacobi matrix, in the convention

```text
J_(h,h+1)=1,
J_(h,h)=b_h,
J_(h,h-1)=lambda_h.
```

Then

```text
P_n(q)=e_0^T J(q)^n e_0.                            (6)
```

Now let `zeta` be a primitive `d`th root of unity.  Since
`[d]_zeta=0`, equation (5) gives `lambda_d=0`.  A Jacobi path from height
zero that reaches height `d` cannot return: its required first step from
height `d` to `d-1` has weight `lambda_d=0`.  Thus (6) is unchanged if
`J(zeta)` is replaced by its leading `d`-by-`d` block `J_d(zeta)`:

```text
P_n(zeta)=e_0^T J_d(zeta)^n e_0.                    (7)
```

This proves the finite-state assertion for every `d`.

## 2. The universal double zero

Let `p_h(x)` be the monic characteristic polynomial of the leading
`h`-by-`h` Jacobi block over `Z[q]`.  Thus

```text
p_0(x)=1,
p_1(x)=x-1,
p_(h+1)(x)=(x-b_h)p_h(x)-q[h]_q^2 p_(h-1)(x).       (8)
```

Put `[h]_q!=product_(j=1)^h[j]_q`.  The constant and linear coefficients
of (8) have the all-rank formulas

```text
p_h(0)=(-1)^h [h]_q!,
p_h'(0)=-h p_h(0).                                  (9)
```

For the first formula, substitute the induction hypotheses in (8) at
`x=0` and use

```text
b_h-q[h]_q=[h+1]_q.                                 (10)
```

For the derivative, differentiate (8), substitute
`p_j'(0)=-j p_j(0)`, and use both the constant-term recurrence and

```text
b_h-1=2q[h]_q.                                      (11)
```

Equations (10)--(11) follow immediately from
`b_h=q^h+(1+q)[h]_q`.

At `q=zeta`, the factor `[d]_zeta=0` makes both quantities in (9) zero.
Hence

```text
p_d(x)=x^2 Q_d(x),
deg Q_d=d-2,                                        (12)
```

over `Q(zeta)`.  Since `p_d` is the characteristic polynomial of
`J_d(zeta)`, Cayley--Hamilton gives

```text
J_d(zeta)^2 Q_d(J_d(zeta))=0.                       (13)
```

Writing `Q_d(x)=sum_(j=0)^(d-2)c_jx^j`, with `c_(d-2)=1`, equations
(7) and (13) yield the exact recurrence

```text
sum_(j=0)^(d-2)c_j P_(N+j)(zeta)=0,   every N>=2.  (14)
```

Thus there is a recurrence of order `d-2`, rather than the a priori matrix
size `d`; its minimal order can be smaller.  For `d=2`, (14) says
`P_N(-1)=0` for `N>=2`; Claim 54's
stronger result determines the exact multiplicity of this zero as a
polynomial in `q`.

## 3. Primitive cube roots

Let `omega^2+omega+1=0` and set

```text
a=1+2omega.
```

From (5), the leading block is

```text
J_3=
 [ 1       1        0 ]
 [ omega   a        1 ]
 [ 0       omega^2 -1 ].                            (15)
```

A direct determinant calculation gives

```text
det(xI-J_3)=x^2(x-a).                               (16)
```

Therefore `P_(n+1)(omega)=aP_n(omega)` for every `n>=2`.  Since

```text
P_2(omega)=1+omega,
```

equation (1) follows.  Equivalently, in `Z[q]/(q^2+q+1)`,

```text
P_(2m)(q)   =(-3)^(m-1)(1+q),   m>=1,
P_(2m+1)(q)=(-3)^(m-1)(q-1),   m>=1.               (17)
```

Finally,

```text
Norm(1+omega)=1,
Norm(1+2omega)=3,
```

which proves (2).

## 4. Primitive fourth roots

At `q=i`, the leading block is

```text
J_4=
 [ 1    1       0       0 ]
 [ i    1+2i    1       0 ]
 [ 0   -2      -1+2i    1 ]
 [ 0    0      -i      -1 ],                       (18)
```

and

```text
det(xI-J_4)=x^2(x-2i)^2.                            (19)
```

Consequently, for `n>=2`, the sequence satisfies

```text
P_(n+2)(i)-4iP_(n+1)(i)-4P_n(i)=0.                 (20)
```

Using

```text
P_2(i)=1+i,
P_3(i)=-1+3i,
```

the repeated-root solution of (20) is exactly (3).  In congruence form,

```text
2P_n(q)=[n+(4-n)q](2q)^(n-2) mod (q^2+1),   n>=2. (21)
```

Taking the product of (3) with its complex conjugate gives

```text
4^(n-2)[n^2+(4-n)^2]/4
 =2^(2n-5)(n^2-4n+8),                              (22)
```

which proves (4).

## 5. Numerical and combinatorial meaning

By Claim 55, equations (1)--(4) can equally be read as

```text
sum_(w in S_n)omega^ell_R(w),
sum_(w in S_n)i^ell_R(w).
```

Thus the cubic identity gives a pure power of the ramified prime above
`3`, while the quartic identity gives a linear-times-power evaluation whose
norm is a quadratic polynomial in `n` times a power of `2`.  On the
minimum-middle side these are exact residue-class cancellations by middle
size.  An object-level cancellation explaining either closed form remains
open.

The Eu--Fu--Lo and Sokal--Zeng sources used in Claim 55 supply the weighted
Motzkin/Jacobi model.  The root-of-unity truncation, double-zero lemma, and
closed evaluations above are proved here; no literature novelty claim is
made without a dedicated broader search.

## Canonical implications

- Add the root-of-unity finite-state law and the cubic/quartic closed
  evaluations as the next exact numerical consequence of Claims 54--55.
- The `q=-1` half-cancellation is the first member of a cyclotomic finite
  hierarchy, but it is exceptional in producing actual polynomial
  divisibility; the cubic and quartic evaluations are nonzero.
- A finite exact continuation is to factor or interpret `Q_d` for `d>=5`,
  and to seek cyclic cancellation maps for (17) and (21).  This direction
  requires neither asymptotics nor approximation.

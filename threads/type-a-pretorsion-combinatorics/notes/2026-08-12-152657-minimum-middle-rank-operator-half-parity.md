# The minimum-middle rank operator and half-parity cancellation

Date: 2026-08-12T15:26:57+09:00
Agent: codex
Type: proof
Strand: MIN-Q

## Summary

Claim 53's factorial theorem has an exact size refinement.  Let `M_n` be the
set of distinct minimum middles for equioriented `kA_n`, let `kappa(Z)` count
the top coordinates of the canonical maximum in the fiber of `Z`, and put

```text
K_n(u,q)=sum_(Z in M_n) u^kappa(Z) q^|Z|.           (1)
```

Then `K_1=u` and

```text
K_n(u,q)=T_q K_(n-1)(u,q),                          (2)

(T_q f)(u)
 =u f(u)+qu [f(1+qu)-f(u)]/[1-u+qu].               (3)
```

The quotient in (3) is a polynomial divided difference.  At `q=1`, (3)
becomes `T_1 f(u)=u f(u+1)`, recovering Claim 53's Stirling polynomial.  At
the opposite specialization it collapses exactly to

```text
K_n(u,-1)=u^ceil(n/2)(u-1)^floor(n/2).              (4)
```

Let

```text
P_n(q)=sum_(Z in M_n)q^|Z|                          (5)
```

be the ordinary size polynomial of distinct minimum middles.  Then

```text
P_n(q)=K_(n-1)(1+q,q),                              (6)
```

and, with `r=floor(n/2)`,

```text
(1+q)^r exactly divides P_n(q),                     (7)

[P_n(q)/(1+q)^r]_(q=-1)
 =(-1)^floor((n-1)/2) r!.                           (8)
```

Equivalently,

```text
P_n^((j))(-1)=0                  for 0<=j<r,
P_n^((r))(-1)=(-1)^floor((n-1)/2)(r!)^2.            (9)
```

All statements are `proved/agent`.  As in Claim 53, the crossing-code theorem
is finite and unconditional; its interpretation as minimum middles of
pretorsion theories depends on `pretorsion-partner:1,30`.

## 1. Child contribution

Use Claim 53's parent/last-column recursion.  If a parent `Z in M_(n-1)` has
size `m` and canonical top set

```text
P={p_1<...<p_k},
```

then its rank-`n` children are indexed by all subsets

```text
S subset {p_2,...,p_k,n}.                           (10)
```

The child size is `m+|S|`.  For `S=empty`, its new top number is `k+1`.  If
`p_(k+1)=n` and `min S=p_j`, then Claim 53 gives

```text
kappa(child)=j-2+|S|.                               (11)
```

Therefore the complete contribution of a `k`-top parent, after removing its
old factor `q^m`, is

```text
C_k(u,q)
 =u^(k+1)+q sum_(j=2)^(k+1)u^(j-1)(1+uq)^(k+1-j)
 =u^(k+1)+qu[(1+uq)^k-u^k]/[1-u+uq].               (12)
```

Since the right side of (12) is `T_q(u^k)`, linearity proves (2)--(3).

Two immediate checks are useful:

```text
T_1 f(u)=u f(u+1),
T_0 f(u)=u f(u).                                    (13)
```

Thus

```text
K_n(u,1)=u(u+1)...(u+n-1),
K_n(u,0)=u^n.                                       (14)
```

The first identity is precisely the Stirling refinement in Claim 53.

## 2. Exact bivariate `q=-1` collapse

At `q=-1`, write `phi(u)=1-u`.  Formula (3) becomes

```text
(T_(-1)f)(u)
 =u f(u)-u[f(1-u)-f(u)]/(1-2u).                    (15)
```

Suppose

```text
f(u)=u^a(u-1)^b,             a=ceil(n/2), b=floor(n/2).
```

If `n` is even, then `a=b` and `f(1-u)=f(u)`, so (15) gives
`T_(-1)f=u^(a+1)(u-1)^b`.  If `n` is odd, then `a=b+1` and

```text
f(1-u)-f(u)=u^b(u-1)^b(1-2u),                      (16)
```

so (15) gives `u^(b+1)(u-1)^(b+1)`.  Starting from `K_1=u`, induction proves
(4).

## 3. Why the univariate zero has half the rank

Formula (4) alone gives the two relevant special points at `q=-1`, but exact
divisibility along the diagonal `u=1+q` requires a local two-point argument.
Put `t=q+1` and consider the ideals

```text
I_0=(u,t),                  I_1=(u-1,t).             (17)
```

They are the maximal ideals of `(u,q)=(0,-1)` and `(1,-1)`.  We claim

```text
K_m in I_0^ceil(m/2) intersect I_1^floor(m/2).      (18)
```

Let `D=1+(q-1)u=1-u+qu`.  This is a unit at both special points, and (3) can
be rewritten as

```text
T_q f
 =(qu/D) f(1+qu)
  +[u(q-1)(u-1)/D] f(u).                            (19)
```

The affine map `u |-> 1+qu` exchanges the two points.  If
`f in I_0^a intersect I_1^b`, then (19) gives

```text
T_q f in I_0^[1+min(a,b)] intersect I_1^[min(a,b+1)].   (20)
```

Indeed, at the first point both coefficients in (19) have an `I_0` factor
`u`; at the second point the first coefficient is a unit and the second has
the `I_1` factor `u-1`.  Pullback exchanges the powers of `I_0` and `I_1`.

Starting from exponents `(1,0)`, the transformation in (20) alternates

```text
(r,r-1) -> (r,r) -> (r+1,r),                       (21)
```

which proves (18).  The orders are exact, rather than lower bounds, because
(4) is not in either next ideal power.

Substituting `(u,t)=(t,t)` into (18) already proves that
`t^floor(n/2)` divides the expression in (6).  To prove that this is the
exact power and calculate the first surviving value, we determine the tangent
term at `I_0`.

## 4. Tangent polynomials and the factorial residue

Put

```text
a_m=ceil(m/2),                  b_m=floor(m/2),

A_m(z)=[t^a_m]K_m(tz,t-1),
B_m(z)=[t^b_m]K_m(1+tz,t-1).                         (22)
```

Here `[t^d]` denotes the first nonzero tangent coefficient, whose existence
at the displayed degree follows from (18) and (4).  Expanding (19) to first
order at the two points gives

```text
m odd:
 A_(m+1)(z)=-z B_m(-z),
 B_(m+1)(z)=A_m(1-z)+2z B_m(z);

m even:
 A_(m+1)(z)=-z B_m(-z)+2z A_m(z),
 B_(m+1)(z)=A_m(1-z).                               (23)
```

For example, at the first point the two coefficients in (19) are
`-tz+O(t^2)` and `2tz+O(t^2)`, while the pulled-back coordinate at the second
point is `-z+O(t)`.  At the second point they are `1+O(t)` and
`2tz+O(t^2)`, and the pulled-back first-point coordinate is `1-z+O(t)`.

The solution of (23), starting from `A_1(z)=z`, `B_1(z)=1`, is

```text
A_(2r-1)(z)=(-1)^(r-1) z(z+1)...(z+r-1),
B_(2r-1)(z)=(z-1)(z-2)...(z-r+1),

A_(2r)(z)=(-1)^r z(z+1)...(z+r-1),
B_(2r)(z)=(z+r)(z-1)(z-2)...(z-r+1).                (24)
```

Empty products have value one.  Substitution in (23) verifies (24)
inductively; no interpolation is used.

Now take `m=n-1` and `r=floor(n/2)=a_m`.  Equations (6), (22), and (24)
give

```text
P_n(t-1)
 =t^r A_(n-1)(1)+O(t^(r+1))
 =(-1)^floor((n-1)/2) r! t^r+O(t^(r+1)).            (25)
```

This proves both the exact multiplicity (7) and the normalized value (8).
Equation (9) follows by differentiating.

## 5. Initial rows

The first size polynomials are

```text
P_1(q)=1,
P_2(q)=1+q,
P_3(q)=1+3q+2q^2,
P_4(q)=1+6q+10q^2+6q^3+q^4,
P_5(q)=1+10q+30q^2+40q^3+27q^4+10q^5+2q^6.
```

Their factorizations begin

```text
P_3=(1+q)(1+2q),
P_4=(1+q)^2(1+4q+q^2),
P_5=(1+q)^2(1+8q+13q^2+6q^3+2q^4).
```

The factor theorem is algebraic and all-rank.  Positivity of the normalized
quotient is visible in these rows but is not proved here; it is a genuinely
stronger possible Boolean-cubulation question.

## Canonical implications

- Add the bivariate divided-difference recurrence (2)--(3) as the exact size
  refinement of Claim 53.
- Record the bivariate `q=-1` collapse (4), the exact half-rank divisibility
  (7), and the factorial residual (8)--(9).
- Add coefficientwise positivity or an object-level Boolean cubulation of the
  normalized quotient as a new exact finite opportunity; do not infer it from
  bounded rows.

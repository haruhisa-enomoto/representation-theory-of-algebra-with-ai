Date: 2026-08-12T04:13:51+09:00
Agent: codex
Type: theory

# Fibonacci formula for the complete trivariate parity enumerator

## Statement

Retain Claim 12's signed enumerator

```text
S_n(x,y)=D_(n+1)(x,y,-1)
        =sum_((T,F))x^b(T)y^e(T,F)(-1)^|T intersect F|.
```

Put `z=x(1-x)` and define the monomer--dimer polynomials

```text
U_0=1,
U_1=y,
U_(n+2)=yU_(n+1)+y(1-y)zU_n.                      (1)
```

Then, for every `n>=1`,

```text
S_n(x,y)=U_n(z,y)+(1-y)(1-x)U_(n-1)(z,y).         (2)
```

Equivalently,

```text
U_n(z,y)
 =sum_(k=0)^floor(n/2)
    binom(n-k,k)y^(n-k)(1-y)^k z^k,               (3)
```

so (2)--(3) are a closed finite formula for the entire bivariate signed
distribution.

In particular, `S_n` itself satisfies

```text
S_(n+2)=yS_(n+1)+y(1-y)x(1-x)S_n,                 (4)
S_0=1,
S_1=1+(y-1)x.
```

Thus the Genocchi-scale trivariate signed enumeration collapses exactly to
a path-tiling polynomial: a monomer has weight `y`, a dimer has weight
`y(1-y)x(1-x)`, and the second summand of (2) is a single boundary tile
followed by an `(n-1)`-board tiling.

Besides Claim 12's specializations, one obtains the new boundary-zero law

```text
S_n(0,y)=y^(n-1)                                  (n>=1).        (5)
```

Hence within the fiber `b(T)=0`, every event level except `e=n-1` is
parity-balanced, and the `e=n-1` level has signed excess one.  Equations
(2)--(3) determine the signed excess for every pair `(b,e)` explicitly.

The representation-theoretic interpretation has Claim 1's conditionality.
The operator recurrence and closed formula are `proved/agent`.

## 1. A quadratic operator algebra

Let `P` be the `q=-1` q-Gandhi transfer, let `X` be multiplication by `x`,
and put `R=P-X` as in Claim 12.  Put also `z=x(1-x)`; multiplication by `z`
commutes with `P`, `R`, and `X`.

Claim 11 gives `P^2=P`, Claim 12 gives `R^2=0`, and multiplication by `x`
satisfies

```text
X^2=X-z.                                           (6)
```

Since `P=R+X`, expansion of `P^2=P` using (6) gives

```text
RX+XR=R+z.                                         (7)
```

Let

```text
A=R+yX.
```

Using (6)--(7) and `R^2=0`, one obtains

```text
A^2
 =y(RX+XR)+y^2X^2
 =y(R+z)+y^2(X-z)
 =yA+y(1-y)z.                                     (8)
```

Claim 12 identifies `S_n=A^n1`.  Multiplying (8) by `A^n1` proves the
recurrence (4).  The initial values follow from

```text
A1=R1+yx=1-x+yx.
```

## 2. Solution of the recurrence

The polynomial `U_n` in (1) is the ordinary weighted tiling polynomial of
a path of length `n`.  Choosing the positions of `k` nonoverlapping dimers
gives (3).

Both sides of (2) satisfy recurrence (4).  At `n=1`, the right side is

```text
y+(1-y)(1-x)=1+(y-1)x=S_1.
```

At `n=2`, or equivalently by setting `U_(-1)=0`, the same initial-value
check holds.  Uniqueness for the second-order recurrence proves (2) in all
ranks.

More explicitly, the standard fundamental-solution identity is

```text
S_n=U_n+(S_1-y)U_(n-1),
S_1-y=(1-y)(1-x),
```

which is (2).

## 3. Numerical consequences

At `x=1`, one has `z=0` and the boundary term in (2) vanishes, giving
`S_n(1,y)=y^n`.  At `y=1`, the dimer weight and boundary term vanish, giving
`S_n(x,1)=1`.  At `x=0`, again `z=0`, and

```text
S_n(0,y)=y^n+(1-y)y^(n-1)=y^(n-1),
```

proving (5).

The exact y-adic valuation and extremal coefficients of Claim 12 also
follow immediately.  For `n=2m+1`, only the boundary term of (2), with `m`
dimers in `U_(2m)`, contributes to `y^m`; it gives

```text
x^m(1-x)^(m+1).
```

For `n=2m`, the `m`-dimer term of `U_(2m)` and the `(m-1)`-dimer term of
the boundary summand contribute; their sum is

```text
x^(m-1)(1-x)^m(x+m).
```

Thus (2) strictly strengthens Claim 12 rather than supplying a separate
bounded specialization.

## Canonical implications

- The complete `(boundary,event)`-refined parity distribution has a closed
  Fibonacci/monomer--dimer formula.
- Claim 12's divisibility and extremal coefficients are consequences of a
  second-order recurrence.
- The `b(T)=0` fiber has signed event enumerator exactly `y^(n-1)`.
- The parity transfer generates a quadratic algebra over `C[x(1-x)]`, not
  merely an isolated nilpotent relation.

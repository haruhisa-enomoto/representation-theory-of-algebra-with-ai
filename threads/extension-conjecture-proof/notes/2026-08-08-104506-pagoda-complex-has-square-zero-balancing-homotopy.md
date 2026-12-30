# The Pagoda complex already has a square-zero balancing homotopy

Date: 2026-08-08T10:45:06+09:00
Agent: codex
Type: exact diagnostic obstruction

## Statement

Let

```text
B=k[z]/(z^d)                         (d>=2),
R=B^e=k[x,y]/(x^d,y^d),
delta=x-y,
N=sum_(i=0)^(d-1) x^(d-1-i)y^i.
```

Then `delta N=N delta=0`, and the finite minimal free `R`-complex

```text
0 -> R --delta--> R --N--> R --delta--> R -> 0           (1)
```

in homological degrees `3,2,1,0` satisfies

```text
H_0(C)~=B,
H_1(C)=H_2(C)=0,
H_3(C)=(N)!=0.                                           (2)
```

Its free-rank vector is `(1,1,1,1)`, the zero-Euler Pagoda vector.
Moreover multiplication by `delta` on `C` has a strict null-homotopy `h`
with `h^2=0`: take

```text
h_0=id:R=C_0 -> C_1=R,
h_1=0,
h_2=id:R=C_2 -> C_3=R,
h_3=0.                                                   (3)
```

Then

```text
d h+h d=delta id_C,
h^2=0.                                                   (4)
```

Consequently the underlying perfect `B^e`-complex, its standard initial
matrix-factorization maps `delta,N`, and even a coherent square-zero
balancing homotopy do not exclude the bounded Pagoda pattern. Any stronger
Extension argument must use additional descent/coring information or the
ordinary finite-dimensional idempotent realization.

## Proof of the homology calculation

The factorization identity is

```text
(x-y)N=x^d-y^d=0 in R.
```

It remains to identify the two annihilators. The quotient
`R/(delta)` is `B`, so the ideal `(delta)` has dimension `d^2-d`. The
elements

```text
N, Ny, ..., Ny^(d-1)
```

are linearly independent: the coefficient of `x^(d-1)y^j` in `Ny^j` is
one and it is zero in every `Ny^ell` with `ell!=j`. Thus `(N)` has
dimension at least `d`. Since `(N) subseteq ann(delta)` and multiplication by
`delta` has image dimension `d^2-d`, rank-nullity gives

```text
ann(delta)=(N).
```

Multiplication by `N` has image `(N)` of dimension `d`, so its kernel has
dimension `d^2-d`. The inclusion `(delta) subseteq ann(N)` and the dimension
calculation give

```text
ann(N)=(delta).
```

These identities prove (2). They are characteristic-free.

## Proof of the homotopy identities

At degrees zero and two, `d h` is multiplication by `delta`; at degrees one
and three, `h d` is multiplication by `delta`. The other summand is zero in
each degree, proving the first identity in (4). No two consecutive
components of `h` are nonzero, so `h^2=0`.

Reducing modulo the maximal ideal `(x,y)`, the differential of `C` becomes
zero while `h` pairs degrees `0` with `1` and `2` with `3`. Thus the
ordinary trace obstruction is exactly the Euler cancellation already
recorded in claim 2; the strict homotopy contains no hidden second
divisibility condition.

## Boundary exposed

This complex is not asserted to be `B tensor_A^L B` for an ordinary
finite-dimensional idempotent quotient, nor is a derived-coring structure
asserted here. Those are precisely the still-available realization inputs.
The diagnostic rules out a weaker proposed proof: one cannot improve the
Euler trace merely by choosing the canonical balancing homotopy coherently,
requiring it to square to zero, or retaining the first `delta,N,delta`
matrix-factorization segment.

## Canonical implications

- The zero-Euler Pagoda boundary has an exact finite `B^e` model for every
  `d>=2` and every field.
- Multiplication by the left-right loop difference is null-homotopic by a
  strict square-zero homotopy on that model.
- Secondary arguments must detect genuine descent/coring or ordinary-
  algebra realization data, not just a more coherent version of claim 2's
  balancing homotopy.

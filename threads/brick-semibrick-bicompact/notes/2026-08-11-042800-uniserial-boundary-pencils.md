# A truncated-polynomial boundary of length four carries an infinite semibrick

Date: 2026-08-11T04:28:00+09:00
Agent: codex

## Setup

Let `A` be a finite-dimensional algebra over an algebraically closed field.
Let `D,U[1]` be a positive/negative pair in a two-term simple-minded
collection, with

```text
Hom_A(U,D)=k f,
```

and suppose `f` is monic.  Let

```text
g:U -> E,                    E in Filt(D),                  (1)
```

be the minimal left `Filt(D)`-approximation used in simple-minded mutation.
Assume that `E` has `D`-length `a>=4` and admits a radical shift `r` for
which

```text
End_A(E)=k[r]/(r^a),
r^(a-1)=jp,                                                 (2)
```

where `p:E -> D` and `j:D -> E` are its unique relative top projection and
socle embedding.  In particular, `E` is uniserial and the same
self-extension direction continues through all its layers.  Call this the
**truncated-polynomial** or **cyclic uniserial** case.

Then `mod A` contains an infinite semibrick.

## The affine family

The approximation property identifies

```text
End_A(E) -> Hom_A(U,E),              h |-> hg              (3)
```

bijectively, and `pg=f`.

For every `lambda in k`, define

```text
G_lambda=(g, (r+lambda r^(a-1))g): U direct-sum U -> E.    (4)
```

Every `G_lambda` is monic.  If `G_lambda(u,v)=0`, applying `p` gives
`f(u)=0`, hence `u=0`.  Multiplying the remaining equality by `r^(a-2)`
gives

```text
r^(a-1)g(v)=jf(v)=0,
```

so `v=0`.  Put

```text
C_lambda=coker(G_lambda).                                  (5)
```

The triangle of (4) is a short exact sequence in the simple-minded heart

```text
0 -> E -> C_lambda -> U[1]^(2) -> 0.                       (6)
```

Thus every `C_lambda` is simultaneously a heart object and an ordinary
`A`-module.

## Hom calculation

Write `S=D` and `T=U[1]` for the two relevant simple objects of the heart.
The extension class of (6), under

```text
Ext^1_H(T,E)=Hom_A(U,E)=End_A(E),
```

is the row

```text
(1, r+lambda r^(a-1)) in (k[r]/(r^a))^2.                  (7)
```

The pushout of (6) along `p:E -> S` has class `(f,0)`, so
`Hom_H(C_lambda,S)=0`; moreover the only simple quotients of `C_lambda` are
the two copies of `T`.  Hence `E` is the heart radical of `C_lambda`, and
every morphism `C_lambda -> C_mu` restricts to some

`h in End(E)` and induces a matrix

```text
M=[x y; z w] in Mat_(2 x 2)(k)
```

on the top.  Compatibility with (8) is

```text
h(1, r+lambda r^(a-1))
  =(1, r+mu r^(a-1))M.                                    (8)
```

The first coordinate gives

```text
h=x+zr+z mu r^(a-1).
```

Substitution into the second coordinate and comparison of the coefficients
of `1,r,r^2,r^(a-1)` (which are distinct because `a>=4`) gives

```text
y=0,             w=x,             z=0,
x lambda=x mu.                                             (9)
```

If `lambda!=mu`, equation (9) forces `x=0`, hence `h=0=M`.
If `lambda=mu`, it forces the morphism to be the scalar `x`.  Therefore

```text
Hom_A(C_lambda,C_mu)=0              (lambda!=mu),
End_A(C_lambda)=k.                                         (10)
```

Since the field is infinite, `{C_lambda | lambda in k}` is an infinite
semibrick.

This is the intrinsic heart version of the elementary family for

```text
k(1 --m--> 2, loop x at 2)/(x^4):
```

take the length-four Jordan block on vertex `2` and let the two rows of the
arrow matrix span `e_1` and `e_2+lambda e_4`.  The same family works for
every truncation exponent at least four.

## Rank-two consequence

Apply the result to the chain in claims 39--41.  On every monic edge, the
mutation target `E_i` already has simple relative top and socle.  If its
endomorphism action is truncated-polynomial as in (2), a counterexample
must have

```text
a_i<=3.                                                    (11)
```

Thus a monic edge with `a_i>=4` can survive only if the unique first
self-extension direction does not continue as one global radical shift.
Claim 43 subsequently shows that `E_i` must be uniserial, so only the second
possibility survives: the successive extension direction changes and
`End(E_i)` is smaller than a truncated polynomial algebra.
Claim 41 still says that the first radical layer is one-dimensional.

## Canonical implications

- A monic boundary with a truncated-polynomial filtered approximation of
  length at least four produces an explicit affine-line semibrick.
- In a rank-two counterexample, every cyclic-uniserial monic exchange
  coefficient is at most three.
- A monic coefficient at least four has a simple first radical layer but
  must change its successive self-extension directions.

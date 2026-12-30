# Cartan cancellation forces two dense cross-Hom contractions

Date: 2026-08-11T03:37:35+09:00
Agent: codex

## Minimum-rank images in an arbitrary Hom space

Let `X,Y` be finite-dimensional modules and let

```text
s=min{rank(f) | 0 != f in Hom_A(X,Y)}.
```

The image of every rank-`s` map is a brick, and the distinct isomorphism
types of these images form a semibrick.  Indeed, if
`0 != h:im(f) -> im(g)` for two minimum-rank maps, then

```text
X -> im(f) --h--> im(g) -> Y
```

is a nonzero map from `X` to `Y` of rank at most `s`.  Minimum rank forces
rank exactly `s`, and since both images have dimension `s`, `h` is an
isomorphism.  Taking `f=g` also proves that each image is a brick.

Put `d=dim_k X`, `e=dim_k Y`, and `h=dim_k Hom_A(X,Y)`.  Restriction to any
fixed `(d-s+1)`-dimensional subspace of `X` is injective on `Hom_A(X,Y)`:
a map in its kernel has rank at most `s-1`.  Likewise, composition with a
quotient of `Y` having dimension `e-s+1` is injective.  Hence

```text
h <= min(e(d-s+1), d(e-s+1)).                              (1)
```

In particular, if `h>=alpha*d*e`, then

```text
s <= (1-alpha) min(d,e)+1.                                 (2)
```

Thus a positive-density Hom subspace always contracts to brick images whose
dimension is uniformly separated from the smaller endpoint dimension.

## The two cross-Hom spaces on the rank-two chain

Retain the two-simple minimal-counterexample chain of claims 37 and 39 and
write

```text
X=T_i,                    Y=T_(i-1),
d_i=dim_k X,              d_(i-1)=dim_k Y,
e_i=dim_k End_A(X),       e_(i-1)=dim_k End_A(Y),
p_i=dim_k Hom_A(X,Y),     q_i=dim_k Hom_A(Y,X).
```

The module `M_i=X direct-sum Y` is a classical tilting module.  Its
endomorphism algebra has Cartan matrix, up to the harmless transpose
convention,

```text
C_i = [ e_i   p_i ]
      [ q_i e_(i-1) ].                                     (3)
```

The g-matrix of `M_i` is unimodular and gives the standard Cartan congruence
between `End_A(M_i)` and `A`.  Therefore, for the fixed integer
`Delta=det C_A`,

```text
e_i e_(i-1)-p_i q_i=Delta.                                 (4)
```

Claim 33 gives a constant `c>0` such that, on the sufficiently large tail,

```text
e_j>=c d_j^2.
```

Since both cross-Hom spaces are subspaces of
`Hom_k(k^(d_i),k^(d_(i-1)))`, each of `p_i,q_i` is at most
`d_i d_(i-1)`.  Equation (4) consequently yields, separately for both
cross-Hom dimensions,

```text
p_i, q_i >= c^2 d_i d_(i-1)
             - |Delta|/(d_i d_(i-1)).                      (5)
```

After shortening the tail and replacing `c^2` by any smaller positive
constant `alpha`, both cross-Hom spaces have dimension at least
`alpha d_i d_(i-1)`.  Applying (2) in both directions gives minimum-rank
maps

```text
X -> Y,                 Y -> X
```

whose brick images have dimension at most

```text
(1-alpha) min(d_i,d_(i-1))+1.                              (6)
```

For each direction and each fixed edge, all minimum-image types form a
semibrick.  Thus a counterexample has to compress two positive-density
rectangular matrix spaces on every large edge into only finitely many brick
image types per edge, while claim 39 simultaneously forces a nonperfect
loop at least once every three vertices.

## Loop interpretation

Let `Gamma_i=End_A(T_i direct-sum T_(i-1))`, and let `J_i` be its radical.
The simple `Gamma_i`-module corresponding under the tilting equivalence to
`B_i` has self-Ext space dual to the loop space

```text
rad End_A(T_i) /
((rad End_A(T_i))^2
 + Hom_A(T_(i-1),T_i) Hom_A(T_i,T_(i-1))).                 (7)
```

Here the product denotes the span of endomorphisms factoring through the
other tilting summand.  Formula (7) is the standard description
`e_i J_i e_i/e_i J_i^2 e_i` of loops in the ordinary quiver of a basic
endomorphism algebra.  Hence claim 39 says that (7) is nonzero at least once
in every three consecutive positions.  The residual quadratic centralizer
cannot therefore be modeled solely by deep powers or by maps factoring
through the adjacent summand; genuinely irreducible radical endomorphisms
occur with positive density.

## Canonical implications

- Minimum-rank images in any nonzero module Hom space are bricks and form a
  semibrick by isomorphism type.
- On every large rank-two cover edge of a minimal counterexample, both
  cross-Hom spaces have dimension bounded below by a fixed positive multiple
  of the full rectangular matrix space.
- Each direction therefore supplies a uniform cross-contraction to smaller
  brick images.  An infinite set of image types on a single edge would
  already settle Enomoto's conjecture.
- The remaining case must realize dense cross-Hom spaces, quadratic local
  corners, and frequent irreducible loop classes simultaneously.

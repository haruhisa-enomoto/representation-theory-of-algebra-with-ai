# Determinantal geometry sharpens the minimum-rank contraction

Date: 2026-08-11T02:46:04+09:00
Agent: codex

## Result

Let `T` be one of the large indecomposable tau-rigid modules in claim 33,
and put

```text
d=dim_k T,       m=dim_k End_A(T),
s=min {rank f | 0!=f in End_A(T)}.
```

Over an algebraically closed field,

```text
m <= (d-s+1)^2.                                             (1)
```

Since claim 33 gives `m>=c d^2`, after choosing `0<c<=1` this implies

```text
s <= (1-sqrt(c))d+1.                                       (2)
```

The minimum-rank map can be chosen square-zero, so independently

```text
s <= floor(d/2).                                            (3)
```

Consequently the contracted brick `I=im f` can be chosen with

```text
dim I <= min {floor(d/2),(1-sqrt(c))d+1}.                   (4)
```

There is also information on the size of the minimum-rank locus.  In the
projective space of endomorphisms, put

```text
X_s=P(End_A(T)) intersect {rank <= s}.
```

Every point of `X_s` has rank exactly `s`, and

```text
dim X_s >= m-(d-s)^2-1.                                    (5)
```

Finally, equality in (3) has a homological meaning.  If `d=2s`, then

```text
0 -> I -> T -> I -> 0                                     (6)
```

is a nonsplit self-extension.  Hence `Ext^1_A(I,I)!=0`.  In particular, a
rigid contracted brick always satisfies `s<d/2`; the extremal half-rank case
escapes the pencil criterion of claim 35 precisely through its self-extension
alternative.

## Proof

Let `D_(s-1)` be the projective determinantal variety of nonzero
`d`-by-`d` matrices of rank at most `s-1`.  Its codimension in
`P(End_k(T))=P^(d^2-1)` is

```text
(d-s+1)^2.
```

By definition of `s`, the linear projective space
`P(End_A(T))`, of dimension `m-1`, is disjoint from `D_(s-1)`.
The projective dimension theorem therefore gives

```text
m-1 < (d-s+1)^2,
```

which is equivalent to (1).  Combining (1) with `m>=c d^2` gives (2).

Claim 33 supplies a minimum-rank endomorphism `f` with `f^2=0`.  Thus
`im f subset ker f`, whence `s<=d-s`, proving (3) and (4).

The projective determinantal variety `D_s` of matrices of rank at most `s`
has dimension

```text
d^2-(d-s)^2-1.
```

The projective dimension theorem applied to
`P(End_A(T)) intersect D_s` gives (5).  There are no nonzero matrices of
smaller rank in this intersection, so all its points have rank `s`.

If `d=2s`, the containment `im f subset ker f` is an equality.  Corestricting
`f` to its image gives (6).  A splitting would decompose `T` as
`I direct-sum I`, contrary to the indecomposability of `T`.  Thus (6) is
nonsplit and represents a nonzero self-extension.

## Canonical implications

- Every residual quadratic centralizer contains a square-zero brick image of
  at most half the ambient module dimension; over the algebraically closed
  base the quadratic lower bound gives the additional square-root estimate.
- When the determinantal lower bound (5) is positive, the counterexample has
  a positive-dimensional family of minimum-rank maps even though only
  finitely many image-brick types may occur for a fixed `T`.
- The half-rank boundary is not a rigid-pencil case: it canonically produces
  a self-extension of the contracted brick.

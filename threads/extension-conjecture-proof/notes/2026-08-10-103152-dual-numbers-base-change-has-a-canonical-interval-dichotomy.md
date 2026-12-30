# Dual-numbers base change has an interval dichotomy

Date: 2026-08-10T10:31:52+09:00
Agent: codex
Type: proof and structural reduction for the bounded one-loop branch

## Setup

Let `A` be a finite-dimensional split basic algebra over a field `k`, let
`p` be primitive, put `f=1-p`, and suppose

```text
dim_k Ext_A^1(S_p,S_p)=1.
```

Write `J=rad(A)` and

```text
B=A/(AfA+J^2)=k[epsilon]/(epsilon^2).
```

Assume for contradiction that the marked self-Ext is bounded.  Let

```text
b_i=dim_k Ext_A^i(S_p,S_p),
M=max{i:b_i!=0},
```

and let `P_bullet->S_p` be the minimal right projective resolution.  The
base-changed complex is

```text
L=P_bullet tensor_A B:
0 -> B^(b_M) -> ... -> B^(b_1) -> B -> 0.              (1)
```

Every differential in (1) is uniquely `epsilon D_i` for a scalar matrix

```text
D_i:k^(b_i)->k^(b_(i-1)).                              (2)
```

There is no equation on two consecutive `D_i`: the complex equation holds
automatically because `epsilon^2=0`.

## Interval decomposition

The matrices (2) form a finite-dimensional representation of the
equioriented line quiver

```text
M -> M-1 -> ... -> 1 -> 0.
```

The elementary type-`A` decomposition writes it uniquely, up to permutation,
as a direct sum of interval representations `[a,b]`, `0<=a<=b<=M`.  Scalar
basis changes lift to `B`-bases, so (1) decomposes as a complex into interval
complexes

```text
I[a,b]:  B --epsilon--> B --epsilon--> ... --epsilon--> B,
```

supported in degrees `a,...,b`.  Its homology is

```text
H_a(I[a,b])=S_p,       H_b(I[a,b])=S_p                (a<b),
H_a(I[a,a])=B,
```

and its other homology vanishes.

Since `b_0=1`, exactly one interval contains degree zero.  Call it the
distinguished interval; it necessarily starts at zero.

This recovers Claim 68's terminal dichotomy geometrically.  The number

```text
q=dim ker(D_M)
```

is exactly the multiplicity of the singleton interval `[M,M]`.  Thus the
terminal free `B`-summand branch is literally a terminal singleton barcode,
whereas `q=0` means that every interval meeting degree `M` continues at
least one step to the left.

## Every proper interval projection is nonliftable

Let `e_C` be the strict chain projection in (1) onto any nonempty proper
union `C` of its interval summands.  Suppose `e_C` were the base change of a
chain endomorphism `E` of `P_bullet`.

If `C` omits the distinguished interval, then `E` induces zero on `S_p`.
The comparison theorem makes `E` null-homotopic, hence makes `e_C`
null-homotopic after base change.  This is impossible because every interval
summand has nonzero endpoint homology.

If `C` contains the distinguished interval, then `E` induces the identity
on `S_p`.  The comparison theorem makes `E` homotopic to the identity, hence
makes `1-e_C` null-homotopic.  The complementary nonempty union again has
nonzero endpoint homology, a contradiction.

Consequently every proper interval projection is nonliftable.  Claims
69--70 can therefore be applied simultaneously to all barcode cuts: a
bounded realization with more than one interval is a filtered indecomposable
coupling of interval complexes, and every cut has a bridge-linear or first
radical cross-obstruction.

## The one-interval branch

If (1) has only one interval, it is necessarily `[0,M]`.  Therefore

```text
b_0=b_1=...=b_M=1.                                    (3)
```

The dual of every `D_i` is right Yoneda multiplication by the unique loop
class `alpha`.  All `D_i` are isomorphisms in the interval `[0,M]`, so

```text
Ext_A^*(S_p,S_p) ~= k[alpha]/(alpha^(M+1)),       |alpha|=1.   (4)
```

This branch also forces the full local vertex quotient to be the dual
numbers.  Indeed, with one loop that quotient is `k[x]/(x^d)` for some
`d>=2`, and the first two base-changed differentials are multiplication by
`x` and `x^(d-1)`.  After passage to `B=k[x]/(x^2)`, the second scalar map
`D_2` is nonzero exactly when `d=2`.  The interval `[0,M]` has `D_2=1`, so

```text
A/AfA ~= k[x]/(x^2).                                  (5)
```

Since the square of the radical of this quotient is zero,
`pJ^2 subset pAfA`.  Claim 67's formula therefore simplifies to

```text
K_alpha=pJ^2+pAfA=pAfA.                               (5a)
```

There is a second useful rigidity statement.  Let `K_alpha` be the universal
one-loop kernel from Claim 67, so

```text
0 -> K_alpha -> pJ -> S_p -> 0.
```

In the long exact Ext sequence, the maps

```text
Ext_A^i(S_p,S_p) -> Ext_A^i(pJ,S_p)
                   ~= Ext_A^(i+1)(S_p,S_p)
```

are right multiplication by `alpha`.  By (4) they are isomorphisms for
`0<=i<M`.  Exactness therefore gives

```text
Ext_A^i(K_alpha,S_p)=0                    (i!=M-1),
dim_k Ext_A^(M-1)(K_alpha,S_p)=1.                     (6)
```

Thus the factor-through-complement ideal `pAfA`, as a right module, has
exactly one marked projective
in all degrees: one copy of `pA` in degree `M-1`.  The generalized-Pagoda
branch is an isolated marked correction return between an away-supported
prefix and an away-supported infinite tail.

If `char(k)=0`, Claim 71's Euler identity applied to (3) forces `M` to be
odd.  Claim 4 gives `M>=2`, hence `M>=3`.  Thus the one-interval branch is
an odd-terminal generalized Pagoda string; the vector `(1,1,1,1)` is its
shortest case.

## Boundary exposed

The old `q>0/q=0` split saw only the last arrow of (2).  The interval
decomposition retains the entire linear ancestry of every terminal marked
block.  It leaves two exact tasks:

1. exclude the single generalized-Pagoda interval `[0,M]`; or
2. for several intervals, propagate the connected family of nonliftable cut
   projections through the radical filtration.

Claim 72 no longer licenses treating one isolated cross-matrix.  The useful
object is the whole finite interaction graph whose vertices are barcode
intervals and whose every proper cut has a nonzero lifting obstruction.

## Canonical implications

- A bounded one-loop base-changed resolution has a canonical finite interval
  decomposition.
- The top Yoneda cokernel is the number of terminal singleton intervals.
- Every proper union of intervals has a nonliftable chain projection.
- A one-interval bounded pattern has self-Ext algebra
  `k[alpha]/(alpha^(M+1))` and local quotient `k[x]/(x^2)`; its universal
  loop kernel is the ideal `pAfA` and has one isolated marked correction
  return.  In characteristic zero its terminal degree is odd.

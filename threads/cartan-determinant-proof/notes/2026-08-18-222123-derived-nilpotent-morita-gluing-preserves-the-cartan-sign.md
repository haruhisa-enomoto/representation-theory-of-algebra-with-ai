# Derived-nilpotent Morita gluing preserves the Cartan sign

Date: 2026-08-18T22:21:23+09:00

Agent: codex

## Status

The determinant factorization below is proved/agent. Green--Psaroudakis's
global-dimension bound and the consequences of their tight-resolution
hypothesis are proved/literature with exact source locators below. The result
is a closure theorem and a diagnosis of Claim 53's cyclic boundary; it is not
a proof that arbitrary cyclic interaction among Auslander--Reiten components
is derived nilpotent.

## Two-block theorem

Let `A` and `B` be finite-dimensional split-basic algebras of finite global
dimension, let `_A N_B` and `_B M_A` be finite-dimensional bimodules, and form
the zero-pairing Morita-context algebra

```text
Lambda = [[A,N],[M,B]].
```

Thus both products `M tensor_A N -> B` and `N tensor_B M -> A` used in the
matrix multiplication are zero. Grouping simples first over `A` and then
over `B`, write

```text
C(Lambda)=[[C_A,X],[Y,C_B]],
```

where the columns of `X` are the composition vectors of the left `A`-modules
`N e_j`, and the columns of `Y` are the composition vectors of the left
`B`-modules `M e_i`.

Assume that one derived round trip vanishes, for example

```text
N tensor_B^L M = 0
```

in the derived category of `A`-`A`-bimodules. Then

```text
det C(Lambda)=det C_A det C_B.                         (1)
```

In particular, if `det C_A=det C_B=1`, then

```text
det C(Lambda)=1.                                      (2)
```

The same conclusion follows from the other derived round trip
`M tensor_A^L N=0`.

## Proof

Finite global dimension makes `C_A` and `C_B` unimodular. Put

```text
U=C_A^(-1)X,                 V=C_B^(-1)Y.
```

The matrix `V` is the map on projective-coordinate `K_0` induced by
`M tensor_A^L -`, and `U` is the corresponding map induced by
`N tensor_B^L -`. Hence the assumed derived vanishing gives

```text
UV=0.                                                   (3)
```

Now

```text
diag(C_A,C_B)^(-1) C(Lambda)
  = I+T,                 T=[[0,U],[V,0]].               (4)
```

Equation (3) implies `(VU)^2=V(UV)U=0`, and therefore `T^4=0`. Thus `T` is
nilpotent and `det(I+T)=1`. Taking determinants in (4) proves (1).

This proof also gives the finite-block version. If a primitive-idempotent
partition has diagonal Cartan blocks `C_i`, set

```text
D=diag(C_i),             T=D^(-1)(C-D).
```

Whenever every `C_i` is unimodular and `T` is nilpotent, one has

```text
det C=product_i det C_i.                                (5)
```

Derived nilpotence of the corresponding cross-block tensor functors is a
categorical sufficient condition for this matrix nilpotence.

## Tight Morita contexts

Green--Psaroudakis define tight projective resolutions for the two cross
bimodules. If both cross bimodules have the relevant tight resolutions,
their argument produces projective resolutions on which the opposite cross
tensor functor is identically zero. Consequently

```text
M tensor_A N = 0,       N tensor_B M = 0,
Tor_i^A(M,N)=0,         Tor_i^B(N,M)=0                  (6)
```

for every `i>=0`; see Edward L. Green and Chrysostomos Psaroudakis,
*On Artin Algebras Arising from Morita Contexts*, arXiv:1303.2083v2,
source lines 2062--2078. Thus both derived round trips vanish and (1)
applies. Their Theorem 5.9 also proves

```text
gldim Lambda <= gldim A + gldim B + 1                  (7)
```

under the same tight hypotheses; see source lines 1719--1742.

It follows that any class of finite-global-dimension algebras already known
to satisfy the Cartan determinant conjecture is closed under tight
zero-pairing Morita gluing.

## What this says about the projective-component cycle

A directed cycle after grouping projectives into Auslander--Reiten
components is not itself a homological obstruction. Green--Psaroudakis give
an explicit radical-square-zero algebra of global dimension four whose
two-block Morita decomposition has nonzero bimodules in both directions and
zero pairings; see source lines 1747--1773. Thus the proof of Claim 53 cannot
be extended by declaring every block cycle incompatible with finite global
dimension.

The correct strengthening is derived rather than graph-theoretic. If the
round trips across a cyclic block decomposition vanish after deriving, their
normalized `K_0` operators are nilpotent and the cycle is harmless for the
Cartan sign. The unresolved case requires cyclic excursions which remain
nonzero on derived `K_0`. In the standard-component setting there is a
second linked difficulty: a diagonal corner need not be convex, so finite
global dimension of the ambient algebra need not pass to that corner. The
cross-component excursions may be exactly what cancels its infinite
resolutions.

Thus the live standard-component obstruction consists of two simultaneous
failures:

1. at least one cyclic cross-component tensor excursion is nonzero on
   derived `K_0`; and
2. at least one nonconvex mesh corner cannot be treated by the
   finite-global-dimension graded-Cartan theorem on its own.

This is strictly sharper than the existence of a directed component cycle or
of nonzero `rad^infinity` maps.

## Canonical implications

- Tight zero-pairing Morita gluing preserves Cartan determinant one.
- A cycle in a coarse block or projective-component graph is not by itself
  incompatible with finite global dimension.
- Claim 53's cyclic residual can only survive through derived-nonnilpotent
  excursions together with loss of finite global dimension in the
  nonconvex diagonal mesh corners.

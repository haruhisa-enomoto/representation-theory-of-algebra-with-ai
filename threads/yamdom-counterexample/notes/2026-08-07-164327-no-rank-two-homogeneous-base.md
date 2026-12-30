Date: 2026-08-07T16:43:27+09:00
Agent: codex

# No split rank-two 2-homogeneous 3-representation-finite base

## Proposed construction and reduction

Darpö--Iyama, arXiv:1702.01866v3, source lines 957--972, prove that the
ordinary trivial extension of a `2`-homogeneous `d`-representation-finite
algebra is self-injective and `(d+1)`-representation-finite.  For `d=3`, a
two-simple base would therefore give a two-simple self-injective algebra with
a `4`-cluster-tilting module, and any nonprojective summand would be rigid in
degrees one through three.

The required two-simple base cannot exist in the split basic setting.

## Cartan obstruction

Assume that `Lambda` is a split basic finite-dimensional algebra of finite
global dimension, with exactly two simple modules, and that it is
`2`-homogeneous for `d=3`.  Let `F` be the integral automorphism of
`K_0(D^b(mod Lambda))` induced by the derived Nakayama functor `nu`.

The equality

```text
nu_3^2(Lambda) = Lambda[-3],       nu_3 = nu[-3],
```

and Krull--Schmidt uniqueness give

```text
F^2 = -P,
```

where `P` is the permutation matrix induced on the two indecomposable
projective summands.  Since `det(F)=1` in rank two, `det(F^2)=1`.  If `P`
were the transposition, `det(-P)=-1`; hence `P=I`.  Therefore

```text
F^2=-I,       trace(F)=0.
```

Write the Cartan matrix as

```text
C = [a b]
    [c d].
```

Up to the immaterial global sign convention distinguishing the Serre and
Coxeter transformations, the Nakayama action is `C^(-T) C`.  Consequently

```text
trace(F) = (2ad-b^2-c^2)/(ad-bc).
```

Thus `trace(F)=0` implies

```text
2ad=b^2+c^2,
det(C)=ad-bc=(b-c)^2/2.
```

Finite global dimension makes the Cartan map
`K_0(proj Lambda) -> K_0(mod Lambda)` an isomorphism, so `C` is unimodular:
`|det(C)|=1`.  The displayed equality forces `det(C)>0` and hence

```text
(b-c)^2=2,
```

which has no integral solution.  This is a contradiction.

## Boundary

The proof uses split basicness when identifying the ordinary integral Cartan
matrix and its Euler inverse.  This is exactly the setting of the explicit
quiver-algebra construction route.  It does not claim an obstruction for
arbitrary nonsplit species.

It also excludes only the particular ordinary trivial-extension shortcut.  A
two-simple self-injective algebra might conceivably be `4`-representation-
finite by a different orbit construction, or merely contain one isolated
3-rigid module without any `4`-cluster-tilting module.

## Canonical implications

- Do not search for a two-simple `2`-homogeneous
  `3`-representation-finite quiver algebra: none exists.
- Search directly among structured representation-infinite two-simple
  self-injective algebras or among more general orbit-algebra constructions.

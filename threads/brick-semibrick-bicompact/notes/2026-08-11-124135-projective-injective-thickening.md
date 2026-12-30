# Asai transfers through projective-injective thickenings

Date: 2026-08-11T12:41:35+09:00

Agent: codex

Status: proved/agent

## Transfer theorem

Let `A` be a finite-dimensional algebra, let `I` be a two-sided ideal, and
put `B=A/I`. Assume that every indecomposable `A`-module not annihilated by
`I` is projective-injective. If Asai's bicompact-torsion conjecture holds for
`B`, then it holds for `A`.

This applies over an algebraically closed field to every self-injective
algebra `A` with `(rad A)^3=0`, taking `I=(rad A)^2`. Therefore Asai's
conjecture holds for all such algebras, without weak symmetry.

## Restricting a bicompact torsion class

Let `T` be a bicompact torsion class in `mod A`, and set

```text
U = T intersect mod B.
```

The class `U` is a torsion class in `mod B`. We prove that it is bicompact.

Since `T` is compact, write `T=T_A(M)`. Put `bar M=M/IM`. We claim

```text
U = T_B(bar M).                                             (1)
```

The inclusion from right to left is immediate. For the reverse inclusion,
an object of `T_A(M)` has a finite filtration by quotients of finite sums of
`M`. Suppose the final object is a `B`-module. If one filtration factor had
a projective-injective direct summand `P` not annihilated by `I`, projectivity
would split `P` into that filtration stage and injectivity would make it
persist as a direct summand through every later stage. This is impossible in
the final `B`-module. Thus every filtration factor is a `B`-module. Any map
from a sum of copies of `M` to such a factor kills `IM`, and hence factors
through a sum of copies of `bar M`. This proves (1), so `U` is compact.

For the cocompact half, write

```text
T^perp = F_A(N)
```

and let

```text
N[I] = {x in N | Ix=0}
```

be the largest `B`-submodule of `N`. First,

```text
U^perp_B = T^perp intersect mod B.                          (2)
```

Only the reverse inclusion needs proof. Let `Y` be a `B`-module with
`Hom_B(U,Y)=0`. Every indecomposable summand of an object of `T` is either
in `U` or is projective-injective. If `P` is one of the latter and
`f:P->Y`, then `f` factors through `P/IP`, which is a quotient of `P` lying
in `U`; hence `f=0`. Thus `Hom_A(T,Y)=0`, proving (2).

The same filtration argument, now using submodules instead of quotients,
gives

```text
T^perp intersect mod B = F_B(N[I]).                         (3)
```

Indeed a projective-injective factor outside `mod B` would split into its
filtration stage and persist to the final `B`-module, while every `B`-submodule
of a sum of copies of `N` lies in the corresponding sum of copies of `N[I]`.
Equations (2)--(3) show that `U` is cocompact.

## Lifting functorial finiteness

By Asai's conjecture for `B`, there is a `B`-module `V` with

```text
U = Fac_B(V).
```

Let `P_T` be the direct sum of the finitely many indecomposable
projective-injective `A`-modules outside `mod B` which belong to `T`. Every
module in `T` is a direct sum of an object of `U` and copies of summands of
`P_T`, by the hypothesis on indecomposables. Consequently

```text
T = Fac_A(V direct-sum P_T).
```

Thus `T` is functorially finite, proving the transfer theorem.

## The self-injective radical-cube-zero case

Let `A` be self-injective with `J^3=0`. Claim 65 proves that every
indecomposable nonprojective module is annihilated by `J^2`. Therefore every
indecomposable outside `mod(A/J^2)` is projective-injective, exactly the
transfer hypothesis. The quotient `A/J^2` has radical square zero, so Claim
15 proves Asai's conjecture for it over an algebraically closed field. The
transfer theorem proves the assertion for `A`.

## Canonical implications

- Asai's conjecture holds for every self-injective radical-cube-zero algebra
  over an algebraically closed field.
- Projective-injective thickening is a second reduction mechanism, distinct
  from the central-radical lattice isomorphism of claim 66.
- A self-injective counterexample to Asai's conjecture must have Loewy length
  at least four.

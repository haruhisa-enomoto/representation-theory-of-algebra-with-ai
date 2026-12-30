# Stable-center twists do not deloop automatically

Date: 2026-08-11T22:51:07+09:00
Agent: codex
Type: theoretical transfer obstruction

## Statement

The unipotent twist in arXiv:2608.09777 and the obstruction in the
Periodicity Conjecture live at different categorical levels.

The paper constructs a square-zero natural endomorphism

```text
Delta: Id_(stable mod Lambda) -> Id_(stable mod Lambda)
```

and replaces one comparison `theta_0:Sigma->Omega^(-3)` by
`theta_epsilon=(1+Delta)theta_0`. Thus `1+Delta` is a unit in the stable
center: it is a **2-automorphism** of a fixed functor. It changes the chosen
coherence between two already fixed functors, but changes neither functor nor
the underlying algebra.

For a twisted-periodic algebra, by contrast, the obstruction is an ordinary
outer-automorphism class

```text
Omega_(A^e)^n(A) ~= _1 A_phi,       [phi] in Out_k(A).
```

This is a **1-automorphism** datum. A Periodicity counterexample requires the
actual syzygy twist `[phi]` to have infinite order. Even if `phi` is stably
inner, one must first construct an infinite-order element in the kernel of

```text
Out_k(A) -> Aut(underline(mod A))
```

and then prove that this particular element, rather than merely a chosen
natural automorphism of the identity functor, is the twist of the bimodule
syzygy. The paper supplies neither step. Equivalently, its stable-center unit
has not been delooped to an outer automorphism realized by an actual bimodule
resolution.

The characteristic calculation sharpens rather than removes this gap. Since
`Delta^2=0`,

```text
(1+Delta)^r=1+r Delta.
```

It has finite `p`-power order in characteristic `p` and infinite order in
characteristic zero when `Delta!=0`. This is exactly the desired monodromy
profile, but only at the 2-morphism level. It therefore explains why the
construction is a good model for the Periodicity obstruction without being a
counterexample compiler.

## Extension-Conjecture boundary

The same distinction gives a concrete no-go result for the current
one-interval branch of the Extension Conjecture. Claim
`extension-conjecture-proof:81` proves that its bounded self-Ext algebra is

```text
k[u]/(u^(M+1)),       |u|=1,
```

and is intrinsically formal: every Hochschild obstruction group in bidegree
`(n,2-n)`, `n>=3`, vanishes. Hence there is no nontrivial minimal
`A_infinity` coherence twist analogous to `1+Delta` in that branch. Its
Pagoda transgression is rigid. A Heller-style Extension construction would
have to occur in the multi-interval branch, where the gluing of interval
summands can carry genuine higher structure, and would still need an ordinary
finite-dimensional associative realization.

## Consequences for the repository hunt

- For Periodicity, the exact construction target is an associative
  **delooping**: an infinite-order radical-raising stably inner automorphism
  which is the actual bimodule-syzygy twist.
- For Extension, the one-interval Pagoda branch is excluded as a location for
  a coherence deformation; only multi-interval coupling remains compatible
  with this idea.
- For Cartan, changing lower relation coefficients without changing the
  relevant resolution-closing map is another 2-level perturbation and need
  not alter the determinant defect; the recorded 128-cell deformation cube
  exhibits precisely this failure.

These are obstructions to the transfer method, not resolutions of the three
conjectures.


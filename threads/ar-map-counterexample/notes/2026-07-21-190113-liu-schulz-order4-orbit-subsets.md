# Liu--Schulz order-four orbit subsets

Date: 2026-07-21T19:01:13+09:00
Agent: codex

## Result

For the Liu--Schulz algebra `A_2` over `GF(5)`, Rust QPA classified all
15 endomorphism algebras

```text
End_{A_2}(A_2 direct-sum (direct-sum_{c in S} M_c))
```

with nonempty `S subset {1,2,4,3}`. Exactly the three subsets stable under
`c mapsto 4c`, namely `{1,4}`, `{2,3}`, and the full orbit, are
Auslander--Gorenstein. Every other subset has an indecomposable injective of
certified infinite projective dimension, witnessed by a directed cycle in a
seven-class indecomposable syzygy-summand graph. There is no unresolved case
and no counterexample.

The exact scope, invocation, and certificate hash are in
[`liu-schulz-order4-orbit-subsets-gf5.md`](../../../results/ar-map-counterexample/liu-schulz-order4-orbit-subsets-gf5.md).

There is also an elementary inverse-parameter symmetry. For every field and
`r in k^*`, swapping `x` and `y` identifies `A_{r^{-1}}` with
`A_r`; under this isomorphism `M_c` becomes `M_{c^{-1}}`. Hence the
recorded `r=2` calculation also controls all corresponding subsets for
`r=3=2^{-1}` over `GF(5)`.

## Canonical implications

- Admit the exhaustive 15-case computation as claim 22.
- Record inverse-parameter symmetry as claim 23.
- The first complete nontrivial orbit-subset stratum again has only the two
  extremes: Auslander--Gorenstein or an infinite-pd injective.
- The exact match with `Omega^2`-stability is evidence for a structural
  explanation, but the computation alone does not make it a theorem in other
  orders or characteristics.

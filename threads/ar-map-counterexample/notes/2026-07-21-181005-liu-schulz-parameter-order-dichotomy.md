# Liu--Schulz singleton parameter-order dichotomy

Date: 2026-07-21T18:10:05+09:00
Agent: codex

## Result

For every nonzero `r` over `GF(3)`, `GF(5)`, `GF(7)`, and `GF(11)`, Rust QPA
classified

```text
End_{A_{p,r}}(A_{p,r} ⊕ M_1),
```

where `A_{p,r}` is the eight-dimensional Liu--Schulz algebra and
`M_1=A_{p,r}/(x+y)A_{p,r}`. The eight parameters satisfying `r^2=1` give
Auslander--Gorenstein algebras with terminal permutation `[1,2]`. Every one of
the other fourteen parameters gives an algebra whose second indecomposable
injective has infinite projective dimension, certified by a cycle in a graph
of exactly `ord(r)+3` indecomposable syzygy summands.

Scaling `y` shows that every nonzero `c` gives an isomorphic singleton
endomorphism algebra, so the computed representatives control all 156
nonzero `(r,c)` pairs in these four prime fields. The exact scope, invocation,
and certificate hash are in
[`liu-schulz-singletons-small-primes.md`](../../../results/ar-map-counterexample/liu-schulz-singletons-small-primes.md).

## Canonical implications

- Admit the 22-case computation as claim 20.
- Record the module-parameter scaling isomorphism as claim 21.
- The field-sensitive route exhibits a real order transition, but no
  intermediate AR-map behavior: singleton cases are either
  Auslander--Gorenstein or have an infinite-pd injective.
- Test sums of distinct modules from one multiplicative `r`-orbit next;
  adding orbit neighbors is the smallest structured way to try to repair the
  infinite resolution while retaining a possible Auslander-condition defect.

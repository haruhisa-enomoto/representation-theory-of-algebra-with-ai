# Triples of two-dimensional quantum modules

Date: 2026-07-21T16:32:13+09:00
Agent: codex

## Result

For all nonzero parameters over `GF(3)`, `GF(5)`, `GF(7)`, and `GF(11)`, Rust
QPA classified every algebra

```text
End_{B_q}(B_q ⊕ M ⊕ N ⊕ L),
```

where `M,N,L` are distinct two-dimensional indecomposable right modules. All
2,624 cases are Auslander--Gorenstein with terminal permutation `[1,2,3,4]`.
Every endomorphism presentation is certified complete; no unresolved case or
counterexample occurs.

The exact scope, invocation, and certificate hash are in
[`quantum-gendo-two-dimensional-triples-gf.md`](../../../results/ar-map-counterexample/quantum-gendo-two-dimensional-triples-gf.md).

## Canonical implications

- Admit the exact 2,624-algebra exclusion as claim 17.
- Every extension using at most three distinct bounded two-dimensional modules
  is Auslander--Gorenstein.
- Test the remaining 3,322 triples containing the simple or a
  three-dimensional module to complete the bounded triple stratum.

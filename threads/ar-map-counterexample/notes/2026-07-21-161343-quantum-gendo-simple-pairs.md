# Quantum-module pairs containing the simple

Date: 2026-07-21T16:13:43+09:00
Agent: codex

## Result

For all nonzero parameters over `GF(3)`, `GF(5)`, `GF(7)`, and `GF(11)`, Rust
QPA classified every algebra

```text
End_{B_q}(B_q ⊕ S_q ⊕ M),
```

where `S_q` is simple and `M` is a two- or three-dimensional indecomposable
right module in the length-three list. All 200 cases with `dim M=2` have an
injective of certified infinite projective dimension; all 44 cases with
`dim M=3` lack a well-defined terminal assignment. Every endomorphism
presentation is certified complete. No unresolved case or counterexample
occurs.

The exact scope, invocation, and certificate hash are in
[`quantum-gendo-simple-pairs-gf.md`](../../../results/ar-map-counterexample/quantum-gendo-simple-pairs-gf.md).

## Canonical implications

- Admit the exact 244-algebra exclusion as claim 16.
- Claims 13--16 exhaust all 1,566 unordered pairs inside the length-three
  module lists: 900 are Auslander--Gorenstein, 622 have a certified infinite-pd
  injective, and 44 have no well-defined terminal assignment.
- Move to triples of two-dimensional modules before broader mixed triples.

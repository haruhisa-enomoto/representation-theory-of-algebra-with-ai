# Complete bounded quantum-module triple stratum

Date: 2026-07-21T16:54:18+09:00
Agent: codex

## Result

Rust QPA classified the 3,322 bounded triples containing the simple or at
least one three-dimensional module over all nonzero parameters in `GF(3)`,
`GF(5)`, `GF(7)`, and `GF(11)`. Of these, 2,700 are
Auslander--Gorenstein, 200 have an injective of certified infinite projective
dimension, and 422 have no well-defined terminal assignment. Every
endomorphism presentation is certified complete; no unresolved case or
counterexample occurs.

Together with claim 17, this exhausts all 5,946 unordered triples inside the
length-three module lists: 5,324 are Auslander--Gorenstein, 200 have a
certified infinite-pd injective, and 422 have no well-defined terminal
assignment.

The exact scope, category distribution, invocation, and certificate hash are
in
[`quantum-gendo-remaining-triples-gf.md`](../../../results/ar-map-counterexample/quantum-gendo-remaining-triples-gf.md).

## Canonical implications

- Admit the complete 5,946-algebra triple exclusion as claim 18.
- Record the repair boundary: all `(2,2,3)` triples are AG, while all
  `(2,3,3)` triples retain a certified infinite-pd injective.
- Test the 900 quadruples of type `(2,2,3,3)` before a full 16,204-case
  bounded quadruple sweep.

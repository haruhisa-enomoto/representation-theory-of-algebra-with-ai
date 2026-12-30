# Triple generator-cogenerators over preprojective A4

Date: 2026-07-21T14:48:23+09:00
Agent: codex

## Result

An exhaustive Rust-QPA computation over `GF(2)` classified the 4,060 basic
endomorphism algebras

```text
End_B(B ⊕ ⊕_{X in S} X),
```

where `B` is preprojective `A4` and `S` is a triple among the 30
nonprojective indecomposable right modules of length at most five in the
bounded QPA enumeration.

| classification | count |
|---|---:|
| Auslander--Gorenstein | 928 |
| an injective has infinite projective dimension | 3,122 |
| terminal map nonbijective | 10 |

There are no unresolved cases and no counterexamples. All 4,060 bounded
endomorphism presentations are certified complete. Every infinite projective
dimension has a directed-cycle certificate in the QPA-computed graph of
indecomposable syzygy summands.

The exact conventions, batch coverage, bounds, certificate hash, and finite
scope are in
[`gendo-preprojective-a4-triples-gf2.md`](../../../results/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.md).
By claim 3, the same exclusion holds for the 4,060 base-changed algebras over
every extension of `GF(2)`.

## Canonical implications

- Admit the exact 4,060-algebra exclusion as claim 9.
- Together with claim 8, all subsets of size at most three in the bounded
  30-module list are exhausted.
- Do not automatically scale to all 27,405 quadruples without comparing its
  expected value to a different structured construction route.

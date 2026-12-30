# Generator-cogenerators over preprojective A3

Date: 2026-07-21T12:48:31+09:00
Agent: codex

## Result

An exhaustive Rust-QPA computation over `GF(2)` classified the 511 basic
endomorphism algebras

```text
End_B(B ⊕ ⊕_{X in S} X),
```

where `B` is the preprojective algebra of type `A3` and `S` is a nonempty
subset of the nine nonprojective indecomposable right modules of length at
most five found in the bounded enumeration.

| classification | count |
|---|---:|
| Auslander--Gorenstein | 184 |
| an injective has infinite projective dimension | 135 |
| terminal map nonbijective | 174 |
| terminal map not well-defined | 18 |

There are no unresolved cases and no counterexamples. Rust QPA performs the
module enumeration, endomorphism conversion, resolutions, duality,
decomposition, and isomorphism tests. Of the 135 infinite projective
dimensions, 127 are certified by eventual periodicity and eight by a directed
cycle in the finite graph of indecomposable syzygy summands.

The exact conventions, invocation, certificate hash, and finite scope are in
[`gendo-preprojective-a3-gf2.md`](../../../results/ar-map-counterexample/gendo-preprojective-a3-gf2.md).
By claim 3 the conclusion also holds for the 511 base-changed algebras over
every extension of `GF(2)`.

## Canonical implications

- Admit the exact 511-algebra exclusion as claim 7.
- Retain generator-cogenerator constructions as a higher-value route than
  unstructured truncated cyclic presentations: they enter the relevant
  homological locus, although preprojective `A3` is now exhausted.
- Reuse the syzygy-summand-cycle classifier when whole syzygies grow by
  multiplicity rather than becoming periodic.

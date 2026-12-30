# Singleton and pair generator-cogenerators over preprojective A4

Date: 2026-07-21T13:52:14+09:00
Agent: codex

## Result

An exhaustive Rust-QPA calculation over `GF(2)` classified the 465 basic
endomorphism algebras

```text
End_B(B ⊕ ⊕_{X in S} X),
```

where `B` is the preprojective algebra of type `A4`, the bounded enumeration
contains 30 nonprojective indecomposable right modules of length at most five,
and `S` is a singleton or pair in that list.

| classification | count |
|---|---:|
| Auslander--Gorenstein | 284 |
| an injective has infinite projective dimension | 181 |

There are no unresolved cases and no counterexamples. All 465 bounded
endomorphism presentations are certified complete. Each non-AG case has a
directed cycle in the QPA-computed graph of indecomposable syzygy summands,
which certifies infinite projective dimension without a resolution cutoff.

The exact conventions, invocation, bounds, certificate hash, and finite scope
are in
[`gendo-preprojective-a4-single-pairs-gf2.md`](../../../results/ar-map-counterexample/gendo-preprojective-a4-single-pairs-gf2.md).
By claim 3, the conclusion also holds for the 465 base-changed algebras over
every extension of `GF(2)`.

## Canonical implications

- Admit the exact 465-algebra exclusion as claim 8.
- Keep larger subsets over preprojective `A4` as a structured next stratum;
  singleton and pair extensions are exhausted.
- Continue to use the Rust-QPA syzygy-summand graph for exact infinite-pd
  certificates when short whole-syzygy searches do not terminate.

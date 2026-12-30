# Small acyclic nonmonomial relation-family search

Date: 2026-07-21T11:01:03+09:00
Agent: codex

## Result

An exhaustive source-faithful Rust-QPA search over `GF(2)` found no
counterexample to the AR-map characterization in 356,751 presentation orbits
from five small acyclic relation families. The exact aggregate was:

| outcome | count |
|---|---:|
| not 1-Gorenstein | 356,645 |
| terminal assignment not well-defined | 55 |
| terminal assignment nonbijective | 15 |
| Auslander--Gorenstein | 36 |
| counterexample | 0 |
| resolution cutoff | 0 |

The finite scope consists of connected simple acyclic quivers over `GF(2)`
with one binomial, one binomial plus one monomial, two binomials, two binomials
plus one monomial, or three binomials, in the precise vertex and arrow strata
recorded in the computation summary. Relation paths have length at least two.
The generator canonicalizes quivers and the full binomial relation subspace;
the count is of presentation orbits and may overcount algebra-isomorphism
classes.

Rust handles only presentation enumeration, canonicalization, batching, and
certificates. The shared `lib/ar-map-rust-qpa` crate delegates the actual
quotient, projective-cover, injectivity, resolution, top, and injective-
dimension calculations to `qpa-core` and `qpa-gbnp`. Its diamond, pentagon, and
`M3` calibrations pass, as do the repository Rust-QPA compatibility fixtures.

The 36 well-defined bijective cases pass every Auslander bound. Since their
ordinary quivers are acyclic, they have finite global dimension and are
Auslander regular. No computation reached the cutoff `2n+2`.

Full commands, per-stratum counts, conventions, certificate hashes, and scope
limitations are recorded in
[`small-acyclic-relation-families.md`](../../../results/ar-map-counterexample/small-acyclic-relation-families.md).

## Scope limit

This is a `GF(2)` finite boundary only. It does not control characteristic
dependence or scalar extension to an algebraically closed field. It also does
not cover parallel arrows, oriented cycles, denser omitted six-vertex strata,
larger quivers, or other relation spaces.

## Canonical implications

- Admit this exact finite boundary as claim 2 of the thread.
- Treat the recorded sparse acyclic relation strata as exhausted over `GF(2)`.
- Prefer a characteristic-change probe or controlled cyclic family to simply
  extending the same dense acyclic enumeration.

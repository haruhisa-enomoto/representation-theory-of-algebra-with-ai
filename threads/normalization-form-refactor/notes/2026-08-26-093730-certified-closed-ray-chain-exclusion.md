# Fresh import audit: closed alternating ray chains force infinite type

Date: 2026-08-26T09:37:30+09:00
Agent: codex
Status: proved/agent; freshly audited formal proof admitted across the clean boundary

## Exact statement

Let `k` be algebraically closed, let `A` be a finite-dimensional split-basic
`k`-algebra, and choose its primitive-projective ray category.  An alternating
ray step consists of nonzero rays

```text
ρ_i, σ_i, ρ_{i+1}
```

such that `ρ_i,σ_i` are incomparable under target factorization and
`σ_i,ρ_{i+1}` are incomparable under source factorization.  A closed chain is
a finite alternating sequence of at least three steps whose first and last
`ρ` states, including endpoints and ray, agree.

If such a closed chain exists, `A` is representation-infinite.  Equivalently,
a representation-finite `A` has no infinite alternating ray chain; finiteness
of the ray-state set turns any infinite chain into a closed one.

## Formal endpoint and proof mechanism

The terminal declaration is

```text
CartanDeterminant.SplitBasicIdempotents.RayCategory.
  hasNoInfiniteRayChain_of_isRepresentationFinite
```

in

```text
formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
  ClosedRayChain/ConcreteRetraction.lean:75
```

The formal proof does not postulate a BGRS chain theorem.  It constructs
stable representatives, exact factorization supplements, and a Hom-bifunctor
retraction from the alternating source.  A balanced coend transfers an
explicit infinite family of thin indecomposables to finite-dimensional
`A`-modules.  Krull–Schmidt and finite retract spectra then contradict
representation-finiteness.

## Fresh verification

At repository commit

```text
8100bd661ce1c84a8fb0ec7cb3c2ab1962181f8b
```

the command

```text
cd formalization/cartan_determinant
lake build \
  CartanDeterminant.RepresentationTheory.ClosedRayChain.ConcreteRetraction \
  CartanDeterminant.AxiomAudit
```

completed successfully with `3,567` jobs.  The axiom audit reports only
`propext`, `Classical.choice`, and `Quot.sound` for the load-bearing
declarations.  A fresh scan of the whole `ClosedRayChain` directory found no
`sorry`, `admit`, project-local axiom, or unsafe declaration; the two textual
matches of “admit” were ordinary English in comments.

## Scope guard

This import excludes a closed alternating ray chain once one has been
constructed.  It does not prove that a correction-graph cycle supplies the
required factorization incomparabilities.  That circuit-to-chain bridge is a
separate carrier obligation in the refactor.

## Canonical implications

- Any ordinary correction circuit which realizes an alternating ray chain is
  forbidden by representation-finiteness.
- Repeated-port loops are not excluded by this theorem and must be handled by
  the folded carrier analysis.


# Active state: pure injective lattice distributivity (dormant handoff)

Status: dormant (idle since 2026-08-07; original conjecture resolved; see [`LEDGER.md`](LEDGER.md)).
Last updated: 2026-08-06T21:29:07+09:00 by codex

## Resolved base theorem

Claim 2 proves the original lattice conjecture at full scope over every field.

## Active poset bridge

The theory-development target is Conjecture A from the ledger: a bounded
poset with a pure regular injective coresolution has an Auslander regular
incidence algebra.

Claim 9 isolates the current bridge. If all simples are perfect and the
incidence algebra is not Auslander regular, prove that some indecomposable
injective `I(x)` contains a principal interval submodule `J[a,x]` with

```text
grade J[a,x] > pd S(x).
```

This global higher-grade interval assertion implies Conjecture A immediately
from claim 1. It is verified over `GF(2)` on all 2,452 bounded posets through
nine elements (1,426 simple-perfect cases, 12,406 injectives, 47,098
intervals; 1,361 non-Auslander-regular cases).

The stronger local assertion from claim 8 fails for exactly two injectives at
the nine-element boundary; the same algebras have witnesses in neighboring
injectives. Among the 1,361 non-Auslander-regular cases, 1,360 already have a
degree-one/grade-two interval obstruction. Only the nine-element index-826
poset needs a degree-two/grade-three witness. Current proof route: first
formalize the degree-one defect relay using the thin up-sets
`U(a) \ D(x)` and an extremal non-Auslander injective; then lift the argument
one degree when every degree-one exit certificate is exhausted.

## Secondary resolved question

Claim 10 gives an exact relative-cohomology criterion for every antichain
module to be perfect, with no minimality assumption on its canonical
resolution. The remaining refinement is structural: replace concentration of
the non-dominating complexes' cohomology by a simpler lattice-theoretic
description where possible.

## Refuted internal degree-one certificate conjecture

Claim 11 gives a nine-element counterexample to completeness of the principal
interval exit certificates. Its impure `I^1` contains the grade-two thin fork
`3 -> 7 <- 4`, but no eligible principal interval has grade at least two.
This was an internal working conjecture, not a conjecture from the paper.
Claim 12 now gives the complete multi-minimal replacement: a component-exit
formula computes every map to the cosyzygies `P(m)/P(b)` and characterizes
`I^1` purity over every field. The remaining target is structural
simplification and integration into the full pure-poset classification.

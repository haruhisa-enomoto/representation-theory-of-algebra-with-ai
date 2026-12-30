# F1 formalization migration checkpoint

Date: 2026-09-14T14:08:08+09:00
Agent: Codex (GPT-6)

## Scope

This checkpoint audits the Lean side against the frozen manuscript
`threads/magnitude-module-categories/notes/2026-09-10-211227-frozen-research-proof.md`,
commit `6d9095121c8cafac4b97e9dfabf1f6bc9b6519e5`.

## Established interfaces

The source-representative route now has compiling, axiom-clean interfaces for
finite orbit representatives, source-orbit completeness, no-shift injectivity,
finite dependency support, endpoint support, and minimal-sink source support.
The incoming-Hom package also proves finite support and invariance of
vanishing under changing a deletion set outside a chosen finite support.  The
finite positive deletion-order arithmetic and the support-quotient positivity
interfaces compile independently.

The newly audited theorem endpoints use only `propext`, `Classical.choice`,
and `Quot.sound` in their printed axiom lists.  The direct source checks and
`generate_challenge.py --check` pass.  The source-structure audit reports no
banned tokens or broad Mathlib imports and no legacy endpoint module reachable
under its configured legacy set.

## Remaining seam

The public theorem `RightModuleF1Proof` still imports
`RightModuleF1CoveringBridge`, whose standard-form endpoint theorems delegate
to `primitiveQuotient_ambientARSurplus_le_ambientARSurplus_of_admissible` and
its equality companion.  Those adapters install residual finiteness and call
the historical finite-cover route.  A bounded public-cone rebuild reached
that bridge and was stopped after roughly ten minutes in the bridge compiler
at about 22 GB RSS; it did not pass.

Replacing this adapter requires three categorical certificates from Sections
9--10 of the frozen proof: locality of the deletion-extended density for
arbitrary sets with equal intersection on the finite dependency support,
transport of that locality under arbitrary deck shifts, and the finite
source/dependency incidence bijection identifying the positive support
quotient sum with the endpoint difference.  The present tree has the support
and arithmetic prerequisites but does not yet prove these three certificates.
No residual-cover theorem was relabeled as the frozen proof.

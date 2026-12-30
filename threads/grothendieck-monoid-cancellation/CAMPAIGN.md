# Campaign: cancellation for torsion(-free) Grothendieck monoids

Status: resolved (positively at `proved/agent`, audited 2026-11-21, Claim 16; field monoid equivalences published in `hexagon:2611.01059v1`, `PALOMAR-2026-11-26-000013`)

## Exact target

Let `A` be a representation-finite finite-dimensional algebra over a field and
let `E` be a torsion class or torsion-free class in `mod A`, equipped with its
induced exact structure. Decide whether the Grothendieck monoid `M(E)` is
cancellative.

A negative resolution may use any convenient field, including an algebraically
closed field or `F_2`. A positive resolution must state its exact field scope;
the preferred endpoint is arbitrary fields, while the owner has authorized a
fixed convenient field as a legitimate campaign scope. Record worthwhile
strictly narrower theorems, especially Dynkin and type-`A` results, even though
they do not resolve the universal target.

The word `reduced` is not the target property: Grothendieck monoids of exact
categories are always reduced. Cancellativity is equivalent to injectivity of
the natural map from `M(E)` to its group completion. In the standard
functorially finite torsion(-free) setting, the cancellative quotient is the
corresponding monoid of dimension vectors, so cancellativity is precisely the
condition under which the full Grothendieck monoid is recovered from that
dimension-vector monoid.

## Scope and exclusions

- Torsion classes and torsion-free classes are both in scope; exact duality may
  transfer results between them when conventions are recorded.
- Literature search, conceptual proofs, closed-stratum computations, and
  construction searches are authorized.
- Computational searches may specialize to a finite field. Quotient algebras,
  modules, exact sequences, and homological invariants use the Rust QPA port;
  torsion-class enumeration uses the fd-applet service when available.
- Bounded family theorems and exact negative census strata are durable progress
  but not campaign resolution.
- The campaign does not authorize editing a research-paper manuscript.

## Resolution standard

The campaign resolves positively by a proof that `M(E)` is cancellative for
every torsion class and torsion-free class in the stated representation-finite
field scope. It resolves negatively by one certified example consisting of:

1. a representation-finite finite-dimensional algebra `A` over an allowed
   field;
2. a specified torsion class or torsion-free class `E` in `mod A`;
3. an explicit failure `a+x=a+y` with `x!=y` in `M(E)`, or an equivalent
   certified failure of injectivity into the group completion; and
4. a concise mathematical note, machine-checkable certificate, and
   re-verification program.

## Return conditions

Return on exact resolution, an owner dependency, a precise obstruction leaving
no credible current route, clearly diminishing expected value after substantial
in-scope work, or an actual interruption. An unresolved return reports all
proved family results and closed computational strata, not merely the last
failed route.

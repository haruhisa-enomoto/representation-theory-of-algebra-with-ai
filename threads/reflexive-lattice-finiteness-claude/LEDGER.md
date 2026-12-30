# Thread: Lattice property and finite reflexive type (claude, parallel)

Status: closed
Active mode: full-resolution campaign
Last updated: 2026-09-25T12:23:57+09:00 by claude
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Campaign record: [CAMPAIGN.md](CAMPAIGN.md)

## Owner direction

On 25 September 2026 the owner approved a standalone full-resolution
campaign, run by claude in this separate thread, to settle the conjecture
that P(ref A) is a lattice exactly when ref A has finitely many
indecomposables. Another agent attacks the same conjecture independently in
`reflexive-categories`. The owner treats this as a benchmark without
cooperation: this thread never opens, reads or edits
`threads/reflexive-categories/`. Its needed material was copied once, from
commit `cd970fce1` before the benchmark began, into
[baseline/](baseline/README.md). By the same direction these copies are an
intentional exception to the one-primary-thread rule for claims. The
mandate is in [CAMPAIGN.md](CAMPAIGN.md).

## Conventions

As in the baseline snapshot: finite-dimensional right modules over any field,
regular-module duality, P(E) the compatible representative poset of E=ref A
including infinite representatives, D the basic reflexive minimum and
L=proj D its least representative.

## Current theory map

The [baseline note](notes/2026-09-25-102602-baseline-status.md) summarizes
the starting position. Finite type gives the finite Boolean lattice. The
lattice property is known to force finite type for module-category
completions and whenever every torsionless module is reflexive. In the
dualizing case it forces every subcategory to be functorially finite, which
excludes one-directional Hom families, infinite radical-free subcategories,
bounded-length infinite families, ascending Gabriel–Roiter sequences and
infinite monomorphism chains. One nondualizing class is known to fail the
lattice property.

## Durable claims

No claims yet; baseline results are cited as "baseline claim N" from
[baseline/CLAIMS.md](baseline/CLAIMS.md).

## Progress log

- 2026-09-25T12:06:36+09:00: [reductions and growth obstructions](notes/2026-09-25-120636-reductions-and-growth-obstructions.md).
  Transpose reduction to an extension-closed 𝒯, increasing Gabriel–Roiter
  paths ending at projectives, a radical criterion for infinite type, a
  linear stable-Hom growth lemma with a Ramsey-type criterion, and, in the
  Frobenius dualizing case, exclusion of all non-periodic infinite
  components. Open: periodic components with growing stable Hom, general
  non-Frobenius E, nondualizing classes.

- 2026-09-25T12:23:57+09:00: the owner ended the benchmark. The other
  agent refuted the conjecture (reflexive-categories claims 103–105): a
  7-dimensional triangular algebra with P(ref A)≅2^N over every field.
  [Audit](notes/2026-09-25-122357-audit-of-the-independent-refutation.md)
  confirms the proof and adds an independent QPA census. This campaign did
  not resolve the target and is closed.

## Current opportunities

The unrestricted target is refuted. The dualizing version (does a lattice
force finite type when E is functorially finite in mod D?) remains open; the
checkpoint note's growth and component results are the starting point if the
owner opens it.

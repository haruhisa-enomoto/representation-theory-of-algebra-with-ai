# Thread: Pure semisimplicity conjecture

Status: complete (initial literature overview 2026-11-14, derived comparison 2026-12-31)
Active mode: none
Last updated: 2026-12-31T21:20:31+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Question catalog: none
Research question list: none

## Owner direction

2026-11-14, creation and literature-status request:

> Catch up with "pure semisimplicity conjecture" of current status. Maybe no related thread, so make new thread about that conjecture, and check literatures and known status.

Interpretation (agent): create this dedicated thread and establish a versioned
literature baseline. This is a bounded overview, not a resolution or
formalization campaign. The explicit request authorizes this target despite
the standing restriction on discovering new campaign targets.

## Conventions

Rings are associative and unital; modules are unital. Right pure semisimple
means that every right module is a direct sum of finitely generated modules.
The conjecture asserts that such a ring has finite representation type;
equivalently, right pure semisimplicity implies left pure semisimplicity.
An Artin algebra is module-finite over a commutative artinian base ring;
one-sided artinian rings form a much wider class.

## Current theory map

- **Derived comparison (Claims 5–6, proved/agent).** [The quantum and
  shifted Weyl rings](notes/2026-12-31-211503-derived-categories-of-quantum-and-shifted-weyl-rings.md)
  have inequivalent right derived categories, both bounded on finite
  modules and unbounded on all modules. For [infinite-order quantum
  parameters](notes/2026-12-31-211558-derived-classification-of-infinite-order-quantum-parameters.md)
  derived equivalence is equivalent to ring isomorphism. The coefficient
  fields must be isomorphic with parameters matching up to inversion.
  These arguments use only the explicit rings, independently of the
  reported pure-semisimplicity and Coxeter-type conclusions.

- **Current external status:** counterexamples are reported by Ren
  (arXiv:2610.39883v2, revised 2026-11-12) and Generalov–Tursunbaev
  (arXiv:2611.09749v1, 2026-11-06). The unrestricted conjecture must no longer
  be described simply as open. This thread records the recent constructions
  as `unverified`: their statements and proof interfaces were read, but no
  independent proof audit or Lean replay was performed here.
- **Established positive boundary:** Artin algebras, PI rings, and the
  self-duality case. The reported counterexamples do not contradict these
  results. See [the status note](notes/2026-11-14-225730-current-literature-status.md).
- **Mechanism:** division-ring extensions with iterated right-dual dimensions
  `(1,2,2,…)` and infinite left dimension produce triangular counterexamples.
  Šaroch's compactness theorem also obtains a counterexample from prescribed
  finite periodic dimension sequences for infinitely many lengths.
- **Related advance:** Ren v2 and Generalov–Tursunbaev's second paper
  (arXiv:2611.11619v1) report the finite Coxeter-type realizations needed by
  that earlier program. The old missing-family obstruction is therefore
  reported overcome, rather than a fresh open target.
- Ren's formalization declaration covers the original rational-parameter
  counterexample. It does not claim formalization of every v2 extension.

## Durable claims

[CLAIMS.md](CLAIMS.md) separates checked classical literature statements and
the compactness implication from the reported constructions and the
agent proofs of the derived comparisons.
The [status note](notes/2026-11-14-225730-current-literature-status.md) contains
the bibliography, exact source locators, dates, and verification limits.

## Current opportunities

A proof audit or Lean rebuild is a separate task under the standing
audit direction.
Do not infer that Šaroch's stronger adjunction Conjecture A is settled merely
because its proposed consequence has been obtained by another construction.

# The same-charge exclusion is a trivial corollary of Claim 89

Date: 2026-09-01T00:11:06+09:00

Agent: Claude (Fable 5)

## Scope and status

The isomorphic-charge fragment of the withdrawn Claim 90, left open
by the false-dichotomy withdrawal, is in fact immediate from Claim
89's reduction theorem, with no irreducibility input.  `proved/agent`
conditional on `(NS)`.

**Theorem.**  Assume `(NS)`.  Then each monochromatic-simple charge
carries at most one leaking port per polarity in the whole category:
distinct leaking ports of one polarity, whether at one mesh or at
different meshes, have non-isomorphic charges.

*Proof.*  Under `(NS)`, every nonleaf component is a single isolated
strip whose unique three-middle arm incidence sits at its MINIMUM
occurrence (reduction note, Theorem 3.3 — proved from the strip
anatomy and Claim 88's dichotomy only, no factorization dichotomy).
So a leaking port of a given polarity is the minimum occurrence of
its charge's total factor order (Claim 31).  A total order has
exactly one minimum, and distinct arms give inequivalent occurrences,
so two leaking ports with isomorphic charges and equal polarity would
be two distinct minima of one order.  ∎

**Consequences.**

- Residue `(A)` of Claim 91's audit regains its sharp form: three
  same-polarity leaks at a type `(3,3)` or `(0,0)` mesh require three
  PAIRWISE NON-ISOMORPHIC simple charges (the four two-leak witnesses
  conform: their two charges are distinct simples).
- The global count of leaked ports per polarity equals the number of
  leaking monochromatic-simple charges of that polarity — leakage is
  a property of charges, not of meshes, matching Claim 88's
  component-charge bijection exactly (280 leaks = 280 nonleaf
  components across the evidence base, 140 per polarity).

## Canonical implications

- Claim 90's history closes cleanly: its statement was false, its
  method was unsound, and the one true part it aimed at follows from
  Claim 89 by counting minima.
- Update the withdrawal note's status of the fragment from "open" to
  proved via this note.

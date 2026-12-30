# Campaign: paper-inspired homological counterexamples

Status: parked (paused by owner 2026-08-11; commutative local targets remain open)
Date: 2026-08-11T17:48:17+09:00
Approved: 2026-08-11T17:55:45+09:00
Agent: codex

## Exact target

Use constructional ideas from Bernhard Böhmler and René Marczinzik,
*Tor and Ext vanishing results for commutative Artinian rings*,
arXiv:2608.09701v1, to construct and certify a genuinely new counterexample
to at least one sourced named homological conjecture in representation theory
of finite-dimensional algebras or a genuinely close commutative-Artinian
interface.

The target conjecture need not be selected before the campaign starts, but it
must be verified by a primary-source and current-status audit to have been open
before this campaign. The final construction must materially use or develop a
mechanism exposed by the paper, rather than merely cite the paper as
motivation.

The natural first targets are the paper's two uniform finite-window
conjectures:

1. whether some uniform number of initial vanishings
   `Ext_R^i(DR,R)=0` forces a commutative Artinian local ring to be
   Gorenstein; and
2. whether some uniform number of initial self-Ext vanishings forces a module
   over a commutative Artinian local Gorenstein ring to be projective.

Refuting either uniform conjecture requires counterexamples with arbitrarily
long initial vanishing windows, or one example with all positive relevant Ext
groups zero. Crossing only the first presently unknown cutoff is substantial
progress but is not a refutation of the uniform statement.

The terminal goal is a counterexample. If the investigation instead produces
a complete proof of an eligible open conjecture, preserve and audit it, then
return to the owner rather than silently changing the campaign's terminal
condition.

## Scope and exclusions

- This thread studies the commutative Artinian local algebras in Böhmler–Marczinzik, arXiv:2608.09701v1 (Sections 2–3).
- In-scope mechanisms include exact pairs of zero divisors and periodic
  resolutions; sparse module presentations; quadratic local algebras encoded
  by multiplication tensors; rank- and Ext-constrained deformation; changes
  of field; and suitable tensor, gluing, extension, endomorphism-ring, or
  realization constructions. Other methods are permitted when they support a
  paper-derived construction rather than replace the mandate.
- Targeted literature discovery, source audit, proof development, scratch
  work, and exact computation are authorized.
- Broad algebra and module computations use QPA through the repository's
  prescribed Python interface, with GAP/QPA as oracle or fallback, following
  `docs/COMPUTATIONS.md`.
- Existing counterexamples may be used as controls or ingredients, but a
  Morita equivalent copy, opposite algebra, scalar extension, tensor
  stabilization, or other standard transport of a known counterexample does
  not resolve this campaign.
- The independent
  [`phantom-counterexample`](../phantom-counterexample/LEDGER.md) campaign
  remains a separate thread. Cross-citations are permitted, but canonical
  ownership and completion claims must not be duplicated.
- Do not edit a research paper, contact an author, or make a public novelty or
  priority claim without separate owner direction.

## Resolution standard

A campaign resolution requires all of the following:

1. a primary-source audit fixing the named conjecture, hypotheses,
   conventions, and previously open scope;
2. an explicit finite-dimensional algebra, algebra family, or uniformly
   specified construction, together with every required module or complex;
3. a checkable proof that all hypotheses hold and the conjectured conclusion
   fails;
4. for an existential uniform-bound conjecture, examples covering arbitrarily
   long required windows rather than a single finite cutoff;
5. a novelty audit showing that the result is not already in the literature
   and is not an immediate reformulation or standard transport of a known
   counterexample; and
6. canonical repository records with provenance. If computation is
   load-bearing, this includes a concise mathematical note, a machine-checkable
   certificate, and a verification program.

New families witnessing conjectures already known to be false, isolated
finite calculations, longer but bounded vanishing windows, equivalent-strength
reformulations, and uncertified candidates are progress rather than campaign
completion.

## Return conditions

Return on a certified counterexample; a complete proof of an
eligible conjecture; a need for owner authority that materially changes the
target or scope; a precise obstruction after the credible paper-derived
construction routes have been developed; or clearly diminishing expected
value. A failed construction family closes only that family, not the umbrella
campaign.

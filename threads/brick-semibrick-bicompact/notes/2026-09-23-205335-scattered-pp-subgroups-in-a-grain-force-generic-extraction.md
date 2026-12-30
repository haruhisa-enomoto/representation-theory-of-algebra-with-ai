# Scattered pp subgroups in a grain force generic extraction

Date: 2026-09-23T20:53:35+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field
of arbitrary characteristic. A grain is an indecomposable pure-injective
module N with Ext^1_A(cogen N,N)=0, where cogen uses finite-dimensional
submodules of finite sums. A pp-definable subgroup is a subgroup specified
by a finite system of linear equations with existentially quantified
auxiliary variables. These need not be A-submodules.

**Theorem.** Suppose A has an infinite-dimensional grain N whose
pp-definable subgroups have no densely ordered chain. Then the Ziegler
closure of N contains a generic grain. Consequently A has an integral
weight outside its g-vector fan and an infinite semibrick.

In particular the conclusion holds if N is Sigma-pure-injective, meaning
that every direct sum of copies of N is pure-injective.

Thus, for an E-finite algebra, every infinite-dimensional grain has a
dense chain of pp-definable subgroups, and every Sigma-pure-injective
grain is finite-dimensional. The same conclusions hold under the
stronger hypothesis that every wide subcategory of mod A is functorially
finite. This is a restriction on grains, not on all pure-injective modules.

## Extracting a generic module without losing rigidity

Krause's Proposition 5.1 supplies an indecomposable endofinite module G
in the Ziegler closure of N when the pp-subgroup lattice of N has no
dense chain. The indecomposability is explicit in the proof of his
Theorem 5.6(1). Over an Artin algebra, if G were finite-dimensional,
Lemma 5.2 would make G a direct summand of N. Since N is indecomposable
and infinite-dimensional, this is impossible. Thus G is generic.

The closure of a cogen-rigid subset of the Ziegler spectrum is again
cogen-rigid. Applying this to the singleton {N} shows that G is a grain.
More explicitly, {N} is contained in the closed cosilting subset formed
by the indecomposable injectives of lim(cogen N). This containing set is
cogen-rigid, so every point of the closure of N satisfies the required
Ext vanishing. This argument does not assume that all pure-injectives in
lim(cogen N) are cogen-rigid.

The [endomorphism-length Euler theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
now applies to G. It produces the missing integral weight and then,
using Asai's theorem, an infinite semibrick.

Finally, Sigma-pure-injectivity is equivalent to the descending chain
condition on pp-definable subgroups. It therefore implies the no-dense-
chain hypothesis. No assertion that a Sigma-pure-injective module is
itself endofinite is used.

## Source checks

- Henning Krause, *Generic modules over Artin algebras*, Proceedings of
  the London Mathematical Society 76 (1998), 276--306,
  DOI [10.1112/S0024611598000094](https://doi.org/10.1112/S0024611598000094).
  Proposition 5.1 on printed page 287 and Theorem 5.6(1), including its
  proof, on printed page 289 were checked visually against the published
  PDF. The source is held in the Benson archive at
  `maths-papers/kl/krause_h/generic-modules-over-Artin-algebras.pdf`;
  physical PDF pages 12 and 14 are rendered in
  `references/derived/pages/generic-modules-over-Artin-algebras_p12.png`
  and `generic-modules-over-Artin-algebras_p14.png`. The theorem's
  right-dualizing-ring hypothesis holds for Artin algebras. Changing
  module sides is handled by applying it to the opposite algebra.
- Kevin Schlegel, *Infinite tau-tilting theory*, arXiv:2606.23297v1,
  `source/preprint.tex`, lines 340--347: closure of a cogen-rigid set
  is cogen-rigid, with the containing closed cosilting set constructed
  in the proof. The grain convention is checked in the preceding note.
- Mike Prest, *Pure-injective modules*, MIMS EPrint 2008,
  [Theorem 5.2](https://eprints.maths.manchester.ac.uk/1148/1/pimod.pdf),
  printed page 9: Sigma-pure-injectivity is equivalent to the descending
  chain condition on pp-definable subgroups. The theorem was visually
  checked on physical PDF page 10 of the university-hosted version,
  downloaded to `references/inbox/prest-pure-injective-modules.pdf` and
  rendered as `references/derived/pages/prest-pure-injective-modules_p10.png`.

## Canonical implications

Claim 139 now applies beyond an endofinite input: an infinite grain with
no dense pp-subgroup chain is enough. A residual E-finite counterexample
to Demonet must have all its infinite grains in the dense-chain case.
This isolates a relative functor-category obstruction without imposing
defined Krull--Gabriel dimension on the entire module category.

Existence of a grain satisfying this chain condition under E-finiteness
or the all-wide approximation hypothesis remains unproved. In particular,
Ziegler compactness does not establish the chain condition. The wild
hereditary preprojective boundary in the preceding note has no generic
point, so its infinite grains necessarily have dense pp-subgroup chains.
No unrestricted campaign conjecture is resolved.

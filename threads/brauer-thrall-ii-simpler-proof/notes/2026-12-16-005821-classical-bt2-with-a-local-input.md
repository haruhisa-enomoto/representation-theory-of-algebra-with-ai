# Classical Brauer–Thrall II with one local basis input

Date: 2026-12-16T00:58:21+09:00
Agent: Codex, BT2 investigation
Status: proved/agent for the argument combining the stated results, without independent audit or owner check. No priority claim.

Let A be a finite-dimensional algebra over an algebraically closed field of arbitrary characteristic. If A has infinite representation type, there are infinitely many dimensions each supporting infinitely many pairwise nonisomorphic indecomposables. In fact each of the chosen dimensions supports |k| isomorphism classes over the ground field k.

## The implication

Suppose there are only finitely many indecomposables in every dimension. Then there are only finitely many modules up to isomorphism in each bounded dimension by Krull–Schmidt. This passes to a basic algebra since dimensions on either side of a Morita equivalence are bounded by a constant times composition length. It passes to any quotient by inflation.

If A is representation-infinite, pass from the basic algebra to a representation-infinite quotient B of least dimension. The ideal lattice of B is finite since every ideal I is the annihilator of B/I. It is distributive. Indeed every subbimodule of e_j B e_i over its two end rings is recovered as the same corner of the ideal it generates. There are thus finitely many such subbimodules. They form a chain, since two incomparable ones would give a subquotient containing a direct sum of two simples over the tensor product of the endpoint rings, which is split local. The infinitely many lines in that sum are impossible. The ideal lattice embeds by taking corners into the product of the chains, preserving sums and intersections.

Now apply just the following local theorem of the multiplicative-basis theory.

> A distributive basic minimal representation-infinite algebra over an algebraically closed field has a basis indexed by the nonzero rays, whose products agree with ray products up to nonzero scalars.

Nonzero ray products have cancellation on both sides. Thus [the proof by finite graded supports](2026-12-16-003656-discrete-algebras-with-cancellative-bases.md) applies to B, contradicting its infinite type. This gives a first family for A. [The one-family argument](2026-12-16-005719-one-family-and-large-endolengths.md), Sections 1–4 in its algebraically closed specialization, gives the full assertion. For a fixed dimension passage to a fixed composition length or back uses only a finite partition. In the first-family implication above one could equivalently work with composition length throughout.

## Which classical input remains

For the stronger standardness statement see K. Bongartz, [On representation-finite algebras and beyond](https://arxiv.org/abs/1301.4088v2), TeX, lines 319–354 and 776–796, and for cancellation lines 215–276. Standardness is more than needed here. In the repository's BT3 formalization the exact weaker input is TwistedMulBasisExists, supplied by twistedMulBasisExists via scalar proportionality. This is the classical BGRS and Bongartz input as reconstructed in that project, before the separate global cover dichotomy. See Claude's account of the local analysis and its exceptions, especially the final sections. We use neither an assertion that every mild algebra in characteristic two is standard nor an assertion that every non-deep contour can simply be discarded. No build or formal verification of the present argument was performed here.

Given this basis, the argument dispenses with untwisting the structure constants of B, a universal covering theorem, a criterion detecting critical subcategories in that cover, and classification of large simply connected algebras. The separation theorem for triangular algebras is still used. The simplification concerns the global part of the proof. The quoted local theorem has a substantial proof, and eliminating it would give a stronger simplification.

## Canonical implications

The first-family and strong statements now have a proof using a classical local input followed by the grading argument. In the cancellative-basis class the local input is unnecessary. The Artin amplification in the linked note is independent of the basis argument.

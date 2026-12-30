# Exact Iyama and Morita delegation

Date: 2026-08-29T10:53:23+09:00
Agent: Codex

## Scope

This checkpoint replaces standard radical-layer and finite-realization proofs
in the mesh section by exact literature imports. It retains the ray-specific
projective-corner comparison. It also corrects the chapter locator for the
Morita evaluation used in the passage from a basic algebra to an arbitrary
algebra.

## Sources checked

### Iyama, τ-Categories I: Ladders

The checked local derivative is
`references/derived/text/iyama-tau-categories-i.txt`.

- Section 4.2, derivative lines 849–916, is the Radical Layers Theorem.
- Theorem 5.2, derivative lines 1018–1057, says that the associated
  completely graded category of a strict τ-category is again strict and
  gives its τ-sequences by taking the degree-one initial forms.
- Theorem 9.2 and its proof, derivative lines 1752–1804, identify the
  associated completely graded category with the completed mesh category of
  its τ-species.

These imported statements are `proved/literature` for their exact published
hypotheses. In the manuscript application, the categorical radical of
`mod B` is nilpotent. Hence Iyama's product of radical layers is the finite
direct sum used in the paper. The mesh relations are homogeneous, so each
degree of the completed quotient is the corresponding degree of the ordinary
mesh quotient. The equivalence makes all degrees at least the nilpotence
bound zero; therefore completion adds no morphism. This specialization is
`proved/agent`.

### Iyama, representation-theoretic realization

The checked arXiv source is
`references/items/arxiv/math0307392v1/source/TAU4new.tex`.

- Section 1.3.2(1), source lines 407–413, states that `mod B` is a strict
  τ-category, identifies its τ-projective and τ-injective vertices, and gives
  module length as an additive function with precisely those boundary
  defects.
- Theorem 3.3, source lines 677–700, makes the existence of an additive
  function with the prescribed injective boundary equivalent to realization
  as the module category of an artin algebra.

The associated graded category has the same τ-sequence terms by Theorem 5.2,
so the dimension function has the same defects. Theorem 3.3 therefore
realizes it as a module category. Its τ-projective objects are the original
projective `B`-modules. Standard evaluation on their direct sum then recovers
the module category from their full subcategory. The imported theorem is
`proved/literature`; this application and identification of the projective
subcategory are `proved/agent`.

### Auslander–Reiten–Smalø

The checked derivative is
`references/derived/text/auslander-reiten-smalo-chapter-i-structure-projectives.ocr.txt`.
Chapter I, Section 2, Proposition 2.5 and Corollary 2.6 occur at derivative
lines 691–763. They give the evaluation equivalence on modules presented by
a projective generator and, for a complete set of indecomposable projectives,
the usual Morita equivalence with the reduced basic algebra. The manuscript's
former “Chapter II” locator was wrong and is now “Chapter I.”

## Manuscript change

The following homemade packages were deleted:

- the finite ladder lemma and its almost-split radical-layer corollary;
- the separate projective-boundary calculation;
- the graded Auslander-algebra and dominant-dimension lemmas; and
- the homemade finite Auslander correspondence.

They are replaced by two application propositions:

1. `prop:mesh-equals-associated-graded`, which applies Iyama's radical-layer,
   strictness, and mesh results and discharges the finite-completion issue;
2. `prop:graded-reconstruction`, which applies Iyama's realization theorem
   and standard evaluation at the projective vertices.

The category formerly denoted by an unexplained `C` is now explicitly
`M_B = mod B`. The human ray-specific portion remains:

- projective ray layers;
- stable irreducible paths;
- the finite layered-mesh construction for a chosen path; and
- additivity of categorical ray degrees, which identifies the projective
  corner with `kP`.

The mesh file lost 445 net source lines. The manuscript decreased from 66 to
62 A4 pages.

## Verification

The complete finite certificate still ends with
`complete_finite_local_delegation PASS`. Two consecutive `pdflatex` runs have
no undefined reference, undefined citation, multiply-defined label, or
overfull box. `git diff --check` is clean. Rendered pages 55, 56, 57, 58, 59,
and 60 were inspected; the replacement propositions and the retained
layered-mesh proof have no visible layout failure.

## Canonical implications

The standard Morita and mesh material is now deletion-safe and source-matched.
The active paper revision can proceed to front-matter compression,
terminology and example reorganization, and the final editorial gates. No
BGRS, covering, or standardness theorem is used as a black box in the
ray-specific projective-corner bridge.

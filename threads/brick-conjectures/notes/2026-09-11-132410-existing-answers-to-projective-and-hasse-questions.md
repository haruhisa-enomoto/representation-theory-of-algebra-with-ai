# Existing answers to the projective-finiteness and Hasse-regularity questions

Date: 2026-09-11T13:24:10.480225+09:00
Agent: /root
Status: source crosswalk to proved/agent and proved/literature results

## Enough Ext-projectives need not give a finite list

Enomoto–Sakai, *Image-extension-closed subcategories of module categories of
hereditary algebras*, [arXiv:2208.13937v1](https://arxiv.org/abs/2208.13937v1),
asks whether an IE-closed subcategory with enough Ext-projectives has only
finitely many isomorphism classes of indecomposable Ext-projectives.
The local source `source/arxiv-source.tex`, lines 509–512, states the question.
Lines 396–397 fix Artin algebras and finite right modules; line 411 explicitly
says that this section does not assume heredity. Definitions are at 460–476,
and the preceding finiteness implications at 480–507. IE means closed under
images and extensions, as defined at lines 415–428.

The answer is already negative by [Claim 5](../CLAIMS.md#5-wide-and-torsion-subcategories-generated-by-the-infinite-rigid-semibrick).
Here is the direct translation to the exact source definitions. Take the
21-dimensional algebra A and modules B_n of Claim 4 over an algebraically
closed field of characteristic zero. To use the source's right-module
convention, put Λ=Aᵒᵖ and regard the same left A-modules as right Λ-modules.
Let C=add{B_n:n≥0}, where sums are finite. The existing proof gives

```text
Hom(B_m,B_n) = k if m=n, and 0 otherwise;
Ext¹(B_m,B_n) = 0 for every m,n;
dimvec(B_n) = (n+1,n+1,n+1).
```

Thus maps in C are separate matrices on each B_n type, and their images,
kernels and cokernels remain in C. Every extension between objects in C
splits. Consequently C is semisimple wide, hence IE-closed, and every object
of C is Ext-projective and Ext-injective for ambient Ext¹. For each X in C,
the exact sequence `0 → 0 → X → X → 0`, with the identity as its last map,
establishes enough Ext-projectives. The B_n are pairwise nonisomorphic
indecomposables, so the list is infinite. No finite object P can satisfy
C=add P, because it involves only finitely many B_n types. The dual
Ext-injective statement fails in the same example.

These are relative projectives in C, not projective Λ-modules. Higher
ambient Ext groups need not vanish. There is no contradiction with the
hereditary result or with results assuming left-and-right finiteness.

The same example answers positively Enomoto's separate existence question
under [Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories):
a wide subcategory with enough projectives and infinitely many indecomposable
projectives does exist. Both translations are already contained in the
September 6 construction and its wide-consequences note. They add source
identifications, not a newly obtained counterexample or a campaign resolution.
The authoring agent rechecked the identity-arrow embedding of finite-dimensional
sl₂-enveloping-algebra modules, extension closure, and the pairwise extension
splitting argument in the construction note. No new computation is needed.

## Later-source check

The source remains at arXiv v1 on September 11, 2026. Both citation providers
resolved and paginated: Semantic Scholar returned nine records, OpenAlex one;
normalization left nine records, including duplicate bibliographic records
for Gao–Liu–Liu and Saito. The exact command was

```sh
uv run python tools/reference_citations.py arxiv:2208.13937v1 --json
```

The output is local at
`data/brick-conjectures/ie-ext-projective-finiteness.citations.json`.
The seven underlying works were screened by topic; the three close
noncommutative follow-ups were checked in versioned TeX:

- Gao–Liu–Liu, arXiv:2603.13006v3,
  `20260831IE-closed_cubcat_and_ext-pair.tex`, lines 174–185 and 483–531:
  the statements require the relevant finite torsion and torsion-free
  generators; they do not prove the unrestricted assertion above.
- Hafezi–Nasr-Isfahani–Wei, arXiv:2410.17965v2,
  `rICE-closed-Final.tex`, lines 603–615: the finite-progenerator theorem
  concerns the hereditary exact category of morphisms of projectives.
  It is not a theorem about arbitrary wide subcategories of mod Λ.
- Yang–Qin, arXiv:2502.03887v1, `arxiv-source.tex`: the paper studies
  transport of ICE-closed subcategories through recollements and supplies
  no matching settlement of this finiteness question.

The other works concern commutative-ring IE/KE classes, coherent sheaves,
and finite-type cluster combinatorics. Focused public searches found no
matching later answer. This is a discovery audit, not a publication-priority
certificate. The decisive reason for exclusion is the existing internal proof.

## Finite torsion Hasse graphs are already known to be regular

Enomoto's public torsion-class question asks whether an arbitrary abelian
length category with finitely many torsion classes has a regular torsion
Hasse graph. Sentieri, *Wide subcategories and brick-finiteness for length
categories*, [arXiv:2607.15991v1](https://arxiv.org/abs/2607.15991v1),
already proves this. In `source/wide_subcategories_finite_bricks.tex`,
lines 391–393 identify finiteness of torsion pairs with brick-finiteness;
lines 708–727 give the degree equal to the number of simple objects; and
lines 728–735 state and prove regularity for brick-finite length categories.
The standing essentially-small abelian length assumptions are at 125–129.
No finite-dimensional algebra, field, or projective-generator hypothesis
is needed. This exact answer has status proved/literature.

## Canonical implications

Exclude both projective-finiteness formulations and the finite torsion
Hasse-regularity question from fresh resolution selection. Enrich Claim 5
with its explicit source consequence, without adding a redundant claim.
No allocation or resolution is counted for these corrections. Sentieri's
infinite-rank WD/WCD converse, the classical parallel pool, and the separate
four-conjecture campaign are unaffected.

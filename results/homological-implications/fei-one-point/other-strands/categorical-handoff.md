# Exact and subcategory targets: bounded selection handoff

Author: `/root/homological_candidates`, 2026-09-28.
This pass produced no full resolution and allocated no new target.
No independent proof audit or replay of another author's proof was performed.

## 1. Scope and records checked

The renewed campaign requires an already-recorded broad structural question
in algebra representation theory. The owner excludes new external target
discovery, specific-family campaigns, independent audits, and the standing
separate allocations. In particular AUS-014, AUS-035, FDA23-061/064 and the
PCR/Xing direction were not approached.

Read the current ledgers and question/status catalogs of
`enomoto-questions`, `extension-closed-subcategories`, and
`ce-ke-t-structures`. The wide-Sperner, semibrick/bicompact, Grothendieck-monoid
cancellation, and CE Q3 directions have their own standing allocations.
The explicit solved items in these records were excluded.

## 2. ENO-057: localization by the unit part

Existing exact record:
`threads/enomoto-questions/QUESTIONS.md#eno-057`; its current status is open
in `threads/enomoto-questions/STATUS.md#eno-057`.

The local primary source is Enomoto–Saito, arXiv:2208.02928v2,
`references/items/arxiv/2208.02928v2/source/arxiv-source.tex`,
lines 2776–2796, question label `q:cat-decomp`.
For the smallest Serre subcategory S₀ of an extriangulated category C,
the exact questions are:

1. When does the exact localization C→C/S₀ exist?
2. If it exists, does M(C/S₀) identify with M(C)/M(C)^×?

The source proves appropriate conditional localization results and the
exact, triangulated, and specified intermediate-category cases. Merely
identifying unit classes with S₀ is already a literature result (ENO-056),
not a solution of ENO-057.

No general localization or monoid-preservation argument was constructed.
An arbitrary realization of the reduced monoid as the monoid of some split
exact category would not address the source's requested localization.

The same local source contains the separate question `q:exact-reduced`
(lines 2741–2748), but an exact-string search of threads, briefings, results,
docs and earlier scratch found no pre-existing repository record of that
question beyond the source itself. Root required this distinction. It was
therefore set aside without allocation; local source availability alone was
not treated as eligibility. Its possible counterexample mechanism does not
refute ENO-057.

## 3. CE/KE GT3: finite tests for paired realization

Existing exact record:
`threads/ce-ke-t-structures/notes/2026-09-16-211511-general-theory-questions-gt1-gt4.md`,
section GT3, and `threads/ce-ke-t-structures/QUESTIONS.md`.
The ledger has a directed finite-data silting-recognition task under Q3;
GT3 remains an alternative general-theory question without a new priority.

Given a finite full Ext-progenerator G of a functorially finite CE category C
and a finite full Ext-injective cogenerator I of a functorially finite KE
category K, GT3 asks for finitely many module Hom, Ext and approximation
calculations deciding simultaneous actual three-intermediate realization,
without assuming Ext²_A(C,K)=0.

The supplied existing criterion, CE claim 62, uses the module adjoints r,l and

    C_N=cone(rN→N),       A_M=cone(M→lM).

Besides cross Hom/Ext¹ vanishing, it requires

    Hom_D(A_M,C_N)=Hom_D(A_M,C_N[−1])=0

for every pair of modules M,N. The existing finite tests cover wide cuts,
outer Ext² zero, an ordinary torsion cut, or an ordinary torsion-free cut.
The finite kernel/cokernel generators in
`notes/2026-09-16-161406-finite-defect-generators-and-paired-tests.md`
already decide the defect-membership part; that is not the remaining gap.

A possible new direction was to express the mixed obstruction as a finitely
presented bifunctor and evaluate finitely many presenting modules. No such
presentation was obtained. One cannot justify it simply by taking kernels
of finitely generated separated bifunctors, as the next elementary observation
shows.

### A boundary for the naive coherent-bifunctor approach

Let A be a finite-dimensional k-algebra and C=mod A. The diagonal bifunctor
Hom_A(−,−) is finitely generated as a k-linear bifunctor on C^op×C if and
only if A is representation-finite.

Here finite generation means a surjection from a finite sum of separated
representables

    Hom_A(−,U_j) ⊗_k Hom_A(V_j,−).

Proof. By Yoneda, a transformation from such a representable to the diagonal
is composition with a fixed map U_j→V_j. Its values factor through U_j.
If finitely many such transformations generate the diagonal, then id_X is
a finite sum of maps factoring through U=⊕_j U_j for every X. Thus X is a
summand of a finite sum of U. Krull–Schmidt implies that only finitely many
indecomposable A-modules exist. Conversely, an additive generator U gives
a surjection onto the diagonal by composition
Hom_A(−,U)⊗Hom_A(U,−)→Hom_A(−,−). □

On the other hand, the diagonal is a kernel of a map between finite sums of
separated representables. As vector spaces, Hom_k(M,N)=D_k M⊗_k N, with
D_k M=Hom_A(M,D_k A) and N=Hom_A(A,N). A finite k-basis of A gives the
linear map imposing A-linearity on a k-linear map M→N. Its kernel is
Hom_A(M,N). Therefore the necessary kernel-closure assertion already fails
for this elementary bifunctor in representation-infinite type.

This observation is an elementary constructing-author argument, not a
novelty claim and not an impossibility theorem for GT3. Special properties
of the canonical-cone obstruction could still provide a finite reduction.
No such properties were proved in this pass.

## 4. Stop and outputs

Root reported another strand's completed Fei construction and requested a
bounded handoff rather than further target allocation. This pass stops here.
No external target or source was discovered, no current-status/provider job
was run, and no QPA computation, data output, canonical edit, commit, or
manuscript edit was made. These source checks are not a fresh literature-wide
openness determination.

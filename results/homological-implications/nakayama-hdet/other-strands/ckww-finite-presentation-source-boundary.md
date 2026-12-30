# Finite presentation does not yet bridge the localization argument

Supporting literature author: `/root/homological_candidates`, 2026-09-28.
This is a bounded source search for the existing CKWW appendix target.
No constructing-agent proof or computation was inspected or audited.

## Supplied setup and requested implication

The constructing agent supplies a field k, a finite separable vertex algebra
E, a finite-cell tensor dg algebra A=T_E(V), a finite set S of closed matrices
between shifted finite vertex-projectives, and its strict localization B.
It supplies the homological-epimorphism conclusion B⊗^L_A B≃B and a finite
semifree description of Omega¹_B over B^e. It also supplies finite graded
generators and relations for B. These are inputs, not independently checked
here.

The requested new bridge has three separate steps:

1. Derive homotopical finite presentation from the supplied graded
   presentation and differential-module finiteness.
2. Deduce compact generation of ker(−⊗^L_A B) from that finiteness and the
   homological-epimorphism property.
3. Identify that kernel with Loc(cones S), rather than with an unspecified
   compactly generated subcategory.

No primary theorem matching all these steps was located in this bounded
search. This is a search outcome, not a proof that such a theorem is false
or absent from the literature.

## Exact primary results located

### Braun–Chuang–Lazarev

*Derived localisation of algebras and modules*, arXiv:1505.01146v3,
local `references/items/arxiv/1505.01146v3/source/localisation.tex`.

Lines 1068–1081 describe the telescope boundary: a homological epimorphism
gives the required derived Cohn localization when its module localization
has compactly generated kernel. The proof characterizes finite localization
by precisely this kernel condition. No homotopical finite-presentation
hypothesis is substituted for it there.

The concrete positive ingredient is `lem:splitting`, lines 928–940. If
k<S>→C is a relative cell dg algebra and C is S-inverting, then
C→C[S^-1] splits in the homotopy category of dg C-algebras. The proof uses
that the strict pushout computes the derived pushout under this relative
cofibrancy hypothesis. Together with the homological-epimorphism computation,
this proves the free-generator localization theorem.

The matrix version is explained at lines 1024–1065. For a matrix, the
universal algebra is free on independent matrix entries, and the derived
matrix localization is its homotopy pushout with the universal inverse
matrix algebra. A strict pushout computes this when the relevant relative
cofibrancy or another sufficient derived-pushout criterion is supplied.

Being finite-cell over E does not state relative cofibrancy over the free
matrix-entry algebra when the entries of S are composite paths. In
particular, the relative-cell splitting lemma cannot be applied merely by
renaming those composite entries as free generators.

### Efimov

*Homotopy finiteness of some DG categories from algebraic geometry*,
arXiv:1308.0135v3, official HTML read at
https://arxiv.org/html/1308.0135v3 . No local source fetch was made.

Theorem 3.1 and Corollary 3.8 distinguish a homological epimorphism from a
localization on perfect categories: the latter is equivalent to compact
generation of the kernel of the large derived localization. Corollary 3.5
shows that a homological epimorphism out of a smooth dg category has smooth
target. It does not assert the stronger perfect-category localization.

Lemma 3.9 is a usable additional criterion in a gluing square: two horizontal
quasi-fully-faithful maps, an existing localization on one side, and a Morita
equivalence on the quotient pieces force the other homological epimorphism
to be a localization. No such gluing square was supplied in this task.

### Chuang–Lazarev

*Homological epimorphisms, homotopy epimorphisms and acyclic maps*,
arXiv:1908.11283; published Forum Math. 32 (2020),1395–1406,
DOI10.1515/forum-2019-0249. Publisher primary text was read at
https://www.degruyterbrill.com/document/doi/10.1515/forum-2019-0249/html .

Theorem 4.4 identifies homological and homotopy epimorphisms of dg algebras.
It does not identify every such map with a derived Cohn localization or
establish compact generation from finite presentation. Thus replacing one
kind of epimorphism by the other does not close step 2.

## A close finite-presentation announcement, with a scope limit

Efimov's primary 2012 report, §1.2, states that an ordinary associative
algebra, viewed as a dg algebra in degree zero, is homotopically finite iff
it is homologically smooth and finitely presented by generators and
relations. It points to [E2], *Homotopy finiteness of algebras over operads*,
listed as **in preparation**. The report is available at
https://old.mccme.ru/dfc/2010/reports/2012-Efimov_Dynasty_report.pdf .

The report describes a broader dg finite-data statement as a principle.
No full proof or published exact version covering the present unbounded
dg differential was located. The ordinary-algebra announcement must not be
silently promoted to the requested general dg result. Even that promotion
would only address step 1, leaving steps 2 and 3.

## Search coverage and handoff

Local catalog queries preceded public searches: homological epimorphism,
derived localisation, homotopically finitely presented, and the relevant
Toën–Vaquié title. Public primary-source searches combined these phrases
with telescope, compact kernel, cotangent complex, smoothness, and finite
presentation. The recent noncommutative Gelfand-duality discussion was also
screened; it preserves the telescope distinction and does not supply the
desired bridge.

The genuinely available shorter route from BCL is to prove the needed
strict-versus-derived pushout comparison, or to construct the S-local module
essential image directly. Calling B finitely presented or smooth alone is
not evidence for either conclusion.

No new target was selected. No source download/preparation, citation-provider
job, QPA computation, data output, canonical edit, or manuscript change was
made by this supporting strand.

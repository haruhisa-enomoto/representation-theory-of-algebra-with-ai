# Higher-Ext iteration: primary-source comparison and stopping decision

Date: 2026-10-03T02:50:39+09:00
Agent: Codex (Astra, high)
Authority: dot's requested limited primary-literature check and final synthesis.
Status: literature comparison and standard-consequence proof candidate, checked
by the author agent only. No independent audit or novelty certification.

## Decision

Shelve this bounded higher-Ext iteration exploration. Its negative example
transports ordinary dual growth to positive grade, while the natural positive
ranges below are already classical higher biduality or short consequences of
published exact sequences. No genuinely unresolved explanatory question with
enough substance to justify a new project emerged from this comparison.
This does not park the owning higher-double-Ext thread or withdraw its
existing endpoint-purity/delooping claims.

The search was deliberately limited to three primary sources already held in
the reference library. It is not an exhaustive priority search, and does not
show that all possible stabilization questions have been solved.

## Exact obstruction, already in the literature

Write E_n=Ext^n(-,A), alternating A and A-op. Let M be a finite right module
of grade n>=1, and sigma_n(M):M -> E_n E_n M the higher evaluation.
Gelinas, arXiv:2004.04828v1, Proposition 2.19, supplies

    0 -> Ext^(n-1)_(A-op)(Ext^n_A(M,A),A)
      -> Ext^1_(A-op)(Tr Sigma^n Omega^n M,A)
      -> M --sigma_n--> E_n E_n M
      -> Ext^2_(A-op)(Tr Sigma^n Omega^n M,A) -> 0.

Consequently its cokernel is exactly the last Ext^2 group. When the adjacent
outer Ext^(n-1) group vanishes, sigma_n is an isomorphism precisely when
Sigma^n Omega^n M is reflexive. For an already split-monic sigma_n, its
complement vanishes precisely when this cokernel vanishes. This is an
existing obstruction formula, not a new definition of a stable core.
Gelinas explicitly credits Hoshino--Nishida for the earlier higher sequence;
their original paper was not separately inspected in this limited check.

Source: references/items/arxiv/2004.04828v1/source/depth.tex,
lines 1018--1044, label propositionreflexivesequence.
Public primary source: https://arxiv.org/abs/2004.04828v1

## Natural sufficient hypotheses and their exact scope

1. Top grade over quasi-Auslander-Gorenstein rings is known duality.
   Huang--Qin, Corollary 3.4: for a left quasi-infinity-Gorenstein ring
   with opposite self-injective dimension t, a finite left module of
   grade t is isomorphic to its double Ext^t. Corollary 3.5 gives a duality
   between the grade-t module categories on both sides for a two-sided
   quasi-Auslander-Gorenstein ring with both self-injective dimensions t.
   These statements use the source's LEFT-module convention; interchange
   sides for this repository's right-module convention. They are top-grade
   statements, not assertions about every pure module in every lower grade.

2. The relative top-grade version is also known.
   Huang, k-Gorenstein Modules, Theorem 4.1: for left/right noetherian rings
   Lambda,Gamma and the paper's faithfully balanced selforthogonal
   Gorenstein bimodule _Lambda U_Gamma, opposite injective dimension g
   gives double-Ext^g recovery for left modules of U-grade g; equal
   injective dimensions g give the two-sided duality. Here "Gorenstein
   bimodule" includes all strong-grade inequalities (Definition 1.1),
   and is not shorthand for arbitrary faithfully balanced selforthogonal U.
   Corollary 4.3's Ext-concentrated category H_g remains under
   Theorem 4.1(2)'s hypotheses. It does NOT remove the top-degree or finite
   injective-dimension assumptions.

3. First nonzero Ext images over Auslander-Gorenstein Artin algebras
   already have no higher-evaluation complement. The short derivation
   below uses the published Huang--Qin exact sequence and the repository's
   established higher triangle identity. It is a standard consequence,
   not a proposed new stabilization theorem. Unlike item 1, this statement
   concerns the first Ext image, not an arbitrary grade-n module.

Huang--Qin primary source:
https://arxiv.org/abs/math/0409161v2
Local source: references/items/arxiv/math-0409161v2/source/arxiv-source.tex,
Theorem 3.2 and equation (4), lines 695--796;
Corollaries 3.4--3.5, lines 817--858.

Huang primary source: https://arxiv.org/abs/math/0409177v2
Local source: references/items/arxiv/math-0409177v2/source/arxiv-source.tex,
Definition 1.1, lines 63--74; Theorem 4.1 and Corollary 4.3,
lines 2298--2383. The source file contains a repeated copy of the article;
these last locators refer to its later copy.

## Why the Auslander-Gorenstein first-Ext case is standard

Let A be an Auslander-Gorenstein Artin algebra, M a finite right A-module
of grade n>=1, N=Ext_A^n(M,A), and B=Ext_(A-op)^n(N,A).
Translate Huang--Qin equation (4) to right modules:

    0 -> K -> M --pi--> B -> C -> 0,
    K=Ext_(A-op)^(n+1)(X,A),
    C=Ext_(A-op)^(n+2)(X,A)

for the resolution cokernel X appearing in that proof. Auslander's
strong-grade inequalities give grade_A K>=n+1 and grade_A C>=n+2.
Set I=im(pi). The two short exact sequences then give

    Ext_A^n(B,A) ~= Ext_A^n(I,A) ~= Ext_A^n(M,A)=N.

For the first isomorphism use Ext_A^n(C,A)=Ext_A^(n+1)(C,A)=0.
For the second use Ext_A^(n-1)(K,A)=Ext_A^n(K,A)=0.
Thus the third Ext iterate is abstractly isomorphic to the first one.

The strong-grade condition gives opposite grade N>=n (and Huang--Qin
Corollary 3.3 gives equality). The existing higher triangle identity
therefore makes sigma_n(N):N -> Ext_A^n(B,A) a split monomorphism.
Both modules have the same finite length by the preceding isomorphism,
so this canonical map is an isomorphism: its complement is zero.

This argument avoids silently identifying Huang--Qin's pi with Gelinas's
specific sigma. It needs only the abstract isomorphism and finite length
to conclude that the already split canonical map is bijective. It is
stated here for Artin algebras; no extension of that length argument to
general noetherian rings is asserted.

The preceding result is an author-checked derivation from known inputs.
It has not been independently audited and is not promoted to the catalog
as a new durable research claim. No weaker-condition hierarchy is proposed.

## What the nine-dimensional growth example now means

In the prior dossier, A=k[u,v]/(u,v)^2 tensor k(a->b) and the chosen simple
has pure grade-one iterates of lengths 2^j. This is the positive-grade
transport of Hom_R(k,R)=k^2. Its same-grade complement is real, but the
algebra lies outside the relevant strong-grade regime and has infinite
self-injective dimension. It diagnoses precisely why purity of an orbit
does not substitute for the ring-level hypotheses. It does not suggest
a new Auslander-Gorenstein duality or a new theory of reflexivity.

Keep the proof and the eight fixed QPA profiles as calibration. Do not
continue generating shifted variants or progressively weakened conditions.

## Night's strongest findings and resumable handoff

The strongest mathematical package is finite completion of torsion
observations: for every finite M there is a finite N=M direct-sum G
whose actual solid-submodule observation is a surjective complete-lattice
quotient and retains M. The finite endpoint closure and its inverse-limit
reconstruction are the central mechanism. The separate bounded external
logical check reported by dot found no gap in this CORE argument, including
arbitrary families and actual inclusion order. That check did not cover
the brick-only strengthening, subsequent counterexamples, or priority.

Canonical core proof:
../../ringel-brick-chain-filtrations/notes/2026-10-03-020536-core-finite-completion-proof.md
Full synthesis:
../../ringel-brick-chain-filtrations/notes/2026-10-03-015236-finite-torsion-observations-research-synthesis.md

Useful secondary boundaries are the distinct obstructions to realizing
arbitrary finite quotients, to brick-only canonical realization, and to
universal compatible torsion/torsionfree generator replacements. Those
are agent-level results with their own bounded certificates, not covered
by the external core check. General canonical module-realization remains
open. The concrete Kronecker observation which is not tors(B) for any
finite-dimensional B uses the already known Hasse-regularity obstruction;
it is an application clarifying scope, not a new obstruction theory.

The higher-Ext growth example is the weakest novelty candidate: a useful
boundary example whose mechanism is standard. The present comparison
closes that bounded exploration. No new computation was run for this
literature checkpoint; exact primary statements, ring sides, long-exact
sequence vanishings and the finite-length step were checked by inspection.

Recommended continuation, if the owner returns to this night's work:
develop the finite-completion core after a targeted comparison of its
adaptive endpoint closure with existing observation/congruence literature.
Do not automatically resume the failed generator-replacement ladder or
the Ext-iteration strand. No manuscript, publication, push, external
correspondence, model change, audit program or schedule was initiated here.

## Canonical implications

Remove the same-grade-complement stabilization item from Current
opportunities: the natural Auslander-Gorenstein Artin first-image range
collapses by the standard argument above, and no new explanatory question
survived this bounded check. Keep the owning thread active and preserve its
other opportunities and four existing claims unchanged.

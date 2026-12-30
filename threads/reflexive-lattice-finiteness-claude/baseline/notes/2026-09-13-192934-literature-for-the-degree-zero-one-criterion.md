# Literature for the degree-zero-one criterion

Date: 2026-09-13T19:29:34+09:00
Agent: /root
Status: source statements checked; the assembled derivations below are proved/agent

## Result of the check

The degree-0,1 simple-module test for each double-centralizer map is
classical. The unrestricted reflexive-generator enlargement follows from
the published framework of dualizing summands, without a (2,2) hypothesis.
Consequently the two-sided simple criterion for a specified corner to
preserve ref can be derived by combining existing results and elementary
identifications. This criterion should not be presented as a new
homological test.

The sources checked do not state the complete canonical-minimum theorem
for arbitrary finite-dimensional algebras, including independence of the
algebra realization. Its exact attribution remains unresolved. Not finding
that formulation is not evidence of novelty.

## Classical double centralizers and simple Ext

R. S. Cunningham, E. A. Rutter, Jr., and D. R. Turnidge,
*Rings of quotients of endomorphism rings of projective modules*,
Pacific Journal of Mathematics 41 (1972), 647–668.

Publisher source:
https://msp.org/pjm/1972/41-3/pjm-v41-n3-p07-s.pdf

Local PDF:
`references/items/papers/cunningham-rutter-turnidge-1972-rings-of-quotients/original/paper.pdf`.
Derivative:
`references/derived/text/cunningham-rutter-turnidge-1972-rings-of-quotients.txt`.
The PDF has a cover: printed pp. 656–657 are physical PDF pages 11–12.
Those pages were rendered and visually checked because the extracted
formulas and torsion-class notation are imperfect.

**Checked source statement (proved/literature).** Theorem 2.6, pp. 656–657:
if R is right perfect and P_R is a faithful projective with trace ideal T,
then P has the double-centralizer property if and only if
Ext¹_R(U,R)=0 for every simple left R-module U in the torsion class
T_T={U:TU=0}. Proposition 1.4, p. 652, identifies faithfulness of P
with faithfulness of this torsion class. Corollary 2.4, p. 655, gives
the corresponding test Ext¹_R(R/T,R)=0 before passing to simples.

Here is the precise translation to our right-module convention. Take
R=Aᵒᵖ and P=eR, corresponding to the projective left A-module Ae.
Then T=ReR and the simple left R-modules killed by T are exactly the
right A-simples S with Se=0. The double-centralizer action map becomes

λ:A→End_{eAe}(Ae).

Faithfulness of P says λ is injective. For finite-dimensional A this is
equivalent to Hom_A(S,A)=0 for all the omitted right simples: the kernel
of λ is the largest right A-submodule of A killed by e, and it is zero
exactly when it has no such simple submodule. Theorem 2.6 then says
that, under this faithfulness hypothesis, λ is surjective exactly when
Ext¹_A(S,A)=0 for those simples. Therefore it gives precisely

λ is an isomorphism ⇔ Hom_A(S,A)=Ext¹_A(S,A)=0 for all Se=0.

Applying the same result with R=A gives the left-simple criterion for
ρ:Aᵒᵖ→End_{(eAe)ᵒᵖ}(eA). Thus both halves of the numerical test have
explicit classical antecedents, rather than merely a vague resemblance
to localization theory. Theorem 2.6 itself cites an earlier result as a
special case; no earliest-priority claim is made here.

## Unrestricted enlargement from dualizing summands

Biao Ma and Julia Sauter, *On faithfully balanced modules, F-cotilting
and F-Auslander algebras*, arXiv:1901.07855v2 (11 June 2019).

Source: https://arxiv.org/abs/1901.07855v2
Local TeX: `references/items/arxiv/1901.07855v2/source/Correspondences.tex`.

The following statements have been checked in their finite-dimensional
scope, before the paper's relative theory:

- Lemma 2.2, label `cogen-k`, lines 623–637: cogen¹(U) is the category
  of U-reflexive modules, characterized by the evaluation isomorphism.
- Lemma 2.7, lines 761–765: a module is faithfully balanced when viewed
  over its endomorphism ring.
- Lemma 2.8, label `lagencogen`, lines 769–775: faithful balancedness
  is equivalent to the regular module belonging to cogen¹(U).
- Lemma 2.9, label `duality`, lines 786–796: a faithfully balanced
  module induces a duality between the two cogen¹ categories.
- Definition 3.1, lines 863–865, and Lemma 3.3, label `dualsum-cogen`,
  lines 877–883: if U is a summand of V, then V∈cogen¹(U) if and only
  if cogen¹(U)=cogen¹(V).

The theorem numbers are determined by the shared section counter in the
versioned TeX; no PDF extraction was used to recover numbering. Ma–Sauter
attribute the notion of dualizing summand to Auslander–Solberg, *Relative
homology and representation theory III. Cotilting modules and Wedderburn
correspondence*, Comm. Algebra 21 (1993), 3081–3097, Section 2. The exact
derivation here uses Ma–Sauter's readable versioned source, not the imperfect
existing extraction of the 1993 paper. This is literature attribution for
the current theorem, not a new relative-correspondence research direction.

**Derivation in our convention (proved/agent).** Let M_A be reflexive and
contain A, and Γ=End_A(M). First cogen¹(A_A)=ref A. Since M belongs to
this category and A is its summand, Lemma 3.3 gives

cogen¹(M_A)=ref A.                                           (1)

The generator M_A is faithfully balanced, so Lemma 2.9 gives a duality

Hom_A(−,M):ref A→cogen¹(_Γ M).                              (2)

Let e∈Γ project onto A. Then _Γ M≅Γe, a summand of the regular left
Γ-module. It is faithfully balanced by Lemma 2.7, hence
_Γ Γ∈cogen¹(_Γ M) by Lemma 2.8. Apply Lemma 3.3 again, now to
Γe⊆Γ, to get

cogen¹(_Γ M)=cogen¹(_Γ Γ)=ref Γᵒᵖ.                         (3)

Combining (1)–(3) with ordinary algebra-dual reflexivity gives
ref A≃ref Γ. More specifically, full faithfulness of the duality (2)
identifies the Γ-dual of Hom_A(X,M) with Hom_A(M,X): the left regular
Γ-module is Hom_A(M,M), so the required Hom space is

Hom_{Γᵒᵖ}(Hom_A(X,M),Hom_A(M,M)) ≅ Hom_A(M,X).

Thus the resulting covariant functor is precisely Hom_A(M,−), as in
our unrestricted enlargement lemma. This establishes a derivation in
the full finite-dimensional scope from checked literature, rather than
an analogy restricted to (2,2) rings or normal domains.

## Combining the results for a corner

For B=eAe, the elementary centralizer calculation in our
[minimum note](2026-09-13-174422-minimal-reflexive-representative.md#two-sided-centralizers-and-reflexivity)
shows that λ and ρ are isomorphisms exactly when λ is an isomorphism
and Ae is reflexive over B. Apply the preceding literature-derived
enlargement result to M=Ae. Its inverse is restriction (−)e.
Conversely a restriction equivalence on ref sends A to a reflexive Ae
and is fully faithful on its endomorphisms, giving both maps.

Hence the complete degree-0,1 criterion for natural reflexive corner
equivalences follows from the checked classical centralizer theorem,
the checked dualizing-summand results, and these explicit identifications.
It has not been located as a single theorem written in exactly our
simple-module notation. The composite assertion remains recorded as
proved/agent with literature-supported derivation, rather than assigning
our exact wording to one author or paper.

## What is not established by this literature check

Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, Section 5, source `reflexive.tex`, lines 955–985,
does explicitly treat reflexive equivalence and enlargement, under the
two-sided (2,2)-condition. These hypotheses are not needed in the
Ma–Sauter derivation above. The source does not state our finite-simple
minimum formula in those passages.

The normal-domain reflexive-equivalence results previously checked in
Iyama–Wemyss concern base-ring duality and do not directly give the
arbitrary finite-dimensional statement.

No checked source in this search states that cutting to the union of
the right and left degree-0,1 detected vertices yields a unique minimal
algebra independent of the realization, classifying all additive ref
equivalence classes. That assembled minimum theorem and its exact
publication status remain unresolved as literature questions.

Forward-citation searches were run for Hanihara and Ma–Sauter. Coverage
was partial: for Hanihara, Semantic Scholar returned one citation while
OpenAlex failed target resolution; for Ma–Sauter, OpenAlex returned three
citations while Semantic Scholar returned HTTP 429. The Hanihara follow-up,
Bauwens–Hanihara–Marczinzik–Plogmann–Thomm, arXiv:2606.10901v1, was checked
in its reflexive-module discussion (source `main.tex`, lines 1480–1592),
which concerns torsion pairs under (2,2), not this minimum theorem.
The Ma–Sauter leads were screened by title and abstract: *Combinatorics of
faithfully balanced modules*, *Resolving dualities and applications to
homological invariants*, and *Dominant Auslander–Gorenstein algebras and
mixed cluster tilting*. This is not a claim that every theorem in those
papers has been checked. Search failure or citation-graph incompleteness
cannot establish novelty or folklore status.

## Canonical implications

The earlier blanket “attribution unresolved” for the numerical test and
unrestricted enlargement is too imprecise. The numerical centralizer
test is classical, and the full unrestricted enlargement and corner
criterion have a checked derivation from existing literature. The
canonical-minimum theorem still lacks an identified exact reference.
Existing proofs remain valid, with their evidence status unchanged;
the correction concerns attribution and the assessment of originality.

# Abelian localizations force effective dimension at most one

Date: 2026-09-26T18:04:43+09:00
Agent: /root
Status: proved/agent, using the checked abelianness and Artinianity theorem

## Scope and theorem

The owner proposes incorporating dimension zero into the minimum theorem
and asks whether abelianness of ref Λ_p at every nonmaximal prime alone
can replace the dimension bound. Retain a commutative henselian Noetherian
local base (R,m), a nonzero module-finite unital R-algebra Λ with central
R-action, and R-linear reflexive equivalences. Reflexivity uses the
regular algebra; all modules in ref are finitely generated.

**Theorem.** Suppose ref Λ_p is abelian for every p≠m with Λ_p≠0.
No assumption on dim R is needed. Set I=ann_R Λ and S=R/I. Then

    dim S≤1.

The class of Λ has a canonical least compatible representative among
module-finite R-algebra representatives. For basic Λ, let Σ consist
of primitive labels detected by Hom or Ext¹ from right or left Λ-simples
into the respective regular module. A natural corner e_TΛe_T preserves
ref exactly when Σ⊆T. The corner D=e_ΣΛe_Σ is the basic minimum,
independent of the starting representative up to R-algebra isomorphism.
Every representative is Morita equivalent to End_D(D⊕X), X∈ref D.

The localization hypothesis is equivalent to dom.dim Λ_p≥2 at the
specified nonzero localizations. If dim S=0 it is vacuous. If Λ is
faithful over R, it forces dim R≤1.

## Checked literature input

For a two-sided Noetherian ring B, ref B is abelian if and only if
dom.dim B≥2; this implies B is Artinian. These statements are given in
Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v2, Theorem 3.19 and the following Remark 3.20.
The Artinianity assertion there cites Y. Iwanaga and H. Sato,
*Minimal injective resolutions of Gorenstein rings*, Comm. Algebra 18
(1990), no. 11, 3835–3856, Proposition 7. The original Iwanaga–Sato
paper was not independently checked in this deduction.

The exact statements and the two-sided Noetherian convention were checked
in the locally available versioned TeX:
`references/items/arxiv/2412.19625v2/source/reflexive.tex`, lines 114,
671–679. The public HTML gives the same statements in Section 3.5:
https://arxiv.org/html/2412.19625v2#S3.SS5.

Each Λ_p in the theorem is two-sided Noetherian because it is finite
over the commutative Noetherian ring R_p. Thus the cited hypotheses apply.

## Reduction to the faithful support

The map S→Λ is injective, and Λ is a finite faithful S-module. The
quotient S is henselian Noetherian local. Let q be a nonmaximal prime
of S, and p its inverse image in R. Then

    B=Λ_p=Λ⊗_S S_q

is nonzero and finite faithful over the local ring T=S_q. By the
hypothesis and the literature input, B is Artinian.

Let n be the maximal ideal of T. The descending chain of right B-ideals

    B⊇nB⊇n²B⊇⋯

stabilizes, say n^r B=n^(r+1)B. The T-module n^r B is finite, so
Nakayama's lemma gives n^r B=0. Faithfulness gives n^r=0 in T.
Thus T is a zero-dimensional Noetherian local ring. Consequently every
nonmaximal prime q of S has height zero, which proves dim S≤1.

This reduction uses neither henselianity nor completeness; henselianity
is used in the existing minimum theorem.

## Applying the dimension-zero and dimension-one proofs

If dim S=1, the
[henselian minimum theorem](2026-09-24-103113-positive-minimum-classes-over-rings.md#one-dimensional-henselian-bases)
applies to Λ as an S-algebra. Its generic reflexive categories are exactly
the nonzero localizations in the hypothesis.

If dim S=0, S is Artinian. Every finite Λ-module has finite S-length.
The same centralizer criterion used in the one-dimensional proof reduces
directly to right and left simple Hom/Ext¹ tests by induction on length.
Passing subsets therefore form the Boolean interval above Σ. Finite
algebras and their endomorphism enlargements are semiperfect and remain
finite over S. The same common-enlargement argument gives independence
of the least corner and the stated classification of representatives.
This zero-dimensional argument was already included in the cited note.

The change of scalar ring does not shrink the class of representatives.
If F:ref Γ≃ref Λ is R-linear, then ann_R Γ=ann_R Λ. Indeed, r∈R
annihilates the regular module exactly when it acts as zero on every
object of its reflexive category; an R-linear equivalence preserves this
property. All representatives therefore carry an S-action, and their
R-linear equivalences are S-linear. The S-algebra minimum is the minimum
in the originally specified R-linear class.

If dim S=1 and a parameter t of S is regular on Λ, the earlier socle
formula still applies: Σ is the union of the right and left socle labels
of Λ/tΛ.

## Included cases and boundary

- For an Artinian local base the condition is vacuous, recovering the
  field and local Artin-algebra cases without a separate theorem statement.
  A commutative Artinian base decomposes into finitely many local factors;
  the corresponding R-linear statement applies componentwise.
- Classical orders over complete DVRs have semisimple generic fiber,
  hence satisfy the hypothesis. Self-injective generic algebras also do.
- A base R of higher dimension is permitted only when Λ has support of
  dimension at most one. For instance an Artin algebra can be viewed as
  an R-algebra through the residue field, and all its nonmaximal
  localizations vanish.
- Nonzero faithful orders over bases of dimension at least two cannot
  satisfy the hypothesis. The theorem does not assert that all such
  orders lack minima; it identifies the scope of this sufficient condition.

## Canonical implications

Strengthen claim 52 to omit the dimension assumption and require only
abelian reflexive categories off the closed point, under the retained
henselian Noetherian local and module-finite hypotheses. Include the
effective-dimension conclusion and the Artinian specialization. The
original proof note retains its historical dimension-one statement.

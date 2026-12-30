# Schurian waist criterion: definitions, hypotheses, and literature boundary

Date: 2026-10-03T03:16:04+09:00
Agent: Codex (Astra, high)
Authority: dot's bounded literature and hypothesis check.
Status: proved/agent as a short corollary of known thin-module theory.
This is the constructing agent's proof development, not an independent audit.
The exact criterion was not located as a stated published theorem; no novelty
claim, publication recommendation, or new campaign follows.

## Decision

Shelve this as a novelty-seeking research direction. Retain the elementary
criterion and its explanation as a useful structural corollary. It replaces
an ideal-by-ideal/cohomological classification by an ordinary-quiver test,
but introduces no new classification mechanism. The current finite-waist
program stays active. No further enumeration is warranted for this question.

The previous dossier's argument survives the requested hypothesis check.
Triangularity is unnecessary. The corrected scope below includes quivers
with oriented cycles, provided the algebra itself satisfies the Schurian
condition. This is a hypothesis clarification, not a new weakening campaign.

## Exact definitions and statement

For a finite right A-module M, a PROPER WAIST is a submodule N with
0<N<M such that, for every submodule X of M, either X<=N or N<=X.
An algebra has FINITE WAIST TYPE if there are only finitely many
isomorphism classes of finite right modules admitting a proper waist.
We count modules, not choices of a waist. Such a module is indecomposable.
Finite-dimensional duality gives the equivalent left-module property.

Let A be a finite-dimensional split basic k-algebra with a complete set
of pairwise orthogonal primitive idempotents e_1,...,e_r. Here split basic
means A/J is k^r, where J=rad A. Say A is SCHURIAN in the strong ordinary
sense

    dim_k(e_i A e_j) <= 1 for EVERY i,j, including i=j.

This is much stronger than End_A(S)=k for each simple S. Iovanov--Koffi
call that latter condition "Schur"; the two words must not be confused.

Orient the ordinary quiver so an arrow i->j represents a basis element
of e_i(J/J^2)e_j and acts M e_i -> M e_j on right modules.
The forbidden rectangle consists of FOUR DISTINCT vertices
s_1,s_2,t_1,t_2 and the four arrows

    s_1 -> t_1,   s_1 -> t_2,
    s_2 -> t_1,   s_2 -> t_2.

It need NOT be induced. Extra arrows on these vertices or elsewhere are
allowed. These are actual arrows, not four arbitrary directed paths.
It is the source-source/sink-sink orientation of a four-cycle, NOT the
diamond s->u->t and s->v->t.

Corollary (proved/agent from known inputs):
For k infinite and A as above, A has finite waist type if and only if
its ordinary quiver contains no such rectangle. No triangularity or
algebraic-closedness assumption is needed.

## Primary-source comparison

1. Auslander--Green--Reiten, Modules with waists, Illinois J. Math. 19
   (1975), 467--478: p.467 gives the waist definition and indecomposability;
   Proposition 1.1 identifies waists among radical/socle layers;
   Proposition 1.4, pp.469--470, bounds their module lengths;
   Section 2 treats radical square zero. Their Theorem 2.2 assumes
   representation-finiteness; it is not this finite-waist-type criterion.
   Reusable primary-source text:
   references/derived/text/auslander-green-reiten-modules-with-waists.txt
   and the section-two derivative.
   https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-19/issue-3/Modules-with-waists/10.1215/ijm/1256050749.pdf

2. Green, A note on modules with waists, Illinois J. Math. 21 (1977),
   385--387: Theorem 1 says representation-finite Artin algebras have
   only waist modules with simple top or simple socle. Corollary 2
   concerns the stronger property that every nonsimple indecomposable
   has a waist. Neither supplies the present criterion.
   Primary-source text read in full:
   references/derived/text/green-note-on-modules-with-waists.txt.
   https://doi.org/10.1215/ijm/1256049422

3. Iovanov--Koffi, On Incidence Algebras and their Representations,
   arXiv:1702.03356v5, is the load-bearing classification input:
   references/items/arxiv/1702.03356v5/source/arxiv-source.tex.
   - line 305: the global field is infinite; the algebras are finite
     dimensional and split, reduced to basic form. Algebraic closure
     is not assumed.
   - lines 955--970, label t.inc: a faithful thin module characterizes
     an incidence algebra; acyclicity is NOT required in this thin
     alternative (it is required in the distributive alternative).
   - lines 1064--1070, label t.Ann: A/ann(M) is an incidence algebra
     for a thin module M over a basic pointed algebra.
   - lines 848--868 and 1074--1079: the multiplicative-scalar / H^1
     classification at fixed quotient.
   - lines 871--885: the rectangle cross-ratio is already explicit.
   Apply the left-module statements to A-op for our right convention.
   https://arxiv.org/abs/1702.03356v5

Iovanov--Koffi explicitly attributes faithful distributive-module
classification to Feinberg, Faithful distributive modules over incidence
algebras (1976). Feinberg's original proof was not independently inspected
in this check and is not an additional load-bearing source.

Focused searches for the exact Schurian/waist criterion found no stated
match, which is NOT a proof of novelty. The author's publication list
still records D'Este--Kaynarca--Keskin Tutuncu, Some Algebras With Finitely
Many Modules Having Proper Waists, as "submitted (2025)"; no public
manuscript was located in this bounded check.
https://yunus.hacettepe.edu.tr/~keskin/Makale/Derya.htm
Thus priority remains unassessed against that unavailable manuscript.
No full forward-citation survey was performed or represented as complete.

## Both directions, with the delicate steps exposed

For sufficiency, let N be a proper waist of M.

First, N e_i is either zero or M e_i. Otherwise choose x in M e_i
outside N e_i. Then N<=xA, while (xA)e_i=kx since e_iAe_i=k, contradicting
0<N e_i<M e_i. Put U=supp(M/N), W=supp(N), disjoint and nonempty.
For u in U and w in W, every nonzero x in M e_u satisfies

    x(e_u A e_w)=M e_w.

The at-most-one-dimensional action space forces dim M e_w=1 and makes
the corresponding linear functional on M e_u injective. Hence
dim M e_u=1. Thus M is thin. No acyclicity was used.

Second, A has finitely many two-sided ideals: each I is the direct sum
of the subspaces e_i I e_j, each either zero or the whole e_i A e_j.
For a fixed annihilator I, the cited thin-module theorem identifies
B=A/I with an incidence algebra of a finite poset P. Fix that algebra
identification once; do not vary it separately for different modules.
Any faithful thin B-module has nonzero scalar maps for all comparable
vertices. A submodule is an upper set. Its waist condition says exactly

    every vertex of U=P minus W is below every vertex of W.

So P is the ordinal sum of U and W.

If both U and W have at least two undirected comparability components,
choose maxima u_1,u_2 in two U components and minima w_1,w_2 in two
W components. All four u_i<w_j are covers. Thus B's Hasse quiver has a
rectangle. This lifts to A's ordinary quiver: explicitly

    rad B/rad^2 B = J/(J^2 + I intersection J),

on the surviving primitive vertices, and its arrow spaces are quotient
spaces of those of A. Deleting vertices does NOT replace a length-two
path by a new arrow. Therefore, if A's quiver has no rectangle, at least
one side of every waist cut is connected.

Finally, at this fixed I all faithful thin modules are isomorphic.
For connected U, normalize all maps u->w_0 to 1 for a fixed w_0 in W.
Multiplicativity makes every map within U equal to 1. Normalize
u_0->w to 1 for a fixed u_0 in U; this preserves the earlier choices.
Connectivity of U and multiplicativity make all cross maps 1, and
then all maps within W are 1. The connected-W case is dual.
Thus there is at most one waist-module class per annihilator, and
finitely many annihilators. This is also the known H^1 classification
specialized to a waist cut; it is not a new invariant.

For necessity, retain the four arrows of a rectangle in A/J^2, and put
one-dimensional spaces at its four vertices, zero elsewhere. Give the
arrows the scalars (1,1,1,lambda), lambda in k*, with all extra arrows
acting as zero. This defines a module over A/J^2 and hence over A,
regardless of higher relations or extra arrows. The two target spaces
form a waist: a vector outside them has a nonzero source component, and
that component generates both targets. The four-scalar cross-ratio is
lambda and is unchanged by changes of vertex bases. Infinite k gives
infinitely many pairwise nonisomorphic modules.

No remaining logical gap was identified in this author check. The exact
corollary receives proved/agent, not proved/literature: its ingredients
are sourced, but its exact statement was not found printed in a source.
No independent audit or owner verification is claimed.

## Hypothesis check

- Triangularity is REDUNDANT. Only e_iAe_i=k and the thin-module
  alternative of t.inc are used. A directed three-cycle with J^2=0
  is split basic Schurian but not triangular, and causes no exception.
- Schurianity is essential to this uniform sufficient condition:
  the unrestricted diamond has no forbidden rectangle but its two
  independent paths give infinitely many waist modules. It fails
  dim e_1 A e_4<=1. Schurianity is not necessary for an individual
  algebra to have finite waist type (for example k[x]/(x^3) is
  representation-finite).
- Basic is a Morita normalization, not an intrinsic restriction:
  equivalences preserve submodule lattices and module isomorphism
  classes. For a nonbasic split algebra, formulate the condition on
  its basic representative.
- Split is the setting for scalar thin representations and the ordinary
  unvalued quiver. With the stated k-dimensional Schurian condition,
  the diagonal corners are already k, so splitting is effectively built
  in. No division-ring-valued analogue is asserted; replacing scalar
  dimensions by an unspecified "Schurian species" would be a different
  statement.
- Infinite field is essential to the iff as stated. Over finite fields,
  the known uniform length bound makes finite waist type automatic for
  every finite-dimensional algebra, even a rectangle algebra.
- Algebraic closure and characteristic restrictions are unnecessary.
  No extension from the GF(3) computation is used.

## Long cycles and relation-dependent tests -- symbolic, no new enumeration

Alternating six-cycle:
    1->2<-3->4<-5->6<-1.
Its path algebra is Schurian and radical-square-zero, without a rectangle.
There is a scalar-cycle family of faithful thin modules with all arrows
nonzero. Nevertheless none of the full-support modules has a waist:
the only possible waist in radical square zero is the full radical,
at the three sinks, whereas any one source generates only two sinks.
Thus H^1 parameters in a longer cycle do not contradict finite waist
type. An arbitrary graph-cycle criterion would have been false.

Directed cycles: the oriented three-cycle with J^2=0 satisfies the
corrected hypotheses. A faithful thin quotient cannot retain the whole
directed cycle with all arrows nonzero: the zero length-two relations
forbid it. The quotient poset step, not an acyclicity assumption on A,
removes the cycle.

Relations on the diamond: ac=bd fixes the all-nonzero path ratio;
ac=0, with bd surviving, instead forbids that full nonzero pattern.
Both algebras are Schurian and rectangle-free. Their allowable supports
can differ without introducing infinite waist families. For ac=bd=0
the same is true. With no relation, the independent path ratio returns
and Schurianity fails. Twisted scalar identifications behave similarly:
a faithful thin quotient, when it exists, trivializes the multiplication
twist; the whole algebra is not presumed to be an incidence algebra.

Non-induced rectangle: start with its four arrows and add s_1->s_2,
then kill J^2. The resulting split basic Schurian algebra still has
the rectangle family, with the extra arrow acting as zero. Thus
"induced rectangle" would be the wrong forbidden configuration.

The prior GF(3) result remains exactly 79 valid thin presentations and
seven positive isomorphism classes on the commutative diamond. It is
not evidence for infinite-field finiteness or for the corrected general
scope. No new module calculation or enumeration was run for this check.

## Categorical explanation and next question

The waist condition forces every cyclic submodule crossing the cut to
contain its entire lower part. In the Schurian setting this leaves no
room for higher-dimensional vertex spaces. Relations then identify the
scalar maps along parallel paths. At a fixed faithful quotient, possible
variation is precisely the familiar scalar-gluing cohomology.
A waist makes the quotient poset an ordinal sum; two disconnected sides
create a rectangle, while a connected side removes all gluing parameters.

The criterion's added practical content is that no enumeration of
annihilator ideals, thin-module supports, or cohomology groups is needed
to decide finiteness in this class: inspect the ordinary quiver.
It also separates existence of waist moduli from unrelated long-cycle
moduli and from the overall representation type of the algebra.

The natural question selected in the dossier is therefore answered as
a short corollary of known theory. No genuinely new unresolved question
survived this check within the selected phenomenon. A new direction
would need concrete non-thin waist behavior or varying annihilators;
this report does not manufacture or allocate such a problem.

Canonical action: preserve this as a standard-corollary claim, replace
the candidate status in the ledger, and stop this bounded novelty route.
Keep the general structural problem and the owning program active.

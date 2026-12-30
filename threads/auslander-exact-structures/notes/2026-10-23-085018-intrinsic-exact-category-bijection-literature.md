# The intrinsic Auslander bijection for exact categories

Date: 2026-10-23T08:50:18+09:00
Agent: Codex

Status: proved/literature for the Jiao--Le statements below; the explanation
of the module-category specialization is proved/agent, not independently
audited. The extriangulated paper is a verified bibliographic and
abstract-level pointer, not a new theorem verification.

## Source and hypotheses

Pengjie Jiao and Jue Le, *The Auslander-Reiten duality via morphisms determined
by objects*, Journal of Pure and Applied Algebra 222 (2018), 807--817,
DOI 10.1016/j.jpaa.2017.05.007,
[arXiv:1612.02591v2](https://arxiv.org/abs/1612.02591v2).

The catalog already held v1. The official arXiv page identified v2 as the
latest revision; v2 was fetched using tools/fetch_arxiv.py --source-only.
The source checked is
`references/items/arxiv/1612.02591v2/source/arxiv-source.tex`:

- line 80: k-linear, Hom-finite, Krull--Schmidt, skeletally small, with k a
  commutative artinian ring;
- lines 150--174: projectively trivial maps and stable factorization;
- lines 184--225: C_r, C_l, generalized AR duality and almost split conflations;
- lines 266--268, theorem `thm:exist`: existence with prescribed Hom-image;
- lines 464--466, theorem `thm:det`: intrinsic-kernel characterization;
- lines 565--600, definition `def:det` and theorem `thm:AR`: equivalence with
  AR duality.

## The actual exact-category theorem

Fix an exact category C satisfying these hypotheses. Let P(X,Y) be the
projectively trivial morphisms: p:X->Y with Ext^1(p,Z)=0 for every Z.
Equivalently p lifts along every deflation into Y. Write

    underline Hom(X,Y)=Hom(X,Y)/P(X,Y).

This definition does not assume enough projectives. With enough projectives,
P is exactly the ideal of maps factoring through projective objects.

Let C_r be the additive closure of the projectives and the indecomposable
end terms of almost split conflations. For C in C_r and arbitrary Y,
Jiao--Le's existence theorem and the elementary uniqueness/factorization
argument give a lattice isomorphism

    {right C-determined deflations into Y}/right equivalence
       -> Sub_End(C)^op underline Hom(C,Y),
    [d] |-> Im Hom(C,d)/P(C,Y).

Equivalently its target is [P(C,Y),Hom(C,Y)] in the ordinary Hom-submodule
lattice. A representative realizing any prescribed submodule can be chosen
with kernel in add(tau C). All factorization tests occur inside C; no
embedding in a module category is required.

Let C_l be the additive closure of injectives and the indecomposable start
terms of almost split conflations. Their intrinsic-kernel theorem states:
a deflation d has some right determiner iff its intrinsic kernel belongs
to C_l. The intrinsic kernel is the kernel of a right minimal version of d.
In this case tau^- of that kernel is a right determiner.

In particular, C has AR duality iff both of the following hold:

1. every deflation has a right determiner;
2. for every C,Y, every submodule containing P(C,Y) is realized by a
   right C-determined deflation.

Thus the general existence and coverage assertions need hypotheses.
Their example `ex:det` gives projective covers without any determiner in
finitely presented representations of the one-way infinite quiver.

## Consequence for the initial investigation

The intrinsic exact-category theory is an established starting point, not
a proposed generalization of our module-category interval description.
The original interval proof remains valid, but its literature framing was
incomplete: Jiao--Le is a more direct antecedent than the route through
Schlegel alone.

For completeness, let E be any exact structure on mod A, A finite-dimensional.
Every E-nonprojective indecomposable X has an ordinary AR sequence ending
at X which is an E-conflation. Indeed, a nonsplit E-deflation into X
factors through its ordinary right almost split map a. Since a has a kernel
in mod A, cancellation of deflations in an idempotent-complete exact
category makes a an E-deflation. The dual argument treats E-noninjectives.
Consequently C_r=C=C_l in this case. Jiao--Le therefore applies for every
test module and recovers the original interval theorem intrinsically.
This specialization argument is elementary agent reasoning; it is not
attributed verbatim to their paper.

## Extriangulated continuation

Tiwei Zhao, Lingling Tan, and Zhaoyong Huang, *A bijection triangle in
extriangulated categories*, Journal of Algebra 574 (2021), 117--153,
[DOI 10.1016/j.jalgebra.2020.12.043](https://doi.org/10.1016/j.jalgebra.2020.12.043).
The publisher abstract and introduction state a restricted Auslander
bijection for Hom-finite Krull--Schmidt extriangulated categories with
AR--Serre duality, connecting it to extension submodules and duality.
The detailed theorem has not been checked here. It is a direct follow-up
to read before claiming a new extension to extriangulated categories.

## Canonical implications

Place the intrinsic known theorem first in the thread's present-facing map
and add this source to claim 1's evidence. Retain the existing proofs and
examples without a novelty upgrade. Future applications should start from
Jiao--Le and distinguish deflations from arbitrary morphisms; extending the
basic bijection to exact categories is not an open task.

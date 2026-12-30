# Torsion posets do not detect faithfulness

Date: 2026-09-11T10:56:30.443220+09:00
Agent: /root
Status: proved/agent; authoring-agent audit, not owner-checked

## Question, allocation and scope

Allocation 51 concerns whether the abstract torsion-class poset determines
its faithful elements, or its faithful functorially finite elements.
Faithful means that the common annihilator of all objects is zero.
This is the faithfulness part of Haruhisa Enomoto's public
[Questions, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes),
checked on September 11, 2026. The separate functorial-finiteness-only
question is not being answered or counted here.

Ryoichi Kase poses the corresponding formal Question for support tau-tilting
posets in *Taking tilting modules from the poset of support tilting modules*,
Mathematische Zeitschrift (2015), DOI 10.1007/s00209-015-1454-3,
[arXiv:1406.4416v1](https://arxiv.org/abs/1406.4416v1).
Local source `references/items/arxiv/1406.4416v1/source/kase-4th-1.tex`,
lines 202–219: must the support tau-tilting poset determine the subposet
of classical tilting modules? The positive theorem immediately following
requires **both** algebras to be hereditary. Definitions at 225–274 use
right modules and classical tilting of projective dimension at most one.

The full negative completion criterion is a pair of finite-dimensional
algebras with isomorphic torsion posets but nonmatching faithful loci,
with all torsion classes and annihilators justified. This criterion does
not require classifying all algebras. The related formulations count as
one target and one resolution. They concern general brick/torsion theory,
not any excluded classical campaign, the dedicated four-conjecture brick
campaign, or a preprojective-algebra-specific target.

## Counterexample over every field

Fix any field k and use right modules, with paths multiplied in traversal
order. Let A=k(0 --a--> 1). Let B have the same arrow and a loop x at 1,
with relations x²=ax=0. Bases are respectively (e0,e1,a) and (e0,e1,a,x),
so the dimensions are three and four. Both algebras are basic and connected.
Write S0,S1 for their simples, and P=e0A or e0B as appropriate.
In both cases P has dimension vector (1,1), with a acting as the identity;
x acts as zero in the B case.

A right B-module consists of vector spaces V0,V1, an arrow map f:V0→V1
and an operator X:V1→V1 such that X²=0 and Xf=0.
The A description omits X. Define the following five full subcategories:

| Position | Over A | Over B |
|---|---|---|
| 0 | zero | zero |
| 1 | add S0 | add S0 |
| 2 | add S1 | all modules supported at 1 |
| 3 | add(S0,P) | add(S0,P) |
| 4 | mod A | mod B |

These are exactly the torsion classes. Here is a proof that avoids a
finite-field extrapolation or dependence on a computed module census.

If a torsion class contains both simples, extension closure gives the
whole length category. If it omits S0, every object has V0=0: a nonzero
functional on V0 defines an epimorphism onto S0. A nonzero such torsion
class contains S1, hence every module supported at 1 by extension closure.
If it omits S1, every object's map f must be surjective: otherwise a
functional on V1 vanishing on im f+im X yields a quotient S1. To see that
such a functional exists when f is not surjective, note that Xf=0 and
X²=0; on V1/im f the induced operator is nilpotent, so its cokernel is
nonzero whenever V1/im f is nonzero. Surjectivity of f implies X=0,
and ordinary linear algebra decomposes the object into copies of S0 and P.
If any P occurs, quotient closure gives S0; if none occurs the class is
add S0. This exhausts the possibilities.

Conversely, vertex-support subcategories are torsion classes. The class
add(S0,P) is exactly the modules with surjective arrow map. This property
survives quotients and extensions, by the diagram of vertex spaces and
its exact rows. Thus it is a torsion class as asserted.

In both cases the cover relations, in the table's numbering, are
0<1<3<4 and 0<2<4. Therefore the table gives a poset isomorphism.

The module P over A is faithful: the actions of e0,e1,a are linearly
independent in End_k(P). Over B, the annihilator of P, and of its entire
torsion class add(S0,P), is exactly kx. The two proper nonzero
vertex-support torsion classes are not faithful, while the whole module
category is faithful. Consequently A has exactly two faithful torsion
classes (positions 3 and 4), whereas B has exactly one (position 4).
No poset isomorphism can identify the faithful loci, even as unlabelled
subsets. In particular, naming the two simple atoms cannot repair the
failure: the exhibited isomorphism already matches those atoms.

## Functorial finiteness and the tilting formulation

All five subcategories are functorially finite over either algebra.
For completeness, the indecomposable B-modules are S0,S1,P together
with J=e1B and one module M. They have dimensions (0,2) and (1,2),
respectively, with the same nilpotent Jordan block X; for M the source
maps isomorphically onto im X. To obtain this list, first split ker f
off as copies of S0. For the remaining module, identify V0 with
W=im f⊆ker X. Choose a basis adapted to W and the flag
im X⊆ker X⊆V1, then complete it to Jordan pairs. Each Jordan pair
whose socle lies in W gives M, each remaining pair gives J, each
one-dimensional zero block belonging to W gives P, and each remaining
zero block gives S1. This works over any field. The five displayed
modules are indecomposable: the first three have endomorphism ring k,
and J and M have endomorphism ring k[t]/(t²).
Thus every subcategory in the table is the additive closure of a finite
module list; evaluation on bases of Hom spaces gives both approximations.
Over A the indecomposables are just S0,S1,P.

The classical tilting modules over A are P⊕S1 and P⊕S0. Indeed the only
other pair, S0⊕S1, has a nonzero first extension. Over B the only classical
tilting module is P⊕J=B: the minimal syzygies of S0, S1 and M are all S1,
and ΩS1=S1, so every nonprojective indecomposable has infinite projective
dimension. Therefore the numbers of classical tilting modules are two
and one, respectively.

For the source's algebraically closed scope, Adachi–Iyama–Reiten's
bijection identifies the support tau-tilting poset with functorially
finite torsion classes, and classical tilting with the faithful locus.
Exact checked source: *tau-tilting theory*, arXiv:1210.1036v4,
`source/TAUTILTING5.tex`, 746–783, especially `basic bijection` and
`basic bijection2`; also `sincere`, 643–649. These hypotheses suffice
for Kase's question. No scalar-extension argument is used for the
all-field torsion and classical-tilting calculations above.

There is also a counterexample within one fixed algebra, if the question
is interpreted in terms of automorphisms rather than comparisons of
algebras. Put C=A×B. Its torsion poset is the product of the two pentagons.
Using their displayed isomorphism, interchange the two factors. This
sends the faithful class (position 3, position 4) to the nonfaithful
class (position 4, position 3). Thus faithfulness is not invariant under
poset automorphisms even for a fixed finite-dimensional algebra.

## Audit, computation and provenance

The arrow-surjectivity argument was developed from the public Enomoto
question before reading Kase's papers. The module normal form, finite
annihilator calculations and source matching were then checked by the
same authoring agent. The argument does not depend on the previously
resolved semibrick-pair or Hall-injectivity questions.

The [verification manifest](../../../results/brick-conjectures/torsion-poset-faithfulness.md)
records QPA checks over Q, F2 and F3. In each field, both Hom tables give
exactly the five claimed torsion classes. Their annihilator dimensions
are (3,2,2,0,0) and (4,3,2,1,0). AR knitting exhausts at three and five
indecomposables over F2 and F3. Over Q, the finite calculation uses the
all-field normal form above, because QPA's knitting decomposition needs
a finite coefficient field. The QPA checks support, but do not replace,
the field-independent proof.

Internal searches of the brick, paper-resolution, union and Auslander
records found no prior allocation or resolution of this question.
The public Enomoto page still lists it; its page is not a bibliographic
object with a usable forward-citation identifier. Kase's v1 is the only
arXiv version. The forward-citation helper completed both Semantic
Scholar and OpenAlex: each returned the same one citing work, Kase's
*From support tau-tilting posets to algebras*, arXiv:1709.05049v2.
That follow-up's `kase_7th_arxiv.tex`, 296–324, recovers supports,
tau-tilting modules and tau-rigid pairs; it does not identify the
**classical** tilting locus. Its comparison with central reductions at
330–338 explains why equal support tau-tilting posets can occur for
nonisomorphic algebras, but supplies no matching explicit resolution
of the faithfulness question in the checked passages. Searches for a
faithfulness/tilting-poset counterexample found no matching settlement.
The source and citation audit do not certify publication priority.
This record claims a new campaign proof, not an original discovery in
the mathematical literature.

## Gentle search handoff

Allocation 50 remains open. The owner questioned the time spent on that
classification; the six-vertex exploratory job was stopped, and the free
campaign pivoted. The ignored checkpoint
`.research-scratch/brick-conjectures/gentle-completion/rank-6-check.json`
is marked interrupted, with 303 completed cases out of 359 and no new
failure. The five-vertex scratch check had completed 122 screened cases.
Neither is promoted to a new canonical computation or counted as a
resolution. The durable boundary remains Claim 31 and
`data/brick-conjectures/gentle-rank-four-completion.json`.
No computation remains live. Resuming with successively larger finite
cutoffs would not by itself settle arbitrary-rank sufficiency.

## Canonical implications

Claim 32 resolves the faithfulness/tilting-poset reconstruction question
negatively. Allocation 51 is resolution 36: totals are sixteen positive
and twenty negative answers. This meets the active free-choice goal's
full negative completion criterion. Allocation 50 and every other
unresolved problem retain their mathematical status. All exclusions
persist; no manuscript is changed and no owner checking is asserted.

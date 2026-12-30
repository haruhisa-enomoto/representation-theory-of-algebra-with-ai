# Orthogonal cover labels require mutual Hom

Date: 2026-10-09T22:34:13+09:00
Agent: Codex /root
Status: proved/agent for the categorical statements; the attached census
has only its stated computational scope. Not independently audited or
owner-checked. General uniqueness remains open.
Question: cover-labels

## Choice and exact target

The preceding gentle example has a unique added upper simple X with
Hom(X,C)=0, whereas the local k[x]/(x³) cover has none. The live question
asks whether uniqueness holds whenever such a label exists. A positive
answer would specify a domain for single labels; a negative answer must
give two orthogonal upper simples in the same cover. Here subcategories
are full additive, isomorphism-, summand- and extension-closed.

## A necessary Hom pattern

Let C⋖D be a cover over any Artin algebra. For every indecomposable
X∈D\C and every finite module T with Hom(T,C)=0,

    Hom(T,X)=0  iff  Hom(T,D)=0.                              (1)

Indeed D=e(C∪{X}) by the cover property. The class of modules Y with
Hom(T,Y)=0 is extension- and summand-closed, by left exactness of Hom.
If it contains C and X it therefore contains D. The converse is immediate.
Equivalently, writing left perpendiculars for ordinary Hom vanishing,

    {}⊥₀C ∩ {}⊥₀X = {}⊥₀D.

If T is nonzero and belongs to D∩{}⊥₀C, then Hom(T,X)≠0, since
Hom(T,D) contains the identity of T. In particular, any two added
indecomposables X,Y with Hom(X,C)=Hom(Y,C)=0 satisfy

    Hom(X,Y)≠0 and Hom(Y,X)≠0.                               (2)

This conclusion does not require X,Y to be upper intrinsic simples.
It also shows that all added generators have the same Hom-zero pattern
on the test category {}⊥₀C. That pattern cannot itself distinguish two
potential labels.

## Domains where uniqueness follows

If the possible upper-simple labels have no mutual nonzero Hom between
distinct objects, (2) proves uniqueness. More generally, uniqueness follows
if every nonzero map between possible labels is a monomorphism, or if all
such maps are epimorphisms: maps both ways between finite-length modules
then force equal lengths and an isomorphism.

For a quotient of the linearly oriented A_n path algebra, this gives
unconditional **at most one** added left-orthogonal indecomposable at any
cover, over every field. Write indecomposables as valid intervals [i,j).
The interval Hom formula is

    Hom([i,j),[k,l))≠0 iff k≤i<l≤j.

Nonzero Hom in both directions forces i=k and j=l. The formula with
relations is proved in the
[linear Nakayama note](2026-10-06-233708-intrinsic-cone-recognition-for-linear-nakayama.md#3-the-interval-extension-formula-with-relations).
Existence of a left-orthogonal label is not asserted.

## What stops the general argument

For nonisomorphic candidates, (2) permits all compositions in both
directions to lie in the radicals of their endomorphism rings. Neither
Hom vanishing nor finite length rules this out. A minimal left
C-approximation of either candidate is the zero map, so that approximation
alone supplies no extra comparison. The missing step is to use the cover
condition to force an invertible composition, or construct a cover where
both composite ideals remain radical. This is the revised next action,
not a claim that such a cover exists.

## Finite test with actual extension tables

The preserved complete D₂ tables provide a test where Hom cycles occur.
The [census report](../../../results/extension-closed-subcategories/cover-orthogonality-from-tables.md)
uses both standard and nonstandard forms over F₂ and F₄. In each of the
four cases it finds 146 closed supports and 384 covers. Exactly 27 covers
have one left-orthogonal added upper simple; the other 357 have none.
No cover in these cases has two. These counts are finite evidence only,
and do not establish general uniqueness or an algebraically closed-field
statement.

The census reuses the certified extension tables; it neither computes new
module operations nor independently audits their provenance. Intrinsic
simples are extracted using claim 26's indecomposable-middle criterion.

## Canonical implications

Keep cover-labels live with (2) as the obstruction and radical compositions
as the next step. Add the perpendicular identity and linear Nakayama
uniqueness boundary to claim 22. The four-case census is evidence in its
report, not a new general catalog claim. No owner direction changes.

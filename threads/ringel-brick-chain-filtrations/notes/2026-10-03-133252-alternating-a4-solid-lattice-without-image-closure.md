# Alternating A4: a solid lattice without image-closed add(M)

Date: 2026-10-03T13:32:52+09:00
Agent: Codex
Status: proved/agent over every field; not independently audited or owner-checked.
Computational supplement: exact QPA verification of the one stated module over QQ.
Novelty: unverified. This is not an orientation census or a new paper draft.

Follow-up 2026-10-03T14:00:37+09:00: dot reports a bounded independent no-gap check of this
five-summand example and its separate rank-minimality argument; see
reported review.
The previously unresolved sufficient direction is now refuted by the
[different two-summand orientation](2026-10-03-140037-nested-a4-image-closure-does-not-imply-solid-compatibility.md). The necessary direction
of the weaker candidate has not been investigated further.

## 1. Answer and the structural distinction

The necessity in the reviewed equioriented criterion DOES NOT extend to
arbitrary orientations of type A. For Q: 1->2<-3->4, write I[a,b] for
the thin interval with identity maps inside its support. Put

    L=I[1,2], B=I[2,4], A=I[1,3], R=I[3,4], C=I[2,3],
    M=L direct-sum B direct-sum A direct-sum R direct-sum C.

Over every field, all nested solid U<=V satisfy Hom(U,M/V)=0.
Consequently Sol(M) is a finite lattice. But add(M) is NOT image-closed.

Every nonzero map BETWEEN INDECOMPOSABLE SUMMANDS of M has image in
add(M). The missing image occurs only for a map between direct sums.
Thus orientation separates two closure conditions that coincide for
equioriented intervals. The example refutes necessity of full image
closure, not sufficiency. Sufficiency for arbitrary orientations remains
unresolved here; the non-type-A framed brick is not used to answer it.

A4 is the smallest type-A rank in which this failure of necessity can
occur. No minimal composition-length assertion is made.

## 2. Literature screen and existing records

The following were checked before promoting this example.

- Enomoto, Rigid modules and ICE-closed subcategories in quiver
  representations, arXiv:2005.05536v3, source/arxiv-source.tex 469--496:
  hereditary rigidity implies Fac(P) intersect Sub(P)=add(P).
  Our M is NONRIGID, so this does not decide the present direction.
  https://arxiv.org/abs/2005.05536v3
- Enomoto--Sakai, Image-extension-closed subcategories of module
  categories of hereditary algebras, arXiv:2208.13937v1,
  source/arxiv-source.tex 414--462: definition of image closure and
  Proposition labelled prop:IE-intersection characterize IE-closed
  subcategories as intersections of torsion and torsion-free classes.
  This includes EXTENSION closure and concerns subcategories, not the
  actual solid parts of one M. We do not identify our question with it.
  https://arxiv.org/abs/2208.13937v1
- Krause--Stoye, Multisets of finite intervals and a universal category
  of poset representations, arXiv:2601.22649v2,
  source/intervals.tex 419--471: the subcategory-lattice discussion is
  about specified quotient/subobject/kernel/cokernel/extension closure.
  It is not an assertion about Sol(M).
  https://arxiv.org/abs/2601.22649v2
- Butler--Ringel, Auslander--Reiten sequences with few middle terms and
  applications to string algebras, Comm. Algebra 15 (1987), 145--179:
  the existing field-scope derivative was screened at its printed
  p.157 definition of string algebras. No formula in that OCR derivative
  is used as proof evidence here; all needed maps are written explicitly.
- The repository already has the arbitrary-orientation boundary Hom
  rule and source/sink-cover description of image closure:
  [image-closed oriented-cover note](../../image-closed/notes/2026-07-20-181325-oriented-type-a-cover-model.md),
  Claim 49 of that thread, proved/agent. This existing mechanism is
  used as context, not rediscovered as the deliverable.
- The [reviewed equioriented result](2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md)
  and its source scope are unchanged.

The source screen does not certify novelty or exclude an exact precedent
elsewhere. The mathematical deliverable is the explicit failure of a
particular extension of the repository's verified criterion.

## 3. Explicit missing matrix image

There are natural maps

    u:L -> A,    v:B -> A,    w:B -> R,

where u is inclusion, v has image C, and w is the quotient onto R.
Consider f:L direct-sum B -> A direct-sum R with block components
(u,0) on L and (v,w) on B.

For row-vector right modules, ordered by vertices 1,2,3,4, its matrices are

    f1=[1], f2=[[1],[1]], f3=[1,1], f4=[1].

The domain arrow matrices for a:1->2, b:3->2, c:3->4 are

    a=[1,0], b=[0,1], c=[1],

and the target matrices are a=[1], b=[[1],[0]], c=[[0],[1]].
These commute with f over EVERY field. Its image has one-dimensional
space at each vertex and all three maps nonzero, so

    im(f) = I[1,4] =: H.

H is indecomposable and is not a summand of M. Krull--Schmidt therefore
gives H notin add(M), proving failure of image closure.

For contrast, the complete nonidentity nonzero Hom spaces BETWEEN the
five summand types are one-dimensional and occur precisely for

    L->A, B->A, B->R, B->C, C->A.

Their images are respectively L,C,R,C,C, all present. Matrix closure,
not a forgotten single indecomposable map, is the extra requirement
which fails.

## 4. Symbolic proof of nested compatibility

A solid U<=M is invariant under every endomorphism of M: compose U->M
with an endomorphism and then M->M/U. In particular summand projections
split U as the direct sum of its restrictions U_T<=T for the five
displayed thin summands. Likewise V splits. Each restriction is an
ordinary successor-closed subset of that interval.

For two chosen summands, the corresponding restrictions of U and V
are solid in their direct sum, because every relevant Hom component
already vanishes in M. We may therefore work pair by pair.

The interval scalar-commutativity rule and hereditary Euler form give

    Ext^1(A,B)=k, Ext^1(R,L)=k,

and every other Ext^1 between the five types, including self-Ext, is zero.
For example, in the order L,B,A,R,C the Hom dimension matrix is

    [1,0,1,0,0]
    [0,1,1,1,1]
    [0,0,1,0,0]
    [0,0,0,1,0]
    [0,0,1,0,1].

Subtract the Euler form
sum_i x_i y_i - x1 y2 - x3 y2 - x3 y4 to obtain the two stated Ext
entries. Thus every two-summand direct sum other than A+B and R+L is
rigid and has compatible nested solid cuts by the existing hereditary
rigidity argument. L and R have disjoint vertex supports, so their
cross Hom components vanish for all submodules and quotients.
Only A,B need an additional argument.

The possible submodule supports are

    A: 0, {2}, {1,2}, {2,3}, {1,2,3};
    B: 0, {2}, {4}, {2,4}, {2,3,4};
    C: 0, {2}, {2,3}.

For rows indexed by these A submodules and columns indexed by these
B submodules W, the dimensions Hom(A_row,B/W) are

    [0,0,0,0,0]
    [1,0,1,0,0]
    [0,0,0,0,0]
    [0,0,1,1,0]
    [0,0,0,1,0].

This small symbolic table follows directly from the three arrow
commutativity equations, with no field restriction. Suppose
Hom(U_A,B/V_B) is nonzero, while U and V themselves are solid.
The {2} row cannot work: solidity of U already forces removal of
vertex 2 in U_B, hence also in V_B. The full-A row cannot work:
V_A=A and the same entry would violate solidity of V.
The only remaining row is U_A=C. If V_A=C, solidity of V again
excludes it. Therefore the ONLY possible offending configuration is

    U_A=C, U_B=0, V_A=A, V_B=S4.                    (*)

Indeed V_B={2,4} would violate solidity of V, and U_B<=S4 together
with solidity of U forces U_B=0.

But the C summand eliminates (*). Solidity of U gives
Hom(C,C/U_C)=0. Every proper submodule of C is either 0 or S2,
and both corresponding quotients receive a nonzero map from C.
Thus U_C=C, so V_C=C. Then

    Hom(V_C,B/V_B)=Hom(C,C)=k,

contradicting solidity of V. Hence Hom(U_A,B/V_B)=0.

For the reverse component Hom(U_B,A/V_A), any proper U_B is a sum
of the sink simples S2,S4. S4 is absent from A, and a surviving S2
in A/V_A was already present in A/U_A, contradicting solidity of U.
If U_B=B, solidity of U forces U_A to contain C (check the quotient
list for A). Then V_A contains C too, leaving only 0 or S1 as
A/V_A, and Hom(B,A/V_A)=0. This proves the reverse vanishing.

All matrix components vanish, so Hom(U,M/V)=0 for every nested solid
pair. The [existing torsion-radical join and meet argument, Section 3.3](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md)
uses only this compatibility, once established, and gives a lattice.
For example the join of solid U,V is t_{T(U direct-sum V)}(M).
No general lattice=>compatibility converse or shadow identification is used.

## 5. Why rank four is minimal for this failure

Ranks one and two and the equioriented orientations of A3 are covered by
the reviewed equioriented necessity theorem (up to relabelling/opposition).
In either fork orientation of A3, EVERY indecomposable is projective or
injective: for the outward fork the three projectives and three injectives
are precisely its six interval types, and the inward case is dual.

For any M over such a fork, if an indecomposable X belongs to
Fac(M) intersect Sub(M), then it belongs to add(M): a projective X
splits off a surjection from a power of M, and an injective X splits
off an embedding into a power of M. Hence

    Fac(M) intersect Sub(M)=add(M)

for every M in these rank-three cases. In particular image closure
cannot fail there, whatever the solid poset is. Our A4 example is
therefore rank-minimal for failure of NECESSITY. This says nothing
about the least composition length of a counterexample on A4.

## 6. Exact diagnostic and failed alternatives

Before choosing the matrix-image witness, two crossing intervals A,B
were tested. Sol(A+B) has 15 elements and fails to have a join;
adding H=I[1,4] leaves a 17-element nonlattice. Adding C instead gives
a 16-element lattice. These disposable QQ diagnostics did not provide
a new mechanism; no general persistence claim follows from them.

The final M contains C to remove the sole local compatibility defect,
and L,R to create the separate matrix-image obstruction. Its exact
QPA certificate over QQ verifies 675 coordinate-cut candidates,
28 solid cuts, 181 ordered nested compatible pairs, all joins and meets,
and the explicit image H with End(H)=QQ.

Projection invariance makes the coordinate candidates exhaustive even
over the infinite field QQ. The all-field theorem comes from Section 4,
not from transferring a rational-field computation.

Verifier:
    uv run python experiments/ringel-brick-chain-filtrations/verify_alternating_a4_image_closure_boundary.py --write
    uv run python experiments/ringel-brick-chain-filtrations/verify_alternating_a4_image_closure_boundary.py

Local ignored output:
    data/ringel-brick-chain-filtrations/alternating_a4_image_closure_boundary.json

[Tracked computation manifest](../../../results/ringel-brick-chain-filtrations/alternating_a4_image_closure_boundary.md)
records backend and encoding. No orientation/support census was run.

## 7. Consequence and next question

Full image closure is too strong as a NECESSARY condition for arbitrary
type-A orientations. The example distinguishes it from closure under
images between indecomposable summands, which here eliminates the
compatibility defect without demanding H.

A sharper next question is whether that weaker, orientation-sensitive
condition controls solid-lattice existence in arbitrary type A.
It is motivated by the explicit separation, not claimed as a theorem
or novel conjecture. Sufficiency of full image closure also remains
unresolved here. Any next step should be a local interval argument
or a structural obstruction, not an orientation census.

## Canonical implications

Add Claim 40 for the rank-minimal failure of necessity. Preserve Claims
37--39 and all their review scopes. Add this boundary to the solid-lattice
ledger. The completed HN illustration and the stopped general converse
route remain stopped.

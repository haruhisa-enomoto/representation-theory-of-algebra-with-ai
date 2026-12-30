# The residual two-object case has stable dual numbers

Date: 2026-09-16T00:19:33+09:00
Agent: Codex

## Outcome

Let C be a connected, Hom-finite, idempotent-complete k-linear
Frobenius extriangulated category with two indecomposables X,Q,
projective-injectives add Q, and End_C(X)/rad End_C(X)=k.
Write R=End_C(X), I=[Q](X,X), and A=R/I. Then

    A≅k  or  A≅k[ε]/(ε²).                                      (1)

The first case is realized by the universal-cover theorem. In the
second case, every conflation is a direct sum, up to endpoint and
middle isomorphisms, of split conflations and copies of two types:

    X → Q^m → X       realizing δ,
    X → X⊕Q^r → X    realizing η=ε_*δ,                          (2)

where δ is a generator of E(X,X) as a left A-module, η is its
nonzero socle class, m≥2, and r≥1. In particular the remaining
extension matrices have a dual-number normal form, not arbitrary
local-ring extension data. This is a reduction, not a realization
of every category in the second case.

We also construct an algebraic example of that residual case with

    End(X)=k[z]/(z⁴), End(Q)=k,
    dim C(Q,X)=dim C(X,Q)=2,
    dim End(X⊕Q)=9,             m=2, r=1.                       (3)

For this existence assertion k is algebraically closed, of arbitrary
characteristic. The total dimension in (3) is the smallest permitted
by the established two-object bounds. The example is nonexact and
not triangulated but is fully realizable in an algebraic triangulated
category with its specified relative structure.

All new deductions below have status `proved/agent`; the cited
ingredients retain their literature provenance. No claim of novelty,
computational census, or general campaign resolution is made.

## 1. A one-indecomposable triangulated category has a tiny corner

Let T be a Hom-finite, idempotent-complete k-linear triangulated
category with exactly one nonzero indecomposable X, and assume
End_T(X)/rad End_T(X)=k. Put d=dim_k End_T(X).

There is an almost-split triangle

    X --f--> X^b --g--> X --h--> ΣX.                            (4)

Indeed finite type supplies sink and source morphisms and hence
almost-split triangles. Their indecomposable endpoints, and ΣX,
are isomorphic to X. These are the same finite-type almost-split
inputs checked in Section 1 of
[the two-object note](2026-09-15-211858-two-indecomposable-realizations.md#1-inputs-and-elementary-tools).
No assumption that the suspension is the identity on morphisms is
being made.

Right almost-splitness gives

    im T(X,g)=rad End_T(X),       rank T(X,g)=d−1.

Hom exactness then gives rank T(X,h)=1. The same rank is obtained
for T(X,Σ⁻¹h): applying Σ identifies that map with T(ΣX,h),
and ΣX≅X. Thus rank T(X,f)=d−1 as well. Exactness at T(X,X^b)
now yields

    bd=2(d−1),       b=2−2/d.                                   (5)

The integer b is nonnegative and strictly less than two. Hence
either d=1,b=0 or d=2,b=1. In the latter case the radical is
one-dimensional and nilpotent, so it has square zero. Scalar
identities split the residue map as k-algebras, giving precisely
End_T(X)≅k[ε]/(ε²).

For completeness, idempotent completeness of the stable category
in the application below also follows directly: I⊆rad R is
nilpotent, idempotents in finite matrix rings lift through it, and
the original category is idempotent-complete. The nonprojective
indecomposable remains nonzero and indecomposable in the quotient.

Applying (5) to T=C/[Q] proves (1). This argument does not require
an identity suspension and therefore imposes no characteristic-two
restriction. The discovered paper by B. Dimitrova, *Triangulated
Structures for projective Modules*, arXiv:0912.4708, explicitly
assumes identity translation; its abstract was inspected, but that
classification is not a load-bearing input here.

## 2. Exactly two nonsplit elementary extension types

Assume A=k[ε]/(ε²). The minimal projective conflation from
[the multiplicity note, Sections 1–2](2026-09-15-213606-frobenius-brick-and-multiplicity.md#1-a-minimal-projective-conflation)
has the form X→Q^m→X and identifies E(X,X) with A as a left
module via a_*δ. Its right action is allowed to be twisted by
the syzygy automorphism of A. That automorphism preserves the
radical and is invertible, so it does not change the matrix
classification below.

All other indecomposable extension blocks vanish. Matrices of
extensions between sums of X therefore have entries in A. Gaussian
elimination first removes any unit entries. The remaining matrix
has all entries in kε and reduces by invertible scalar matrices
to copies of ε and zero. Thus every such matrix is equivalent
to a diagonal matrix with entries 1, ε, and 0.

These operations are actual endpoint automorphisms in C: invertible
matrices over A lift to invertible matrices over R because I is
nilpotent. The twist in the right action is an automorphism, so
all required right operations are still available. Additivity of
the realization gives exactly the decomposition asserted in (2).

The class η=ε_*δ is almost split. Every radical endomorphism of
X kills it on either side, and maps from or to Q kill E by
projective-injectivity. For a nonretraction from an arbitrary sum
to X every X-component is radical; the dual assertion holds for
nonsections. Thus η has the defining two annihilation properties
of an almost-split extension. Its realization has middle
X^b⊕Q^r, and passing to the stable triangle and (5) gives b=1.

The multiplicity-one theorem already proved in the cited note
forces A to be a division ring when m=1. Hence here m≥2.
Also r cannot be zero: the almost-split deflation would then be
a radical endomorphism h:X→X. Projectivity of Q would make
C(Q,h) surjective on U=C(Q,X). Since h is nilpotent, this forces
U=0, contrary to connectedness and the nonzero minimal projective
approximation. Therefore r≥1.

The same earlier bounds give dim R≥4. Minimality of the two
projective-injective approximations gives dim C(Q,X)≥m and
dim C(X,Q)≥m, while dim End(Q)≥1. Thus any residual split
two-object category has

    dim End(X⊕Q)≥4+2+2+1=9.                                    (6)

This is only a lower bound; attaining it does not imply a
nonembedding obstruction or a uniqueness classification.

### The projective brick subcase

There is a stronger constraint when End(Q)=k. In this case

    m=2r,       dim R=4r²,       dim End(X⊕Q)=(2r+1)².           (7)

To prove it, write U=C(Q,X), V=C(X,Q). Every composite VU is
a nonunit endomorphism of Q, hence is zero. It follows that
IU=VI=I²=0, so U and V are respectively left and right
A-modules. Minimality of the projective and injective
approximations in (2), now over End(Q)=k, gives
dim U=dim V=m.

Write the almost-split deflation as [q_1,…,q_r,h], where h is
a lift of a nonzero multiple of ε. Its evaluation at Q is
onto U. Minimality says exactly that the q_j form a basis of
U/hU: a linear dependence modulo hU would make a Q summand
redundant in this deflation. Thus

    r=m−rank(ε:U→U).

On the other hand, evaluate its conflation at Q. The first map
U→k^r⊕U has zero k^r component because VU=0. Its U-component
is the action of the loop in the almost-split inflation, which
also lifts a nonzero multiple of ε. Since the last map is
surjective, exactness makes the rank of that first map r. Hence
rank ε on U equals r, giving m=2r. The dual argument gives
rank ε on V equal to r. Therefore U and V are free of rank r
over the dual numbers on their respective sides.

Finally apply C(X,-) to the projective conflation X→Q^m→X.
The first map R→V^m factors through A and has rank two: its
components form a k-basis of V, whose A-action is faithful.
The second map has image I, of dimension dim R−2. Exactness
at V^m gives m²=2+(dim R−2)=dim R. This proves (7).
It is a dimension constraint for the whole End(Q)=k residual
subcase, not an existence theorem for every r.

## 3. A realized nonsemisimple stable example

Work over an algebraically closed field k. Take the algebraic
triangulation T on proj P(L₂), with loop object now labelled X
and the other object Q. Write its full Hom spaces as

    R=End_T(X)=k[z]/(z⁴),
    S=End_T(Q)=k[t]/(t²),
    C(Q,X)=ka⊕k(za),        C(X,Q)=kb⊕k(bz),
    ab=z²,                 ba=0,              bza=t.           (8)

These relations imply z²a=bz²=0, at=tb=0, and all other
products by composition. The ten basis elements in (8) are the
standard L₂ basis, with a permissible sign change of an arrow.

Existence of this algebraic triangulation and its inverse shift Ω
was checked against the primary source Díaz Cabrera–Muro,
arXiv:2608.15203v3, local
`references/items/arxiv/2608.15203v3/source/main.tex`, lines
282–287 and 365–390. The inverse shift fixes both object classes
and negates the three arrows in the source's coordinates. This
is the algebraic triangulation, not the exotic pretriangulation
whose octahedral axiom is unresolved. The independent Amiot–Muro
ingredient check is also recorded in Section 7.1 of
[the earlier dual-number realization](2026-09-15-233220-dual-number-realization.md#71-checked-literature-input).

Define a relative subbifunctor F of E_T(C,A)=T(ΩC,A) by
requiring that its contravariant defect vanish at Q. Equivalently,

    f∈F(C,A) iff f kills every map ΩQ→ΩC.                       (9)

This is a closed subbifunctor by Enomoto's Serre-subcategory
classification: evaluation at Q is exact, so the defects vanishing
there form a Serre subcategory. The checked source is
arXiv:2005.13381v1, local `source/arxiv-source.tex`, lines
550–560 and 624 onward, as used in Section 5 of
[the small-corner note](2026-09-15-232419-dual-number-small-injective-corner.md#5-realizing-the-truncated-polynomial-three-dimensional-corner).

Formula (8) calculates (9) completely:

    F(X,X)=kz²⊕kz³,
    F(Q,-)=F(-,Q)=0.                                           (10)

For F(X,X), exactly the multiples of z² kill both a and za.
For F(X,Q), a vector αb+βbz composed with a gives βt and
composed with za gives αt, so it must be zero. The blocks with
first argument Q vanish by applying the condition to its identity.
The inverse-shift twist preserves all these subspaces.

Complete z²:ΩX→X to a triangle ΩX→X→B→X. For any W,
the Hom sequence gives

    dim T(W,B)=2 dim T(W,X)−2 rank T(W,z²),                     (11)

since Ω fixes the isomorphism classes and the shifted map has
the same rank. Multiplication by z² on R has rank two, while
z² annihilates T(Q,X). Consequently

    dim T(X,B)=4,           dim T(Q,B)=4.

If B=X^u⊕Q^v, these dimensions are 4u+2v and 2u+2v;
hence u=0,v=2. Thus z² realizes a conflation X→Q²→X.
Together with (10), this makes (T,F) Frobenius with
projective-injectives add Q. Its stable corner is
R/[Q](X,X)=R/(z²)=k[z]/(z²).

Likewise z³ has rank one on R and rank zero on T(Q,X).
The same rank formula now gives dimensions 6 and 4, so its middle term
is X⊕Q. This is the second elementary conflation of (2).

By the closure theorem for algebraic relative substructures,
(T,F) is algebraic. Its identity functor into the original T is
not the requested realization: F(X,X) has dimension two while
E_T(X,X) has dimension four. The closure theorem supplies an
algebraic target with the correct induced extensions.

Finally quotient (T,F) by the ideal generated by t:Q→Q.
This ideal has only the Q,Q component kt: it is annihilated
by all cross maps in (8), and t²=0. Chen's injective-to-projective
morphism-ideal theorem applies. The quotient D is algebraic,
has precisely the Hom spaces (3), and inherits unchanged E
and the two elementary conflations. Idempotent completeness is
clear from its finite-dimensional two-vertex endomorphism algebra
with local diagonal corners: its finite additive closure already
contains every indecomposable projective summand.

The generator inflation X→Q² is not monic: every map X→Q
annihilates z²≠0. D is not triangulated because Q is nonzero
projective-injective. This proves the claimed realized example,
including attainment of (6). No machine computation is used.

## 4. Why adding projective variables cannot repair the scalar cover

Let B be any Frobenius extriangulated category and let a be an
ideal generated by maps between its projective-injectives P.
The quotient B/a has the same extension groups, so an object
is projective or injective there exactly when its preimage is.
The images of projective and injective conflations give enough
of both. Since a⊆[P], the stable quotients identify as

    (B/a)/[P] ≅ B/[P].                                         (12)

Their stable triangles agree: in both cases they are the images
of the same conflations and projective-injective approximations.
Thus (12) is a triangle equivalence, not just an additive one.

In particular the exact covers from the scalar and permutation
theorems have split semisimple stable category, and no quotient
by such an ideal can give D or any residual category in Section 2.
Adding further free variables only on projective-injective vertices
in those constructions leaves their stable Hom calculation
unchanged, so it cannot solve this problem.

At the level of the one-object formula, the missing map is visible:
the functor with endomorphisms λ1+p h i only sees
k·1+[P](X,X). When A has dimension two, it misses a lift of
ε outside [P](X,X), and its one-dimensional extension group also
cannot map isomorphically to E(X,X). The failure is not fixed by
any enlargement of End(P) within that same normal form.

A new cover must already contain the stable radical generator
and both nonsplit conflation types in (2), with their interaction.
The realized example shows that these requirements are consistent.
We have not proved that such a cover exists for every residual
two-object structure or for arbitrary Frobenius input with an
algebraic stable category.

## Canonical implications

Record the two-object stable-ring and elementary-conflation reduction
as the current structural frontier. Replace the vague possibility
of arbitrary nondivision stable corners in the split two-object
case by the precise dual-number alternative. Retain the independent
larger-object and non-Frobenius routes.

Record the nine-dimensional realized example and the preservation
of stable categories by projective-injective morphism quotients as
evidence for the next cover design, not as a new universal embedding
claim. No data files were produced; the general question remains open.

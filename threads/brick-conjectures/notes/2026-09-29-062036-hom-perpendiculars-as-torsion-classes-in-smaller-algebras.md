# Hom-perpendiculars as torsion classes in smaller algebras

Date: 2026-09-29T06:20:36+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let A be a nonzero finite-dimensional algebra over an algebraically
closed field of arbitrary characteristic. Use finite left modules.
Let S be a left finite semibrick with r members, so that
T=Filt Fac S is functorially finite. Write n for the number of
ordinary simple A-modules and put

    R(S)={M : Hom_A(S,M)=0=Hom_A(M,S)}.

This is the common Hom-perpendicular, without any Ext condition.
It need not be wide. The result below gives a smaller finite
algebra model for its objects and morphisms, while keeping the
restriction on the image explicit.

## The reduction

There are a finite-dimensional algebra B with n-r simple classes
and a finite right B-module N such that

    R(S) is k-linearly equivalent to K=^perp(DN) in mod B, (1)

where D=Hom_k(-,k), and the perpendicular on the right means
Hom_B(X,DN)=0. The algebra B is allowed to be zero if r=n.
The class K is a torsion class. Equivalently,

    K={X : N tensor_B X=0}.                              (2)

The construction preserves all Hom spaces and therefore bricks,
semibricks and their cardinalities. Dimensions in the two module
categories bound one another by fixed positive linear constants.
Consequently brick finiteness, existence of an infinite semibrick,
and existence of infinitely many bricks of one bounded dimension
transfer between R(S) and K, with the latter viewed as a class of
B-modules. This does not assert that the equivalence preserves
their ambient exact sequences.

There is also a finite maximality test:

    S is maximal among A-semibricks
    iff K=0
    iff soc_B(DN) contains every simple B-module
    iff top(N_B) contains every simple right B-module.  (3)

The simple B-modules absent from soc(DN) lie in K. Their images
under the inverse of (1), adjoined to S, form a finite maximal
A-semibrick. This statement only concerns that semibrick's
maximality; the reduction does not assume that arbitrary
semibricks in K are left or right finite.

## An elementary corner lemma

Let Gamma be a basic finite-dimensional algebra, let e be a sum
of primitive idempotents, and let E be the ordinary simples at
the omitted vertices. Set B=e Gamma e and

    L(X)=Gamma e tensor_B X.

Restriction e(-) is exact and eL is the identity. Tensor induction
L is left adjoint to restriction and is fully faithful. Its
essential image is precisely

    C={M : Hom_Gamma(M,E)=0=Ext^1_Gamma(M,E)}.            (4)

Here is a direct proof of the image statement. A projective
presentation of X over B induces a right exact presentation of
L(X) by modules in add(Gamma e). Its first syzygy is generated
by Gamma e, and therefore has no maps to E. Applying Hom(-,E)
proves both vanishings in (4).

Conversely, take the projective cover P_0 of M in C. The Hom
vanishing says that P_0 belongs to add(Gamma e). Its kernel
Omega M satisfies Hom_Gamma(Omega M,E)=0 by the Ext vanishing,
so its projective cover P_1 also belongs to add(Gamma e).
The resulting presentation P_1 -> P_0 -> M -> 0 is obtained
by inducing its e-restriction. Thus L(eM)=M. All identifications
are the adjunction unit and counit, so they are natural.

## Constructing the heart and the finite module

The two-term silting and simple-minded correspondences give a
bounded heart H in D^b(mod A) with the following properties:

- H consists of the complexes Z with standard cohomology only
  in degrees -1 and 0, with H^(-1)(Z) in F=T^perp and
  H^0(Z) in T;
- its unshifted simple objects are exactly S;
- H is equivalent to mod Gamma for a basic finite-dimensional
  algebra Gamma with n ordinary simple classes.

Fix such an exact equivalence Phi:H -> mod Gamma. Let E be
the simple Gamma-modules corresponding to S, let e retain all
the other primitive idempotents, and put B=e Gamma e. Thus B
has n-r simple classes. No assertion that D^b(H) is equivalent
to D^b(mod A) is needed.

Every object of H has standard cohomology in degrees -1 and 0.
Its short exact sequences yield derived triangles, so the
restriction H^0:H -> mod A is right exact. Hence

    G=H^0 Phi^(-1) L : mod B -> mod A

is a finite k-linear right exact functor. Set N=G(B). The right
endomorphisms of the left regular B-module give N its right
B-action, commuting with A. The usual presentation argument
gives a natural isomorphism

    G(X)=N tensor_B X.                                  (5)

For completeness, choose a finite free presentation of X.
Both sides of (5) are right exact and agree, including their
maps, on finite free B-modules. Taking cokernels gives (5)
and its naturality. This only uses finite modules.

## Identifying the essential image

For M in R(S), the first orthogonality gives M in F, since
F=T_A(S)^perp=S^perp. Thus M[1] belongs to H. For S_i in S,

    Hom_H(M[1],S_i)=0,
    Ext^1_H(M[1],S_i)=Hom_A(M,S_i)=0.                   (6)

The first equality is negative-Ext vanishing in D^b(mod A).
The second uses the canonical identification of Ext^1 in a
heart with degree-one derived Hom. Under Phi, (6) is exactly
condition (4). Therefore Phi(M[1])=L(X), where

    X=e Phi(M[1]).                                      (7)

Since H^0(M[1])=0, (5) shows X in K.

Conversely, let X belong to K and put Z=Phi^(-1)L(X).
Equation (5) gives H^0(Z)=0. Thus Z=M[1] with M=H^(-1)(Z)
in F. In particular Hom_A(S,M)=0. The corner lemma gives
Ext^1_H(Z,S_i)=0 for every S_i, and (6) then gives
Hom_A(M,S)=0. Hence M belongs to R(S).

Full faithfulness of L and Phi, together with the shift
equivalence on F, proves (1). The two quasi-inverse functors
are (7) and

    X |-> H^(-1)(Phi^(-1)L(X)).                         (8)

Finally, dualizing the finite tensor product yields

    D(N tensor_B X)=Hom_B(X,DN).

This identifies (2) with the stated Hom-perpendicular torsion
class. In particular K is closed under quotients and extensions;
it is not being asserted to be closed under submodules.

The right finite version follows by applying the construction to
D S over A^op and then dualizing the smaller module category.
The two contravariant dualities cancel, giving a covariant
equivalence from R(S) to a torsionfree class of the form
N^perp over a finite algebra with n-r simple classes. All Hom
and dimension statements transfer through these dualities.

## Size bounds and maximal completion

Here are explicit choices of linear bounds after passing to
basic algebras. Choose a basic two-term silting complex P
realizing H and take Phi to be its derived Hom equivalence,
with the opposite endomorphism algebra when necessary for
the left-module convention. Then (7) gives

    dim X <= dim Hom_D(P,M[1])
          <= (dim P^(-1)) dim M.                        (9)

Indeed the derived Hom is computed by the two-term projective
complex, and this group is a quotient of Hom_A(P^(-1),M).

For the other direction, let c be the largest dimension of
H^(-1)(Z_i), where Z_i runs through the finitely many simple
objects of H. An H-composition series and its long cohomology
sequences show

    dim H^(-1)(Z) <= c length_H(Z).

Every B-module X is a quotient of B^(dim X), so L(X) is a
quotient of (Gamma e)^(dim X). Since Gamma is basic and k is
algebraically closed, its ordinary length is its k-dimension.
Consequently (8) gives

    dim M <= c (dim Gamma e) dim X.                     (10)

The zero-category cases are immediate; taking the maximum of
each displayed constant with one gives positive constants in
all cases. The bounded-dimension assertions follow from
(9)--(10), nonisomorphism preservation, and finite pigeonhole.

Any nonzero torsion class K contains an ordinary simple:
take a simple quotient of any nonzero member. Thus K=0 if
and only if every simple B-module embeds into DN. Also any
nonzero module in R(S) has a brick in R(S): take the image of
a nonzero endomorphism of smallest nonzero image dimension.
That image is a quotient and submodule of the original object,
so retains the two Hom vanishings, and is a brick by minimality.
Alternatively, its existence follows at once from (1) and a
simple object in K. This proves all equivalences in (3).

Let I be the ordinary simple B-modules in K. Their inverse
images in R(S) are a semibrick and are orthogonal to S.
Any nonzero X in K has a simple quotient in I, and hence a
nonzero map to a member of I. No additional brick in K is
orthogonal to every member of I. Transporting these maps by
(1) proves maximality of the stated finite completion.

## Consequence for finite-size uniqueness

Assume U(A), and suppose S contains a nonsimple A-brick.
Every semibrick C in K gives the semibrick

    S union (the inverse image of C)

in mod A, of cardinality r+|C|. Uniqueness therefore implies

    |C| <= n-r-1 = number of simple B-types minus one.   (11)

In particular, a nonzero reduced class when r=n-2 is a torsion
class over a two-simple algebra containing no two-element
semibrick. This is a lower-rank problem with a finite defining
module DN. The proof does not give U(B): bricks outside K
have not been controlled. Nor does it give functorial finiteness
of K. Thus (11) supplies a concrete reduction of the extension
problem, not an induction resolving the campaign target.

The maximality certificate only requires the finite heart
algebra, its indicated corner, and top(N_B). It supplies a
finite alternative to searching all bricks orthogonal to a
given left finite semibrick. Existence of a finite maximal
completion for a left finite semibrick was already available
from Asai's completion theorem; that existence alone is not
being claimed as new here.

## Literature inputs

Sota Asai, *Mutations of simple-minded collections revisited*,
arXiv:2606.15537v1, local
`source/mutation_smc2_arXiv1.tex`:

- lines 526--532: arbitrary base field and right-module convention;
- lines 1184--1233: silting hearts and their simple objects;
- lines 1426--1488, Proposition `Prop_E_S`: the finite module
  category model, projective/simple correspondence, and Ext^1
  in the heart as degree-one derived Hom;
- lines 1833--1982: two-term collections, their two ordinary
  module parts, and the bijections with left finite semibricks;
- lines 2235--2339: the previously known maximal-completion
  result for right finite semibricks and its dual consequence.

For the HRS description and its torsion pair, also use Asai,
*Semibricks*, arXiv:1610.05860v5, local `source/arxiv-source.tex`,
lines 2683--2738 and 2785--2903. These sources use right modules;
apply their statements to A^op to obtain the left-module version
used throughout this note. There is no characteristic restriction.

## Canonical implications

Add the finite torsion-class model as an independent claim.
It does not replace the earlier Hom--Ext reflector: its input
is a left finite semibrick, its perpendicular is only for Hom,
and its output is a torsion class rather than a wide category.
Neither ambient exactness nor the uniqueness hypothesis has
been transported to the whole smaller algebra.

The full finite-size criterion remains open. The constructing
proof is not independently audited or owner-checked. No QPA
computation was used and no data file was produced.

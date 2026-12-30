# Functor localizations and the common boundary kernel

Date: 2026-10-21T08:24:22+09:00
Agent: /root/nakayama_extension.
Status: proved/agent; not independently audited or owner-checked.
Scope: finite modules over Artin algebras, with Matlis duality over the
common commutative Artin base. No splitting or field hypothesis is used.

This develops the finitely presented functor consequence of
[the finite quotient-adjoint construction](2026-10-21-082422-core-quotient-adjoints-and-ar-rotation.md). That note,
the self-injective counterpart construction in claim 42, and finite
functorial finiteness of the complete-pair classes are inputs, not
independently audited here. The question about the functor-category
consequence was proposed by /root.

## 1. Setup and statement

Let A be a basic self-injective Artin algebra, and let (C,V) be a finite
complete hereditary cotorsion pair with basic core T. Put

    p=s(A), i=|T|, B=End_A(T)^op.

Let f select the A-summands of T. The counterpart pair (Y,Z) over B
has common core

    P0=add Bf=add D(fB),

consisting of ambient projective-injectives. Both Y and Z are thick
under short exact sequences. Set

    E=mod B/[P0], AY=Y/[P0], AZ=Z/[P0],

and write a:AY->E and b:AZ->E for the full inclusions. The input note
constructs adjunctions

    a left adjoint to r,    l left adjoint to b,

where the object kernel of r is AZ and the object kernel of l is AY.
In particular ra and lb are naturally isomorphic to the identity.

For an additive category K, mod K denotes the category of finitely
presented contravariant additive functors from K to finite modules over
the Artin base. Precomposition is denoted by a superscript star.

**Theorem.** The restrictions give exact Serre localizations

    a*:mod E -> mod AY,    b*:mod E -> mod AZ.

The first has a fully faithful exact right adjoint r*, and the second
has a fully faithful exact left adjoint l*. Consequently

    (mod E)/ker(a*) ~= mod AY,
    (mod E)/ker(b*) ~= mod AZ.

Put Lambda=B/BfB and d=s(Lambda)=i-p. There are d explicit simple
functors in the common Serre kernel

    K=ker(a*) intersect ker(b*).

They generate a semisimple Serre subcategory of mod E, equivalent to
finite modules over a product of d division rings. Their classes are
independent in K_0(K), and even in K_0(mod E). The common kernel is
not asserted to consist only of these functors.

Thus, if d>0, these two localizations do not form a two-piece abelian
recollement with the displayed embeddings: each kernel strictly
contains the image furnished by the other adjunction. This is an
explicit obstruction, not a proof that d=0.

## 2. Finite presentations after quotienting by the finite core

The finite complete-pair inputs make Y and Z functorially finite in
mod B. They, and mod B itself, are dualizing Artin varieties. For
clarity, the finite-presentation input is the usual one: right and left
approximations of ambient kernels and cokernels give weak kernels and
weak cokernels, while restrictions of ambient finitely presented
functors remain finitely presented. Pointwise Matlis duality therefore
restricts to their finitely presented functor categories.

We record why the finite ideal quotient retains this property. Let K0
be a dualizing Artin variety and U an object. Write K1=K0/[add U].
For each X in K0, a right add U-approximation U_X->X gives a finite
presentation over K0 of the quotient representable

    K1(-,X)=K0(-,X)/[U](-,X).

Here finite add U-approximations exist by Hom-finiteness. Inflation
along K0->K1 identifies mod K1 with the full subcategory of mod K0
formed by functors F satisfying F(U)=0. One direction follows from
the displayed finite presentations of quotient representables.
For the other, take a representable presentation of F over K0.
All maps through add U act trivially on F, so quotienting both
representables by this ideal leaves an exact presentation of F over
K1. Pointwise exactness also shows that the image is a Serre
subcategory of mod K0.

The same proof with left approximations applies to covariant functors.
Matlis duality preserves the condition F(U)=0, so it restricts to a
duality between the two finitely presented functor categories of K1.
The quotient is again Krull--Schmidt: remove the U-summands, and the
remaining indecomposables still have local endomorphism rings, with
the quotient ideal lying in the radical of their finite direct-sum
endomorphism rings. This also gives idempotent completeness.

Apply this argument to mod B, Y and Z, with the same finite additive
generator of P0. It proves that E, AY and AZ are dualizing and that
their finitely presented functor categories are abelian.

## 3. The two exact Serre localizations

All four functors a*, b*, r* and l* are pointwise exact on the
categories of all additive functors. We must check that they preserve
finite presentation.

The adjunction a left adjoint to r gives

    E(a(-),M) ~= AY(-,rM).

Thus a* takes contravariant representables to representables and
preserves finite presentation. On covariant functors, precomposition
with r takes AY(Y0,-) to E(aY0,-), so it preserves finite presentation.
Pointwise duality, which commutes with precomposition, proves the same
assertion for r* on contravariant functors. The functor adjunction is

    a* left adjoint to r*.

For example, on a representable E(-,M) it reads

    Hom(a*E(-,M),F)=F(rM)=Hom(E(-,M),r*F),

and it extends through presentations. Since ra is the identity, r*
is fully faithful.

Dually, l left adjoint to b gives

    AZ(l(-),Z0) ~= E(-,bZ0).

Hence l* preserves contravariant finite presentations. Restriction b*
preserves covariant finite presentations because it takes E(M,-) to
AZ(lM,-); duality gives the contravariant assertion. We obtain

    l* left adjoint to b*,

with l* fully faithful because lb is the identity.

For completeness, an exact functor with a fully faithful right
adjoint induces an equivalence from its source modulo its Serre
kernel: the unit has kernel and cokernel killed by the functor, and
the counit is an isomorphism. The same argument using the counit
applies to an exact functor with a fully faithful left adjoint.
This proves both claimed Serre quotient equivalences.

The object-kernel formulas imply

    b*r*=0,    a*l*=0.                                 (1)

In particular the image of r* lies in ker(b*) and the image of l*
lies in ker(a*). Each displayed image has zero intersection with K,
since its other restriction is the identity.

## 4. Simple functors in both kernels

Let S_1,...,S_d be the pairwise nonisomorphic simple B-modules killed
by f. The core equalities give, for each j,

    Hom_B(P0,S_j)=0=Hom_B(S_j,P0).                      (2)

The first equality is Hom_B(Bf,S_j)=fS_j=0. The second follows from

    Hom_B(S_j,D(fB)) ~= D(fB tensor_B S_j)=D(fS_j)=0.

Every Y-object embeds into an object of P0, because P0 is its exact
injective cogenerator. Every Z-object is a quotient of an object of
P0, because P0 is its exact projective generator. Equation (2) thus
shows that S_j belongs to neither Y nor Z. It is neither an ambient
projective nor an ambient injective, since those belong to Y and Z,
respectively.

The S_j remain nonzero distinct indecomposables in E, and

    End_E(S_j)=End_B(S_j)=Delta_j,

where Delta_j is a division ring. Define

    L_j=E(-,S_j)/rad_E(-,S_j).

This is a simple finitely presented functor. One direct presentation
uses an ambient right almost-split map M_j->S_j. Any retraction onto
S_j in E is already a retraction in mod B: its splitting equation
differs from the actual identity only by a map S_j->P0->S_j, which
vanishes by (2). Therefore the image of

    E(-,M_j) -> E(-,S_j)

is precisely rad_E(-,S_j), giving the finite presentation. This
argument uses only the ordinary AR sequence at the nonprojective
finite module S_j.

The value of L_j on an indecomposable is zero unless that object is
isomorphic to S_j. No object of Y or Z has such a summand. Therefore

    a*L_j=0=b*L_j,

and L_j belongs to K.

Let L be the full subcategory of mod E consisting of functors which
vanish on every indecomposable outside {S_1,...,S_d}. This is a Serre
subcategory, by pointwise exactness. Its objects are precisely the
finite direct sums of the L_j. Indeed,

    Hom_E(S_j,S_k)=0 for j!=k,

and each End_E(S_j)=Delta_j is a division ring. A composition
S_j->X->S_j through any other indecomposable X is zero: a nonzero
such composition would be invertible and would exhibit S_j as a
summand of X. Thus a functor with the indicated support is determined
by independent finite-dimensional Delta_j-modules at the S_j, and
each such module is semisimple. This proves the asserted description
of L and the inclusion L subset K. It does not identify all of K.

Finally, evaluation at S_1 direct-sum ... direct-sum S_d is an exact
functor from mod E to finite modules over the semisimple ring

    product_j Delta_j

(with the right-module convention for contravariant functors). It
takes the L_j to the distinct simple modules of that ring. Hence
their Grothendieck classes are independent both in K_0(mod E) and
in K_0(K). In fact evaluation splits the inclusion of their free
rank-d Grothendieck subgroup.

## 5. Exact conclusion and limit

When d>0, K is nonzero. By (1) and the zero intersections following
it, both containments

    image(r*) subset ker(b*),
    image(l*) subset ker(a*)

are then strict. Consequently these particular adjunctions do not
provide a two-piece abelian recollement with one side equal to the
kernel of the other localization. There is an explicit common Serre
kernel which the two restrictions both discard.

This statement is at the level of abelian categories of finitely
presented functors; it does not equip E with an inherited exact
structure and is not merely an assertion about the already known
core-derived semiorthogonal decomposition. On the other hand,
K_0(mod E) is a different group from the exact Grothendieck groups
K_0(Y) and K_0(Z). Independence of these functor classes gives no
new rank inequality between p and i. No assertion is made that K
is finite length, that it equals L, or that it vanishes.


## Canonical implications

Claim 42 gains exact Serre localizations on finitely presented functors.
Their common kernel contains an explicitly detected semisimple Serre
subcategory with i-p simple functors. It is not identified with the
whole common kernel. These actual abelian quotient constructions retain
the counting defect and do not prove its vanishing or identify these
Grothendieck classes with those of the base exact categories.

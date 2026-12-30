# Finite stable adjoints and AR rotation for the two thick classes

Date: 2026-10-21T08:24:22+09:00
Agent: /root/nakayama_extension.
Status: proved/agent; not independently audited or owner-checked.
Scope: finite modules over Artin algebras, with the usual Matlis-dual
Auslander–Reiten formulas. The assertions below concern additive
quotients and their adjoints. They do not impose a new relative exact
structure on the module category.

Inputs are the [self-injective two-pair construction](2026-10-21-072632-two-corner-transversal-pairs.md),
[finite-resolution rigidity](2026-10-21-080457-same-core-finite-resolution-rigidity.md),
and the [complementary finite pair](2026-10-21-082422-relative-coinduction-and-periodic-transport.md)
constructed by `/root/tensor_goodness`.
No independent audit of these inputs is undertaken.

## 1. The four classes and the common projective-injectives

Let B be the core endomorphism algebra arising in claim 42. Write

    (Y,Z), (Q,R), (P,S)

for the three finite complete hereditary pairs, so that

    P0=Y intersect Z=add Bf

consists of ambient projective-injective B-modules. The classes Y
and Z are thick under short exact sequences, by finite-resolution
rigidity. The two additional pairs satisfy

    R=Z^perp_1, Q=perp_1 R,
    P=perp_1 Y, S=P^perp_1,
    Y intersect Q=proj B,
    Z intersect R=inj B,
    P intersect Y=proj B,
    Z intersect S=inj B.

All these classes and their special approximations consist of finite
modules. Set E=mod B/[P0], where [P0] is the ideal of morphisms
factoring through objects of P0. Use the same notation for a full
subcategory and its essential image when there is no ambiguity.

Every map Y->Z, with Y in Y and Z in Z, factors through P0.
Indeed, choose 0->Y->I_Y->Y_1->0 in Y with I_Y in P0.
The map extends to I_Y because Ext_B^1(Y_1,Z)=0. Consequently

    Hom_E(Y/[P0],Z/[P0])=0.                            (1)

The reverse Hom group is not asserted to vanish.

## 2. A coreflector and a reflector before deleting the extra boundaries

**Proposition.** The inclusion Y/[P0]->E has a right adjoint r,
given by finite special Y-precovers. Its object kernel is Z/[P0].
The inclusion Z/[P0]->E has a left adjoint l, given by finite special
Z-preenvelopes. Its object kernel is Y/[P0].

To construct r, choose for each M a special precover

    0 -> Z_M -> Y_M --p_M--> M -> 0.                   (2)

For Y in Y, p_M induces a surjection

    Hom_E(Y,Y_M) -> Hom_E(Y,M).

For injectivity, suppose p_M h factors through P0. Write
p_M h=a b with b:Y->I and a:I->M, I in P0. Projectivity of I
lifts a to a':I->Y_M. The map h-a'b factors through Z_M, hence
through P0 by (1). Therefore h is zero in E. We obtain a natural
bijection

    Hom_E(Y,Y_M) ~= Hom_E(Y,M).                       (3)

It defines the functor r and the right adjunction, independently
of the chosen special precovers up to canonical isomorphism in E.

If M belongs to Z, its precover middle term belongs to Y intersect Z,
so rM=0. Conversely, if rM=0, the object Y_M is a summand of an
object of P0 and hence belongs to P0. Since Z is coresolving, (2)
then places M in Z. This proves the object kernel assertion.

For l, take 0->M --j_M--> Z^M->Y^M->0. Every map M->Z' with
Z' in Z extends along j_M. If a map h:Z^M->Z' becomes zero after
precomposition with j_M modulo [P0], write h j_M=a b through
I in P0. Injectivity of I extends b:M->I to b':Z^M->I. Then
h-a b' factors through Y^M, and every map Y^M->Z' factors through
P0 by (1). This proves the dual natural bijection and the left
adjunction. Its object kernel is Y, using resolvingness of Y in the
dual of (2).

In particular r and l are jointly conservative on objects: if both
vanish on M, then M belongs to Y intersect Z=P0 and is zero in E.
This statement does not assert joint faithfulness on morphisms.

These adjoints retain the finite boundary objects outside P0.
Projective B-modules remain in Y/[P0] unless they belong to P0;
injective B-modules similarly remain in Z/[P0]. Thus this construction
does not discard the i-p boundary types on either side.

## 3. Ambient AR translation rotates the enlarged pairs

Write underline Hom for maps modulo ambient projectives and overline
Hom for maps modulo ambient injectives. The standard AR formulas are

    D underline Hom_B(X,N) ~= Ext_B^1(N,tau X),
    D overline Hom_B(M,N) ~= Ext_B^1(tau^-1 N,M),       (4)

interpreted on the stable/costable categories. Projective or injective
summands are omitted where the translate is formed.

**Proposition.** Ambient AR translation restricts to equivalences

    tau: Y/[proj B] ~= R/[inj B],
    tau: P/[proj B] ~= Z/[inj B].                     (5)

For the first equivalence, (1) says that underline Hom(Y,Z)=0.
Formula (4) gives Ext_B^1(Z,tau Y)=0 for every Z in Z, hence
tau Y belongs to R. Conversely, if R0 is in R, every map Z->R0
factors through an ambient injective: embed Z into an injective I
with cokernel Z_1 in Z and use Ext_B^1(Z_1,R0)=0. Formula (4)
then gives Ext_B^1(tau^-1 R0,Z)=0, so tau^-1 R0 belongs to Y.
The ambient stable/costable AR equivalence therefore restricts as
claimed.

For the second equivalence, a map P0'->Y with P0' in P and Y in Y
factors through an ambient projective. Choose a projective
epimorphism P_Y->Y whose kernel Omega Y belongs to Y. The map
lifts because Ext_B^1(P0',Omega Y)=0. Formula (4) now puts tau P0'
in Z. Conversely overline Hom(Y,Z)=0 by (1), so (4) puts
tau^-1 Z in perp_1 Y=P. This proves the second equivalence.

The same formulas give useful orthogonality descriptions:

    Q={X:underline Hom_B(Y,X)=0 for all Y in Y},
    S={X:overline Hom_B(X,Z)=0 for all Z in Z}.         (6)

For example, R is formed from the tau-images of Y and the ambient
injectives. Thus Ext_B^1(X,R)=0 is, by the first formula in (4),
equivalent to the first vanishing in (6). The other statement is dual.

These are equivalences of additive stable categories. They are not
claimed to be exact equivalences of the inherited module categories.

## 4. The corresponding adjoints in the ambient stable categories

The argument of Section 2 also works after quotienting by all ambient
projectives. The factorization to be lifted in its proof is then
through an arbitrary projective, which still lifts along (2).
It yields a right adjoint

    underline mod B -> underline Y

to inclusion. By (6), its object kernel is underline Q. Dually the
costable inclusion overline Z->overline mod B has a left adjoint
with object kernel overline S.

The right adjoint commutes with the ordinary loop functor Omega
on stable categories. Apply a projective horseshoe to (2). It gives
a special Y-precover of Omega M whose middle term is Omega Y_M
up to a projective summand: the kernel is Omega Z_M, which belongs
to Z by thickness. Uniqueness of stable approximations identifies
this with r(Omega M). The dual statement holds for the costable
reflector and cosyzygy. These assertions do not make either loop
functor invertible on the whole ambient quotient.

## 5. What is still missing

The adjoints in E, their object kernels, and the finite AR equivalences
are genuine additional structure. They do not by themselves give a
triangulated recollement of E. The quotient by P0 need not carry an
exact structure in which the images of all ambient short exact
sequences are conflations. For instance a nonzero object Y in
Y/[P0] has a core sequence Y->I_Y->Y_1 with I_Y in P0. Its image
would begin with Y->0, which cannot be an inflation in an exact
category. One-sided stable or extriangulated formulations do not
remove this distinction.

Nor do the adjunctions prove that the counit rM->M and unit M->lM
form a kernel-cokernel sequence in the additive quotient. Such a
claim would require a uniqueness property for maps from arbitrary
objects, whereas (3) controls maps only from Y and its dual controls
maps only to Z. No such extension has been constructed here.

After passing to ambient stable/costable categories, (5) and (6)
give precise finite approximation comparisons, but the i-p unmatched
projectives or injectives have been killed on the respective sides.
Before that passage, Section 2 retains them but supplies only the
one-sided adjunctions just proved. No argument making B/BfB vanish,
no new complete pair with the old core, and no compatible periodic
lift follows from these statements alone.


## Canonical implications

Claim 42 gains finite adjoints in the additive quotient by the common
projective-injectives and ambient AR equivalences relating the enlarged
pairs. Their [functor-category consequence](2026-10-21-082422-stable-functor-localizations-and-common-serre-kernel.md) has a separate
proof. No inherited exact structure, triangulated recollement, counting
equality, or new periodic lift is asserted here.

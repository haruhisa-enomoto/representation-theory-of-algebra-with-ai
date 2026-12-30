# Doubled ideal powers compute the entire dominion at a chamber

Date: 2026-12-20T08:12:01+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Dependencies: 2026-12-07-055644-doubled* for the finite backward
hearts and strict descent, 2026-12-13-043804 for the interpretation
of a dominion, 2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md for the starting object and
2026-12-20-080524-the-dominion-cannot-increase-rank-under-the-two-signs.md for the optional independent rank calculation.

Let B be a finite-dimensional algebra over algebraically closed k,
v a classical tilting torsion class in B-mod, w=v^⊥ and
h=w[1]*v the tilted heart. Write h=Γ-mod so that its derived
category is identified with Dᵇ(B-mod) by classical tilting. Put
𝒰=w[1], 𝒱=v viewed as the torsion pair in h.

For any ideal I⊆rad Γ write h_I=(Γ/I)-mod and define 𝒞_I by the
backward tilt of h_I at the restriction of (𝒰,𝒱). As in the note
on doubled powers, this is a finite module category of rank n,
with an exact conservative realization into B-mod. The same proof
works for any such I: the weight minus signed ordinary B-length
has uniform strict signs on both pure parts, giving a chamber on
the quotient. The realization is via derived restriction followed
by the classical equivalence. Its two parts are 𝒱_I and 𝒰_I[−1].
The realized torsion decomposition is precisely the ordinary
(v,w) decomposition over B. A map between two objects of the same
part realizes to the full space of B-maps, by fullness in h. An
inclusion h_I⊂h_J, J⊆I, induces an exact conservative functor
𝒞_I→𝒞_J, compatible with realization. Derived restriction is
t-exact for these tilted hearts, by the two parts and boundedness.
It reflects membership in their hearts by conservativity on
cohomologies.

Write C_I for the algebra of natural operators on the underlying
vector spaces of the realized objects. Thus 𝒞_I=C_I-mod with
realization by restriction via B→C_I, by representing the faithful
exact vector space functor by a projective generator. Accordingly
write C_J→C_I for the operator maps, over B. Assume B→C_I is
injective. This holds for the mixed quotient at late chambers by
2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md and therefore for all smaller ideals too.

## Statements

For H_I=Dom(B,C_I) one has

    im(C_{I²}→C_I) = H_I.                                         (1)

Furthermore H_I has rank n, the simple restriction matrices along
B⊆H_I⊆C_I are unimodular, and both inclusions B⊆S, S=C_I,H_I
have the signs

    S/B∈v,                      D(S/B)∈w.                       (2)

The operator maps C_{I²}→C_I have nilpotent kernels. Thus the
descent through doubled powers is linked to consecutive dominions.
We take the dominion inside each full C_I. We do not identify
the next step with a second dominion inside H_I.

## Two-term roofs

Every object X∈𝒞_I gives after shifting an object X[1] of
Dᵇ(h_I) with cohomology only in degrees −1,0, so it is represented
by a two-term complex. We recall the following elementary description
of morphisms in such a derived category, also used over h.

For complexes [A⁻→A⁰] and [L⁻→L⁰] in degrees −1,0 a morphism is
represented by a roof through [A⁻⊕L⁻→E] where

    0→L⁻→E→A⁰→0

is exact. The two maps in degree −1 are projections and the maps
in degree zero are E→A⁰ and β:E→L⁰. The map into A is a
quasi-isomorphism. To obtain this form, first truncate any roof
through a quasi-isomorphic complex R to these degrees by the good
truncations. The maps to A and L still exist since their terms
outside these degrees vanish. Add the contractible complex on
A⁻ to R to make R⁻→A⁻ epic. Then R⁰→A⁰ is epic as well.
The kernel complex is [K→K] with identity differential after an
identification. Push out R⁰ by K→L⁻ induced by R⁻→L⁻ to get
E and β. Subtracting the composite R⁻→L⁻→E from R⁻→R⁰→E
gives a map through A⁻. Use this and L⁻→E as the new differential.
The resulting map from R to the new roof is a quasi-isomorphism
by comparison over A and gives the same morphism.

If A⁻=0, the cone of this morphism is represented by [E→L⁰] with
differential β, and the map from L by the inclusion L⁻→E and
the identity on L⁰. This follows by cancelling the identical
L⁻ terms in the cone of the map of complexes from the roof.

## The operator image

Every ordinary B-map between C_I-modules lifts to C_{I²}.
Indeed apply the preceding description over h to the shifted
two-term representatives over h_I. The terms of the roof are
annihilated by I² since the only extra term is an extension of
two objects annihilated by I. The same roof therefore gives the
desired morphism in Dᵇ(h_{I²}) and hence in its backward heart
after shifting back. This proves the inclusion into H_I in (1)
by the naturality criterion of 2026-12-13-043804.

Conversely we prove that every C_{I²}-submodule W of any
C_I-module X is H_I-stable. First its v-part is a C_I-submodule.
Indeed this part belongs to the v-part of X as a subobject in h,
since its ordinary cokernel there belongs to v. Thus it belongs
to h_I and the inclusion realizes a C_I-map. Mod out by this
submodule, so that W is in w and A⁰=W[1] belongs to 𝒰_{I²}.

Represent X[1] by [L⁻→L⁰] over h_I. Apply the special case A⁻=0
over h_{I²} to W[1]→X[1], giving E,β as above. Then (X/W)[1]
is represented by [E→L⁰]. Put

    Z=L⁻+I E⊆E.

Here L⁻ is viewed via its inclusion in E. The module Z is killed
by I since I²E=0, and E/Z belongs to 𝒰_I as a quotient of W[1].
Write E/Z=D₀[1] for a negative C_I-module D₀. The intermediate
complex [Z→L⁰] therefore represents Y[1] for a C_I-module Y.
In detail the short exact sequence of complexes with this
subcomplex gives after shifting the triangle

    D₀→Y→X/W→D₀[1].

This puts Y in the backward heart over h_{I²}, and hence already
over h_I by reflection. The original quotient X→X/W factors as
X→Y→X/W through the inclusion of complexes. Thus W is the inverse
image of D₀⊂Y under X→Y. Both maps X→Y and D₀→Y are B-maps
between C_I-modules, so commute with H_I. This proves stability.

Apply stability to the image of C_{I²} as a submodule of the
left regular C_I-module. It contains 1, hence contains H_I.
This proves (1).

The restrictions C_I→C_{I²} on module categories and C_I→B
give unimodular matrices on G₀, as in 2026-12-07-055644-doubled*.
Indeed before the tilt they are identity on the ordinary simple
basis. Therefore every C_{I²}-simple occurs in a restricted
C_I-module, so the kernel of the operator map kills every simple
and is nilpotent. This proves the rank and unimodularity assertions.

## The signs

For S=C_I let S⁻ be its quotient by its v-part. In h the map
B→S→S⁻, shifted, induces an epimorphism

    (f_v B)[1] → S⁻[1],

where f_v means quotient by the v-part. Indeed every quotient in
h of S⁻[1] is a negative S-module shifted by one, by closure
of h_I under quotients and closure of 𝒰 under quotients. For
any such module N the equality
Hom_B(S⁻,N)=Hom_S(S⁻,N)=Hom_S(S,N)=Hom_B(B,N) is induced by
the original map. Test on the displayed map's own cokernel.
Thus the ordinary cokernel B→S⁻ is in v, and so is S/B by
extension closure. Dualize using the opposite heart to get
the other sign.

For S=H_I one can apply this result to C_{I²} and take the
quotient by the kernel in (1). Here is also a direct alternative
explaining the role of extension lifting. Set C=C_I and Z=C/B.
By the signs just proved and the universal derivation calculation,

    Ω=C⊗_B Z

is a positive C-module, the unit Z→Ω is epic and its kernel is
H_I/B. For every negative C-module N, the map

    Ext¹_C(Ω,N)→Ext¹_B(Ω,N)

is bijective. It is the inclusion of a Hom space in h_I into the
corresponding one in h, by the backward tilt interpretation of
extensions. Pullback along Z→Ω is injective on these extensions
by ordinary induction adjunction, since any splitting after
pullback gives a C-linear splitting. Thus Hom_B(H_I/B,N)=0.
The image of Z→Ω in h is an object of h_I by subobject closure,
and it belongs to v as a subobject there of Ω. Its map to Ω is
an ordinary epimorphism with negative C-module kernel, since it
is an ordinary map of positive C-modules, monic in h, and the
original ordinary map was epic. That negative kernel is a quotient
of H_I/B by the ordinary exact sequence, and so is zero. Thus the
map Z→Ω is epic in h and its ordinary kernel belongs to v.
The opposite gives the other sign.

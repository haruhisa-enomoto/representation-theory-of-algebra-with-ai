# Tor-independent quotient realization and its first-Ext obstruction

Date: 2026-10-27 10:09:04 JST
Agent: Codex, constructing agent

The construction and proofs below have status `proved/agent`; they have not
been independently audited or owner-checked. No novelty claim is made. The
source statements identified separately below have status `proved/literature`.
This is progress on an intermediate construction, not a resolution of ARC.

## Purpose

The campaign permits noncommutative and dg intermediate objects and has no
dimension bound. This note investigates one commutative realization step:
turn a pair of modules with vanishing higher Tor into a pair of quotient
rings with the same vanishing. Such quotient rings occur in the
Jørgensen–Leuschke–Sather-Wagstaff construction of semidualizing modules.
The realization succeeds for Tor in every degree. Its first cross-Ext is
explicit, and usually does not vanish.

All rings in the argument are commutative. Modules are finite. Write
`A ⋉ U` for the idealization, with multiplication
`(a,u)(a',u') = (aa', au' + a'u)`.

## A realization theorem

Let A be an Artinian local ring and U,V be nonzero finite A-modules with
Tor_i^A(U,V)=0 for every i>0. Set

    B = A ⋉ U,    C = A ⋉ V,    Q = B ⊗_A C.

There are quotient maps Q→B and Q→C, obtained from the augmentations
B→A and C→A. Regard B and C as Q-modules by these maps. Then

    Tor_i^Q(B,C) = 0                         (i>0),
    B ⊗_Q C ≅ A,
    Ext_Q^i(C,B) ≅ Ext_B^i(A,B)              (i≥0).

Interchanging B and C gives the other cross-Ext formula.

As an A-module, Q is

    A ⊕ U ⊕ V ⊕ (U ⊗_A V).

For w,w' in U⊗_A V its multiplication is

    (a,u,v,w)(a',u',v',w')
      = (aa', au'+a'u, av'+a'v,
         aw'+a'w + u⊗v' + u'⊗v).

In particular Q is commutative Artinian local. The kernel J of Q→A has
J³=0, and Q/J=A. The ideals defining its two quotient rings satisfy
ker(Q→B) ∩ ker(Q→C) = ker(Q→B) ker(Q→C) = U⊗_A V,
where the last module is the fourth summand of Q.

### Proof

The hypothesis gives Tor_i^A(C,B)=0 for i>0, since C=A⊕V and B=A⊕U
as A-modules. Choose a resolution P→A by finite free B-modules. Each
P_j is Tor-acyclic against C over A. So is its augmentation target A.
Induction through the short exact sequences of successive kernels shows
that every kernel is also Tor-acyclic against C and that C⊗_A P→C is
exact: for a short exact sequence 0→K→P_j→L→0, the higher Tor terms
of P_j and L vanish, giving both Tor_{>0}^A(C,K)=0 and exactness after
tensoring. This starts with L=A.

Each C⊗_A P_j is free over Q, so C⊗_A P is a Q-free resolution of C.
Tensoring it over Q with B recovers P, with augmentation target A.
This proves the Tor assertions. Applying Hom_Q(-,B) instead gives
Hom_B(P,B): the C-action on B factors through C→A. This proves the
Ext formula. The multiplication and ideal assertions follow directly
from the tensor product of the two idealizations. Finiteness over A and
nilpotence of J give Artinianness and locality.

## The first cross-Ext is explicit

For an arbitrary nonzero finite module U over an Artinian local A, put
B=A⋉U and let h:A→End_A(U) be the homothety map. There is an
A-module isomorphism

    Ext_B^1(A,B)
      ≅ Hom_A(U,Ann_A U) ⊕ (End_A(U)/h(A)).                 (1)

Consequently Ext_B^1(A,B)=0 if and only if U is faithful and h is an
isomorphism. If A is additionally Gorenstein, this is equivalent to
U≅A.

### Proof of (1)

Apply Hom_B(-,B) to 0→U→B→A→0, where U is the square-zero ideal.
Because B is projective, Ext_B^1(A,B) is the cokernel of the restriction
map B→Hom_B(U,B). The image of a B-linear map from U lies in

    Ann_B U = (Ann_A U) ⊕ U.

Conversely every A-linear map from U to this annihilator is B-linear.
Restriction of multiplication by (a,u) is the map x↦(0,ax). Thus the
restriction image is 0⊕h(A), giving (1).

Two nonzero finite modules over an Artinian local ring admit a nonzero
homomorphism: compose a quotient onto the residue field with an inclusion
of the residue field into the socle. Hence Hom_A(U,Ann_A U)=0 implies
Ann_A U=0. Under this faithfulness condition h is injective, and (1)
vanishes precisely when it is also surjective.

Now suppose A is Artinian local Gorenstein. Its socle is simple and
essential, and A is injective over itself. If U is faithful, choose a
nonzero socle element s and an element u of U with su≠0. The map
A→U, a↦au, is injective: a nonzero kernel would contain the socle and
would therefore contain s. Injectivity of A splits this inclusion, so
U≅A⊕W. If W≠0, a nonzero map A→W defines a nonzero off-diagonal
endomorphism of U. Such an endomorphism cannot be scalar multiplication,
contrary to surjectivity of h. Thus W=0 and U≅A. Conversely U=A
plainly makes both summands in (1) zero.

### Consequence for the realization

If A is Artinian local Gorenstein and U is not isomorphic to A, then
Ext_Q^1(C,B)≠0, regardless of V, whenever the Tor hypothesis of the
realization holds. Even a free U of rank greater than one fails this
first-Ext test. The obstruction concerns this specific construction and
these quotient modules; it is not an obstruction to every module over Q,
or to later changes of ring or module.

## Application to a literature seed

Jørgensen and Şega construct a 12-dimensional commutative local Gorenstein
k-algebra A with Hilbert series 1+5t+5t²+t³. For every nonzero parameter
α, their module M is the image in A² of

    [ x1    x3 ]
    [ x4    x2 ].

It has Hilbert series 2t+8t²+2t³. Their four-dimensional module V is
the quotient of A² by (m²,x5)A² and the six vectors

    (x3,-x2), (0,x3), (x1,-x4), (x4,0), (x2,0), (0,x1).

They prove Tor_i^A(M,V)=0 and Ext_A^i(M,V)≠0 for every i>0.
The complete resolution uses matrices
`[[x1, α^i x3], [x4, x2]]`. This cross-Tor assertion does not require
α to have infinite multiplicative order. Parameter-dependent isolated
Ext windows elsewhere in the paper do require a separate order condition.

Thus B=A⋉M and C=A⋉V provide an actual input to the realization theorem.
The resulting Q has Tor_i^Q(B,C)=0 for every i>0. However,
Ext_Q^1(C,B)≠0. One can see the obstruction without any calculation of a
resolution: M⊂mA², so the nonzero socle of A annihilates M, and the first
summand in (1) is nonzero. The pair therefore cannot be used unchanged
as the cross-Ext-vanishing input in the next source theorem.

Source: David A. Jørgensen and Liana M. Şega, *Nonvanishing cohomology
and classes of Gorenstein rings*, arXiv:math/0306001v2,
<https://arxiv.org/abs/math/0306001v2>.
Local TeX: `references/items/arxiv/math-0306001v2/source/arxiv-source.tex`.
Checked locators: lines 477–509 (rings), 542–578 (module and complete
resolution), 630–636 (Hilbert series), 963–1078 (V, all-degree Tor
vanishing and Ext nonvanishing, proof).

## What the semidualizing realization would require

A semidualizing module C over R satisfies the homothety isomorphism
R≅End_R(C) and Ext_R^{>0}(C,C)=0. It gives a possible ARC witness only
if it is nonfree and also has Ext_R^{>0}(C,R)=0. The latter condition is
not part of the definition.

Jørgensen, Leuschke and Sather-Wagstaff give a sufficient construction
from a Gorenstein local Q and two ideals I1,I2. Among its hypotheses are
R=Q/(I1+I2) Cohen–Macaulay with a dualizing module, Q/Ij
Cohen–Macaulay, Q/I2 non-Gorenstein, vanishing of all cross-Tate Tor and
Ext, vanishing of positive ordinary cross-Tor, and a noncyclic ordinary
cross-Ext module in some degree. The resulting semidualizing module is
neither free nor dualizing. In their proof it is
Ext_{Q/I2}^g(R,Q/I2), where g is the finite G-dimension of R over Q/I2.

In the Artinian Gorenstein ambient case, cross-Tate Ext vanishing
includes positive ordinary cross-Ext vanishing. The quotient realization
above supplies cross-Tor but does not in general supply a Gorenstein Q
or cross-Ext vanishing. The displayed first-Ext obstruction is already
decisive for its unchanged output over a Gorenstein seed A. Furthermore,
even a successful application of the source theorem would still leave
Ext_R^{>0}(C,R) to establish for ARC.

Source: David A. Jørgensen, Graham J. Leuschke and Sean Sather-Wagstaff,
*Presentations of rings with non-trivial semidualizing modules*,
arXiv:0905.0685v2, <https://arxiv.org/abs/0905.0685v2>.
Local TeX: `references/items/arxiv/0905.0685v2/source/arxiv-source.tex`.
Checked locators: lines 604–622 (definition), 907–989 (sufficient
conditions and constructed module), 1027–1135 (iterated idealizations
in the converse direction). No regular-target Ext vanishing is inferred
from this theorem.

## Canonical implications

This supplies an all-degree commutative realization of a cross-Tor
pattern, together with the exact first-Ext condition that it preserves.
It closes the attempt to feed the unchanged Jørgensen–Şega pair into the
semidualizing quotient-ring construction by tensoring idealizations.
It does not close the campaign or impose a restriction on future
intermediate objects. A continuation of this route needs a step that
changes the quotient modules or the cross-Ext pattern, rather than only
adding another tensor factor to this same realization.

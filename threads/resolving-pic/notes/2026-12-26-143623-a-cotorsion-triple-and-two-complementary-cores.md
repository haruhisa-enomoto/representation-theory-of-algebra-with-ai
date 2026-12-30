# A cotorsion triple built from both sides of a good core

Date: 2026-12-26T14:36:23+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary pair over a finite-dimensional
algebra A over a field. Use its basic core T, B=End_A(T)ᵒᵖ and the
[counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)

    Y=Hom_A(T,V),          Z=D Hom_A(C,T)

over B. Put R=A×B and take the R-bimodule I with diagonal entries
zero, upper right T and lower left DT. Let

    Λ=R⋉I,       E=C×Y,       F=V×Z.

Here Λ has zero cross products. Denote restriction to R by U.

**Theorem.** There is a complete hereditary cotorsion triple (P,M,W)
over Λ, meaning that (P,M) and (M,W) are complete hereditary pairs,
given by

    P=U⁻¹(E),            W=U⁻¹(F),
    M=Λ⊗_R E=Hom_R(Λ,F)

with images taken up to isomorphism. The middle class M is thick in
finite modules. P and W are Frobenius with common projectives and
injectives proj Λ and inj Λ respectively. The Nakayama functor
DΛ⊗_Λ− is an exact equivalence P→W. Restriction gives

    K₀(P) ≅ K₀(C) ⊕ K₀(Y),           K₀(W) ≅ K₀(V) ⊕ K₀(Z),

and reduction modulo I gives K₀(M)≅K₀(C)⊕K₀(Y).

The same construction works with any finite number of alternating
copies on an oriented even cycle. At vertices labelled A use (C,V),
at those labelled B use (Y,Z). On each arrow from A to B use DT and
on each arrow from B to A use T, with products of two arrows zero.
Take R the product of the vertex algebras and E,F the corresponding
products of the two classes. The formulas use these products.

## The two lifts have the same middle class

Tensoring by I is an exact equivalence E→F with inverse Hom_R(I,−).
Indeed its two components are the counterpart equivalences
DT⊗_A−:C→Z and T⊗_B−:Y→V. We have

    Tor₁ᴿ(I,E)=0,              Ext¹_R(I,F)=0

by the cross vanishings in the two pairs. The first formula uses both
D(T)=DT in Z over B and D(DT)=T in V over A. The left restriction
of I lies in E and its right dual lies in F.

Apply the [nilpotent lifting theorem](2026-12-12-075846-lifting-over-nilpotent-ideals.md)
and its opposite to the square-zero ideal I. In the first case the
resolving lift is the image of E by induction. Indeed these induced
objects have the required reduction and Tor vanishing, and every
isomorphism class in E gives just one lifted class. The right class
is W by the induction adjunction on projective resolutions. Dually
the coresolving lift is the coinduced image of F and has left class P.

For X in E, coinduction of I⊗_R X agrees with induction of X.
Indeed their restrictions have terms X and I⊗_R X by the equivalence.
In both cases the action out of X is the identity of I⊗_R X and that
out of I⊗_R X is zero. This identifies the two middle classes and
proves the cotorsion triple. Being both resolving and coresolving,
M is thick. The projectives of E go to the projectives of F and the
injectives of E to the injectives of F. Hence the core of (M,W)
is inj Λ and that of (P,M) is proj Λ. These are the asserted
Frobenius structures.

## Nakayama and the exact groups

The bimodule evaluation gives I⊗_R I≅DR in the two-vertex case by

    T⊗_B DT≅DA,              DT⊗_A T≅DB.

For longer cycles the corresponding products give these bimodules
across two steps. More directly, for every Λ-module L the restriction
of Hom_Λ(L,Λ) is Hom_R(UL,I). To see this, write a candidate map to
Λ=R⊕I as (a,b). The necessary equations at x in L, u in I, are

    b(ux)=u a(x),                 a(ux)=0.

Given the R-map b, the first equation uniquely defines a since the
right action identifies Rᵒᵖ with End_R(I). This identification follows
componentwise by the double centralizer property and the fact that
each vertex has exactly one outgoing and one incoming arrow. The
resulting a is R-linear by substituting ur for u. Applying the first
equation twice gives the second by right faithfulness. Thus b gives
the asserted identification, with its ordinary right R-action.

Consequently the Nakayama functor ν on Λ restricts under U to
DI⊗_R−. For two vertices DI≅I, and on a longer cycle DI uses the same
two types of bimodule in the reverse cyclic direction. In both cases
DI⊗_R− is an exact equivalence E→F. In particular ν is exact on P and
takes it into W.

The right adjoint Hom_Λ(DΛ,−) is exact on W since DΛ belongs to M.
Its restriction is Hom_R(DI,U−). Indeed DΛ is the coinduction of DR,
hence the induction of DI because I⊗_R DI≅DR by the two evaluation
identities. This is an identification of Λ–R bimodules, using the
natural coinduction formula and the right R-linear evaluation maps.
The adjoint therefore takes W into P. The usual unit is invertible
on projectives and the counit on injectives. Apply exactness to a
projective presentation inside P and an injective copresentation
inside W to conclude that the unit and counit are invertible
throughout, proving the equivalence.

Restriction P→E and W→F has an exact section in each case by
inflation. The source and target exact groups have equal finite
ranks by the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
Indeed each pair of consecutive vertices contributes s(A)+s(B) to
both ranks. The groups are free, so the two split surjections are
isomorphisms. The assertion for M follows by reduction and induction
from the uniqueness of lifts in the nilpotent lifting theorem.

## The middle category

For X,X' in E the induced objects have Hom space

    Hom_R(X,X') ⊕ Hom_R(X,I⊗_R X').

Composition of two terms from the second summand is zero. All positive
Ext groups between the induced objects are the original Ext groups
between X and X', since I⊗_R X' lies in F. Each vertex category embeds
fully faithfully and exactly, and the only extra maps go across one
arrow. Each such map factors through the finite core in the target
vertex's original pair by the special precover of an F-object.

Thus M places the two original exact categories in a common thick
subcategory with both ambient boundaries. Its total discrepancy is
zero. This construction does not show equality of the counts at an
individual vertex.

## A reduction to one idempotent containing both ambient boundaries

In the two-vertex case denote the unit idempotents at A and B by e
and f. Write p=s(A) and i=s(B). There are two further complete
hereditary pairs over Λ, with respective cores

    Λf ⊕ D(fΛ),            Λe ⊕ D(eΛ).

Thus at each idempotent the whole list of projectives and the whole
list of injectives occur together as a core, with no repeated types.
The counts are 2i and 2p, so their discrepancies are i−p and p−i.
In particular every discrepancy over a field occurs already with
a core of the form Λf⊕D(fΛ) and with the two types of summands
disjoint, even requiring the complementary idempotent to give
another such core over the same algebra.

Indeed on R take the pair with left class C×proj B and right class
V×mod B. Its left class lies in E and its right class contains F.
The nilpotent lifting argument above therefore still applies in the
induction direction. Its core is induced from T at A and B at B,
which gives D(fΛ) and Λf respectively. For the first identification
use coinduction of DB, or the calculation using DI above. Reduction
identifies the two groups of indecomposables with the distinct
labels at A and B respectively. Interchanging the choices of vertices
gives the other pair.

Write Γ_B for the opposite endomorphism algebra of Λf⊕D(fΛ).
In the order of the two summands above one gets

            [ B    DB ]
    Γ_B ≅   [ B     B ]      with zero cross products.             (1)

Indeed the diagonal corners are B, and before taking the opposite
the two cross maps are Hom_B(B,DB) and Hom_A(T,T), respectively.
Their bimodule structures after taking the opposite give the dual
of the regular and the regular bimodules. The products vanish by
the description of the middle category. The same result holds for
the other core with A in place of B.

Consequently the two algebras Γ_A and Γ_B given by (1) arise from
the same Λ by two different good cores. The construction does not
supply a good core over Γ_A having opposite endomorphism algebra
Γ_B or conversely. That further step would suffice for counting as
shown next.

## A numerical obstruction to composing the two changes

Suppose from now on that A,B are split basic, that the Cartan C_A is
nonsingular over a coefficient field, and that h=(i−p)/2>0. Use
the [Cartan congruence theorem](2026-12-26-134205-congruences-for-the-two-cartans.md).
It gives

    C_B ≅ C_A ⊕ N₂^h

up to congruence, where N₂ has its only nonzero entry 1 above the
diagonal. The Cartan of Γ_B is the block matrix

             [ C_B    C_Bᵗ ]
    D_B =    [ C_B    C_B  ].

For a square matrix D put

    a(D)=dim ker D − dim(ker D ∩ ker Dᵗ).

Then a(D_B)=h. In fact a is a congruence invariant and additive on
direct sums. The contribution from C_A has equal left and right
kernels, both consisting of (v,−v) with (C_A−C_Aᵗ)v=0. Each N₂
gives a four-by-four block of rank three, with distinct one-dimensional
left and right kernels, so contributes one.

For any split pair with split core endomorphism algebra, the general
lower bound on the core count is

    core count ≥ simple count − 2a(D)                           (2)

for its ambient Cartan D over any coefficient field. Indeed in the
two presentations of the Cartan congruence theorem, D=JᵗP and the
stack of P and J is injective. The kernel of P lies in ker D. To
bound its dimension in the presence of a common kernel, put
K=ker D∩ker Dᵗ. The linear map J sends K into the annihilator of
im P. It is injective on K∩ker P, so

    dim ker P ≤ a(D)+dim(K∩ker P)
              ≤ a(D)+r−rank P,

where r is half the sum of the boundary counts. Rearrangement gives
(2).

Hence the core count over Γ_B is at least 2i−2h=p+i, a sharp bound
since the counterpart of Λf⊕D(fΛ) attains it. It cannot be 2p under
h>0. In particular a direct good-core realization from Γ_B to Γ_A
would already force h=0, under the stated nonsingularity hypothesis.

## Canonical implications

For a discrepancy over a field it suffices to treat the two complementary
cores above. The simultaneous presence of both pairs does not by itself
compose their two changes of algebra. The bound (2) applies without
the cotorsion triple hypothesis.

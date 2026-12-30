# An ordinary mutated G coefficient and its residual E/F coupling

Date: 2026-10-10T06:12:17+09:00
Agent: /root (recording)
Constructing agent: /root/cotilting_construction
Evidence: proved/agent; not independently audited or owner-checked.
No large algebra is expanded. Finite global dimension of a whole end
algebra containing this new coefficient is not claimed below.

The ordinary modules and source conventions are those of the
[E-stage construction](2026-10-10-055648-ordinary-e-channel-repair-and-complete-seed-survivors.md)
and the [simultaneous E/F completion](2026-10-10-055648-simultaneous-ordinary-e-f-preimage-completion.md).

## 1. An ordinary left-mutated G image

Use F3=J(Omega F->P1), F4=F tensor j^4, G4=G tensor j^4. The fixed
projective-cover sequence and the source Ext2(F,G) basis give

    Hom(F3,G4)=k,  Ext1(F3,G4)=k^7,
    RHom(G4,F3)=0.

Take the ordinary universal coextension

    0 -> G4 -> M_G -> F3^7 -> 0.                           (1)

Its seven components are exactly the seven Ext1(F3,G4) basis classes,
obtained by dimension shifting the fixed Ext2(F,G) representatives
through0->F3->D0(P1)->F4->0. Thus(1) is specified by actual finite
module maps. Its dimension is112+7*384=2800. Applying a_C gives

    a_C(M_G)=L_F(G)[4].

The connecting map Ext1(F4,F3^7)->Ext2(F4,G4) is an isomorphism. Hence

    RHom(F4,M_G)=RHom(M_G,F4)=0.                           (2)

The module M_G is selforthogonal. To see this directly,
Ext1(M_G,G4) is the quotient of k^49 by the line represented by the
universal extension; the map from End(F3^7) onto this quotient is
surjective. Applying Hom(M_G,-) to(1) then kills Ext1(M_G,M_G).
All constituent positive groups are in degree1, so no higher degree
can survive. Its ordinary end ring is

    End(M_G)=k direct_sum k^7, with radical square zero.   (3)

The seven radical maps are M_G->F3^7->G4->M_G. Their pairwise products
are zero because the quotient in(1) annihilates its kernel. Formula(3)
means that the isolated corner is not a smooth ordinary algebra; it
must not be used to infer finite global dimension of a larger end ring.

## 2. Full derived Hom with the ordinary E/F generator

Recall H_EF=F4 direct_sum all X^F, where
0->F4^(d_X)->X^F->X->0 and X ranges over H0=(E3,P65,YE).
By(2), replacing X^F by X changes neither derived Hom direction with
M_G. Thus it suffices to give the complete H0 table.

For E3, use RHom(E3,F3)=k^5[-2] and the known E3-to-G4 groups:

    dim Hom(E3,M_G)=3,
    dim Ext1(E3,M_G)=31,
    dim Ext2(E3,M_G)=35,
    RHom(M_G,E3)=0.                                      (4)

For YE_(l,w), write e=E_l and g=G_l. Then

    dim Hom(YE_(l,w),M_G)=g+3e,
    dim Ext1(YE_(l,w),M_G)=7+31e,
    dim Ext2(YE_(l,w),M_G)=35e,
    RHom(M_G,YE_(l,w))=0.                                (5)

There are no higher groups. For verification, RHom(W,M_G) has Hom
dimension g and Ext1 dimension7. The possible connecting map
Hom(E3^e,M_G)->Ext1(W,M_G) is zero: every map E3->M_G factors through
G4, whereas Ext1(W,G4)=0. The long exact sequence of
0->E3^e->YE->W->0 now gives(5).

All P65 cross groups are in degree0. The only nonzero outgoing target
from M_G is D0(P1), with Hom dimension7; this follows from(1) and the
corresponding outgoing F3 evaluation. Incoming Hom can be read from
the actual sequence(1). Equations(2), (4), and(5), together with this
kernel evaluation, specify both derived Hom directions with every
summand of H_EF.

In particular M_G removes the direct F4 coupling, but it does not yet
complete the E/F generator selforthogonally. Both degrees1 and2 in(4)
and(5) are real remaining constraints.

## 3. An ordinary move removes the degree-two E3 channel

Let E2 be the projective resolution of E at old vertices0,1,2. Its disk
cosyzygy is E3:

    0 -> E2 -> D_E=D0(P2^10) direct_sum D1(P1^3)
            -> E3 -> 0.                                 (6)

The E2 module is exceptional. Its resolution is minimal and all possible
chain homotopies would require maps from P1 to P2 or from P2 to P3,
which vanish. The old-line derived calculation gives its positive
self-Ext equal to that of E, hence zero.

The disk evaluation gives no positive Ext into M_G. From(4) and(6),

    Ext1(E2,M_G)=k^35,
    Ext^q(E2,M_G)=0 for q>=2,
    RHom(M_G,E2)=0.                                      (7)

For the reverse statement, both RHom(M_G,D_E) and RHom(M_G,E3) are
zero: the only outgoing disk target of M_G is D0(P1), which is absent
from D_E. Take the ordinary universal coextension

    0 -> M_G -> M2 -> E2^35 -> 0.                         (8)

The connecting map
Ext1(E3,E2^35)->Ext2(E3,M_G) is an isomorphism, by the dimension-shift
identification in(6). Consequently

    dim Hom(E3,M2)=3,
    dim Ext1(E3,M2)=31,
    Ext^q(E3,M2)=0 for q>=2.                             (9)

The new module M2 is again selforthogonal. The matrix action of
End(E2^35) spans Ext1(E2^35,M_G), so applying the two Hom sequences to
(8) proves this exactly as for(1); exceptionality of E2 and(7) remove
all higher terms. No finite-global-dimension assertion about its
isolated ordinary end ring is needed.

## 4. The next E3 coextension restores an F channel

Since E2 has first term P3^12 and F4 is the old-line injective at
vertex0,

    Hom(E2,F4)=k^12,  Ext^{>0}(E2,F4)=0,
    RHom(F4,E2)=0.

Together with(2), sequence(8) therefore gives

    Hom(M2,F4)=k^420,
    Ext^{>0}(M2,F4)=0,
    RHom(F4,M2)=0.                                      (10)

Every map in the420-dimensional space factors through the quotient
E2^35 in(8). Now use the full31-dimensional group in(9) to form the
ordinary universal coextension

    0 -> M2 -> M3 -> E3^31 -> 0.                         (11)

Its connecting map kills Ext1(E3,M2), so RHom(E3,M3) has only degree0.
However applying Hom(-,F4) gives

    Ext1(M3,F4)=k^155.                                  (12)

The possible boundary map k^420->k^(31*5) is zero, not an unspecified
rank. Indeed every map M2->F4 factors through E2^35, while the class
Ext1(E3,M2) projects to zero in Ext1(E3,E2^35): in the long exact
sequence of(8), the next map to Ext2(E3,M_G) is the isomorphism used
in(9). Thus(12) follows. In the reverse direction RHom(F4,M3)=0.

This gives a precise outcome for the two specified ordinary E moves:
they remove the E3-positive channel but restore155 positive extensions
towards the retained F4 summand. No selforthogonality of M3 or of the
full new collection is claimed. A simultaneous further replacement
must address those actual maps; neither the nonsemisimple corner(3)
nor the latest count proves nonexistence of an ordinary tilting
generator for the whole B0 preimage.

## 5. A finite obstruction to the immediate alternating extension repair

The concrete dimensions in(8) and(11) are

    dim E2=888, dim M2=33880, dim M3=71080.

The Hom sequences also give

    dim Hom(E3,M3)=3,
    dim Hom(M3,F4)=31*3+420=513.

Together with(12),

    chi(E3,M3)=3, chi(M3,F4)=358.

Now perform the proposed universal F-extension that kills all155
classes in(12):

    0 -> F4^155 -> M4 -> M3 -> 0.                         (13)

This is ordinary. It kills the positive Ext from M4 to F4, but it
cannot be the start of a successful completion using only further
ordinary extensions by E3 and F4. Define

    lambda(X)=2 chi(E3,X)+chi(X,F4).

Here chi(E3,F4)=3-5=-2, so lambda(E3)=0 and lambda(F4)=-3. Consequently

    lambda(M4)=2*3+358-3*155=-101.

Every object obtained from M4 by finitely many ordinary extensions whose
additional factors are copies of E3 and F4 still has strictly negative
lambda. On the other hand an ordinary object X satisfying both

    Ext^{>0}(E3,X)=0,  Ext^{>0}(X,F4)=0

has lambda(X)=2 dim Hom(E3,X)+dim Hom(X,F4)>=0. This is a contradiction.

Thus the specified E2/E3 coextensions followed by the full F universal
extension cannot be completed by more extensions with the same two
coefficients, regardless of their order or grouping. This is a finite
Euler obstruction to that actual extension family. It does not exclude
quotients, kernels, changes of the retained E/F generator, new coefficient
modules, or an arbitrary ordinary model of the full B0-preimage.

## Canonical implications

The new ordinary coefficient and coextensions move the final coupling
between the E and F blocks. The specified alternating extension family
is excluded by a strict Euler inequality; kernels, quotients and changed
generators remain outside that exclusion. Full-end-algebra eligibility
and a full original-block tilting generator remain unestablished here.

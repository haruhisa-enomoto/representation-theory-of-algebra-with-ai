# An ordinary F-extension and its retained degree-two defect

Date: 2026-10-10T05:51:29+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/cotilting_construction
Status: proved/agent for the ordinary modules, end-algebra eligibility and
Hom/Ext statements; not independently audited or owner-checked. The exact
arithmetic in section6 is the parent /root's constructing computation.

This note uses the actual M1, Z=Z1 and Y_W from
[ordinary cosyzygy construction](2026-10-10-051833-ordinary-cosyzygy-and-coupled-kernel-repair.md), and the trace-ideal
argument in [coupled end-algebra proof](2026-10-10-052351-coupled-kernel-end-algebra-and-complete-seed-survivors.md).

## 1. The ordinary exceptional coefficient

Let F3 be the staircase of the ordinary two-term inclusion

    Omega F -> P1

at old-line vertices0,1. Here Omega F=ker(P1->F) has dimension vector
(0,3,12), so dim F3=16*15+8*18=384. The actual quotient triangle gives
 a_C(F3)=F[3]. In what follows a subscript on F3 is part of its name,
not a cohomological degree.

There is a useful direct Hom calculation for these two-term modules.
For X=F,G, let N_X=(Omega X->P1), and use

    0 -> N_X -> D0(P1) -> X tensor j^4 -> 0.                  (1)

The derived Hom from D0(P1) to N_Y is zero: it is the vertex1 component
of Omega Y, which is zero. The derived Hom from X tensor j^4 to
D0(P1) is also zero, by the auxiliary simple-to-injective orthogonality.
Applying the two triangles yields

    RHom(N_X,N_Y) = RHom_A(X,Y).

Consequently F3 is exceptional, RHom(Z,F3)=0, and

    RHom(F3,Z)=k^7[-2].                                     (2)

For W=P_l tensor w with w in U15, the endpoint formula gives

    RHom(W,F3)=k[-1],  RHom(F3,W)=0.

Since Y_W fits0->Z^(G_l)->Y_W->W->0, equations(2) give the exact groups

    RHom(Y_W,F3)=k[-1],
    RHom(F3,Y_W)=k^(7 G_l)[-2].                             (3)

Thus the next ordinary universal extension exists, but the other
cross-Hom direction is not zero.

## 2. Actual universal extensions and their whole family

For each of the45 W, take the nonzero universal extension

    0 -> F3 -> T_W -> Y_W -> 0.                             (4)

This specifies a literal ordinary finite module: for instance it may
be formed by a projective presentation of Y_W and the representative
of its one-dimensional Ext1 into F3. Equivalently the right-mutation
cone is ordinary by (3). No inverse mutation or placement of a complex
in an ordinary module category is assumed.

Applying RHom(-,F3) gives RHom(T_W,F3)=0. Applying RHom(F3,-) gives

    Hom(F3,T_W)=k,
    Ext2(F3,T_W)=k^(7 G_l),

with all other positive groups zero. For two such extensions, first
use RHom(T_i,F3)=0 and then the defining triangle of T_i. Since the Y
family is selforthogonal, the result is

    Hom(T_i,T_j)=Hom(Y_i,Y_j),
    Ext2(T_i,T_j)=k^(7 G_(target coefficient)),              (5)

and all other positive degrees vanish. The isomorphism on Hom respects
composition, so End(direct_sum T_W) is the same finite-global-dimension
ordinary algebra as the Y-family's end algebra. The family is nevertheless
not selforthogonal; equation(5) is retained below.

## 3. Interaction with the old block and projective kernel words

The quotient F2=(M1)_F/Z^7 is the projective resolution of F at old
vertices0,1,2. Its disk cosyzygy is F3. The ordinary disk terms are
D0(P2^3) and D1(P1). Derived Hom from F3 to both is zero, by the
coefficient Hom(P1,P2)=0 and evaluation at the zero vertex2 of F3.
It follows that RHom(F3,F2)=k[-1].

The original extension0->Z^7->(M1)_F->F2->0 represents the complete
basis of Ext2(F,G). Its connecting map

    k = Ext1(F3,F2) -> Ext2(F3,Z^7)=k^49

is nonzero, hence injective. Therefore

    RHom(F3,(M1)_F)=k^48[-2].

For the E summand, the quotient of (M1)_E by five copies of (M1)_F is
the projective resolution of E at old vertices1,2,3. Its derived Hom
from F3 is zero: using(1), this is a shift of RHom_A(F,E)=0. Along with
(2), this proves the complete incoming row

    RHom(F3,M1)=k^(240,48,7)[-2].                           (6)

The reverse direction has no positive Ext. One way to see it is to
apply Hom(M1,-) first to Z^7->(M1)_F->F2 and then to the disk cosyzygy
of F2, using the established selforthogonality of H65^1. Its ordinary
Hom row is

    Hom(M1,F3)=(201,9,0).                                  (7)

Here is a direct dimension check. A map M1->F3 is determined by its
map from the old vertex1 term to P1, whose composite to F kills the
old differential. The dimensions are therefore Hom(X2,Omega F)
plus Hom(coker d,F). For the F summand these are9 and0. For the E
summand they are189 and12; its latter cokernel is an extension of five
F-summand cokernels by P3^12, and Hom from the F-summand cokernel to F
is zero. For Z both dimensions are zero.

The cross-Homs F3 with L_P=A tensor P65 have no positive degrees. In
one direction the incoming evaluation formula reads off the two terms
Omega F,P1; in the other direction the only nonzero target is D0(P1),
with its monic map from(1). Equivalently this follows from the disk
cosyzygy of F2 and the actual approximation by disks.

Use(4), (6), and the existing Y cross-Homs. It follows that

    Hom(T_W,M1)=Ext1(T_W,M1)=0,

while the map Ext2(Y_W,M1)->Ext2(T_W,M1) is injective. In particular the
old F contribution(5F_l,F_l,0) survives. The degree2-to-degree3 product
may affect the individual higher dimensions; none of the calculations
below assumes that product zero. The Euler characteristic is obtained
from the actual class [T_W]=[Y_W]+[F3]. In the reverse direction
M1->T_W has only degree0. Both directions between T_W and L_P also
have only degree0.

## 4. Finite global dimension of the full ordinary end algebra

Put

    H_F = M1 direct_sum L_P direct_sum F3 direct_sum all T_W.

The evaluation of all maps from F3 to a summand is monic: it is the
inclusion in(4), the inclusion F3->D0(P1), the identity on F3, or a
zero-domain map. Equation(6) gives zero Hom into M1. The other L_P
summands have zero incoming Hom from F3. As End(F3)=k, the associated
trace ideal in End(H_F) is a heredity ideal by the composition-injectivity
argument of the preceding note.

Moreover Ext1(X,F3)=0 for every summand X of H_F: this was proved above
for M1 and L_P, follows from exceptionality for F3, and follows from
RHom(T_W,F3)=0 for T_W. Consequently the ordinary heredity quotient is
the end algebra of the actual trace quotients. It replaces

    T_W by Y_W,
    D0(P1) by F4:=F tensor j^4,
    F3 by zero,

and leaves M1 and every other L_P summand unchanged.

The module F4 is an ordinary Hom-sink in this quotient. Its Hom to
L_P vanishes at a p factor. Its Hom to W vanishes at a u factor, and
its Hom to Z is zero by(1)-(2), so its Hom to Y is zero. For M1, the
old vertex0 terms are extensions of P3 copies by Omega G copies, and
Hom_A(F,P1)=Hom_A(F,P3)=0, hence Hom(F,Omega G)=0. Here Hom(F,P1)=0
follows because a nonzero composite P1->F->P1 would be a nonzero
scalar endomorphism of P1, splitting its proper projective quotient.
Finally End(F4)=k.

It remains to prove finite global dimension of

    End(M1 direct_sum (L_P minus D0(P1)) direct_sum all Y_W). (8)

Use exactly the Z-trace argument of the preceding note, now omitting
D0(P1). The Z-evaluations into M1 and Y are still monic; all others
are zero. The heredity quotient consists of E1,F2, the remaining P65
summands, and W. Its first three groups have the finite-global-dimension
end algebra R_base constructed in that note. There are no maps from
W into that generator, and End(W-family) has finite global dimension.
The quotient is triangular and has finite global dimension. Thus(8)
has finite global dimension. Reattaching the sink F4 and then the F3
heredity ideal proves finite global dimension of End(H_F) and its
opposite.

This is an ordinary end-algebra proof. It neither discards(5)-(6) nor
claims a fully faithful derived realization by H_F.

## 5. Exact complete matrix input

Order the244 summands as M1(3), L_P(195), F3(1), T(45). The class of F3
is the staircase with old terms(Omega F,P1,0,0,0), and [T_W]=[Y_W]+[F3].
The total module dimension is

    dim H_F=81388+46*384=99052.

Let D be the full Euler matrix computed from these ordinary module
classes over Gamma. Its conversion into the ordinary source-row Hom
matrix E is precisely:

* Set rows F3 and T, columns M1, to zero.
* Set the F3-to-T block to1 in all45 columns.
* In the T-to-T block subtract7G_l from every entry of a column whose
  target has coefficient P_l.
* Leave all other entries unchanged. The T-to-F3 block is already zero.

Equations(3), (5)-(7) prove all these corrections. The complete ordinary
mirror criteria retain all244 seed columns on both sides. In particular
the new F3 seed is retained.

## 6. Exact arithmetic and the next construction boundary

The parent /root's full rational calculation gives

    dim End(H_F)=201527,
    dim ordinary mirror=464431,
    number of mirror simples=487.

Its rank2 compressed numerical return is

    N=[[168,31],[-637,-117]],
    det N=91,
    characteristic polynomial t^2-51t+91.

The exact complete-seed computation gives

    (Q^2 W_first)_120=-299359,
    ((Q^R)^2 Z_first)_0=-153632830.

The parent owns `data/gorenstein-symmetry-counterexample/f3-extension-mirror-euler.json`
and the corresponding --f3-extension replay mode. Since N is invertible,
these nonzero coordinates certify permanent survival. Both regular
injective dimensions are infinite over Q.

The actual ordinary extension is useful, but adding it while retaining
M1 cannot remove its F-degree channel: the injection
Ext2(Y_W,M1)->Ext2(T_W,M1) proves the obstruction before any arithmetic.
Another repair must replace the relevant M1_F and M1_E summands, for
example through the actual Z-trace quotients F2,E1 and their ordinary
cosyzygies, or alter the retained Ext2(F,G) coupling. The current proof
does not decide that changed construction and does not justify repeating
unchanged F3 extensions.

## Canonical implications

The ordinary mirror is eligible but has two infinite regular injective
dimensions. Its exact matrix certificate and replay are in the
[F-stage manifest](../../../results/gorenstein-symmetry-counterexample/f-stage-mirror-euler.md).
No GSC refutation follows.

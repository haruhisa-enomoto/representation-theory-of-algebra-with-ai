# Actual replacement of the F block and its complete ordinary seed input

Date: 2026-10-10T05:51:29+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/cotilting_construction
Evidence: proved/agent; not independently audited or owner-checked.
No new QPA computation is used. Arithmetic of complete regular seeds is
assigned to the parent /root and will be recorded separately.

## 1. Change the block before forming another extension

Keep Gamma=A25 tensor H^4 and the families P65,U15 of the
[ordinary cosyzygy note](2026-10-10-051833-ordinary-cosyzygy-and-coupled-kernel-repair.md)
and the [coupled end-algebra proof](2026-10-10-052351-coupled-kernel-end-algebra-and-complete-seed-survivors.md). Write L_P=A tensor P65 and W_(l,w)=P_l tensor w. Let Z=Z1 be the
two-term module(Omega G->P1). Its actual trace quotients are

    F2=(M1)_F/Z^7,
    E1=(M1)_E/Z^35,
    G4=G tensor j^4=D0(P1)/Z.

Here F2 is the projective resolution of F at old-line vertices0,1,2.
The ordinary E1 has projective terms

    (P3^15, P2^15 direct_sum P3^12,
     P1^5 direct_sum P2^10, P1^3, 0).                       (1)

Its differentials are the actual quotient differentials of the fixed
universal-extension complex, not arbitrary matrices with these sizes.
There is an actual degreewise split short exact sequence

    0 -> F2^5 -> E1 -> Eres1 -> 0,                         (2)

where Eres1 is the projective resolution of E at old vertices1,2,3.

The ordinary module

    E1 direct_sum F2 direct_sum G4 direct_sum L_P           (3)

is selforthogonal and generates the same admissible category as H65.
Indeed left mutation through Z gives the selforthogonal trace-quotient
family, in which D0(P1) has become G4. Reattaching D0(P1) creates no
positive Ext: maps from M1 to D0(P1) restrict surjectively to its Z-trace,
since the P1 components at vertex1 already supply all restrictions.
The reverse direction is evaluation at the vertex0 terms P3^15,P3^3,
whose positive Ext with coefficient P1 vanishes. Both cross directions
of G4 and D0(P1) have no positive Ext. Finally Z is recovered from
0->Z->D0(P1)->G4->0, and M1 is recovered from its trace sequences. This
proves both selforthogonality and equality of the generated category.
Its ordinary end algebra therefore has finite global dimension.

In(3), G4 has no ordinary or derived maps to any other summand. The
vanishing into E1,F2 follows from the trace triangles and evaluation
at their vertex0 terms; into L_P it follows from Hom(j,p)=0 at the
first p. Consequently removing G4 leaves a selforthogonal generator
whose ordinary end algebra still has finite global dimension, by the
triangular homological quotient.

## 2. Ordinary cosyzygies of the remaining two summands

Take the standard disk inclusions of F2 and E1. Their first differentials
are monic, so these are actual monomorphisms of ordinary modules. Put

    V = coker(F2 -> D0(P2^3) direct_sum D1(P1)),
    U = coker(E1 -> D0(P2^15 direct_sum P3^12)
                        direct_sum D1(P1^5 direct_sum P2^10)
                        direct_sum D2(P1^3)).              (4)

Thus V=F3=(Omega F->P1). The exact functorial quotient construction
applied to(2) gives

    0 -> V^5 -> U -> Eres2 -> 0,                           (5)

where Eres2 is the projective resolution of E at old vertices0,1,2.
All maps are obtained from the already specified source maps by ordinary
cokernels. The old vertex0 term of U is isomorphic as an A-module to

    (Omega F)^5 direct_sum P3^12,                          (6)

because the quotient P3^12 is projective. No canonical splitting of(6)
is needed for the construction.

The disk sequences in(4) are add(L_P)-split. The right approximation is
selforthogonality of L_P with E1,F2. The left approximation follows from
the old-line evaluation description of maps into the first-p-word
family: all those maps factor through the specified disk maps. Hence
U direct_sum V direct_sum L_P is selforthogonal and its end algebra has
finite global dimension (also obtained by the explicit two-term tilting
complex for these split sequences).

The source dimensions are

    dim U = 16*87 + 8*150 + 4*54 = 2808,
    dim V = 16*15 + 8*18 = 384,
    dim G4 = 16*7 = 112.                                  (7)

Under a_C their images are the shift of the E/F quotient block and G[4].
Unlike merely adding V to the old M1, this step actually replaces the
summands against which the incoming F-extension is tested.

## 3. The universal extensions now remove the F channel

For each W=P_l tensor w in the45-member U15 family, take

    0 -> V -> YF_W -> W -> 0.                             (8)

The class is the basis of Ext1(W,V)=k, obtained from the fixed projective
cover P1->F and the nonzero auxiliary map w->j^4. It can be formed by the
same literal pullback recipe as the G-extension, now with F in place of
G. In particular YF_W is an ordinary module and [YF_W]=[W]+[V].

The reverse derived Hom RHom(V,W) is zero. Hence this exceptional
mutation is fully faithful on the W-family, and the45 YF_W form a
selforthogonal family with the same ordinary end algebra as the W-family.
This end algebra has finite global dimension.

The actual inclusion V^5->U in(5) gives all maps V->U. To see there are
no further maps in any degree, use the two-term presentation of V and
the projective resolution Eres2: RHom(V,Eres2) is a shift of
RHom_A(F,E)=0. Thus

    RHom(V,(U,V))=(k^5,k)

in degree0. On the other hand the endpoint formula gives

    Ext1(W,(U,V))=(k^5,k),
    Ext2(W,U)=k^(E_l),

with other positive groups zero, where E=(3,2,1). The connecting map
from(8) is the isomorphism induced by the five actual inclusions in(5).
It follows that

    Hom(YF_W,U)=Ext1(YF_W,U)=0,
    Ext2(YF_W,U)=k^(E_l),
    RHom(YF_W,V)=0.                                       (9)

The whole F-degree channel has therefore been removed. The incoming E
channel is retained. In the reverse direction U,V->YF has only degree0:
U,V have zero derived Hom into W and no positive Ext into V. Both cross
directions between YF and L_P have only degree0, by(8).

## 4. Retain the coupling to G explicitly

Although G4 has no outgoing derived Hom to U,V,L_P,YF, there are new
incoming extensions. A target G tensor j^4 is the old-line injective
at vertex0, so

    RHom_Gamma(X,G4)=RHom_A(X_0,G)

for these old-line modules. From(6), Hom(Omega F,G)=k and
Ext1(Omega F,G)=Ext2(F,G)=k^7. Therefore

    Hom(U,G4)=k^53,       Ext1(U,G4)=k^35,
    Hom(V,G4)=k,         Ext1(V,G4)=k^7.                    (10)

All higher degrees in(10) vanish. Applying Hom(-,G4) to(8), and using
RHom(W,G4)=Hom_A(P_l,G), gives

    dim Hom(YF_W,G4)=G_l+1,
    Ext1(YF_W,G4)=k^7,                                    (11)

with no further positive groups. These are precisely the F-to-G
extensions that would be lost by treating the replacement as a blockwise
orthogonal operation. They are part of the ordinary input below.

## 5. Finite global dimension of the full ordinary end algebra

Let

    H_new = U direct_sum V direct_sum G4 direct_sum L_P
                          direct_sum all YF_W.             (12)

First omit G4. The V-trace evaluation is monic into every summand:
it is V^5->U, V->YF_W, the identity on V, the unique map V->D0(P1),
or a zero-domain map. There are no other L_P targets. The corner End(V)
is k. All Ext1(X,V) vanish, by selforthogonality of U,V,L_P and by
RHom(YF,V)=0. The corresponding ideal is therefore a heredity ideal,
and its ordinary quotient is obtained by taking the actual trace
quotients:

    U -> Eres2,
    YF_W -> W,
    D0(P1) -> F4:=F tensor j^4,
    V -> 0.

The same trace construction on U direct_sum V direct_sum L_P alone
starts with a finite-global-dimension end algebra. Its quotient has
finite global dimension; removing the sink F4 leaves

    End(Eres2 direct_sum (L_P minus D0(P1)))

of finite global dimension. Restoring the W-family is a triangular
extension: W has no ordinary maps to Eres2 (its incoming cohomology is
in degree2) or to L_P. Its own end algebra has finite global dimension.
Reattach the sink F4 and then the V-heredity ideal. This proves finite
global dimension before G4 is added.

Finally G4 is an ordinary Hom-sink, its corner is k, and its outgoing
Hom to every other summand of(12) is zero. Adding it is another
triangular extension. Thus End(H_new) and its opposite have finite
global dimension, even though(9)-(11) make H_new nonselforthogonal.

The full ambient thick category is unchanged from the80-word preimage:
(8) recovers W, (4) recovers E1,F2, the disk/G4 sequence recovers Z, and
the original trace sequences recover M1. This statement does not claim
an equivalence of the full ordinary end rings or inflated mirrors.

## 6. Exact ordinary matrix input, with all243 seed columns

Order the summands as (U,V,G4), L_P(195), YF(45). Their class columns are
specified by(1), (4), and(8). The total dimension is

    dim H_new = 2808+384+112 + 25*1215 + 25*65+45*384
              = 52584.

There are243 indecomposable summands and the inflated mirror has486
simples. For its complete test, form the full Euler matrix from these
classes over Gamma. The only corrections to obtain the ordinary
source-row Hom matrix are:

* Set the YF-to-U entries to0; their Euler value is E_l.
* Add35 to the U-to-G4 entry and7 to the V-to-G4 entry.
* Add7 to every YF-to-G4 entry.

All other entries equal their Euler characteristics. In particular
YF-to-V is zero and the YF diagonal block is its actual selforthogonal
ordinary end matrix. Equations(9)-(11) prove that these are exactly the
higher-Ext corrections. The full243-column forward and reverse regular
seeds, including all YF and kernel summands, must be retained.

At the time of writing this construction proof, the parent owns the
complete exact arithmetic step. No finite regular side is inferred from
the removal of the F channel alone: the residual E channel and the
explicit incoming G-extensions remain in the input.

## 7. Parent's exact complete-seed result

The parent /root completed the rational arithmetic on the full input:

    dim End(H_new)=66465,
    dim ordinary mirror=236433,
    number of mirror simples=486.

The numerical return has rank2, with compressed image matrix

    N=[[-117,-637],[31,168]],
    det N=91,
    characteristic polynomial t^2-51t+91.

The full243-column seed computation gives

    (Q^2 W_first)_120=-27436,
    ((Q^R)^2 Z_first)_0=736577361.

Since N is invertible these certify permanent numerical survival, so
both regular injective dimensions are infinite over Q. This construction
has removed the incoming F channel from the block, but its retained
F-to-G extensions still yield a nonzero invertible numerical component.
The parent owns the exact certificate and replay program. This is a
constructing arithmetic result, not an independent audit of this note.

## Canonical implications

The ordinary mirror is eligible but has two infinite regular injective
dimensions. Its exact matrix certificate and replay are in the
[F-stage manifest](../../../results/gorenstein-symmetry-counterexample/f-stage-mirror-euler.md).
No GSC refutation follows.

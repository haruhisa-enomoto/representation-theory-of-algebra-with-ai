# Activating the h2 radical creates one actual incoming operator per coefficient object

Date: 2026-10-24T20:24:53+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, parameter search, or independent audit is used.

The parent proposed the specific added tensor map below. This note constructs
it on the fixed R-projective cover P(E), derives the full incoming operator
space, and proves that the new basic adjunction still has determinant -1.
The homological continuation belongs to `/root/graded_realization`; the
existence of the new operators is not a finite-global-dimension inference.

## 1. Fixed source and the added tensor map

Use every map and convention of `2026-10-24-201639-a-compatible-evaluation-action-on-the-projective-cover-of-the-extension.md`.
In particular

    P=P1_p plus P1_q plus P0_h --pi--> E,
    Omega=ker pi=D plus iota(Irow) plus S2^3,
    D=span(hJ0,hb,hba',c0),
    c0=(-z_12(1),c,-haa'),
    d0=(-z_12(y),d,0),
    iota(j)=(-xj,j,0).

The three terminal simple summands are hac,had,d0. The old evaluation
kernel has terminal coordinates C(r),D(s), r,s in T, and

    E tensor M=A_p plus C,
    C=(A_q plus F)/span{(xv,-tau(v)),(yv,0)},
    F=Q_a tensor M.

The previously fixed epimorphism nu1:A_p plus C->Omega is the constructing
input. Define an additional map delta on the q-A and F terms by

    delta_q(C(r))=r_x iota(z_2),
    delta_q=0 on every other old-kernel coordinate and on all buffers,
    delta_F:S2_C in F -> k iota(z_2) by the identity,
    delta_F=0 on every other actual F summand.                  (1)

Here z=xy, the subscript 2 denotes vertex 2, and S2_C is the class
of the free old kernel generator C(1) in the identity-chain tensor F.
Thus iota(z_2)=(0,q z_12(z),0) is an actual terminal simple vector.
Both maps in (1) are R-linear: the C(x) coordinate is one of the terminal
simple quotient coordinates of K, and S2_C is the displayed direct
simple summand of F.

They descend to C. The strict left-T action sends C(r) to C(xr) or C(yr).
Since (xr)_x=epsilon(r) and (yr)_x=0,

    delta_q(xv)=delta_F(tau(v)),   delta_q(yv)=0.

On all other coordinates both sides are zero. These are exactly the two
relation types defining C. Set

    nu2=nu1+delta,
    w m = inclusion_Omega(nu2(pi(w) tensor m)).                  (2)

This is an actual B action on P. It is still onto Omega: the explicit
surjectivity preimages in A_p are unchanged, and the old q coefficient
vectors supplying iota(yT) have zero delta_q. Hence WM=Omega and W/WM=E
for W=(P,nu2). Its ordinary R-module is projective of dimension 51.

The added action sends the h2 radical to a nonzero vector. For an
evaluation with value C(1), both ha and haa' act by iota(z_2). The
relation qc-p z_12(1)-haa'=c0 remains annihilated, as it must because
c0 belongs to Omega. Thus this operation changes the hypothesis that
h2's entire radical is annihilated.

## 2. Exact annihilator and quotient representation

The exact annihilator is

    ann_M W = J1_p plus J1_q plus D plus k(hac) plus k(had) plus k d0.
                                                               (3)

Its dimension is 24+15+3=42. The quotient has dimension vector (1,3,5).
Choose its basis

    vertex 0: h,
    vertex 1: p,q,ha,
    vertex 2: pa',pc,pd,qa',haa'.                              (4)

All coefficient-ideal actions vanish in this quotient. The directed
maps are the natural ones, with qc=haa', qd=0, hb=0, and hac=had=0.

For exactness of (3), evaluations at C(1) and its x,y translates detect
p and the three p paths through c0,hac,had. Old free coefficient values
detect q and qa' through iota(yj). The added map detects ha and haa'
through iota(z_2); the old top map still detects h. At vertex 2 the
only new relation among the directed vectors is qc=haa' modulo the
coefficient row, exactly represented by c0. The displayed coefficient
rows and three simple summands are killed. This proves both (3) and
(4) directly from the fixed action, without comparing annihilator
dimensions alone.

## 3. All possible incoming operators

For a balanced F_i, any B-map F_i->W induces an R-map from X_i to the
quotient (4). Write Q_i=T/I,T/I^2,T,T,T for its vertex-1 and vertex-2
coefficient spaces. The identity a' in X_i determines its vertex-2 map
from its vertex-1 map. The independent pc and pd directions first force
its p coefficient to vanish. Thus it has the form

    d_1(v)=mu(v)q+eta(v)ha.

The c and d equations are precisely

    mu(v)=eta(vx),      eta(vy)=0.                (5)

The vertex-0 map is then forced by the a equation. It is the restriction
of eta to the image of I, and vanishes on the kernel of that a map.
For Q_1 only eta(1) is available. For Q_2 and the three copies of T,
the possible functionals eta are spanned by augmentation and the x
coordinate functional.

The x-coordinate is incompatible with evaluation. Test a free old
coefficient value j=z_11(1). The ha contribution to this evaluation is
zero, because (1) selects only the C summand. The q contribution must
have q-J1 component eta(x) yj. Projection from (3) to J1_q is an actual
R-direct projection. Its composite from the first U_i kills U_i Jc,
whereas the source vector j lies in U_i Jc. Since yj is nonzero,
eta(x)=0. Therefore every incoming operator is a scalar multiple of

    d_1(1)=ha,    d_2(1)=haa',
    d_1(I)=d_2(I)=0,    d_0=0.                   (6)

This proves the upper bound of one operator dimension for every i.
It does not yet infer that (6) lifts.

## 4. An actual lift for every i

Define f_i:F_i=U_i(first) plus O_i(second)->W as follows:

    first old P1 generator e1 |-> iota(-y_1),
    second old P1 generator e1 |-> ha,
    every old I tensor P0 coordinate and every first buffer |-> 0.       (7)

The two R-maps descend through all five source quotients. They kill
I U and the directed leaf spaces; the first component in fact factors
through U_1. Its image lies in the annihilated iota(Irow). It sends
C(1) to iota(z_2), because (-y)x=z, and sends D(1) to zero.

For B-linearity it suffices to compare evaluation on the old generators.
On the second old P1 generator, the first map in (7), applied to an
evaluation value a in A, extracts exactly the C(1) scalar coefficient
and returns that multiple of iota(z_2). This equals the action of ha
by (1). On the old I tensor P0 coordinates, the second map is zero.
A T-linear map from I to a free T orbit has radical image, so evaluation
on these coordinates has zero C(1) scalar coefficient; the first map
therefore gives zero as well. R-bilinearity gives all other cases.
Thus f_i is an actual B-map lifting (6).

Every map with zero induced operator has image in (3), and every map
F_i->ann_M W is of this type. Consequently there is an exact split
vector-space description

    Hom_B(F_i,W)=Hom_B(F_i,ann_M W) plus k f_i.    (8)

The splitting is the displayed actual map (7), not a dimension guess.
Inflated G16 summands have all their maps into the annihilator.

## 5. The actual orientation and basicness

The ordinary module D in (3) has dimension vector (4,5,6) and

    h(Y,D)=0, h(Z,D)=1, h(J,D)=3, h(X,D)=4.

Indeed the a map is injective at vertex 0, and the latter three sources
have coefficient-row images; their a' identity excludes the extra c0
terminal direction, while their coefficient-ideal annihilation excludes
hb. The inflated alpha formula gives

    alpha(D)=4-5+2-9+8=0.

Thus alpha(ann_M W)=2. The coefficients of the five F_i in the primitive
left Cartan kernel are (-2,3,-6,4,0), by the parent's fixed G16 calculation.
The five actual new operators in (8) contribute their sum -1. Therefore

    alpha(W)=2+(-2+3-6+4+0)=1.

Since WM=Omega and W/WM=E, every outgoing map to an inflated target factors
through E. Hence beta(W)=beta(E)=1.

Basicness follows exactly from the actual quotient E: a B-direct summand
with zero M-quotient must be zero, and the kernel of End_B(W)->End_R(E)
is square-zero. The latter image is a unital subalgebra of the split
local algebra End_R(E). Thus W is split indecomposable. It is distinct
from the G16 summands by its nonzero action and dimension 51. Consequently

    End_B(G16 plus W) is split basic with seventeen simples,
    det Cartan End_B(G16 plus W)=-1.

No full outgoing Cartan row or endomorphism-algebra dimension is asserted.
The two exact pairings and actual basicness suffice for this determinant.

## 6. The composite needed for the separate kernel continuation

Let eta:E->R0 be the original extension quotient. Every new operator
f_i in (7) has eta pi f_i=0: its first component lies in Omega and its
second lies in the h2 chain. Moreover

    eta pi(ann_M W) is contained in J0.

The D and terminal-simple components have zero image, and the two
coefficient rows map into J0. Therefore every G16->W map has composite
into R0 with coefficient-row image, even though (8) contains genuine
nonzero operators. This is the precise handoff to the separately assigned
kernel proof. It is stronger than recording the operator dimensions,
and different from the earlier zero-operator premise. No recurrence is
independently proved or audited in this note.

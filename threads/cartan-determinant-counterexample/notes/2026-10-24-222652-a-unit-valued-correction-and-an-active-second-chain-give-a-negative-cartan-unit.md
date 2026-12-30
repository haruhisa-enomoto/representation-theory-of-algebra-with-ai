# A T-unit attachment requires an active second-chain channel

Date: 2026-10-24T22:26:52+09:00
Agent: /root/geometric_orientation

The unit correction and outgoing counts were supplied by /root. The actual host and annihilator are the construction of /root/field_reductions.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, scan, canonical edit, or Git operation is used.

The initial p-only action is well-defined, but its proposed incoming maps
fail on evaluation at y in I. This note repairs that equation by activating
q and h2. The earlier tentative annihilator and operator pattern are not
used. The host and ordinary-annihilator Hom proof are the separate
constructing contribution of `/root/field_reductions` in
`2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md`.

## 1. Ordinary source and quotient

Keep right modules over the exterior source R, with
T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T and z=xy. Put

    Hbar=J1_T plus Z_g,  g z_1j(t)=xt, gc=gd=0,
    H0=Hbar plus L2,     L2=P0/(J0,kac,kad).

Push out the fixed presentation of R0=rad P0, with kernel
L0=J1 plus S2_c plus S2_d, along J1->J1_T by identity,
c->haa' in L2, d->0. The resulting R-module W has

    0 -> H0 -> W -> R0 -> 0,
    q z_1j(t)=p z_1j(xt)+t_j,
    qc=p z_12(1)+haa', qd=p z_12(y).              (1)

Its basis is

    vertex0: p_0(T), T_0, h;
    vertex1: p_1(T), T_1, g,ha,hb,p,q;
    vertex2: p_2(T), T_2, g',haa',hba',pa',pc,pd,qa'.

Thus dimvec W=(9,13,15), dim W=37. The following actual submodule
N<=H0 has dimension vector (2,4,6):

    N0=xT,
    N1=xT plus kg plus k hb,
    N2=T plus kg' plus k hba'.                    (2)

Closure follows from the coefficient-row transports and gJ(t)=xt.
The quotient Etr=W/N has first chain Jtr=(T/xT,T/xT,0), second
chain Q_a, and dimension25. Equivalently it is the pushout of L0
to Jtr plus Q_a using the coefficient quotient, c->h2_2,d->0.
It is not the earlier quotient E or E_y.

## 2. Tensor presentation and the p map

Write A=K_old plus X^3 and M=Hom_T(X,A). Since J1->Jtr is onto
and the coefficient entries in L0->P1^2 tensor to zero, the whole
inclusion-induced Jtr channel is killed. The actual tensor is

    Etr tensor_R M=A_p direct_sum C,
    C=(A_q direct_sum F)/span{(xv,-tau(v)),(yv,0):v in A},
    F=Hom_T(I,A)/{i->ixv+iyw:v,w in A}.           (3)

These are the same tensor relations as before, now derived for Etr.
On U=(I tensor P0) plus P1 define an R-map a4 to Hbar by

    old P1 generator ->g,
    P0_y generator ->1_T at vertex0,
    P0_x,P0_z generators ->0.                    (4)

Extend it by zero on the buffers. Its restriction nu_p:A->N is

    old z_1j(t)->xt_j,
    C(r)->r_y x_2,
    D(s)->-epsilon(s)1_T,2+s_y y_2,
    I tensor J0, B(v),B'(v), buffers ->0.         (5)

Here C(1)=c-x tensor aa', D(1)=d-y tensor aa', and for radical
parameters C(r)=r tensor ac-rx tensor aa',
D(s)=s tensor ad-sy tensor aa'. R-linearity of (5) follows by
restriction of (4), not by treating all terminal vectors as simple.
In particular

    nu_p(xA)=nu_p(zA)=0,
    nu_p(y C(1))=x_2, nu_p(y D(1))=y_2.           (6)

The two nonzero values in (6) refute the proposed incoming map with
second P0_y sent to zero. They also show that pd is active.

## 3. The required q and h2 maps

Define an R-map nu_q:A->N by

    C(r)->r_x x_2, D(s)->s_x y_2,
    all other coordinates ->0.                  (7)

Its targets are terminal simples. The coefficient products of C,D
enter I tensor J0, which (7) kills; all B products enter that killed
part as well. The remaining arrow equations are zero. Thus it is
indeed R-linear.

Define

    nu_h:F->N, [f:I->A] |-> a4(f(y)).             (8)

This is R-linear and descends: evaluating a denominator at y gives
yxv+yyw=-zv, killed by (6). Its image lies in span{x_2,y_2}.
On a free left-T terminal orbit it reads the y coefficient; on the
nonfree I tensor Z directions and the buffers a4 is zero. One has

    nu_q(xv)=nu_h(tau(v))=nu_p(yv),
    nu_q(yv)=0.                                  (9)

On the free terminal generators C(1),D(1), the first equality reads
x_2=x_2 and y_2=y_2. All other orbit types give zero. Thus (7),(8)
induce an actual C->N in (3).

Set L=Hom_k(Z,N), B_N=R semidirect(M plus L), and replace every
coefficient object by F_i^N=F_i plus N_first, evaluated through
O_i->X_i->Z. On W use (5),(7),(8) for old M, and evaluation through
the p-chain map Etr->Z for L. The maps take values in N and kill N,
so all ideal products act zero. New evaluation is onto N. Hence

    W(M plus L)=N, W/N=Etr.                       (10)

This is an actual ordinary algebra/module construction. The q and h2
actions are essential, rather than optional corrections to a p-only map.

## 4. Correct annihilator

Put beta=nu_p composed with left y. The actions on p,q,ha at vertex1
are nu_p,nu_q,beta. They are independent: a free coefficient value
detects nu_p; C(x) detects nu_q; C(1) then detects beta. At vertex0,
the map I->T C(1), i->C(i), detects h. At vertex2 the actions on
pa',qa',pd are the same three independent maps. The action of haa'
equals that of pd. The vector pc is killed by nu_p(xA)=0.

Consequently the exact annihilator is the actual direct sum

    V=J1_p plus Hbar plus Z_b plus S2_pc plus S2_(pd-haa'),
    dimvec V=(8,10,12).                           (11)

Both displayed simple vectors are annihilated by rad R. The coefficient
annihilator inside V is J1_p plus J1_T plus Z_b plus S2^2; g,g' are
excluded by their nonzero coefficient action. The a map of V0 is
injective, and the elementary row counts give

    h(Y,V)=0, h(Z,V)=3, h(J,V)=7, h(X,V)=9.        (12)

The action quotient W/V has vertex spaces (k h,I,I). Identify its
vertex1 p,q,ha with x,-y,z. Then qc=ha, pd=ha, a(h)=ha, and a'
is the identity. This identifies the whole quotient representation.

## 5. Complete incoming operators

A map F_i^N->W induces X_i->W/V. At vertex1 its parameter is
A p+B q+C ha. Only the ha direction is available for i=1; all three
are ordinary R-map directions for i=2,3,4,5. New evaluation forces
the appended N map to be A times inclusion. If the quotient map is
zero, the whole map is exactly an ordinary map
D_i=O_i plus X_i plus S2^(b_i)->V.

Let w,v_x,v_y be the images of the first old P1,P0_x,P0_y generators
after precomposition by U. They lie in V. The free coefficient test
forces the g coefficient of w to be A. Write s,s_x,s_y for their
respective T-row coordinates. The C(1) equation is

    s x-s_x=C x.                                 (13)

Thus s_x has zero constant coefficient. The D(x) equation requires
s_x y=B y; when D(x) is killed in the source quotient it immediately
requires B y=0 instead. Since a radical s_x has y product in kz,
B=0 in every case. This includes all possible correction maps.
The tempting q lift P0_x->1_T fails already at C(1), whose image
would be -1_T.

The D(1) equation is

    s y-s_y=-A 1_T+C y.                          (14)

Hence the constant coefficient of s_y is A. For i=1 the P0_y
quotient Y forces v_y a=0, hence v_y=0 by injectivity on V0 and A=0.
For i=2,5 the Axy relation y ad=0 forces s_y y=0 and again A=0.

The ha direction lifts for every i by

    first old P1 ->1_T, second old P1 ->ha,
    all other old coordinates and appended N ->0.             (15)

The first restriction takes C(1),D(1) to x_2,y_2 and kills every
radical terminal parameter, exactly beta. On I inputs the free-orbit
values are radical and beta kills them; the nonfree directions are
also killed. This verifies old evaluation on every source component.
New evaluation is zero on both sides.

The p direction lifts for i=3,4 by

    first map a4, all first buffers ->0,
    second old P1 ->p, second P0_y ->h,
    other second coordinates ->0, appended N ->N.              (16)

The first map descends through U3 since its killed terminal relations
are C(z),D(z); it certainly descends through U4. The second map
descends because h ac=h ad=0. For input y in I, compatibility is
exactly (8). Inputs x,z give zero: on a free T target, every map
from I has the form i->it and a4 kills xA,zA; the other orbit types
are killed directly. The free vertex1 and vertex2 inputs give (5).
New evaluation matches by the identity on N. Thus (16) is B-linear.

These equations prove the complete classification

    Hom_B(F_i^N,W)=Hom_R(D_i,V) plus k f_ha       (i=1,2,5),
    Hom_B(F_i^N,W)=Hom_R(D_i,V) plus k f_ha plus k f_p (i=3,4).

The exact operator dimensions are (1,1,2,2,1). The earlier tentative
pattern (0,0,1,1,0) is not a statement about this repaired action.

## 6. Basicness and orientation

The changed quotient Etr is split indecomposable. Write the top matrix
of an endomorphism as f(p)=a p+b q+lower terms,
f(q)=c p+d q+lower terms. At vertex2, Jtr vanishes, so
qJ2(t)=pJ2(xt) forces c=0,d=a. The qc equation forces the h2 top
coefficient to be a. If r' is the p-coefficient correction in f(q)
and r the p-coefficient correction in f(h2), that equation also gives
r=r'x-bx. The qd equation gives r'y=bz, hence epsilon(r')=0.
The relation h2 ad=0 gives ry=0, so -bz=0 and b=0. Thus all three
projective-cover top generators have the same scalar. The zero-top
endomorphisms form a nilpotent ideal by the radical filtration.
Therefore End_R(Etr) is local with residue Q.

By (10), End_B(W)->End_R(Etr) has square-zero kernel and unital image.
It is consequently split local as well. W is distinct from the
inflated generators by its action and from the five F_i^N by dimension.
Together with the separately constructed host basicness, this gives
a basic seventeen-object endomorphism source.

The parent's exact host arithmetic and the ordinary Hom proof in the
cited note of `/root/field_reductions` give cofactor one and primitive
left nullvector

    l37=(1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2).

Its coefficient entries are all zero. Therefore (11),(12) give

    l37 u_W=8-10+2*3-3*7+2*9=1.                 (17)

For outgoing maps into P0,P1,X, target a' is injective, so Jtr maps
zero. The remaining relations give the parent's exact counts (7,6,6),
with h(Etr,S2)=0. Thus beta(W)=beta(Etr)=7-12+6=1.
The actual border determinant is -1 once the cited host proof is
included; no earlier host cofactor is reused.

## 7. Homological handoff

The actual first-projective correction in (16) maps to the T-row unit
at vertex0. It therefore changes the premise of the previous P0-head
projection return. It simultaneously activates the entire h2 chain,
and the corrected annihilator is (11), not the earlier proposal.

The homological input is precisely (5),(7),(8),(15),(16). Since q is
active, the safe first map to R0 uses P1^2 plus W; the old P1 plus W
map is not presumed full. No global-dimension or completed-resolution
conclusion is made here. The separate kernel construction is assigned
to `/root/graded_realization`.

The outgoing parameter derivation is supplied in [the constructing calculation](2026-10-24-222652-outgoing-maps-from-the-truncated-quotient-and-its-chain-extension.md).

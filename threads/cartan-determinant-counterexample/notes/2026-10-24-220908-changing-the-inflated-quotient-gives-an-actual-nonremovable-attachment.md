# Changing the inflated quotient gives a nonremovable attachment

Date: 2026-10-24T22:09:08+09:00
Agent: /root/geometric_orientation

The quotient and amalgam construction, and the ordinary incoming Hom counts, were supplied by /root. Host arithmetic is the construction of /root/field_reductions.
Status: `proved/agent`, over Q, without independent audit or owner check.
No computation, parameter search, canonical edit, or Git operation is used.

The exact enlarged-host Hom matrix is a constructing input of
`/root/field_reductions` in
`2026-10-24-220908-the-augmentation-ideal-evaluation-host-has-a-changed-left-cartan-kernel.md`, SHA256
`c2fe50e6b152690757115dfcb17b911e8db10df8494126c935324584a9c54771`.
The parent supplies the ordinary incoming Hom counts used in Section 7.
This note constructs the changed quotient, action, complete incoming
operators and an attachment which cannot be removed through the ideal
image or any object of the actual generator. The separate kernel
construction of `/root/graded_realization` nevertheless finds a radical
return. Nonremovability of this attachment is not a claim of finite
global dimension.

## 1. The changed inflated quotient

Use right modules over the fixed exterior source R. Put

    T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy,
    Q=Q_a, J_y=(T/xT,T/xT,T/xT), R0=rad P0.

The a and a' maps of a coefficient row are identities; its c,d maps
are right multiplication by x,y. The coefficient ideal Jc acts zero
on these rows. Write u_j,y_j for the basis of J_y at each vertex.

Let E_y be the ordinary R-module underlying the earlier partial
deaugmentation W_y, now inflated with zero evaluation action. It is
the pushout of the fixed kernel

    L0=J1 plus S2_c plus S2_d -> P1_p plus P1_q -> R0

along the coefficient quotient J1->J_y, c->h2_2 in Q_h2, d->0.
Thus

    0 -> J_y plus Q_h2 -> E_y -> R0 -> 0,
    dimvec E_y=(7,9,11), dim E_y=27,

with relations

    q z_1j(t)=p z_1j(xt)+u_j(t mod xT),
    qc=p z_12(1)+h2_2,   qd=p z_12(y).           (1)

These are the ordinary-module formulas in the earlier
`2026-10-24-202453-partial-deaugmentation-gives-a-one-channel-negative-unit-source.md`;
its old evaluation action is not retained here.

The changed quotient has a genuine map X->J_y->E_y with unit
coefficient parameter. In particular it sends y at vertex 0 of X
to y_0 in J_y. That direction was absent from the augmented quotient E.
There is an important distinction between X and its truncation J:
Hom(X,J1)->Hom(X,J_y) is onto, whereas Hom(J,J1)->Hom(J,J_y)
has image only the parameter line ky. The unit map J->J_y does not
lift to J1. Indeed maps from J to a regular T row have parameters in I,
and their images in T/xT lie in ky. The later attachment uses this
truncated direction, not merely the existence of an X map.

## 2. Its actual old tensor presentation

Keep A=K_old plus X^3 and M=Hom_T(X,A). The previously constructed
identity-chain tensor is F=Q tensor_R M, with restriction tau:A->F.
Tensoring the pushout defining E_y gives

    E_y tensor_R M=A_p direct_sum C,
    C=(A_q direct_sum F)/span{(xv,-tau(v)),(yv,0):v in A}.       (2)

Here is why changing E to E_y does not change this presentation.
The J1 component of L0 enters the projective source by coefficient
maps. These tensor to zero because the left coefficient ideal kills M.
The map J1->J_y is onto, so its tensor is onto J_y tensor M.
Consequently the entire inclusion-induced J_y tensor image is killed
in E_y tensor M. The c and d components give exactly the two relations
in (2), as before. In particular the new y_h1 submodule does not acquire
an old M action merely because the inflated quotient changed.

We use the actual quotient

    A/IA=J1 plus Z_x plus Z_y plus S2_C plus S2_D plus X.        (3)

The terminal generators of the old kernel are

    C(1)=c-x tensor aa',    D(1)=d-y tensor aa',
    C(r)=r tensor ac-rx tensor aa'       (r in I),
    D(s)=s tensor ad-sy tensor aa'       (s in I).

The full coordinate definition and (3) are the existing tensor inputs;
no simplification of K_old to projective and simple summands is used.

## 3. The actual 40-dimensional extension

Take the direct sum of coefficient rows

    H1=J1_T direct_sum Q_v.

Its map to J_y is (t,s)->t mod xT+s y at every vertex. Its kernel is
the row with basis

    x, z, e=y-v,

and products xy=z, ex=-z, with the remaining radical products zero.
Thus this kernel is isomorphic to the row I.

Adjoin to H1 a two-vertex a' chain g,g', with

    g z_1j(t)=xt in the T row,    gc=gd=0.         (4)

This defines an actual R-module H_y. The coefficient products in (4)
are compatible with a,a', and their products by c,d are respectively
x t x and x t y on both sides. Products through the left c,d and
right b actions are zero. The module has dimension 17. Put

    D_I=Irow_(x,z,e) plus span{g,g'},
    H_y/D_I=J_y.

The indicated sum is an actual submodule; D_I has dimension 11.
Its g coefficient products lie in xT<=Irow.

Let L2=P0/(J0,kac,kad), with generator h and independent a and b
chains. Denote its radical b chain by Z_b. Push out the same L0
presentation using J1->J1_T<=H_y, c->haa' in L2, d->0. The result W
satisfies

    0 -> H_y plus L2 -> W -> R0 -> 0,
    0 -> N=D_I plus Z_b -> W --eta--> E_y -> 0.   (5)

The projective-source relations are now

    q z_1j(t)=p z_1j(xt)+t_j in J1_T,
    qc=p z_12(1)+haa',    qd=p z_12(y).           (6)

A basis is

    vertex0: p_0(T), T_0, v_0, h;
    vertex1: p_1(T), T_1, v_1, g,ha,hb,p,q;
    vertex2: p_2(T), T_2, v_2, g',haa',hba',pa',pc,pd,qa'.

Thus dimvec W=(10,14,16), dim W=40; dimvec N=(3,5,5).
The map eta sends the T and Q_v rows by the displayed map H1->J_y,
kills g and Z_b, and fixes the named p,q and h2 images.

## 4. The enlarged algebra and specified action

Set L=Hom_k(Z,N)=dual_k(Z) tensor N and

    B_N=R semidirect (M plus L).

The host replaces each F_i by F_i^N=F_i plus N_first, with new
evaluation through O_i->X_i->Z and into its appended N. All old
inflated objects remain. This is precisely the new host constructed
in the cited `2026-10-24-220908-the-augmentation-ideal-evaluation-host-has-a-changed-left-cartan-kernel.md`; its matrix is
not the old enlarged-host matrix.

Define nu_M in (2) to be zero on C and to factor the p channel through
(3), with values

    J1: t_j |-> xt_j in Irow<=N,
    S2_C generator |-> x_2,
    S2_D generator |-> e_2,
    all other summands |->0.                    (7)

All three displayed maps are R-linear. The first is left multiplication
by x on a coefficient row; the latter two have simple terminal targets.
Thus (7) is an actual tensor map, and it kills IA.

Let phi_p:E_y->Z take p to the Z generator and kill q,J_y,Q_h2.
Relations (1) prove R-linearity. Define

    w m=nu_M(eta(w) tensor m),
    w ell=ell(phi_p eta(w)),                     (8)

with both values included in N<=W. These maps are R-bilinear, kill N,
and have image in N. Thus all products of ideal actions vanish and
(8) defines an ordinary B_N-module. New evaluation is onto N, so

    W(M plus L)=N,    W/N=E_y.                    (9)

Only p and pa' act nontrivially: the old pc,pd actions use xA,yA,
which (7) kills; all q and h2 actions are zero by (2),(7).

## 5. Exact annihilator and complete incoming operators

The annihilator V of M plus L is the span of every displayed basis
vector except p,pa'. Consequently

    dimvec V=(10,13,15),    W/V=Z_p,
    ann_(Jc) V=J1_p plus J1_T plus Q_v plus L2 plus S2_pc,pd.   (10)

For exactness in the second formula, the coefficient products of q,g
at parameter 1 are p_j(x)+1_j and x_j. These are independent. Hence
neither q,g nor a nonzero combination is coefficient-annihilated.
The same reasoning applies to qa',g'.

An incoming map F_i^N->W induces a single augmentation scalar mu
from X_i to Z_p. New evaluation forces its appended N block to be
mu times inclusion N->W. For mu=0 it is exactly an ordinary map

    D_i=O_i plus X_i plus S2^(b_i) -> V.           (11)

There are no further appended-block corrections, because the new
evaluations span that entire block.

To classify nonzero scalars, precompose the first U_i map by old U
and let w be the image of its P1 generator. The old free coefficient
test requires w z_1j(t)=mu xt_j. Formula (10) therefore forces

    w=mu g+w0,
    w0 in (J1_p plus J1_T plus Q_v plus L2)_1.    (12)

Every possible correction is retained here: the q coefficient is zero,
and the g coefficient is mu.

For i=1, the first P0_y quotient is Y=P0/aP1, so D(1) becomes the
old P1 vector d. But w d has no Q_v coordinate for every w in (12).
The required value mu e_2=mu(y_2-v_2) has Q_v coefficient -mu.
Thus mu=0. This is nonexistence including arbitrary correction maps,
not just failure of a chosen lift.

For i=2,3,4,5 the following actual map realizes mu=1:

    first old P1 generator |-> g+1_T,
    first P0_y generator |-> v_0,
    other first P0 generators and all buffers |->0,
    second old P1 generator |->p,
    other second coordinates |->0,
    appended N |->N by inclusion.                (13)

The map descends through U2: v ac=v ad=0 verifies the Axy relations,
and the remaining Y coordinate maps zero. It therefore descends through
the weaker old relations for the other three coefficients as well.
On the whole old-kernel coordinate list its values are (7): the free
coefficient row maps by x multiplication, C(1) maps to x_2, and D(1)
maps to y_2-v_2=e_2. All radical C(r),D(s) values vanish, since their
aa' corrections have z coefficient and that P0 coordinate maps zero.
All B,B', I tensor J0 and buffer values vanish as well.

For an input in the I component of X, a T-map into any old free-T
orbit has radical image, killed by (7). The two nonfree I tensor Z
directions and all buffer directions are also killed by (7).
Consequently all such evaluations match the zero second-P0 map in
(13). This checks old M compatibility on every source component.
New L compatibility is exactly the prescribed identity on N.

The quotient maps F_i^N->F_2^N for i=3,4,5 carry (13) to the i=2
map, so that map generates the four operators for approximation use.
We have proved the complete vector-space description

    Hom_B(F_1^N,W)=Hom_R(D_1,V),
    Hom_B(F_i^N,W)=Hom_R(D_i,V) plus k f_i (i=2,3,4,5).        (14)

In particular the exact operator pattern is (0,1,1,1,1).

## 6. Split indecomposability of the changed quotient and source

For completeness, E_y itself is split indecomposable as an R-module;
this does not follow merely by forgetting the earlier W_y action.
Write the top coefficients of an endomorphism as

    f(p)=a p+b q+lower terms,
    f(q)=c p+d q+lower terms,
    f(h2)=e h2+P_0(r)+u_0(s).

Applying (1) to t=x forces c=0. The qc equation gives e=d,
s=-b in T/xT and epsilon(r)=d-a. The equation h2 ac=0 gives d=a.
The equation h2 ad=0 then has independent coefficient-row and y_h1
terms -b p_2(z)-b y_2, so b=0. Thus every endomorphism acts by one
common scalar on the three projective-cover top generators. The
endomorphisms acting zero there form a nilpotent ideal, by the radical
filtration. Hence End_R(E_y) is local with residue Q.

Every endomorphism of W preserves N=W(M plus L). The induced map
to End_R(E_y) has square-zero kernel: a kernel map has image in N
and kills N. Its image is a unital subalgebra of the split local
End_R(E_y), hence is local with residue Q. Therefore W is split
indecomposable. Its nonzero ideal action separates it from all inflated
objects; its dimension 40 separates it from the five F_i^N. Together
with the cited host basicness, the new source is basic with seventeen
objects.

## 7. The new cofactor and negative unit

The actual host order is

    P0,P1,P2,F1^N,F2^N,F3^N,F4^N,F5^N,Z,Y,Axy,Z0,S2,S0,J,X.

The cited host construction proves dimension 9842, rank 15, and
adj(H_N)=r l_N with

    r=(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr,
    l_N=(1,-2,0,2,-3,6,-4,0,0,-2,3,-6,1,-1,0,0).

The normalization is the actual minor (0,0)=1. In particular the old
left nullvector must not be reused: the new N has old alpha -2.

The parent's ordinary Hom construction supplies

    h(Y,V)=h(S0,V)=0, h(Z,V)=5, h(J,V)=9, h(X,V)=11,
    h(Axy,V)=10, h(Z0,V)=4, h(S2,V)=13,
    h(D_i,V)=(31,71,87,93,77).

These ordinary counts retain the parent's provenance. Combining them
with the proved operator classification gives

    u_W=(10,13,15,31,72,88,94,78,5,0,10,4,13,0,9,11)^tr,
    l_N u_W=1.                                  (15)

All maps to inflated targets factor (9). The parent's source-map
calculation for E_y gives h(E_y,P0),h(E_y,P1),h(E_y,X)=(7,6,6)
and h(E_y,S2)=0. Hence v_W r=7-12+6=1. The exact corank-one
border identity yields

    det Cartan End_B(G_N plus W)=-(l_N u_W)(v_W r)=-1.          (16)

This uses the new host matrix, not a numerical transfer from W31.
The outgoing row and End dimension are the parent's separately
assigned constructing task of `/root/field_reductions`.

## 8. An attachment which cannot be sheared away through the generator

This section isolates the exact new feature independently of whether
a later kernel has some other return. Let Tstar denote the actual module

    U2_first plus (Axy plus Y_z plus S2_c plus S2_d)_second,

with the inherited old evaluation action and zero new L action. The
second evaluation image in X has radical coefficients. Put
H0=H_y plus L2, inflated. The first-U part of (13) defines a B-map

    a_U:Tstar->H0,

with image in H_y. Indeed (7) kills every evaluation from the I
component and the x,y translates arising from the second c,d vectors.
Put v_y=the first P0_y generator in Tstar. Then a_U(v_y)=v_0.

The projection lambda:H0->Q_v, zero on L2, is R-linear: gJ lies wholly
in the T row, and the Q_v row is a direct ordinary summand of H_y. Define

    Phi(f)=the coefficient of v_0 in lambda(f(v_y)),
    f in Hom_B(Tstar,H0).

We have Phi(a_U)=1. We prove that Phi annihilates both

    Hom_B(Tstar,N), included in Hom_B(Tstar,H0),
    [add(G_N plus W)](Tstar,H0).                 (17)

For the first assertion, f(v_y)=alpha e+beta x+gamma z in N_0.
The first P0_z coordinate is a Y quotient. Its generator must map
zero into N, whose a map at vertex 0 is injective. The actual vector
C(y)=y tensor ac+z tensor aa' belongs to Tstar M: use the T-linear
evaluation i->i C(1) on the I source. Therefore f(C(y))=0. Directly
from ex=-z it is -alpha z_2, so alpha=0 and Phi(f)=0.

For an inflated generator V, any Tstar->V sends v_y into ker b,
because B(y)=y tensor b also belongs to Tstar M (use the identity
I->I tensor b). For every inflated object in the displayed list,
every map V->Q has zero value on this part of vertex 0. For P0,Y,Z0
and Axy the b images of their vertex-0 top generators are independent,
so ker b there consists of coefficient vectors, which maps to Q kill.
For P1,P2 the entire vertex-0 space is coefficient-valued. Maps J,X
to Q vanish at vertex 0, S0 has no nonzero map to Q, and Z,S2 have
zero vertex-0 space. Applying lambda proves the required vanishing
for every inflated factor.

For a factor through F_i^N, v_y first maps into ann F_i^N. A map
F_i^N->H0 kills its old image A_i and its appended N. On its first
U_i it therefore factors X_i plus S2^(b_i); every map from that module
to Q has zero vertex-0 component. On the second source, the vertex-0
part of K_i^o consists entirely of coefficient vectors: the remaining
P0 top generators map independently to the displayed basis of (X_i)_0.
Every map O_i->Q kills those coefficient vectors. Thus Phi vanishes
on every factor through a modified coefficient object as well.

Finally any W->H0 factors through E_y. Every R-map E_y->Q vanishes
at vertex 0. Indeed the coefficient relations (1) kill both the p
coefficient row and J_y under such a map; the qc relation then kills
the h2 terminal vector, and the identity a,a' maps of Q kill its
vertex-0 h2 image too. This proves vanishing for the W factor.
Linearity gives (17), including finite direct sums and summands.

Consequently the class of a_U is nonzero modulo the sum of the two
spaces in (17). Its first P0_y image projects to the nonzero y_h1
direction in E_y. The argument excludes all ideal-image and generator
factorizations, not only the previously tried J lift.

## 9. Scope of the surviving class

The changed quotient and action realize the requested attachment
mechanism and an actual negative Cartan unit. They do not show that
all possible kernel returns have disappeared. In a separate
constructing proof, `/root/graded_realization` finds a full H_y cover
with a P0 summand mapping to the T-row unit. In its pullback, all
other inputs, N and a_U have zero T-unit coefficient at vertex 0.
Projection onto this P0 therefore lands in rad P0 and has an explicit
section through the accompanying X summand. That gives a radical
return without removing a_U. This conclusion is attributed to that
agent's proof, not independently audited here.

Thus the nonzero class in Section 8 and the new return are compatible.
The useful boundary is exact: a nonremovable attachment can coexist
with a different split projective-cover kernel. No finite-global-
dimension counterexample or universal obstruction is claimed.

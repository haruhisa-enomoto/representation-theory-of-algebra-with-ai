# A compatible evaluation action on the projective cover of E

Date: 2026-10-24T20:16:39+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The parent proposed putting an actual B action on the R-projective cover
of E by a surjection E tensor_R M -> Omega_R E. This note constructs that
surjection explicitly. Its first version has determinant -2. The parent's
specified top-action correction then gives a new split indecomposable
51-dimensional B-module with orientation (1,1). Its underlying R-extension
is genuinely nonsplit on the first Q_a submodule. No global-dimension
conclusion is made here.

## 1. Inputs and names

Keep the exterior source R over Q, T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T,
z=xy, balanced B=R semidirect M, and G16. All modules are right modules.
The inflated E and its explicit presentation are the constructing input
of `/root/field_reductions` in
`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`.
Write Q=Q_a. Its cover is

    P=P1_p plus P1_q plus P0_h --pi--> E,

with p,q sent to the two named vertex-1 generators and h sent to h2_0.
Thus dim P=51, dim E=24. Its kernel is denoted Omega, to distinguish it
from the old evaluation kernel K=ker(U->X).

The present agent's `2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md` supplies the actual
presentation

    E tensor_R M=A_p direct_sum C,
    A=K plus X^3,
    C=(A_q plus F)/span{(xv,-tau(v)),(yv,0):v in A},
    F=Q tensor_R M.

Let psi:A->J1 be zero on the buffers and the old-kernel quotient
K->K/IK->J1. It kills I A. Hence

    psi_C:C->J1,    [(a,f)] |-> psi(a)            (1)

is an actual epimorphism, well-defined on both displayed relation types.
The kernel of F->C is the separate Z^2 summand, as proved in that tensor
note. The parent's `2026-10-24-201639-the-identity-chain-tensor-contains-a-nonsplit-coefficient-row-extension.md` supplies the actual map

    F/tau(A) -> Z

coming from the old I tensor Z part of K; on its End_T(I) parameter it
keeps the scalar multiple of id_I and kills the two socle maps.

## 2. The exact ordinary syzygy

For j in the coefficient row Irow=(I,I,I), put

    iota(j)=(-xj,j,0) in P1_p plus P1_q plus P0_h.

Also put

    c0=(-z_12(1),c,-h aa'),
    d0=(-z_12(y),d,0).

The actual relations of E show that these vectors and hJ0, hb, hba',
hac, had lie in Omega. Here J0=e0 Jc is the full coefficient row.
There is a direct sum of right-R modules

    Omega = D direct_sum iota(Irow)
                  direct_sum k(hac) direct_sum k(had) direct_sum k d0,  (2)
    D=span{hJ0,hb,hba',c0}.

The dimension of D is 15, and its dimension vector is (4,5,6).
It is an R-submodule: hb c=h z_02(1), hb d=h z_02(y), and multiplying
c0 by a coefficient vector in rad P2 gives the negative of the matching
h coefficient vector. All of these lie in hJ0. The iota copy of Irow
is a submodule because I is stable under right x,y. The final three
vectors are terminal simples. Their coordinates make all four parts
independent. They have total dimension 15+9+3=27, which equals
51-24. Hence (2) is the whole kernel, not merely a submodule of it.
In particular dimvec Omega=(7,8,12).

## 3. Fixed source coordinates for K

The old K is the kernel of

    U=(I tensor P0) plus P1 -> X.

Use its actual vector-space coordinates:

- I tensor J0 and the old P1 coefficient row J1;
- B(v)=v tensor b and B'(v)=v tensor ba', v in I;
- the eight terminal vectors C(r),D(s), r,s in T, where

    C(r)=epsilon(r)(c-x tensor aa')
          +(r-epsilon(r)) tensor ac
          -((r-epsilon(r))x) tensor aa',
    D(s)=epsilon(s)(d-y tensor aa')
          +(s-epsilon(s)) tensor ad
          -((s-epsilon(s))y) tensor aa'.

These coordinates are independent and have dimensions 48,6,8,
respectively, giving dim K=62. The terminal coefficient-ideal action is

    (C(r)+D(s)) j = -(rx+sy) tensor j.             (3)

The actual split terminal S2^5 is

    C(x), C(y)+D(x), D(y), C(z), D(z).

Its splitting is the source construction of `/root/field_reductions` in
`2026-10-24-165614-independent-cocycle-returns-retain-the-source-simple-summands.md`, specialized
to the exterior source. No T-linearity of that splitting is required.

## 4. An explicit epimorphism nu0:E tensor M -> Omega

Fix the functional beta:I->Q with beta(x)=1, beta(y)=beta(z)=0.
Define nu_A on K by the following actual table, and make it zero on
the three X buffers of A:

    v tensor z_0j(t) |-> beta(v) h z_0j(t),
    old z_1j(t)     |-> iota(x t),
    B(v)           |-> beta(v) hb,
    B'(v)          |-> beta(v) hba',
    C(r)           |-> epsilon(r)c0+r_x hac+r_y had,
    D(s)           |-> s_y d0.                    (4)

The subscript j on iota(x t) is the same vertex as the source coefficient
vector. Coefficients r_x,r_y,s_y refer to the basis 1,x,y,z.

The table is R-linear. The coefficient-row maps and iota(x-)
commute with the right T actions. The B(v) products use exactly
bc=z_02(1), bd=z_02(y), and left b multiplication by x. For terminal
vectors, (3) is sent to -beta(rx+sy)h j. Since beta(rx)=epsilon(r)
and beta(sy)=0, this equals the coefficient action of the c0 term in
(4); the other three displayed targets are simple. The a,a' equations
are the displayed coefficient and B/B' transports. These verify every
radical product on the source coordinate list.

On C define

    nu_C= iota composed with (left multiplication by y) composed with psi_C.

This is well-defined by (1); it is zero on F. Set

    nu0=nu_A plus nu_C:A_p plus C -> Omega.        (5)

It is onto. The first map supplies hJ0 from x tensor J0, hb and hba'
from B(x),B'(x), c0 from C(1), and the three simple targets from
C(x),C(y),D(y). It supplies iota(xT) from the old coefficient row.
The second map supplies iota(yT). Since xT+yT=I, these images span
all four summands of (2). This also makes the surjectivity independent
of any action that might subsequently be added on F.

Define a B action on P by

    w m = inclusion_Omega(nu0(pi(w) tensor m)).    (6)

R-bilinearity follows from the tensor construction. Omega is annihilated
by this action because pi(Omega)=0; hence a second M action is zero.
Thus (6) is an actual ordinary B-module with PM=Omega and quotient E.

## 5. The specified top-action correction

The parent proposed adding the map

    C -> F/tau(A) -> Z -> Irow --iota--> Omega,    (7)

zero on the q-A component. The first map is well-defined on (3)'s tensor
relations because tau(A) is killed. The middle map is the old-kernel
Z quotient specified in Section 1. The map Z->Irow sends its two chain
basis vectors to z=xy at vertices 1 and 2; it is R-linear since z x=z y=0.
Denote the resulting map by nu_top and set

    nu1=nu0+nu_top.                               (8)

It remains onto, since (7) vanishes on A_p and qA, and the proof of
surjectivity of (5) used only those two parts. Thus (6) with nu1 defines
another actual B-module W on the same R-projective P, with WM=Omega and
W/WM=E.

The added action is concrete. A map in e0M that sends I identically to
I tensor b in the old kernel acts on h by iota(z) at vertex 1, which is
nonzero. The corresponding map to I tensor ba' acts by iota(z) at vertex
2. The h a and h aa' vectors have zero added action, since their tensor
maps lie in tau(A). Thus (7) activates exactly the h2 vertex-0 top;
it is not an assertion that the entire Q_h2 acquires faithful action.

## 6. Exact annihilators and the incoming operator theorem

For nu0 the annihilator is

    ann_M P = P0_h plus J1_p plus J1_q plus S2_qc plus S2_qd.   (9)

For nu1 it is

    ann_M W = (rad P0)_h plus J1_p plus J1_q
                         plus S2_qc plus S2_qd.                (10)

To see exactness, p and q at vertex 1 are independently detected:
the value C(1) detects p through c0, while an old free coefficient value
j detects q through iota(yj). At vertex 2 the same C(1) and its x,y
translates detect pa',pc,pd independently through c0,hac,had; the old
free coefficient value detects qa'. The qc,qd and all coefficient rows
are killed, as are hP0 for nu0. The extra map (7) kills rad P0_h but
detects h itself, proving (10).

For nu1, the quotient by the annihilator is

    W/ann_M W = S0_h direct_sum (R0/J0)_pq.        (11)

Any F_i->W induces an R-map from X_i to (11). The second part must be
mu q, with the corresponding a' translate, by the identity a' and
independent c equations. Choose an evaluation with old free coefficient
value j=z_11(1). Compatibility requires the q-J1 component of the image
of the source j to equal mu yj. But the projection from (10) to J1_q is
an actual R-direct projection. Every map U_i->J1_q kills U_i Jc,
whereas the displayed source j lies in U_i Jc. Since yj is nonzero,
mu=0.

After this, the only possible induced operator is X_i->S0_h. Evaluations
supported on the vertex-1 free-T summand of X span all A_i, while S0_h
acts as zero on those evaluations. Compatibility therefore forces the
image map A_i->Omega to vanish. The nonzero e0 evaluation in Section 5
then forces every value of X_i->S0_h to vanish. Thus all F_i->W maps
land in (10). Inflated G16 summands land there directly. Inclusion gives
an actual natural isomorphism

    Hom_B(G16,ann_M W) -> Hom_B(G16,W).            (12)

The same argument for nu0 has no S0 component; it gives (12) with (9).

## 7. Orientation, basicness, and the changed extension premise

For nu0, (9) gives alpha=2 and beta=beta(E)=1, hence determinant -2.
This explains the role of the specified correction rather than treating
it as a free choice of a numerical parameter.

For nu1, the actual radical pairing and the coefficient-row pairing give

    alpha(W)=alpha(rad P0)+2alpha(J1)+2alpha(S2)=-1+2=1.

Every outgoing map to an inflated target factors through W/WM=E, so
beta(W)=beta(E)=1. The source-row incoming column, in the fixed G16 order,
is consequently the completely specified vector

    u_W=u_(rad P0)+2u_(J1)+2u_(S2)
       =(12,14,18,33,80,101,110,86,3,0,9,3,16,0,9,12).        (13)

The module W is split indecomposable. Its M-quotient is the split
indecomposable E. A B-direct summand with zero M-quotient satisfies
L=LM and is zero because M^2=0. The map End_B(W)->End_R(E) has square-zero
kernel; its unital image in the split local End_R(E) is local with
residue Q. Therefore End_B(W) is split local. W is new: its action is
nonzero and its dimension 51 differs from all five noninflated G16
summand dimensions. The corank-one border identity now proves

    End_B(G16 plus W) is split basic with seventeen simples,
    det Cartan End_B(G16 plus W)=-1.               (14)

No total endomorphism-algebra dimension or full outgoing Hom row is claimed.
They are unnecessary for (14), which uses actual basicness and both exact
orientation numbers.

Finally the ordinary extension 0->Omega->P->E->0 does not split after
pullback along Q_h1->E. Every R-map Q->P1^2 plus P0 has coefficient-socle
image; under pi it lands in the p coefficient-socle chain or is zero,
and cannot map onto the h1 chain. Hence there is no lift of that inclusion.
This is a genuinely different source premise from an R-split E plus N
with a literal annihilated h1 summand. Finite or infinite global dimension
of the new ordinary endomorphism algebra requires the separately assigned
kernel construction; (14) is an eligibility result, not a counterexample.

## Homological continuation

The [projective-cover kernel proof](2026-10-24-201639-the-negative-unit-projective-cover-action-retains-a-larger-coefficient-row-return.md)
proves infinite global dimension for the specified nu1 action. Its return
uses the whole annihilator functor and does not require the old h1 chain
to split from the underlying R-extension.

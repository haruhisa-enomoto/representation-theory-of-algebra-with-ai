# Regular coefficients retain their exact projective dimensions

Date: 2026-10-24T13:30:42+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)
Status: proved/agent; not independently audited or owner-checked.
No computation. Every assertion holds over every field under the splitness
hypotheses below. The scope is W=T, the regular coefficient family.
No assertion for arbitrary partial families W is made.

Input/provenance: /root/geometric_orientation constructed the common-channel
B-modules and the natural Hom decomposition in
2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md,
Sections 1--4. Those constructing results are used as input, not independently
audited. The exact-projective-dimension transfer below, the corrected
radical-square-zero coefficient resolution, and the explicit first R-coupling
are the present agent's construction. /root supplied the fixed test algebras
and corrected the first coefficient proposal to remove a Gabriel loop.

## 1. Exact functor and quotient

Retain the common-channel setup. Let R be split basic, choose projective
covers V->D and U->L with kernels K and I, and assume D,I are nonzero. For
an arbitrary finite-dimensional split basic coefficient algebra T put

    M=(D^vee tensor_k I) tensor_k T,       B=R semidirect M,
    E_Z=(U direct_sum V) tensor_k Z

for every right T-module Z. Its actual B-action is

    ((u,v) tensor z)(eta tensor i tensor t)
        =eta(f(v))(i,0) tensor (zt).

Let P be the inflated regular R-module, G=P direct_sum E_T, and

    Lambda=End_B(G),      H=Hom_B(G,-),      F(Z)=H(E_Z).

We can use this possibly nonbasic Lambda: passing to its basic algebra
preserves projective dimensions and global dimension.

The supplied natural Hom decomposition, for arbitrary right T-modules Z,Y,
is

    Hom_B(E_Z,E_Y)
      =Hom_T(Z,Y) direct_sum B_0 tensor_k Hom_k(Z,Y),       (1)

where B_0 is the fixed sum of four R-Hom spaces displayed in the source note.
The old-projective component is

    Hom_B(P,E_Y)=Hom_R(P,U direct_sum K) tensor_k Y.         (2)

Setting Z=T in (1) shows that F is exact: Hom_T(T,-), Hom_k(T,-), and
(2) are all exact. If Q is T-projective then E_Q belongs to add(E_T), so
F(Q) is Lambda-projective.

Extracting the induced coefficient intertwiner gives a surjective unital
algebra homomorphism

    pi:Lambda -> End_T(T)=T.                              (3)

It kills all old vertices, all maps through old projectives, and the additional
square-zero lower-left ideal. The source note's quotient-category formula
shows that (3) respects composition. The literal map g |-> id_(U+V) tensor g
is a section into the new corner. For a right T-module Y write pi^*Y for
its inflation to Lambda.

For every finite projective T-module Q, restricted Yoneda gives a natural
isomorphism

    Hom_Lambda(F(Q),pi^*Y) = Hom_T(Q,Y).                   (4)

For Q=e_iT this just evaluates the inflated module at the corresponding
new idempotent. Old summands inside E_Q make no contribution, since pi
kills them. Naturality follows because the coefficient of the literal map
id_(U+V) tensor g is g.

## 2. Exact projective-dimension preservation

For any finite right T-modules N,Y and every n>=0,

    Ext_Lambda^n(F(N),pi^*Y) = Ext_T^n(N,Y).               (5)

Take a projective T-resolution Q_*->N. Exactness of F and its preservation
of projectives make F(Q_*)->F(N) a projective Lambda-resolution. Apply (4)
term by term. The resulting Hom complexes are naturally isomorphic, proving
(5). No assertion that the entire induced resolution is minimal is needed.

Consequently

    pd_Lambda F(N)=pd_T N,                                (6)

including infinite projective dimension. The upper bound for finite pd
comes from the induced resolution. For the lower bound, a minimal projective
T-resolution is detected degree by degree by some simple T-module S; applying
(5) transfers the corresponding nonzero Ext group. In particular

    gldim Lambda >= gldim T.                              (7)

Thus every singular regular coefficient algebra remains singular in the
common-channel endomorphism construction, independently of R,D,L. Combined
with the source note's separate finite-global-dimension regular-coefficient
closure, this shows that no choice of regular coefficient T repairs a
singular R in this operation. The latter combined conclusion retains the
source note as its additional input; (5)--(7) themselves do not assume that
R is singular.

## 3. The corrected five-dimensional coefficient and its dual fiber

The fixed test uses the loopless radical-square-zero algebra T with arrows

    u,v:0->1,       c:1->0,

and all length-two paths zero. Use right modules. Its right projectives are

    P_0=(e_0,u,v),      rad P_0=S_1^2,
    P_1=(e_1,c),        rad P_1=S_0.

Thus their dimension vectors are (1,2) and (1,1). In source-row Hom order,

    C_W=[[1,1],[2,1]],       w=(3,2)^tr,
    det C_W=-1,             w^tr C_W^(-1) w=5.

The right dual of the left regular module is DT=I_0 direct_sum I_1.
Here I_0=P_1. The other injective has basis u^*,v^* at vertex 0 and e_1^*
at vertex 1, with

    u^* u=e_1^*, v^* v=e_1^*,
    u^* v=v^* u=0,         e_1^* c=0.

Its projective cover P_0^2->I_1 sends the two top generators to u^*,v^*.
The kernel is precisely the three-dimensional semisimple module S_1^3,
with basis

    (v,0),        (0,u),        (u,-v).                   (8)

The projective I_0 summand contributes no kernel. Therefore, for every r>=0,

    Omega_T^(2r+1)(DT)=S_1^(3*2^r),
    Omega_T^(2r+2)(DT)=S_0^(3*2^r).                     (9)

The projective-cover terms begin

    P_1+P_0^2,  P_1^3,  P_0^3,  P_1^6,  P_0^6, ... .

Every map and kernel in (8)--(9) is specified by the radical-square-zero
actions; these are exact recurrences, not a bounded resolution prefix.
In particular pd_T DT=infinity. Equation (6) gives the actual new-algebra
witness

    pd_Lambda Hom_B(G,E_DT)=infinity.                    (10)

This closes the designed infinite-pd gate without a larger endomorphism
presentation or a simple-resolution computation.

## 4. The determinant-negative host is still an actual algebra

The host supplied by /root has arrows x:1->1, a:1->2, b:2->1 and relations

    x^5=ab,      xa=bx=0.

It is the symmetric Brauer-type algebra R with Cartan matrix

    [[6,1],[1,2]],       det C_R=11.

Take D=S_1, L=S_2^2, V=P_1, U=P_2^2. Then K=rad P_1,
I=(rad P_2)^2. The supplied Schur pairing is q_R(L,K)=-2/11.
Using the common-channel determinant formula and Section 3,

    det C(Lambda)
       =11*(-1)*(1-(2/11)*5)=-1.                        (11)

This is a genuine determinant-negative endomorphism algebra, but (10)
proves infinite global dimension over every field. The first proposal with
a loop in the coefficient quiver was withdrawn before any computation;
only the corrected loopless T is used here.

## 5. First old-syzygy coupling, with its actual map

The coefficient obstruction does not mean that the common channels were
inactive. The first nonzero interaction can be located explicitly.
Let

    X=Omega_R^2(S_1)=ker(P_1+P_2 --(x,a)--> rad P_1).

It has the basis

    r=(x^4,-b),    s=(x^5,0),    t=(a,0),    z=(0,ba),

with r,s at vertex 1 and t,z at vertex 2. The only nonzero radical actions
on this basis are

    r x=s,       r a=-z,       t b=s.                    (12)

In contrast, Hom_R(S_2,rad P_1)=0. In X the socle vector z supplies a
nonzero stable map S_2->X: every map P_2->X kills soc(P_2)=k ba, since
(t b)a=s a=0 and z is already in the socle. Thus

    underlineHom_R(L,X)=k^2.

Let h_j:L->X send the jth simple copy to z and the other to zero.
An R-projective cover Q=P_1+P_2->X sends its top generators to r and t.
A lift of h_j composed with U->L sends the jth P_2 component of U to
-a in the first P_1 summand of Q, because r(-a)=z. Call this lift l_j.
On the two basis elements of the corresponding rad P_2 it has values

    l_j(b)=-x^5,       l_j(ba)=0.                        (13)

Use the coefficient functional ell_u:P_0->k with ell_u(u)=1 and zero
on e_0,v. The associated map E_(P_0)->X is

    (u_0,v_0) tensor w |-> h_j(pi_U(u_0)) ell_u(w).

It lifts to Q by l_j tensor ell_u on U and zero on V. In the R-splitting
of the resulting pullback kernel, the M-action has an old-syzygy component

    ((u_0,v_0) tensor w, eta tensor b_j tensor t_0)
        |-> -eta(f(v_0)) x^5 ell_u(w t_0).                (14)

This is nonzero: choose f(v_0)=1 in S_1, eta(1)=1, w=e_0 and t_0=u.
It lands in Omega_R X, inside the first P_1 summand of Q. Hence the
coupling first visible at X=Omega_R^2 S_1 really reaches the following
old R-syzygy; it is not merely a dimension comparison.

The coefficient-cover maps for a single stable h_j are represented by
ell_u, ell_v on two copies of P_0 and ell_c on P_1. The three kernel
directions (8) are therefore the actual radical intertwiner maps

    E_(P_1) -> E_(P_0)^2
       given by (v,0), (0,u), (u,-v).

Their coefficient sums annihilate every t-translate under the associated
DT-cover, so the contribution (14) cancels on those coefficient-relation
combinations. This observation is compatible with the exact transfer
(5); it is not used to infer any unproved splitting of subsequent kernels.

The first coupling is therefore present, but it cannot repair this regular
coefficient input. Equation (10) supplies an infinite projective-dimension
witness regardless of all such interactions. This closes the assigned
fixed test and stops at the regular-family boundary.

## Canonical implications

Claim 99 gives exact projective-dimension transfer from every regular coefficient algebra. Together with the finite-global-dimension coefficient tilting argument in the common-channel note, it excludes every regular coefficient family as a repair of singular R. This does not extend to arbitrary partial families, where the coefficient Hom functor need not be exact.

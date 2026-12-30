# Shared evaluation, an actual split attached row, and the basic Cartan matrix

Date: 2026-10-25T05:13:28+09:00
Agent: /root/field_reductions
Coauthor provenance: `/root` proposed the common action on the existing
d-attachment s and identified the attached-row retraction below while
the changed terminal Hom equations were being derived. The coefficient
encoding is the parent's existing construction. The source V and its
ordinary relations are supplied by `/root/geometric_orientation` in
`2026-10-25-050651-a-second-first-quotient-gives-a-complete-seven-object-negative-unit.md`.
Status: `proved/agent` over Q; not independently audited or owner-checked.
No algebra census or software module calculation is used.

The result is an actual eight-object basic algebra. Its determinant is
`-444` for every positive domain multiplicity n. The seven-object
aggregate proposal must not be treated as basic: its second evaluator
has the literal inflated summand A constructed in Section 2.

## 1. The proposed common channel

Keep the repaired R, coefficient algebra T, and elements f,x,y,h.
Write d=dim T=318351, s=dim fT=297, and tau=dim Tf=446.
Let J(t) denote the coefficient row. The first source is

    q1:B_b -> R0,       ker q1=k s0,

with the altered products

    b c=J_2(1),       b d=J_2(y)+s0.

Use s0 for this terminal vector to distinguish it from the integer s.
The second ordinary source V is the deleted-a-head rank-two extension.
It has row J(T), vertex-one vector b, terminal vectors

    B=ba',       U=aa',       C=ac,       H=ad,       t0,s0,

and products

    b J(a)=J(xa),
    b c=J_2(1)+t0,       b d=J_2(y)+s0.                 (1)

The coefficient multipliers of U,C,H,B are 1,f,h,x. Let

    q2:V -> T_c=V/k s0.

Fix a positive integer n, take D=J_g^n, and let

    M=Hom_k(D,S2),       B=R semidirect M.

Both evaluators E1=B_b+D and E2=V+D use the same channel, with
evaluation image the displayed s0. Their second D coordinates have
the identity domain map. In particular the operator condition is
shared, rather than two independent scalar conditions.

For either pair of these evaluators, rank-one evaluation gives the
complete form

    F=[A,b0;0,lambda id_D],       A(s0)=lambda s0,        (2)

where b0:D->the target first source is arbitrary. The zero-operator
part is Hom_R(W_i+D,U_j), where (U1,W1)=(B_b,R0) and
(U2,W2)=(V,T_c). There is an actual active map E2->E1: on first
sources it kills t0 and includes all remaining V coordinates into
B_b; on D it is the identity.

There is no reverse active operator. For a map B_b->V, write the
a,b images at vertex one as alpha b+J(u), beta b+J(v). Their
coefficient relation gives beta x=alpha x^2, hence alpha=beta=0.
The image of s0 is consequently coefficient-valued. It cannot be
a nonzero scalar multiple of the independent terminal s0 in V.
Thus the operator-dimension matrix, in source-row convention, is

    [1,0;1,1].                                          (3)

Formula (2) remains valid even though E2 is not indecomposable.

## 2. A splits from both V and T_c

Let A=J_f+k c_A+k d_A, with c_A J(a)=J_f(fa) and
d_A J(a)=J_f(ha). Define p:T_c->A by

    J(a) -> J_f(fa),       b -> J_f,1(f),
    B -> J_f,2(f),         U,C -> c_A,       H -> d_A,
    t0 -> -J_f,2(f).                                    (4)

The same formula defines p_V:V->A by also sending s0 to zero.
These are actual R-maps. For example, the c relation in (1) maps
to f-f=0, which is the product f x; the d relation maps to fy,
the product of the image of b with d. The coefficient relation
uses fx=0, and the terminal relations use f^2=f and fh=h.

The map i:A->V, and its composite into T_c, sends its row to
J(fT), c_A to C, and d_A to H. It satisfies p_V i=p i=id_A.
Therefore

    V=A+V',       T_c=A+T',       q2=id_A+q',             (5)

where V'=ker p_V and T'=ker p. In particular q2 is not a
categorical-radical map.

Put e=1-f. The residual modules have row J(eT), vector
b'=b-J_1(f), its a' product B'=B-J_2(f), and terminal vectors

    omega=U-C,       theta=t0+J_2(f).

Their relations are

    b' J(a)=J(xa),       omega J(a)=J(ea),
    b' c=J_2(e)+theta,
    b' d=J_2(ey)             in T',
    b' d=J_2(ey)+s0          in V'.                      (6)

The dimensions are

    dimvec T'=(d-s,d-s+1,d-s+3),
    dimvec V'=(d-s,d-s+1,d-s+4).

The evaluation image is in V', so the B-module decomposition is

    E2=A(inflated)+E2',       E2'=V'+D.                 (7)

This is a decomposition of the actual module, not just an equality
of dimension vectors or classes in a Grothendieck group.

## 3. Residual localness and the active cross map

An endomorphism of T' has row map left multiplication by a in eTe.
If its b' coefficient is lambda, (6) gives ax=lambda x. Since x
is invertible in eTe, a=lambda e. Write the remaining coefficient
part of the b' image as v. The d relation then says vy=0.
All maps are consequently

    J(eT) -> lambda J(eT),
    b' -> lambda b'+J_1(v),       v in eT, vy=0,
    B' -> lambda B'+J_2(v),
    theta -> lambda theta+J_2(vx),
    omega -> lambda omega+an arbitrary terminal socle vector.

The scalar-zero ideal has cube zero: it kills the coefficient row,
sends b' into that row, sends theta into that row, and can send
omega into the row plus k theta. Hence End_R(T') is split local.

For a map T'->V', the d relation instead contains lambda s0+vy.
The two summands are independent, so lambda=0. Conversely every
radical endomorphism just displayed lifts to V'. Thus

    q' Hom_R(T',V')=rad End_R(T'),

and q' is categorical radical. Full evaluation now proves E2' is
split indecomposable: its endomorphisms are lambda id plus
[a q',b0;0,0], and lambda is nonzero exactly for units. The same
argument applies to E1 using the previously proved q1.

The map V->B_b in Section 1 restricts to a monomorphism V'->B_b.
Its original kernel k t0 has zero intersection with ker p_V, since
p_V(t0)=-f_2 is nonzero. This gives an active monomorphism E2'->E1.
The reverse active operator is still impossible by Section 1.

A is split local: its endomorphisms are lambda id plus the maps
sending c_A,d_A independently into J_f,2 and killing the row.
That radical has square zero and dimension 2s. Its dimension vector
distinguishes it from P0,P1,P2,Z,S2. The evaluators are not inflated,
and E1 and E2' have different ordinary dimensions. Therefore

    G=P0+P1+P2+Z+S2+E1+E2'+A                            (8)

is split basic with eight indecomposable summands.

## 4. The actual right-y kernel in the encoded T

Temporarily write

    c=dim ker(R_y:T->T),
    c_f=dim(fT intersect ker R_y).

These dimensions are determined from the existing encoding without
a matrix census. Let p=1-f-g, and C=pyp. Modulo rad T, C is the
direct sum of the prescribed invertible 74-cycles in the five large
blocks. Thus C is invertible in pTp. In the ordered corners p,f,g,
y has the form

    [ C, b, 0 ; a, 0, 0 ; 0, zeta, 0 ],
    a=fyp,       b=pyf.

The omitted g-to-large and large-to-g corners are zero in the
one-point coefficient algebra. Also a C^(-1)b=0: it belongs both
to rad T and to fTf=kf. The corner Tg is kg, and multiplication
g->zeta is injective on it. Solving t y=0 therefore gives exactly

    ker R_y={v(f-a C^(-1)):v in Tf}.                    (9)

Projection to the f column is inverse to this parametrization.
Intersecting with fT restricts v to fTf=kf. Consequently

    c=tau=446,       c_f=1.                             (10)

In particular no dimension of ker R_y was imported from the earlier
right-x calculation or inferred from the total dimension of T.

## 5. Literal Hom parameters for the changed quotient

For T_c maps, the possible row parameter is a scalar quotient part
plus a multiple of f. The new f part is precisely the projection
(4) followed by a map from A. It is the extra parameter missed by
formally interchanging c and d in the old T_b calculation.

After subtracting the listed scalar maps, all remaining maps kill
the row, send b to a coefficient v satisfying vy=0, send t0 to
vx, and send U,C,H independently to terminal socle vectors. This
gives the following complete descriptions and counts.

* For target P0, there are two scalar maps: the quotient into R0
  followed by R0->P0, and (4) followed by A->P0. There are c
  choices for v and 3d terminal coefficients.
* For P1, only the second scalar map remains. For P2, neither
  scalar remains. The c+3d coefficient parameters remain in both.
* For targets B_b and V, only the map through A remains. Their
  terminal socles have dimensions d+1 and d+2 respectively.
* For target A, the scalar map is (4), the b coefficient belongs
  to fT intersect ker R_y, and the three terminal coefficients
  independently belong to fT.

Thus

    Hom(T_c,R)=(3d+c+2,3d+c+1,3d+c),
    h(T_c,Z)=4,             h(T_c,S2)=3,
    h(T_c,B_b)=3d+c+4,       h(T_c,V)=3d+c+7,
    h(T_c,A)=3s+c_f+1.                                  (11)

The maps to Z and S2 kill the row. The b head contributes one
parameter to Z, and U,C,H contribute one each to both targets.
The t0 image is forced to be zero in these targets.

The other required ordinary blocks are

    Hom(R0,R)=(d+2,d+1,d+1), h(R0,Z)=2, h(R0,S2)=0,
    h(R0,B_b)=h(R0,V)=d+1,  h(R0,A)=s,

    Hom(A,R)=(2d+1,2d+1,2d), h(A,Z)=h(A,S2)=2,
    h(A,B_b)=2d+3,           h(A,V)=2d+5,
    End(A)=2s+1.                                         (12)

For example, A->B_b or V is its scalar section plus arbitrary
images of c_A,d_A in the respective terminal socle. A map R0->A
sends a to any coefficient in fT and b to zero. The older
coefficient descriptions R0->B_b,V give the other entries in (12).

Finally the coefficient module J_g has

    Hom(J_g,R)=(1,1,1),   h(J_g,Z)=h(J_g,S2)=0,
    h(J_g,B_b)=h(J_g,V)=1,   h(J_g,A)=0.                 (13)

These are row maps from Tg=kg; the last vanishing is fTg=0.
Equations (11)--(13) specify actual maps and show how n enters
every evaluator row.

## 6. Complete basic matrix

The old five-object block in the order P0,P1,P2,Z,S2 is determined by

    C_R=[d+1,d,d-1; d+2,d+1,d; d+4,d+3,d+1],
    Hom(R,Z)=(0,1,1)^tr,    Hom(R,S2)=(0,0,1)^tr,
    Hom(Z,R)=(1,1,1),       Hom(S2,R)=d(1,1,1),
    [h(Z,Z),h(Z,S2);h(S2,Z),h(S2,S2)]=[1,0;1,1].

Its outgoing border to E1,E2',A is

    P0: (d,   d-s,   s),
    P1: (d+2, d-s+1, s),
    P2: (d+5, d-s+4, s+2),
    Z:  (1,   1,     0),
    S2: (d+1, d-s+2, s).

The reverse border is

    E1:  (d+n+2,d+n+1,d+n+1,2,0),
    E2': (d+c+n+1,d+c+n,d+c+n,2,1),
    A:   (2d+1,2d+1,2d,2,2).

The final three-by-three block, in the same order E1,E2',A, is

    [ d+n+2,       d-s+n+1,                s          ;
      d+c+n+2,     d-s+c-c_f+n+3,          s+c_f      ;
      2d+3,        2(d-s)+4,               2s+1       ]. (14)

For the E2'->E1 entry the scalar 1 is the active cross operator.
All these entries follow either from (2), (11)--(13), or from
subtracting the literal summand A in (7). Thus this is the full
basic matrix, rather than an aggregate matrix whose determinant
is presumed to survive decomposition.

## 7. Determinant and scope

Here is a small symbolic reduction of the full matrix. It is convenient
to replace E2' by E2=A+E2' while retaining A as a separate row and
column. This is an integral unimodular basis change and leaves the
determinant unchanged. Eliminate C_R and then S2 as in the general
Schur theorem. The Z row has entries -1 at E1 and zero at E2,A.
The determinant is consequently the negative of the determinant of

    [ F1,  1,   2-s       ;
      F2,  1,   c_f+1-s   ;
      FA, -1,   s-1       ],                            (15)

where

    F1=d-2-n,       F2=d-c-n,       FA=2-d.

For example, q_R(T_c,V)=6 and gamma(T_c)=3, so the E2 diagonal
entry after eliminating S2 is 1+6-2*3=1. The off-diagonal entry
E2->A is c_f+1-s. These are consequences of the changed row
parameter in Section 5, not the former independent-channel counts.

Expanding (15) gives the exact formula

    det C(End_B(G))=2-c+(c_f-1)n.                       (16)

Substitution of (10) yields

    det C(End_B(G))=-444       for every n>=1.           (17)

Thus this specified common-channel family is excluded by its actual
nonunit basic Cartan determinant. No resolution argument or transport
from the former independent-channel family is needed for that verdict.
The active monomorphism E2'->E1 remains an actual new map; its quotient
and relative prefix are separately constructed by the geometric agent.

Source provenance: frozen scratch SHA256 `6ef656c6d3faa5b41559d5fac5706d0ad606254688d4a4b5c374a37828fc1df5` before date and reference normalization.

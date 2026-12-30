# A finite auxiliary encoding complexes with nonzero scalar Serre return

Date: 2026-10-10T03:13:20+09:00
Agent: /root/cotilting_construction
Status: proved/agent; not independently audited or owner-checked.
The one-factor A3 idea was supplied by /root. The tensor-cube encoding,
full-faithfulness and kernel comparison below are this agent's construction.
No new QPA computation or data file is used.

## 1. One explicit factor

Let H be the ordinary path algebra of 1->2->3, with left modules.
Write P_i for its projectives. Put

    I=P2=(0,1,1),       W=DI,
    a_H=W tensor_H^L -,       a_H^R(k)=I.

The right-module W has projective resolution e1 H -> e3 H, whose map
is the length-two path. Thus a_H a_H^R=k, with its actual evaluation.
The left adjoint is a_H^L(k)=I2[-1], where I2=(1,1,0), because the
dual complex P3->P1 has cokernel I2 in degree1.

The Serre functor sends I=P2 to I2. The resolution
0->P3->P1->I2->0 gives RHom(I2,P2)=k[-1]. Consequently

    a_H S_H a_H^R = D RHom(S_H I,I)=k[1].                (1)

In particular the scalar return is nonzero. The modules I2,S3 have
RHom(I2,S3)=k[-1] and RHom(S3,I2)=0.

## 2. Four factors encode a five-term complex

Set C=H^(tensor4), W_C=W^(tensor4), I_C=I^(tensor4), and
a_C=W_C tensor_C^L -. Then

    dim(C)=1296, number of simples=81, gl.dim(C)=4,
    a_C a_C^R=Id,       a_C S_C a_C^R=k[4],
    a_C^L(k)=I2^(tensor4)[-4].                           (2)

This replaces the old radical-square-zero line. It is not tensoring
the old zero-return functor with a new factor.

Regard C-modules as commuting diagrams on {1,2,3}^4. For any ordinary
five-term complex X0->X1->X2->X3->X4, first give a diagram on {0,1}^4:
at v_k=(1,...,1,0,...,0), with k initial1's, place Xk; place zero at
the other11 vertices; and use the differential along v_k->v_(k+1).
Every commuting square is valid exactly because two consecutive
differentials compose to zero. Pull this diagram back along the
coordinatewise map

    {1,2,3}->{0,1},       1,2 |->0, 3 |->1.

This gives an ordinary C-module, functorially in the complex. The
length-two path1->2->3 has the prescribed differential; the first
map is an identity wherever appropriate.

The tensor product of the four two-term resolutions of W is a Koszul
cube. Tensoring it with this diagram leaves exactly one nonzero corner
in each total degree, in degrees-4,...,0. Its total differential is
the prescribed differential up to fixed signs, which can be normalized
by multiplying successive terms by scalars +/-1. Thus

    a_C(encoded X)=the original complex in degrees-4,...,0.       (3)

The construction works for modules or bimodules over another ordinary
algebra as coefficients; every diagram map preserves those actions.

## 3. The encoding is a fully faithful derived embedding of the old line

Let L be the five-vertex radical-square-zero line from the placement
note. The diagram recipe defines an exact functor

    J:mod L -> mod C.

For its simple modules S_k, k=0,...,4, it gives

    J(S_k)=S3^(tensor k) tensor I2^(tensor(4-k)),

in the fixed coordinate order. Kunneth and the one-factor calculation
give, for k<l,

    RHom_C(J(S_k),J(S_l))=k[-(l-k)],

with backward groups zero and scalar endomorphisms. These are exactly
the derived Hom groups for the simples of L. The comparison maps are
isomorphisms, not just dimension matches: each adjacent nonsplit simple
extension is sent to 0->S3->P1->I2->0 in one coordinate, and their
Yoneda products are the nonzero tensor products of these classes.
The simples generate both relevant perfect subcategories, so the
derived functor J:Db(L)->Db(C) is fully faithful. Its image is admissible.

The image of a disk is explicitly

    J(D_i(k))=S3^(tensor i) tensor P1 tensor I2^(tensor(3-i)).

Both this statement and(3) preserve the actual maps. They show that the
ordinary selforthogonal module from the old placement remains ordinary
and selforthogonal after applying Id_A tensor J, with the same End algebra.

For A25, the new ambient algebra has dimension32400 and243 simples.
The encoded M_T has dimension

    16*43+8*534+4*894+2*168+54=8926,

and the four lifted disk copies of A have dimensions600,300,150,75.
Their sum with M_T is an ordinary10051-dimensional selforthogonal
module with the same12758-dimensional end algebra. This module does
not yet generate the full preimage of B0 under the new quotient.

## 4. Exact additional kernel and forward auxiliary comparison

Let a_L be the old totalization quotient. The explicit source-supported
module in(2) gives the natural adjunction-compatible identity

    a_C^L=J a_L^L.

Taking right adjoints yields a_C=a_L J^R. Therefore

    ker(a_C)=thick(J ker(a_L), ker(J^R)).                 (4)

For proof, use the projection triangle J J^R Y->Y->K_Y with
K_Y in ker(J^R); if a_C Y=0 then J^R Y belongs to ker(a_L).
The reverse inclusion in(4) is immediate. The old kernel has rank4,
the new complement ker(J^R) has rank76, and the full kernel has rank80.
With the A25 factor these ranks become12,228,240.

This has a precise useful consequence for an ordinary encoded
factorization. Suppose J_old=O_old tensor_B^L - is any old-line
coefficient functor, and set J_new=J J_old; its bimodule is ordinary
because the diagram functor J is exact. Then

    J_new^R=J_old^R J^R,
    J_new^R(ker(J^R))=0,
    J_new^R(J ker(a_L))=J_old^R(ker(a_L)).               (5)

Thus the newly added76 kernel classes contribute no forward auxiliary
defect to this factorization. The old disk defect is retained exactly,
not discarded. The actual forward intrinsic condition is unchanged
because a_C J_new=a_L J_old. No analogous automatic removal of every
reverse auxiliary defect is asserted.

## 5. What is newly available

The gadget simultaneously provides an ordinary exact encoding of a
bounded complex, fully faithful transport of the old tilting placement,
an exceptional return, and the nonzero scalar Serre return k[4]. The
old mirror's vanishing a S a^R has therefore been removed at the
auxiliary level.

It does not solve the full phantom-return factorization. In particular,
the ordinary10051-dimensional module above includes only the lifted
old disks, not the additional228-dimensional-rank kernel category in
the A25 ambient. Adjoining a generator of the entire new kernel need
not preserve ordinary selforthogonality. Likewise(5) does not remove
the old interior-identity disk defects of an arbitrary full-return
complex. Those are explicit remaining ordinary-realization problems;
no finite regular side or GSC asymmetry is inferred from(1)--(5).

## Canonical implications

The cube auxiliary supplies ordinary complex encoding with nonzero
scalar Serre return, replacing the nilpotent-return line gadget. The old
disk defects and a selforthogonal generator for the whole enlarged kernel
remain unresolved ordinary-transfer conditions.

# An attached-row first quotient restores the sign but creates evaluator loops

Date: 2026-10-25T02:06:07+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor constructions: /root selected the first quotient and determinant
compensation, and identified the candidate loop functionals. Status:
proved/agent over Q, not independently audited or owner-checked.
No parameter search or resolution computation is used.

## 1. The prescribed source

Use R,A=J_f+kc+kd, its ordinary cover q_A:Q_A=P0+P2_c+P2_d -> A,
and L_A=ker q_A from the attached-row proof. Retain z=fy and put

    T_z=P2/k z22(z),       D=A/(0,0,fT),
    V=P0+T_z+P2,       pi:V -> D,
    Kbar=ker pi=L_A+S2^(s-1),       s=dim fT.

The components of pi send their heads to f,c,d. The actual cut,
coefficient section, and new Z map are proved in
`2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md`.
In particular Kbar is in rad V, h(Z,Kbar)=3, and its vertex-one minus
vertex-zero dimension is three.

Set d=dim T=318351 and choose exactly m=2d-5=636697. Define

    W*=A+T_z^m,
    U*=U_min+T_z^zero,       U_min=Q_A+P2^m.

The map q*:U* -> W* is q_A, the m ordinary covers P2 -> T_z, and
zero on the last summand. Thus its actual kernel is

    K*=L_A+S2^m+T_z^zero.

Put M*=Hom_k(D,K*), B*=R semidirect M*, and

    E*=U*(first)+V(second),
    (u,v)theta=(theta pi(v),0).

The image, annihilator, and action-quotient are exactly

    E*M*=K*(first),
    ann E*=U*(first)+Kbar(second),
    E*/E*M*=W*(first)+V(second).                           (1)

The generator is G*=R+Z+E*.

## 2. Scalar operators and basicness

Every k-linear map D -> K* is used in the evaluation. The induced
endomorphisms on these two spaces must therefore be the same scalar.
Subtracting the corresponding identity of E* leaves exactly

    Hom_R(W*+V,U*+Kbar),                                  (2)

with all four blocks retained.

Neither A nor T_z has a projective R-summand. This is supplied for A
by the attached-row proof; T_z has simple top S2 and is a proper
quotient of the indecomposable P2. Thus every map W* -> U_min has
radical image: a nonzero projective-top image would give a split
surjection onto an indecomposable projective.

On ordinary R-tops, a map in the zero-operator ideal has only the
possible directions

    V(second) -> U_min(first) -> T_z^zero(first),
    V(second) ----------------> T_z^zero(first).

The first-quotient map kills T_z^zero, and all maps into Kbar are
top-zero. A product of three zero-operator maps is therefore top-zero.
R-linearity and the finite Loewy length imply that this ideal is
nilpotent. End(E*) has split residue k. Consequently G* is a basic
five-object generator; E* is distinguished from its inflated summands
by its nonzero action image.

## 3. The exact negative-unit sign

Let C_R be the old projective source-Hom matrix and zcol=(0,1,1)^tr.
For an ordinary module M write

    beta(M)=h(M,Z)-h(M,R) C_R^(-1) zcol,
    delta(M)=h(Z,M)-dim M_1+dim M_0.

Projectives have both values zero. The actual cut gives
beta(T_z)=delta(T_z)=1. For beta, h(T_z,Z)=1 and its outgoing
projective row is row_P2-(1,1,1). For delta, its Z maps have parameters
f,zeta, whereas its vertex-one minus vertex-zero dimension is one.

The actual A maps give

    h(A,P0)=h(A,P1)=2d+1, h(A,P2)=2d, h(A,Z)=2.

The terminal heads map independently into coefficient socles; the
additional maps into P1 and P0 are the attached-row inclusion and
its composition with a. There is no P2-head map, because the proper
coefficient row fT cannot map onto the full T row. Since
C_R^(-1)zcol=(2-d,d-3,2)^tr, beta(A)=3-2d.

Eliminating the old R block in the actual Hom matrix of (1) gives

    delta_E=delta(U*)+delta(Kbar)=1,
    beta_E=beta(W*)+beta(V)=(3-2d+m)+1=-1.

The residual Z diagonal is zero. Thus the residual matrix in order
(Z,E*) is [[0,1],[-1,*]]. Since det C_R=-1, the actual basic Cartan
determinant is -1. The multiplicity was fixed by this equation, not
selected by a search. The full scalar Hom counts are the separate
construction of /root/geometric_orientation.

## 4. The old approximation is genuinely changed

The first action-quotient gives an actual map eta:E* -> W* -> A.
Its composition with the augmentation-head map A -> S0 is nonzero.
It cannot factor through q_A: restricting a proposed lift to the
first A quotient would split q_A, contrary to nonprojectivity of A.
Thus the former argument that correcting maps miss the P0/rad P0
graph does not apply. No claim that eta alone is a full approximation
is made.

## 5. The full radical square misses m explicit endomorphisms

For each 1<=j<=m define a_j on the first P2_j summand by

    P2_j -> T_z_j -> T_z^zero(first),

and set it zero elsewhere. This is a zero-operator B-map: it factors
through W*, kills K*(first), and lands in the first annihilator. Its
square is zero. Let ell_j take the ordinary-top matrix entry from
this first P2_j to the first T_z^zero. Then ell_i(a_j)=delta_ij.

Each ell_j vanishes on the FULL evaluator corner of the radical
square of Lambda*=End_B*(G*), as follows.

For products of evaluator radicals, both first-to-first top blocks
map U_min to T_z^zero and kill T_z^zero. The first-to-second block
is top-zero because its target is Kbar. Hence the first-to-first top
of any such product is zero.

For a product through an old projective P_i, its restriction to the
first P2_j factors through T_z_j. Every map T_z -> P_i has radical
image, so subsequent R-linear maps cannot reach the T_z^zero top.

For a product through Z, projection of its second map to the first
T_z^zero top is a map Z -> S2. This is zero because a' is onto in Z.
These exhaust all intermediate objects of G*.

Thus the m classes of a_j are independent in the actual Gabriel-loop
space at E*, and

    dim Ext^1_Lambda*(s_E,s_E) >= m=636697.

The one-dimensional simple s_E has infinite projective dimension by
Igusa--Liu--Paquette, arXiv:1103.5361v1, Theorem 2.2; the exact primary
source locator is retained in
`2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md`.
Therefore this negative-unit source has infinite global dimension.

The obstruction is the actual quotient-to-kernel head map between
the repeated nonprojective T_z quotient and the independent T_z^zero
kernel. The universal evaluator binds them into one indecomposable
object without making those maps radical-square products. A successor
must change that map or its factorization, rather than only changing
the number of copies. No successor or determinant for it is asserted
here.

Source provenance: frozen scratch SHA256 `3bffb40172a0355ae893b3772809ad504560049c1eb3b70608289541fcf53719` before date, link, and record normalization.

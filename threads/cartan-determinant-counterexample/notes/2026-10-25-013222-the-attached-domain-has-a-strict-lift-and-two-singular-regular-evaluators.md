# Changing the evaluation domain to the attached row

Date: 2026-10-25T01:32:22+09:00
Agent: /root/field_reductions
Recorded by: /root
Status: proved/agent over Q, not independently audited or owner-checked.
The parent proposed the domain change and the strict endomorphism lift.
The actual attached-row cover is supplied by /root/graded_realization in
`2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md`.
No coefficient-family census or computation is used.

## 1. The actual cover and endomorphism action

Retain the repaired source R with terminal left actions f,h. Put

    A=J_f+kc+kd,       J_f=(fT,fT,fT),       s=dim fT,
    Q=P0+P2_c+P2_d,
    pi:Q -> A,        e0 |-> f, e2_c |-> c, e2_d |-> d.

The supplied source proof constructs the exact ordinary cover

    0 -> L -> Q -> A ->0,
    L ~= rad P0 + X + X_(1-f).                            (1)

The module A has no projective summand. Its ordinary endomorphisms are
exactly a common scalar on J_f,c,d, plus independent maps sending c,d
to arbitrary vectors of the vertex-two row fT and killing J_f. Indeed
End_T(fT)=fTf=k, and the coefficient products of c,d are f,h. Their
linear independence forces the same scalar on both terminal heads.
Consequently

    S=End_R(A)=k + (fT)_c + (fT)_d,
    (rad S)^2=0.                                          (2)

For (r,t) in rad S, define its action on Q by sending the c and d
projective heads to z22(r),z22(t) in the c-projective copy and killing
P0 and both P2 radicals. These are R-maps. Their products are zero,
and pi intertwines them with (2), since c z22(r)=fr=r. Together with
the scalar identity, they define an actual strict S--R structure on Q.

Every vector of L has zero c,d projective-head coordinates. Hence

    (rad S)L=0,       (rad S)A=F2,
    F2=(0,0,fT) subset J_f.                                (3)

The sequence (1) splits as LEFT S-modules. Choose lifts of c,d to their
projective heads and lift F2 by the coefficient section

    w:F2 -> Q,       r2 |-> z22(r) in P2_c.                (4)

The remaining vectors of A may be lifted to rad-S-annihilated vectors
of Q: at vertex zero use e0 for f and coefficient vectors in P2_c
for fI; at vertex one use P2_c coefficient vectors. These k-linear
choices are S-linear, because only c,d have nonzero radical action.
No R-linear splitting of (1) is asserted.

## 2. Universal k-evaluation is indecomposable but has determinant zero

First use M_k=Hom_k(A,L), B_k=R semidirect M_k, and E=Q(first)+Q(second)
with (q1,q2)theta=(theta pi(q2),0). Then

    EM_k=L(first),    ann E=Q(first)+L(second),
    E/EM_k=A(first)+Q(second).

All k-linear evaluation tests force a scalar operator. The complete
zero-operator part is Hom_R(A+Q,Q+L), retaining all four blocks.
This is an actual Hom description, not an imported coefficient theorem.

The zero-operator endomorphism ideal is nilpotent. Any map A -> Q has
image in rad Q: otherwise projection onto an indecomposable projective
summand would be surjective and split a projective summand off A.
Also L is contained in rad Q because pi is minimal. Thus, modulo the
ordinary radical of Q+Q, a zero-operator endomorphism has only its
second-to-first block. A product of two has image in rad(Q+Q);
iteration and R-linearity force eventual zero. Therefore End_B(E)
has split residue k and E is indecomposable.

Let Z be the retained path carrier. Its maps into A vanish: a Z map
has row parameter in the augmentation socle of fT, whereas the unique
augmentation socle in T is in the different row gT. Thus

    Hom_R(Z,A)=0,
    h(Z,Q)=3,       h(Z,L)=3,       h_B(Z,E)=6.              (5)

Here h(Z,P_j)=1 for each old projective, and (1) gives the equality
of the first two map spaces in (5). Since dim A=(s,s,s+2), the
annihilator Q+L has difference six between vertices one and zero.
For the actual basic generator R+Z+E, the complete source-Hom rows obey

    row_Z = row_P1 - row_P0.                               (6)

On old projective columns this is the known source Cartan difference;
on Z it is 1=1-0; on E it is exactly (5) and the annihilator dimension
difference. All five objects are distinct split indecomposables, since
E has nonzero evaluation action. Thus its basic Cartan determinant is
zero and its global dimension is infinite.

## 3. Natural S-balancing loses the vertex-two row

Now use the actual S action (2)--(4). Formula (3) gives

    M_S=Hom_S(A,L)=Hom_k(D0,L),       D0=A/F2.               (7)

Therefore the regular balanced evaluator Q+Q acts through Q -> D0;
it does not detect the entire domain A. Its image is still L(first),
but its annihilator is

    Q(first)+Lbar(second),       Lbar=pi^(-1)(F2),           (8)

strictly larger than Q+L. In fact Lbar=L+F2 by the R-linear section
(4). This is failure of joint detection, not failure of tensor exactness
in (1), which is left-S split.

For this REGULAR evaluator, the same five-object determinant obstruction
persists. All maps Z -> Q already land in L by Hom(Z,A)=0, so
h(Z,Lbar)=3 and h(Z,E)=6. The first two dimensions of D0 are still
s,s, so the annihilator Q+Lbar again has difference six. Equation (6)
holds unchanged. The scalar operator and the nilpotent correction proof
remain valid: Lbar is in rad Q, since F2 is in rad A, and the first
quotient is still A. Hence this regular balanced object is indecomposable
and its basic five-object algebra has determinant zero.

This does not close arbitrary nonprojective S-coefficient base changes.
Such a tensor quotient can remove a coefficient socle vector from Q
and create new maps from the retained path module. The one prescribed
cut developed next is a separate actual operation, not a consequence
of the regular-case row identity.

Source provenance: frozen scratch SHA256 `a1d3ad867b3d277a701543dc271eb5527df8c85bf7a0089bd5e23c584f07ee9f` before date, link, and record normalization.

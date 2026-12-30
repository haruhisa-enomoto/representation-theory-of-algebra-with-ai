# The opposite-corner attachment removes the top transfer

Date: 2026-10-25T03:23:59+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor construction: `/root` selected the opposite-corner twist;
`/root/graded_realization` supplies the actual pushout and the relation
signs below. Status: `proved/agent` at the displayed factorization
scope over Q, not independently audited or owner-checked.

The original projection pushout splits an inflated summand B_t from
its aggregate evaluator, by the graded agent's separate construction.
Consequently its visible upper-right transfer is not called a Gabriel
loop here. This note concerns the changed pushout with the r attachment.
It proves actual projective factorizations and split localness of the
changed evaluator. It does not assert finite global dimension.

## 1. The supplied pushout and the changed relation

Retain the encoded coefficient source and the coupled tower W_m.
Write the ordinary projective cover as

    P_W=P0+P2_C+P2_D+sum_(i=1)^m P2_(Y_i).

The graded agent's ordinary kernel is

    Omega_R W_m=X+J_(1-f)+B_b+S2^(m-1).

Push this kernel out onto B_b by the map which is identity on B_b,
zero on J_(1-f) and the terminal simples, and sends eta in X to
J_N(r eta) in the coefficient row of B_b. Here

    r in e_iTf, i!=f,g,   rx=0, rf=r, ry=w,
    z=fy,                fw=hw=0,
    fz=z, hz=0,          w and z linearly independent.

These corner identities are supplied by
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`.
Denote the resulting epimorphism and kernel by

    q_r:U_r -> W_m,       ker q_r=B_b.

After eliminating the separate B_b variable, the defining coefficient
relations in U_r are

    D eta-C(h eta)-Y_m(f eta)=P0(r eta),       eta in X,
    C J_(1-f)=0,
    Y_i z=Y_(i-1) f,                         2<=i<=m.       (1)

The first line is interpreted at the three coefficient-row vertices
of X=(I,T,T). In particular its vertex-two instance gives

    D z-Y_m z=P0(w).                                    (2)

There is no relation killing Y_1 z: it represents the retained
terminal extension vector of B_b. The projective P0 coefficient row
embeds, with J_N(t)=P0(t). All relations lie in the ordinary radical,
so the P0 head and the C,D,Y_i projective heads remain independent.

The second source and its quotient stay fixed:

    V=P0+T_z+P2,       T_z=P2/kz22(z),
    pi:V -> A_C=A/kz_2,       L=ker pi.

Define the actual full evaluator

    M_r=Hom_k(A_C,B_b),       B_r=R semidirect M_r,
    E_r=U_r(first)+V(second),
    (u,v)theta=(theta pi(v),0).                           (3)

The same elementary evaluation identities give

    E_r M_r=B_b(first),       ann E_r=U_r+L,
    E_r/E_rM_r=W_m+V.                                    (4)

## 2. All T_z maps into U_r have zero projective-head component

A map T_z->U_r is determined by the image of its terminal projective
head, a vector in (U_r)_2 annihilated by the coefficient z relation.
Write its directed part as

    P0(A aa'+B ba'+C0 ac+D0 ad)
       +lambda C+mu D+sum_i nu_i Y_i.                    (5)

Its remaining component is a coefficient-terminal vector. Such
coefficient vectors already annihilate z and contribute nothing to
the following condition.

Use (1) to eliminate the D coefficient row. The remaining coefficient
space has the P0 row, the C fT row, and the Y_i rows, modulo only
Y_i z-Y_(i-1)f for i>=2. In particular the P0 row is independent
of the others. The z product of (5) is

    P0((A+C0)z+mu w)
       +lambda C z+mu Y_m z+sum_i nu_i Y_i z.             (6)

The P0 component and independence of z,w force

    mu=0,       C0=-A.

The C row then forces lambda=0. Finally the vectors Y_1z and
Y_i z=Y_(i-1)f, i>=2, are independent in the remaining Y quotient:
they use z in the first block and distinct f coordinates in the
preceding blocks, with f,z independent. Hence every nu_i=0.

Thus every map T_z->U_r has directed image in exactly the possible
subspace

    span{P0(aa'-ac), P0 ba', P0 ad},                     (7)

plus coefficient-terminal outputs. All vectors in (7) lie in the
ordinary radical of U_r. In particular the former map with head
D-Y_m does not exist: its z product is the nonzero P0(w) in (2).
This is an actual changed relation, not a top-dimension argument.

## 3. Every remaining transfer factors through old projectives

The three directed maps in (7) have explicit old-projective lifts.
The maps T_z->P1 with head images a'-c and d are defined, because

    (1-f)z=0,       hz=0.

Composing them with a:P1->P0->U_r gives the first and third maps
in (7). For the middle map, compose a'-c with b:P1->P0->U_r.
The resulting image is

    P0 b(a'-c)=P0 ba'-P0 J02(1).

Add the coefficient correction through P2: send the T_z head to
J22(1) in P2, and send the P2 head to P0 aa' in U_r. This supplies
P0 J02(1) and gives exactly P0 ba'.

Every coefficient-output map factors through P2 as well. For a
coefficient row originating in a C,D or Y_i projective coordinate,
use the P2->U_r map to that projective head and precede it by the
coefficient-valued T_z->P2 map. For the P0 coefficient row, use the
P2->U_r map with head image P0 aa'. These maps span all coefficient
outputs before taking the relations (1), hence span their quotient
too. All coefficient-valued maps T_z->P2 respect its z relation
because the coefficient ideal is square-zero.

Consequently the exact factorization statement is

    Hom_R(T_z,U_r)=[add R](T_z,U_r).                     (8)

The other two summands of V are already ordinary projective. Thus

    Hom_R(V,U_r)=[add R](V,U_r).                         (9)

In (8)--(9), the notation means actual sums of maps through the old
projective modules, not equality of their dimensions.

## 4. Consequence for the evaluator radical calculation

The full-evaluation matrix calculation writes a zero-scalar operator
on E_r as

    [ alpha q_r    beta  ]
    [ gamma q_r    delta ],

with alpha:W_m->U_r, beta:V->U_r, gamma:W_m->L, delta:V->L.
Equation (9) proves that every pure upper-right beta endomorphism
factors through an inflated old projective as a B_r-map. Indeed
projection E_r->V is B_r-linear, and inclusion U_r->E_r is an
annihilator inclusion, so the ordinary factorization is a literal
B_r-factorization.

The quotient W_m+V and the kernel L in the second source are
unchanged. Therefore the previously constructed factorizations

    Hom_R(W_m,L)=[add(R+S2)](W_m,L),
    Hom_R(V,L)=[add R](V,L)

from
`2026-10-25-023143-retaining-the-terminal-simple-removes-all-evaluator-loops.md`
remain actual factorizations of the gamma and delta blocks in the
new B_r. Their use here retains that constructing agent's provenance.

Thus the beta, gamma and delta blocks factor through the retained
inflated modules. The next section supplies the remaining first
diagonal factorization and, with it, the changed-source localness.

## 5. The first diagonal block also factors through old projectives

The parent observed that the projective lifts in Section 3 kill f
and can therefore be used before passing through the W_m pushout.
We develop that observation at the actual map level.

First let Y_m->U_r be any map, with images v_i for its projective
heads. The first relation says v_1 z=0, so Section 2 applies.
Each possible directed term in (7) kills f: its coefficient
multiplier is respectively 1-f,x,h, all of which annihilate f.
Coefficient outputs kill f as well. Thus v_1 f=0. The subsequent
relations v_i z=v_(i-1)f now show inductively that every v_i kills
both z and f and has the same form (7).

Choose the Section 3 projective lift separately for each head.
The lifts themselves kill f, before mapping to U_r: a'-c and d
in P1 have multipliers 1-f,h; coefficient vectors in P2 kill the
coefficient ideal. Consequently these lifts define a map Y_m->P
for a finite sum P of P1 and P2, and kill both f-row components of
the original W_m pushout attachment. They extend through W_m by
zero on Q_A. Subtracting the resulting projective factorization
from a map W_m->U_r leaves a map through A. It remains to treat
Hom_R(A,U_r).

Here the coefficient normal forms at vertices zero and one are

    (U_r)_0,coef=P0*T + C*fI + sum_i Y_i*I,
    (U_r)_1,coef=P0*T + C*fT + sum_i Y_i*T.               (10)

The arrow a embeds the former into the latter coordinatewise.
It is also injective on the entire U_r: the additional P0 head
maps to its independent directed a vector. Equivalently the
vertex-one relations intersect the old vertex-zero coefficient
space exactly in the relations with eta in I in (1). Thus no
unrecorded kernel of a is used in (10).

Consider a map A->U_r, and denote its coefficient-row map by phi
and its c,d images by p,q. Since that row is coefficient-annihilated,
its vertex-zero image lies in the coefficient part of (10). The
c coefficient-product equation gives

    phi_1(f t)=p J21(t) for every t in T.                 (11)

Write the directed part of p as in (5). In the normal forms of
(10), its J21 multiplier has components

    P0: A*1+B*x+C0*f+D0*h+mu*r,
    C:  lambda*f+mu*h,
    Y_i: nu_i*1+delta_(i,m)*mu*f.                         (12)

The equalities phi_1(f)=phi_1(ff) force (12) times 1-f to be
zero. The C row forces mu=0, the Y rows force all nu_i=0, and
independence of 1-f,x,h forces A=B=D0=0. Only the directed terms
C0*P0 ac and lambda*C remain. But phi_1(f) must lift from
vertex zero along a, because f occurs in A's vertex-zero J_f row.
The C row at vertex zero is fI, which does not contain f. Formula
(10) therefore forces lambda=0.

It follows that the whole row map phi is C0 times the coefficient
f row in P0: its vertex-one values follow from (11), its vertex-zero
values from injectivity of a, and its vertex-two values from a'.
The d product equation is now

    q J21(t)=C0*P0(h t).

Applying (12) to q, independence of f,h in the C row first kills
its C,D head coefficients; the Y rows kill its tower heads; and
independence of 1,x,f,h leaves precisely C0*P0 ad. Therefore the
directed part of every map A->U_r is the scalar multiple

    coefficient row fT -> P0(fT),
    c -> P0 ac,       d -> P0 ad.                        (13)

This is the actual map A->P1 --a-> P0->U_r. The remaining
c,d outputs are coefficient-terminal vectors and factor through
P2 by the coefficient-lift construction of Section 3. Hence

    Hom_R(A,U_r)=[add R](A,U_r),
    Hom_R(W_m,U_r)=[add R](W_m,U_r).                     (14)

Every map in (14) has ordinary radical image in U_r. This is also
visible directly from (7), (10) and (13); in particular none sends
the W_m head to the P0 head or a terminal head of U_r.

## 6. Split localness and the exact loop conclusion

For the full evaluation in (3), the kernel of the scalar-operator
homomorphism End_Br(E_r)->k consists of the four blocks in Section 4.
By (14), the first diagonal block has ordinary radical image.
The lower blocks land in L subset rad V. Therefore only the
upper-right block may act nontrivially on ordinary tops. Squaring
this ideal gives radical-valued maps; iterating raises the finite
ordinary radical filtration. The scalar kernel is consequently
nilpotent, so End_Br(E_r) is split local.

All four radical blocks now factor through inflated retained
modules: alpha and beta through R, gamma through R+S2, and delta
through R. These ordinary factorizations give actual B_r maps
using the quotient in (4) and the annihilator inclusion there.
Thus

    rad End_Br(E_r)=[add(R+S2)](E_r,E_r).                 (15)

In the basic generator R+Z+S2+E_r, the evaluator Gabriel-loop
space is zero: every factorization in (15) passes through a
different indecomposable retained object, hence lies in the full
radical square. This is a positive change of the current source,
not a global-dimension conclusion. The old D-Y_m transfer is
blocked by (2), and all of its surviving replacements have the
explicit factorizations above. Further homological work must use
the changed kernels rather than transfer a loop from the former,
decomposable aggregate evaluator.

Source provenance: frozen scratch SHA256 `e52c01668d4ed609b9e53e6fa43ba7b37f193dc79041eeb43387b6c08e01cc66` before date, link, and current-status normalization.

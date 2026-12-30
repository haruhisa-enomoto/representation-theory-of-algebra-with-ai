# Identity second quotient: actual Hom defects and evaluator localness

Date: 2026-10-25T03:23:59+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor construction: `/root` proposed the identity second quotient
and its determinant equation. The opposite-corner first pushout is
the constructing input of `/root/graded_realization`; the general
two-quotient determinant formula is the parent's input. Status:
`proved/agent` over Q, not independently audited or owner-checked.
No algebra/module computation is used. Global dimension is settled
by the separate attached-row degree argument cited below.

## 1. Actual changed source

Keep the opposite-corner pushout

    0 -> B_b -> U_r --q_r-> W_m -> 0

from `2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md`.
In particular the X part of the ordinary tower kernel is attached
by eta->J_N(r eta), with ry=w!=0. The supplied exact Z boundary
gives delta(U_r)=-1 for every positive m.

Replace the second epimorphism by the identity of the actual cut
module A_C=A/kz_2, where A=J_f+kc+kd and z=fy. Define

    M=Hom_k(A_C,B_b),       B=R semidirect M,
    E=U_r(first)+A_C(second),
    (u,a)theta=(theta(a),0).                              (1)

This is an actual module over the square-zero extension, with

    EM=B_b(first),       ann_M E=U_r(first),
    E/EM=W_m(first)+A_C(second).                          (2)

The second kernel is zero. No second copy of L_A or X is present
in this source. Retain the inflated generator objects R,Z,S2 and E.

## 2. Complete outgoing cut-domain facts used by the determinant

The ordinary maps from A to P0 have a unique directed part:

    row fT -> P0(fT),       c->ac,       d->ad,

up to a common scalar. Its two terminal coefficient outputs are
arbitrary. Indeed the c coefficient-product equation forces its
directed multiplier A*1+B*x+C*f+D*h to lie in Tf; multiplication
by 1-f and independence of 1,x,f,h leave only C*f. The d equation
then gives C*h. The same argument for P1 gives the canonical
inclusion A->P1 as its sole directed part. For P2 there is no
directed part, because its head multiplier is 1, which cannot lie
in Tf up to a nonzero scalar.

The canonical maps to P0 and P1 send the cut vector z_2 to the
nonzero corresponding coefficient z vector. The coefficient-output
maps kill it. Passing to A_C therefore leaves exactly two arbitrary
coefficient-head outputs for each old projective target:

    h_R(A_C,(P0,P1,P2))=(2d,2d,2d).                      (3)

Every A_C->Z map kills the entire coefficient row, since its
vertex-zero part is zero and a,a' transport that row. Its c,d heads
may independently map to the terminal generator of Z. The same
statement with target S2 gives

    h_R(A_C,Z)=2,       h_R(A_C,S2)=2.                    (4)

These are actual factorizations through the two terminal quotients
A_C->S2, not additive predictions from the cut sequence.

For the fixed projective block C_R one has
(1,1,1) C_R^(-1)=(-1,1,0). Consequently the defined Hom defects are

    beta(A_C)=2-2d,       gamma(A_C)=2,
    beta(A_C)+(d-1)gamma(A_C)=0.                         (5)

## 3. All cut-domain maps into the new first source factor

The actual calculation in
`2026-10-25-032359-the-opposite-corner-attachment-factors-all-evaluator-loops.md`
proves that every A->U_r map is a scalar multiple of

    row fT -> P0(fT),       c->P0 ac,       d->P0 ad,

plus arbitrary coefficient-terminal c,d outputs. The P0 coefficient
row embeds in U_r, so the displayed canonical map does not kill
z_2. It therefore does not descend to A_C. All remaining maps do,
and factor as

    A_C -> S2^2 -> U_r.                                  (6)

The socle outputs in (6) are precisely coefficient-terminal vectors;
they lift through old P2 copies, using the actual first-projective
heads and P0 aa'. Thus they also factor through add(R).

For completeness, the coefficient-terminal space of U_r has dimension

    (m+1)d+s-m+1,       s=dim fT.

This follows from its normal form P0*T+C*fT+sum Y_i*T modulo the
m-1 independent relations Y_i z-Y_(i-1)f. Hence (6) also gives

    h_R(A_C,U_r)=2((m+1)d+s-m+1).                        (7)

The same companion factorization proof supplies

    Hom_R(W_m,U_r)=[add R](W_m,U_r),                     (8)

and every map in (7)--(8) has ordinary radical image in U_r.
These statements concern the new nonsplit first source; no
factorization through the former split U is used.

## 4. Actual basicness and the absence of evaluator loops

Full evaluation in (1) forces one common scalar operator. Since the
second kernel is zero, a zero-scalar endomorphism has only the blocks

    [ alpha q_r    beta ]
    [    0          0   ],

with alpha:W_m->U_r and beta:A_C->U_r. Equations (7)--(8) show
that these maps have ordinary radical image. Their ideal is therefore
nilpotent by the finite ordinary radical filtration. The quotient is
k, so End_B(E) is split local.

Moreover both blocks factor through old R-projectives. Projection
from E to W_m or A_C is B-linear, and inclusion of U_r is an
annihilator inclusion. These ordinary factorizations therefore give
literal B-factorizations. Conversely a factorization through R
cannot be an automorphism of the noninflated indecomposable E.
It follows that

    rad End_B(E)=[add R](E,E).                            (9)

Thus G=R+Z+S2+E is basic with six summands, and its evaluator
Gabriel-loop space is zero. This is a loop statement only; it does
not assert that all simples have finite projective dimension.

The same argument gives the natural equality of subfunctors

    rad Hom_B(G,E)=Hom_B(G,U_r),                          (10)

because the inflated sources map into ann E and every evaluator
radical has precisely the first-row form above. The changed first
projective kernel is consequently the represented module H(U_r).
Its subsequent relative resolution is treated in the companion kernel notes.

## 5. Exact negative-unit equation

Apply the parent's actual basic two-quotient determinant theorem
`2026-10-25-032359-full-evaluation-has-an-exact-two-quotient-determinant-formula.md`.
Its incoming factor is delta(U_r)=-1, since the second kernel is
zero. The ordinary tower has the constructed values

    beta(W_m)=3-2d+m,       gamma(W_m)=1.

Combining these with (5) yields the exact basic Cartan determinant

    det C(End_B(G))
      =- [beta(W_m)+beta(A_C)
                  +(d-1)(gamma(W_m)+gamma(A_C))]
      =-(m+2-d).                                        (11)

Choose the prescribed positive multiplicity m=d-1=318350. Equation
(11) is then -1. This is one actual composition of the r-attached
first quotient with an identity second quotient, selected by its
exact sign equation. The construction, basicness and Hom defects
are established here; infinite global dimension is established in the separate degree argument.

## 6. Complete six-object Hom matrix

The parent supplied the following full-matrix assembly from the
actual map descriptions above. We record its derivation and every
entry, leaving the separate scalar certificate to the parent.
Put

    S=(m+1)d+s-m+1.

This is the dimension of the coefficient-terminal space of U_r,
and it is exactly its vertex-two socle dimension. Indeed the J21
multiplier of a directed vector has the three components (12) in
the companion factorization note. Vanishing of the C component
kills its C,D head coefficients; vanishing in the Y rows kills
all tower heads; independence of 1,x,f,h then kills the four
directed P0 coefficients. Thus no extra directed simple occurs.

The complete T_z maps into U_r have the three directed choices
P0(aa'-ac), P0ba', P0ad and arbitrary coefficient output. Thus
h(T_z,U_r)=S+3. The independent Y_m head choices give m(S+3)
maps, all extending across the tower attachment by Section 5 of
the companion proof. Together with h(A,U_r)=1+2S this gives

    h(W_m,U_r)=(m+2)S+3m+1,
    h(A_C,U_r)=2S,
    h_B(E,E)=1+h(W_m,U_r)+h(A_C,U_r)
             =(m+4)S+3m+2.                              (12)

The ordinary dimensions of U_r follow directly from its presentation:

    u=((m+1)d-m+s, (m+1)d+s+2, (m+1)d+s+7)^tr.           (13)

Using delta(U_r)=-1 and its first two dimensions gives h(Z,U_r)=m+1.
The incoming S2 count is S. The outgoing counts use the actual
quotient W_m+A_C, so the complete old-projective row is

    v=(4d+1+m(d+3), 4d+1+m(d+2), 4d+md),
    h(E,Z)=h(E,S2)=m+4.                                 (14)

In source-row convention, order the six indecomposables as
(P0,P1,P2,Z,E,S2). Their complete Hom matrix is

    [ C_R             zcol       u                   e2;
      (1,1,1)         1          m+1                 0;
      v               m+4        (m+4)S+3m+2         m+4;
      d(1,1,1)        1          S                   1 ], (15)

where zcol=(0,1,1)^tr and e2=(0,0,1)^tr. Every entry in (15)
counts actual maps, and split basicness was established in Section 4.

Eliminating the old C_R block yields, in order (Z,E,S2),

    [ 0,         -1,                0;
      m+5-4d,    eta,               3;
      1-d,       s-m+1-d,           1 ],                 (16)

where eta is the diagonal Schur entry determined by (12)--(15).
It is unnecessary for the determinant (11), but no unknown Hom
entry remains in the full matrix (15).

## Subsequent closure

The same identity-domain algebra has infinite global dimension by
[the attached-row projective-dimension argument](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
That proof uses the actual full approximations and a nonsplit kernel
extension; it does not require a direct-summand return from the coupled
radical kernel. The present calculation remains its construction evidence.

Source provenance: frozen scratch SHA256 `65485da3c0c1dcbb039590c2fa7baaba69da12653894826d4b893e6f038bf202` before date, link, and current-status normalization.

# A single coefficient-socle cut creates exactly one new path-carrier map

Date: 2026-10-25T01:32:22+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor construction: /root selected z=fy and the quotient S/k phi,
and supplied the reserved-cycle argument in Section 3. Status:
proved/agent over Q; not independently audited or owner-checked.
The full endomorphism Hom matrix and basicness are the separate
construction of /root/geometric_orientation. No family scan is used.

## 1. The specified strict tensor quotient

Use Q,A,L,S and the strict S action in
`2026-10-25-013222-the-attached-domain-has-a-strict-lift-and-two-singular-regular-evaluators.md`. Put F2=(0,0,fT), and write
w:F2 -> Q for the coefficient section into the c-projective summand.
The left S action on L is trivial. The parent selects

    z=fy !=0,
    phi in rad S: c |-> z2, d |->0, J_f |->0,
    C=S/k phi.                                            (1)

The nonvanishing follows also from generation by x,y: if fy were
zero, fx=0 would imply fT=kf, whereas its supplied projective radical
cover is nonzero. Since (rad S)^2=0, k phi is a two-sided ideal.
The strict lift of phi sends the c-projective head to w(z), kills
the d-projective and P0, and kills all projective radical vectors.
Consequently the actual tensor objects are

    Q_C=Q/k w(z),       A_C=A/k z2,       L_C=L.             (2)

The last equality is an actual embedded module identification:
C tensor_S L=L, and L intersects k w(z)
trivially because pi(w(z))=z2. Thus

    0 -> L -> Q_C -> A_C ->0                               (3)

is exact. The left-S splitting in the companion note also proves
tensor exactness directly; no Tor vanishing is presumed.

Set D0=A/F2, so the evaluation bimodule is unchanged:

    M=Hom_S(A,L)=Hom_k(D0,L).

The balanced module E_C=Q_C(first)+Q_C(second) acts by

    (q1,q2) theta=(theta pi_bar(q2),0),
    pi_bar:Q_C -> D0.                                     (4)

In particular this evaluator is defined by the actual tensor quotient,
not by a chosen pair of vector-space dimensions. Put Lbar_C=ker pi_bar.
The section w descends modulo kz and gives the actual R-decomposition

    Lbar_C=L + (F2/kz2).                                  (5)

The image, annihilator, and action-quotient are exactly

    E_C M=L(first),
    ann E_C=Q_C(first)+Lbar_C(second),
    E_C/E_C M=A_C(first)+Q_C(second).                      (6)

Here L always denotes the original ordinary kernel, not its quotient.
The summand F2/kz2 in (5) is an inflated sum of vertex-two simples.
No splitting of that summand out of the evaluator itself is asserted.

## 2. The new map is explicit

In the truncated c-projective summand of Q_C, define

    b_new:Z -> Q_C,
    1 at vertex1 |-> z21(f),
    1 at vertex2 |-> class of z22(f).                      (7)

The a' condition holds by coefficient-row transport. The c and d
conditions are respectively fx=0 and fy=z, the latter now killed
by the quotient. Coefficient-ideal products of these vectors are zero.
Hence (7) is an actual R-map. Its composite with pi_bar is nonzero
at vertex one and zero at vertex two, so (7) does not land in Lbar_C.

All maps Z into that truncated summand are given by parameters r in T
satisfying

    rx in kz,       ry in kz.                              (8)

The old socle parameter zeta satisfies both products zero. The new
parameter f satisfies (8). The next section proves these are the
only directions for the specified encoding.

## 3. The encoding prevents a second new direction

Let x^{-1}_0 denote the inverse of x on 1-f, extended by zero at f.
The key actual encoding property is

    z x^{-1}_0 y is not in k z.                            (9)

Use the prescribed corner bases and matrix-unit cycles in Section 2
of the parent's
`2026-10-25-004405-a-two-generator-morita-encoding-gives-an-explicit-eleven-simple-negative-unit-algebra.md`.
In a nonzero large corner fAe_j, the entries of fy occur at columns
r+2, for 1<=r<=b_j=dim fAe_j. Its last nonzero coefficient v_(b_j)
is at column b_j+2. Multiplying by x^{-1}_0 rescales it by a nonzero
rational number. The cycle part of y then moves it to column b_j+3,
where z has no entry. This column exists since b_j+3<=N.

No extra entry to a large target can cancel it: all such extra entries
from a large source block are in source row one, while z is supported
only at columns at least three. Extra entries to the two small targets
may use other source rows, but their total products lie in fTf or fTg.
The first is zero here because the factors are radical and fTf=k;
the second is zero because fTg=0. In any event they do not contribute
to the specified large successor column. Thus its coefficient is
nonzero, proving (9) without changing the encoding.

Suppose (8) holds and write rx=lambda z. Since x is invertible on
1-f, this gives

    r=rf+lambda z x^{-1}_0.

As fTf=k, left multiplication by f and then by y gives

    f r y=epsilon(r)z+lambda z x^{-1}_0 y.

The left side is in kz. By (9), lambda=0. Therefore rx=0, so r=rf.
The condition ry in kz now implies

    (r-epsilon(r)f)x=(r-epsilon(r)f)y=0.

Since x,y generate the augmentation ideal, this difference lies in
the unique right augmentation-socle line k zeta. Hence the full
solution space of (8) is

    k f + k zeta.                                         (10)

## 4. The exact row defect is one

The two untouched projectives in Q_C contribute one Z map each, and
the truncated c-projective contributes the two maps in (10). Thus

    h_R(Z,Q_C)=4.

On the other hand h_R(Z,L)=3 by Hom_R(Z,A)=0 and the original cover.
Also Hom_R(Z,S2)=0, since a' is onto on Z. Decomposition (5) therefore
gives h_R(Z,Lbar_C)=3. Using (6),

    h_B(Z,E_C)=7.                                         (11)

The difference between the vertex-one and vertex-zero dimensions of
ann E_C remains six: Q_C has the same first two dimensions as Q,
and D0 has equal first two dimensions. Therefore

    h(P1,E_C)-h(P0,E_C)=6.

The exact new defect in the old row dependence is consequently one,
represented by (7). This calculation distinguishes the actual new
map from the unchanged coefficient-socle maps.

The companion full Hom/basicness calculation by /root/geometric_orientation
determines whether this one new direction has the required Cartan sign.
No determinant or global-dimension conclusion is inferred from (11)
alone, and no further socle cut is selected here.

Source provenance: frozen scratch SHA256 `a03b538434e6faf2670b078f01b2fcc4d1f3ec560a9ff21bdd9cbf9dc676b837` before date, link, and record normalization.

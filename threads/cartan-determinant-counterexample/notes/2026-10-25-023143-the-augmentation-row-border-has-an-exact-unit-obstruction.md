# The augmentation-row border and its exact unit obstruction

Date: 2026-10-25T02:31:43+09:00
Agent: /root/field_reductions
Recorded by: /root
Status: `proved/agent` over Q at the stated scope, not independently
audited or owner-checked. The current evaluator and its old five-object
Cartan matrix are constructing inputs of `/root/geometric_orientation`.
The exact dimension of one cut-target Hom space is left open. Its bounds
already exclude this adjunction at both specified multiplicities.

## 1. Source and notation

Use the full-cut source in
`2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`.
Thus

    U=P_W + T_w,     P_W=P0+P2^(m+2),
    V=P0+T_z+P2,     pi:V -> A_C=A/kz_2,
    L=ker pi=L_A,
    E=U(first)+V(second),
    E/EM=W_m+V,     ann_M E=U+L.

The source construction and split localness of E are supplied there.
The tower W_m is the pushout of the ordinary cover of A along

    alpha:L_A=R0+X+J_(1-f) -> Y_m,
    alpha(r,eta,b)=j_f beta_b(r)+(f eta)_last.

Set

    X_f=(fI,fT,fT),    d=dim T, s=dim fT, t=dim Tf.

The exact encoded input has d=318351, s=297, t=446. Here s=4*74+1
and t=6*74+2, from the f column and row of the supplied seven-projective
coefficient Hom matrix. The three source maps a,a',c,d on X_f are the
coefficient-row maps: a is inclusion, a' is identity, c is right x,
and d is right y. The coefficient ideal acts by zero. End_R(X_f)=fTf=k.

The actual opposite-corner construction of w=ry is in
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`.
It supplies rx=0, ry=w, and the maps j_r,j_zeta:Z -> T_w.

## 2. Old-projective and Z borders

The coefficient-row calculation gives

    h((P0,P1,P2),X_f)=(s-1,s,s)^tr,
    h(X_f,(P0,P1,P2))=(t,t,t),
    h(X_f,Z)=1,       h(Z,X_f)=0,       End(X_f)=1.       (1)

For the outgoing projective maps, a coefficient-row map is left
multiplication by an arbitrary element of Tf. Conversely a and a'
force the three row maps to agree, and c,d force that common map to
commute with x,y, hence with T. The row-zero inclusion respects I.
The Z quotient in (1) is augmentation. A map Z -> X_f would give an
augmentation-socle vector in fT. The supplied unique augmentation
socle lies instead in gTf, so that map is zero.

These facts also show X_f is a new split indecomposable summand:
it differs from the projectives and Z by its ordinary dimension vector,
and from E by its zero evaluation-ideal action. Thus the adjunction is
basic; no aggregate-module determinant is used.

## 3. The outgoing E border has no extension defect

Every map A -> X_f kills the coefficient row J_f. Indeed c times the
coefficient ideal generates that row, whereas the coefficient ideal
annihilates the target. The c and d heads have arbitrary independent
images in (X_f)_2=fT. Consequently h(A,X_f)=2s.

Likewise a map Y_m -> X_f has arbitrary images in fT for its m terminal
heads. All coefficient-row vectors are killed, so its defining relations
and both parts of alpha are killed. Such a map extends through the
pushout by zero on Q_A. Applying Hom(-,X_f) to the tower extension is
therefore right exact and gives

    h(W_m,X_f)=(m+2)s.

Projective evaluation and the zero coefficient-ideal action of X_f give

    h(V,X_f)=(s-1)+s+s=3s-1.

Since maps E -> an inflated module factor through E/EM, the actual
outgoing border is

    h(E,X_f)=(m+5)s-1.                                    (2)

## 4. The incoming E border and its sole open count

Write

    a_w=dim Hom_R(X_f,T_w).

First, h(X_f,A)=1: the source a' identity prevents directed c,d head
outputs, leaving precisely the coefficient-row endomorphism of fT.
That map lifts through the c-projective summand of Q_A, by sending the
coefficient row to its f row. Since h(X_f,Q_A)=3t, left exactness gives

    h(X_f,L_A)=3t-1.                                     (3)

Maps from an inflated source to E land in ann_M E=U+L. Therefore

    h(X_f,U)=(m+3)t+a_w,
    h(X_f,E)=(m+6)t-1+a_w.                               (4)

The count a_w is not assigned a guessed value. It satisfies the exact
bounds

    t+1 <= a_w <= s*d.                                   (5)

For the lower bound, all t maps through P2 remain independent after
the cut, since Hom(X_f,S2)=0. The additional map j_r composed with the
augmentation X_f -> Z does not lift to P2: at vertex one it sends t to
epsilon(t)r, whereas a lift with the same value r at f must be left
multiplication by r and sends z=fy to w!=0. For the upper bound, every
map is determined by its vertex-one linear map fT -> T; the injective
a and surjective a' in the source determine the other vertices.

More explicitly, the open count is the dimension of the linear maps
phi:fT -> T such that

    phi(fI) subset I,
    phi(tx)-phi(t)x in kw,
    phi(ty)-phi(t)y in kw   for every t in fT.             (6)

The target at vertex two is T/kw. This quotient need not be a right
T-module, so (6) is not replaced by a T-module Hom calculation.

## 5. Exact Schur matrix and exclusion of both specified multiplicities

Let C_R be the supplied old-projective source-Hom matrix

    [d+1,d,d-1; d+2,d+1,d; d+4,d+3,d+1],

of determinant -1. Eliminate this block in the six-object matrix,
using the supplied E border and (1)--(4). In order (Z,E,X_f), the
remaining exact Schur matrix is

    [ 0,          1,              -1;
      m+4-2d,     2m-2s+4,        m+2s+2-2d;
      1-t,        a_w-t-1,        1-t ].                  (7)

In particular the full basic Cartan determinant is exactly

    (m+4-2d)*a_w + 2dt+2d+mt-3m-2t-6.                  (8)

At the original negative-unit evaluator multiplicity m=2d-5, (8) is

    (4d-7)t-4d+9-a_w.

For the actual d,s,t, the bounds (5) place this determinant in the
integer interval

    [472111420,566661220].                               (9)

Thus retaining X_f does not give a Cartan unit in that construction.
No exact evaluation of the open Hom count (6) is required for (9).

The other specified multiplicity is m=d-4, chosen by the parent for
the distinct operation retaining S2. If one instead retains X_f at
that multiplicity, (8) becomes

    -d*a_w+(3d-6)t-d+6,

and is congruent to -6(t-1)=-2670 modulo d=318351. It is therefore
neither 1 nor -1, independently of a_w. This is only the X_f border;
it makes no assertion about the separately owned S2 adjunction.

The displayed Schur expansion and numerical bounds were evaluated by
exact SymPy arithmetic through `uv run python`. This is arithmetic on
the theoretically derived Hom entries, not a module computation or a
Hom-dimension certificate for (6).

Source provenance: frozen scratch SHA256 `2dd6dd448bc63a318f8738a45dc628694f3e81f66b39c158547eaa2107f9ac85` before date, link, and record normalization.
